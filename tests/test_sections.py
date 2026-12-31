"""Original synthetic documents and byte locations, independent of any publisher."""
from copy import deepcopy
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import re
import runpy
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "research" / "compare_sections.py"
tool = runpy.run_path(str(SCRIPT))
compare = tool["compare"]
SUBJECT = "demo.Reader.peek"
PARTS = ("declaration", "body", "condition")
SAME, DIFF, GAP = "same-bytes", "different-bytes", "unresolved"


def raw(obj):
    return json.dumps(obj, ensure_ascii=False, allow_nan=False).encode()


def record(n, declaration="peek()", body="Keep place.", condition="Open only.", prefix=""):
    doc = prefix.encode()
    spans = {}
    for key, line in (("condition", condition), ("declaration", declaration), ("body", body)):
        start = len(doc)
        doc += line.encode()
        spans[key] = [start, len(doc)]
    return dict(id=f"12000000000040008000{n:012x}", edition=f"4.0.{n}", route="direct",
                target=SUBJECT, document=doc.decode(), sha256=sha256(doc).hexdigest(), **spans)


def query(**changes):
    return dict(subject=SUBJECT, first=record(1), second=record(2, **changes))


def run(payload, *args):
    return subprocess.run([sys.executable, "-I", "-B", SCRIPT, *args],
                          input=payload, capture_output=True, timeout=20)


class Sections(unittest.TestCase):
    def test_each_passage_independently(self):
        for choices in product((SAME, DIFF, GAP), repeat=3):
            obj = query(**{key: "Changed " + key for key, state in zip(PARTS, choices) if state == DIFF})
            for key, state in zip(PARTS, choices):
                if state == GAP:
                    obj["second"][key] = None
            for left, right in (("first", "second"), ("second", "first")):
                request = dict(obj, first=obj[left], second=obj[right])
                result = compare(raw(request))
                self.assertEqual(result["comparison"], dict(zip(PARTS, choices)))
                for side in ("first", "second"):
                    self.assertEqual(result[side]["edition"], request[side]["edition"])
                    self.assertEqual(result[side]["id"], request[side]["id"])
                    self.assertIsNone(result[side]["barrier"])
                    for key in PARTS:
                        if request[side][key] is None:
                            self.assertIsNone(result[side]["spans"][key])

    def test_whole_document_and_span_identities(self):
        obj = query(prefix="π🙂\r\n")
        data = raw(obj)
        for buf in (data, data + b" ", json.dumps(obj, indent=2).encode()):
            out = compare(buf)
            self.assertEqual(out["stage"], "ungraded")
            self.assertEqual(out["input_sha256"], sha256(buf).hexdigest())
            self.assertEqual(set(out["comparison"].values()), {SAME})
            self.assertNotEqual(out["first"]["sha256"], out["second"]["sha256"])
            for side in ("first", "second"):
                document = obj[side]["document"].encode()
                self.assertNotIn("document", out[side])
                self.assertEqual(out[side]["size"], len(document))
                self.assertEqual(out[side]["sha256"], sha256(document).hexdigest())
                for key in PARTS:
                    start, end = obj[side][key]
                    self.assertEqual(out[side]["spans"][key],
                                     dict(start=start, end=end, sha256=sha256(document[start:end]).hexdigest()))
        for a, b in [("x\n", "x\r\n"), ("é", "e\u0301"), ("a b", "a  b")]:
            req = query(body=b)
            req["first"] = record(1, body=a)
            self.assertEqual(compare(raw(req))["comparison"]["body"], DIFF)

    def test_route_and_owner_barriers(self):
        def observation(n, case):
            direct = record(n)
            if case == "direct":
                return direct
            if case in ("missing", "redirected"):
                return dict(id=direct["id"], edition=direct["edition"], route=case, target=SUBJECT)
            return dict(direct, target=None if case == "unknown-target" else "demo.reader.peek")

        states = ("direct", "missing", "redirected", "unknown-target", "other-target")
        for a, b in product(states, repeat=2):
            request = dict(subject=SUBJECT, first=observation(1, a), second=observation(2, b))
            result = compare(raw(request))
            expected = SAME if a == b == "direct" else GAP
            self.assertEqual(set(result["comparison"].values()), {expected})
            for side, state in (("first", a), ("second", b)):
                self.assertEqual(result[side]["target"], request[side]["target"])
                self.assertEqual(result[side]["barrier"], None if state == "direct" else state)
                self.assertEqual("spans" in result[side], state not in ("missing", "redirected"))

    def test_offsets_and_content_are_checked_even_for_other_owners(self):
        for key, bad in [
            ("id", [record(1)["id"], "a" * 32, False]),
            ("edition", ["4.0.1", "4.0", 5, "4.0." + "0" * 29]),
            ("target", ["peek", "demo.Reader.1", "x.y." + "a" * 253, {}]),
            ("route", ["missing", "redirected", [], "mirror"]),
            ("sha256", ["0" * 64, True, record(2)["sha256"].upper()]),
            ("document", ["edited", "", [], None, "\udfff"]),
            ("condition", [[], {}, [0], [0, 2, 4], [-1, 5], [False, 4], [0, 1.0],
                           [0, 0], [4, 2], [0, 11], [0, 2**53]]),
            ("body", [[14, 20], [16, 28], [16, 22.0]]),
            ("declaration", [[10, 17], [2, 11]]),
            ("extra", [True]),
        ]:
            for value in bad:
                obj = query()
                obj["second"]["target"] = "other.Reader.peek"
                obj["second"][key] = value
                with self.subTest(field=key, value=value), self.assertRaises(ValueError):
                    compare(json.dumps(obj).encode())

        for start, end in ((1, 3), (0, 1)):
            obj = query(condition="πx")
            obj["second"]["condition"] = [start, end]
            with self.assertRaises(ValueError):
                compare(raw(obj))
        obj = query()
        row = obj["second"]
        row["body"], row["declaration"] = row["declaration"], row["body"]
        with self.assertRaises(ValueError):
            compare(raw(obj))

    def test_closed_shape(self):
        obj = query()
        for scope in (None, "second"):
            for key in (obj if scope is None else obj[scope]):
                bad = deepcopy(obj)
                parent = bad if scope is None else bad[scope]
                del parent[key]
                with self.assertRaises(ValueError):
                    compare(raw(bad))
        for bad in (dict(obj, subject=None), dict(obj, subject="Reader.peek"), dict(obj, extra=0),
                    dict(obj, second=[obj["second"]]), [], None):
            with self.assertRaises(ValueError):
                compare(raw(bad))

    def test_examples_and_cli(self):
        path = ROOT / "research" / "sections.md"
        text = path.read_bytes().replace(b"\r\n", b"\n")
        first, changed, redirect = re.findall(rb"~~~json\n(.*?)~~~", text, re.S)
        data = json.loads(first)
        for buf, expected in [(first, (SAME, DIFF, SAME)),
                              (raw(dict(data, first=json.loads(changed))), (DIFF, SAME, DIFF)),
                              (raw(dict(data, first=json.loads(redirect))), (GAP, GAP, GAP))]:
            process = run(buf)
            self.assertEqual((process.returncode, process.stderr), (0, b""))
            self.assertEqual(process.stdout, tool["encode"](compare(buf)))
            self.assertEqual(json.loads(process.stdout)["comparison"], dict(zip(PARTS, expected)))
            self.assertNotIn(b"Blocked reads", process.stdout)

    def test_bounded_input_and_no_echo(self):
        data = raw(query())
        at_limit = data.ljust(tool["LIMIT"], b" ")
        self.assertEqual(compare(at_limit)["input_sha256"], sha256(at_limit).hexdigest())
        for buf, args in [(b"", ()), (b"\xff", ()), (b"[" * 3000, ()), (at_limit + b" ", ()),
                          (data + data, ()), (data, ("private-marker",)), (b'{"private-marker":', ()),
                          (data.replace(b"{", b'{"subject":"private-marker",', 1), ()),
                          (data.replace(b'"body":', b'"bo\\u0064y":null,"body":', 1), ())]:
            process = run(buf, *args)
            self.assertEqual((process.returncode, process.stdout), (2, b""))
            self.assertEqual(process.stderr.strip(), b"Invalid section comparison.")
