"""Locate possible cross-inventory matches. Never infer an API change from a name."""
from collections import defaultdict
from hashlib import sha256
import json
import re
import sys


LIMIT = 8 * 1024 * 1024
ID = re.compile(r"[0-9a-f]{12}4[0-9a-f]{3}[89ab][0-9a-f]{15}")
NAME = re.compile(r"[A-Za-z_][A-Za-z_0-9]*(?:\.[A-Za-z_][A-Za-z_0-9]*){2,}")


def require(condition):
    if not condition:
        raise ValueError("invalid occurrence list")


def unique(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs))
    return obj


def qualified(name):
    return type(name) is str and len(name) <= 256 and NAME.fullmatch(name)


def encode(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n").encode()


def compare(raw):
    require(0 < len(raw) <= LIMIT)
    data = json.loads(raw.decode("utf-8"), object_pairs_hook=unique)
    require(type(data) is dict and set(data) == {"subject", "first", "second"})
    subject = data["subject"]
    require(qualified(subject))
    groups = defaultdict(list)
    identities = set()
    sizes = {}
    for side in ("first", "second"):
        entries = data[side]
        require(type(entries) is list)
        for row in entries:
            require(type(row) is list and len(row) == 7)
            key, edition, digest, size, start, end, target = row
            require(type(key) is str and ID.fullmatch(key) and key not in identities)
            identities.add(key)
            require(type(edition) is str and re.fullmatch(r"[0-9]+(?:\.[0-9]+){2}", edition)
                    and len(edition) <= 32)
            require(type(digest) is str and re.fullmatch("[0-9a-f]{64}", digest))
            require(all(type(n) is int for n in (size, start, end)))
            require(0 <= start < end <= size < 2**53)
            require(sizes.setdefault(digest, size) == size)
            require(target is None or qualified(target))
            groups[edition, digest].append((start, end, key, side, target))
    require(identities)

    def describe(edition, digest, cluster):
        left = sorted(key for _, _, key, side, _ in cluster if side == "first")
        right = sorted(key for _, _, key, side, _ in cluster if side == "second")
        targets = defaultdict(list)
        for _, _, key, _, target in cluster:
            targets[target].append(key)
        missing = sorted(targets.pop(None, []))
        for keys in targets.values():
            keys.sort()
        if not (left and right):
            shape = "one-sided"
        elif len(cluster) > 2:
            shape = "multiple"
        elif cluster[0][:2] == cluster[1][:2]:
            shape = "same-span"
        else:
            shape = "overlap"
        return dict(edition=edition, sha256=digest, first=left, second=right, shape=shape,
                    subject=targets.pop(subject, []), other=targets, unresolved=missing)

    result = []
    for (edition, digest), entries in sorted(groups.items()):
        # Connected components of the interval graph. Just touching is disjoint.
        cluster = []
        stop = 0
        for entry in sorted(entries):
            if cluster and entry[0] >= stop:
                result.append(describe(edition, digest, cluster))
                cluster = []
            cluster.append(entry)
            stop = max(stop, entry[1])
        result.append(describe(edition, digest, cluster))
    return dict(input_sha256=sha256(raw).hexdigest(), subject=subject,
                occurrences=len(identities), groups=result, stage="ungraded")


def main(args):
    try:
        require(not args)
        result = compare(sys.stdin.buffer.read(LIMIT + 1))
    except (ValueError, RecursionError):
        print("Invalid occurrence list.", file=sys.stderr)
        return 2
    sys.stdout.buffer.write(encode(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
