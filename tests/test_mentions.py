"""Independent invented locators. No release data or upstream examples."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import runpy
import unittest

tool = runpy.run_path(str(Path(__file__).resolve().parents[1] / "research/compare_mentions.py"))
compare = tool["compare"]
encode = tool["encode"]
subject = "sample.Entry.fetch"
other = "store.Entry.fetch"


def entry(n, a=0, b=10, name=subject):
    return [f"1100000000004000a000{n:012x}", "2.0.0", "a" * 64, 100, a, b, name]


def request(left, right):
    return {"subject": subject, "first": left, "second": right}


def groups(left, right):
    return compare(encode(request(left, right)))["groups"]


class Mentions(unittest.TestCase):
    def test_missing_and_homonym(self):
        x, y, z = entry(1), entry(2, name=other), entry(3, name=None)
        g, = groups([x, y], [z])
        self.assertEqual((g["shape"], g["subject"], g["unresolved"], g["other"]),
                         ("multiple", [x[0]], [z[0]], {other: [y[0]]}))
        left, = groups([], [z, x])
        self.assertEqual(left["shape"], "one-sided")
        self.assertEqual(left["second"], [x[0], z[0]])

    def test_same_span_different_owner(self):
        a, b = entry(1), entry(2, name=other)
        g, = groups([a], [b])
        self.assertEqual(g["shape"], "same-span")
        self.assertEqual(g["subject"], g["first"])
        self.assertEqual(g["other"][other], g["second"])

    def test_endpoint_boundaries(self):
        left = entry(1)
        for a in range(12):
            for b in range(a + 1, 14):
                result = groups([left], [entry(2, a, b)])
                if a >= 10:
                    expected = ["one-sided"] * 2
                elif (a, b) == (0, 10):
                    expected = ["same-span"]
                else:
                    expected = ["overlap"]
                self.assertEqual([r["shape"] for r in result], expected)

    def test_chains_keep_all_ids(self):
        a, b, c = entry(1, 1, 5), entry(2, 7, 9), entry(3, 4, 8)
        d, e = entry(4, 9, 30), entry(5, 29, 100)
        original = groups([a, b, d], [c, e])
        self.assertEqual(groups([d, b, a], [e, c]), original)
        self.assertEqual([r["shape"] for r in original], ["multiple", "overlap"])
        self.assertEqual(original[0]["first"], [a[0], b[0]])
        self.assertEqual(original[0]["second"], [c[0]])

    def test_separate_payloads_and_editions(self):
        a, b, c = entry(1), entry(2), entry(3)
        b[1], c[2] = "2.0.1", "b" * 64
        self.assertEqual([r["shape"] for r in groups([a], [b, c])], ["one-sided"] * 3)

    def test_digest_preserves_physical_input(self):
        raw = encode(request([entry(1)], []))
        for buf in (raw, raw + b" ", json.dumps(json.loads(raw)).encode()):
            output = compare(buf)
            self.assertEqual(output["input_sha256"], sha256(buf).hexdigest())
            self.assertEqual((output["stage"], output["occurrences"]), ("ungraded", 1))

    def test_malformed(self):
        source = request([entry(1)], [entry(2)])
        for field, bad in enumerate([
            [entry(1)[0], "q", False, "0" * 32], [True, "v", "1.2.3 "],
            ["A" * 64, "z" * 64, 3], [101, 2**53, 2.5, True],
            [True, -1, 10], [False, 101, 0], ["Entry.fetch", [], "x.y.z ", False]
        ]):
            for value in bad:
                example = deepcopy(source)
                example["second"][0][field] = value
                with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                    compare(encode(example))
        for data in (b"", b"{", b"\xff", b"[" * 4000, b" " * tool["LIMIT"] + encode(source),
                     encode(source).replace(b'{', b'{"first":[],', 1), encode(request([], [])),
                     encode(dict(source, subject=None)), encode(dict(source, second=[[]])),
                     encode(dict(source, extra=1))):
            with self.assertRaises((ValueError, RecursionError)):
                compare(data)
