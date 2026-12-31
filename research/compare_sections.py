"""Compare three already located byte ranges. Never retrieve or interpret a manual."""
from hashlib import sha256
import json
import re
import sys


LIMIT = 8 * 1024 * 1024
ID = re.compile(r"[0-9a-f]{12}4[0-9a-f]{3}[89ab][0-9a-f]{15}")
NAME = re.compile(r"[A-Za-z_][A-Za-z_0-9]*(?:\.[A-Za-z_][A-Za-z_0-9]*){2,}")
PARTS = ("declaration", "body", "condition")


def require(valid):
    if not valid:
        raise ValueError("invalid section comparison")


def unique(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs))
    return obj


def qualified(name):
    return type(name) is str and len(name) <= 256 and NAME.fullmatch(name)


def encode(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n").encode()


def locate(document, ranges):
    spans = {}
    selected = {}
    used = []
    for part in PARTS:
        pair = ranges[part]
        if pair is None:
            spans[part] = None
            continue
        require(type(pair) is list and len(pair) == 2)
        start, end = pair
        require(type(start) is int and type(end) is int and 0 <= start < end <= len(document))
        require(all(end <= left or right <= start for left, right in used))
        if part == "body" and spans["declaration"] is not None:
            require(spans["declaration"]["end"] <= start)
        used.append((start, end))
        data = document[start:end]
        data.decode("utf-8")  # Reject boundaries inside a multibyte character.
        selected[part] = data
        spans[part] = dict(start=start, end=end, sha256=sha256(data).hexdigest())
    return spans, selected


def inspect(row, subject):
    common = {"id", "edition", "route", "target"}
    require(type(row) is dict and common <= row.keys())
    key, edition, route, target = (row[k] for k in ("id", "edition", "route", "target"))
    require(type(key) is str and ID.fullmatch(key))
    require(type(edition) is str and len(edition) <= 32 and re.fullmatch(r"[0-9]+(?:\.[0-9]+){2}", edition))
    require(route in ("direct", "missing", "redirected"))
    require(target is None or qualified(target))
    info = dict(id=key, edition=edition, route=route, target=target)
    if route != "direct":
        require(set(row) == common)
        info["barrier"] = route
        return info, {}

    require(set(row) == common | {"document", "sha256", *PARTS})
    require(type(row["document"]) is str and row["document"])
    document = row["document"].encode("utf-8")
    digest = sha256(document).hexdigest()
    require(row["sha256"] == digest)
    spans, selected = locate(document, row)
    barrier = None
    if target is None:
        barrier = "unknown-target"
    elif target != subject:
        barrier = "other-target"
    info.update(sha256=digest, size=len(document), spans=spans, barrier=barrier)
    return info, selected if barrier is None else {}


def compare(raw):
    require(type(raw) is bytes and 0 < len(raw) <= LIMIT)
    data = json.loads(raw.decode("utf-8"), object_pairs_hook=unique)
    require(type(data) is dict and set(data) == {"subject", "first", "second"})
    subject = data["subject"]
    require(qualified(subject))
    first, left = inspect(data["first"], subject)
    second, right = inspect(data["second"], subject)
    require(first["id"] != second["id"] and first["edition"] != second["edition"])
    comparison = {}
    for part in PARTS:
        if part not in left or part not in right:
            comparison[part] = "unresolved"
        elif left[part] == right[part]:
            comparison[part] = "same-bytes"
        else:
            comparison[part] = "different-bytes"
    return dict(stage="ungraded", subject=subject, input_sha256=sha256(raw).hexdigest(),
                first=first, second=second, comparison=comparison)


def main(args):
    try:
        require(not args)
        result = compare(sys.stdin.buffer.read(LIMIT + 1))
    except (ValueError, RecursionError, OSError):
        print("Invalid section comparison.", file=sys.stderr)
        return 2
    sys.stdout.buffer.write(encode(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
