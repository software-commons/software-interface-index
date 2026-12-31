"""Emit questions or reconcile work lists. This tool cannot grade API behavior."""
from hashlib import sha256
from itertools import product
import json
import os
import re
import sys


REGISTER = "61ad65339ac617ae91403e60d2945d7183309eea4ff694b2fd5fe2580af7c938"
SEEDS = {
    "read": ["read_text", "read_bytes", "open"],
    "write": ["write_text", "write_bytes", "open"],
}


def encode(obj):
    return (json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False) + "\n").encode()


def decode(raw):
    def unique(pairs):
        obj = dict(pairs)
        if len(obj) != len(pairs):
            raise ValueError("duplicate key")
        return obj
    return json.loads(raw.decode("utf-8"), object_pairs_hook=unique)


def register():
    with open(os.path.join(os.path.dirname(__file__), "discovery.json"), "rb") as source:
        raw = source.read()
    if sha256(raw).hexdigest() != REGISTER:
        raise ValueError("research register changed, review the successor first")
    return decode(raw)


def editions(frame):
    return [anchor["edition"] for anchor in frame["anchors"]]


def inquiries(frame):
    paths, questions, probes = [], [], []
    for anchor in frame["anchors"]:
        version = anchor["edition"]
        for key, route in sorted(frame["routes"].items()):
            for template in route["search"]:
                url = template.format(edition=version, digits=version.replace(".", ""),
                                      minor=version.rsplit(".", 1)[0])
                paths.append([anchor["id"], route["id"], key, url, route["follow"]])
        for family, names in sorted(frame["families"].items()):
            for name in names:
                prompt, contrasts = frame["questions"][name]
                questions.append([version, family, name, prompt, contrasts.split()])
        for action, methods in sorted(SEEDS.items()):
            for method, existing in product(methods, ("absent", "present")):
                probes.append([version, action, method, existing])
    return {"register_sha256": REGISTER, "anchors": frame["anchors"], "stage": frame["stage"],
            "cutoff_exclusive": frame["cutoff_exclusive"], "subject": frame["subject"],
            "paths": paths, "questions": questions, "probes": probes,
            "outcomes": frame["outcomes"], "peer_triggers": frame["peer_triggers"]}


def reconcile(frame, raw, *, audit):
    """Compare independently proposed variant groups after a reversible crosswalk."""
    request = decode(raw)
    expected = {"first", "second", "schedule"} if audit else {"first", "second"}
    if type(request) is not dict or set(request) != expected:
        raise ValueError("unexpected work lists")
    versions, outcomes = editions(frame), frame["outcomes"]
    reserved = {r["id"] for r in frame["anchors"] + list(frame["routes"].values())}

    def read(name):
        width = 3 if name == "schedule" else 2
        rows = request[name]
        if type(rows) is not list or (not rows and width == 2):
            raise ValueError("missing inventory")
        cells = set()
        for row in rows:
            if (type(row) is not list or len(row) != width or
                    any(type(x) is not str for x in row) or row[0] not in versions or
                    not re.fullmatch("[0-9a-f]{12}4[0-9a-f]{3}[89ab][0-9a-f]{15}", row[1]) or
                    row[1] in reserved or (width == 3 and row[2] not in outcomes)):
                raise ValueError("invalid row in " + name)
            if tuple(row) in cells:
                raise ValueError("duplicate row in " + name)
            cells.add(tuple(row))
        return cells

    first, second = read("first"), read("second")
    union = first | second
    variants = {key for _, key in union}
    pairs = set(product(versions, variants))
    cells = set(product(versions, variants, outcomes))
    result = {"stage": frame["stage"], "first_only": sorted(first - second),
              "second_only": sorted(second - first), "neither": sorted(pairs - union)}
    if audit:
        scheduled = read("schedule")
        result.update(missing=sorted(cells - scheduled), extra=sorted(scheduled - cells))
    else:
        result["schedule"] = sorted(cells)
    return result


def main(args):
    frame = register()
    if args in ([], ["--emit"]):
        result = inquiries(frame)
        if not args:
            counts = {k: len(result[k]) for k in ("paths", "questions", "probes")}
            result = dict(counts, stage=frame["stage"], plan_sha256=sha256(encode(result)).hexdigest())
    elif args in (["--expand"], ["--audit"]):
        result = reconcile(frame, sys.stdin.buffer.read(), audit=args == ["--audit"])
    else:
        raise ValueError("use --emit, --expand, --audit or no arguments")
    sys.stdout.buffer.write(encode(result))
    return 1 if any(result.get(k) for k in ("first_only", "second_only", "neither", "missing", "extra")) else 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (ValueError, RecursionError) as error:
        print(error, file=sys.stderr)
        sys.exit(2)
