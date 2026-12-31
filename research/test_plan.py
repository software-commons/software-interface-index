"""Offline controls, with original synthetic work lists and no observed API data."""
import json
import os
import runpy
import subprocess
import sys
import unittest


SCRIPT = os.path.join(os.path.dirname(__file__), "plan.py")
CODE = runpy.run_path(SCRIPT)
FRAME = CODE["register"]()
OLD, NEW = "3.12.0", "3.13.0"
A = "10000000000040008000000000000001"
B = "10000000000040008000000000000002"
OUTCOMES = "accepted binding-failure precondition-failure effect-failure partial deferred unresolved".split()
ROWS = [[OLD, A], [NEW, A], [OLD, B], [NEW, B]]
CELLS = [row + [case] for row in ROWS for case in OUTCOMES]


def raw(obj):
    return json.dumps(obj).encode()


def run(flag, data=b""):
    return subprocess.run([sys.executable, "-I", "-B", SCRIPT, flag], input=data, capture_output=True)


def audit(cells):
    request = {"first": ROWS, "second": ROWS[::-1], "schedule": cells}
    return CODE["reconcile"](FRAME, raw(request), audit=True)


class PlanTests(unittest.TestCase):
    def test_route_and_question_coverage(self):
        plan = CODE["inquiries"](FRAME)
        self.assertEqual(plan["stage"], "pre-source")
        self.assertEqual([a["edition"] for a in plan["anchors"]], [OLD, NEW])
        keys = "release manual declarations delegates history corrections rights".split()
        ids = [a["id"] for a in plan["anchors"]] + [r["id"] for r in FRAME["routes"].values()]
        self.assertEqual(len(set(ids)), 9)
        for anchor in plan["anchors"]:
            paths = [r for r in plan["paths"] if r[0] == anchor["id"]]
            self.assertEqual({r[2] for r in paths}, set(keys))
            self.assertEqual(len(paths), 18)
            self.assertEqual(len({(r[2], r[3]) for r in paths}), 18)
            self.assertEqual(len({r[3] for r in paths}), 17)
            self.assertEqual({r[2] for r in paths if r[3] == "https://www.python.org/downloads/"},
                             {"release", "corrections"})
            for _, group, key, path, instruction in paths:
                self.assertEqual(group, FRAME["routes"][key]["id"])
                self.assertTrue(path.startswith("https://") and "{" not in path and instruction)
            version = anchor["edition"]
            rows = [r for r in plan["questions"] if r[0] == version]
            self.assertCountEqual([r[2] for r in rows],
                                  "entry binding default access host return error read write repeat change lifecycle".split())
            self.assertEqual(len({r[1] for r in rows}), 5)
            self.assertTrue(all(len(set(r[4])) >= 5 for r in rows))
        self.assertEqual(set(plan["peer_triggers"]), {x+"-index" for x in ("language","software","capability","protocol")})
        self.assertEqual(plan["outcomes"], OUTCOMES)

    def test_first_pairs(self):
        actual = CODE["inquiries"](FRAME)["probes"]
        expected = [[v, action, method, state] for v in (OLD, NEW) for state in ("present", "absent")
                    for action in ("read", "write") for method in ("open", action + "_text", action + "_bytes")]
        self.assertCountEqual(actual, expected)

    def test_expansion_preserves_blind_disagreement_and_unmatched_edition(self):
        result = run("--expand", raw({"first": [[OLD, A], [NEW, A]], "second": [[NEW, A], [NEW, B]]}))
        self.assertEqual(result.returncode, 1)
        obj = json.loads(result.stdout)
        self.assertEqual(obj["first_only"], [[OLD, A]])
        self.assertEqual(obj["second_only"], [[NEW, B]])
        self.assertEqual(obj["neither"], [[OLD, B]])
        self.assertCountEqual(obj["schedule"], CELLS)

    def test_audit_is_order_invariant_and_never_certifies(self):
        data = {"first": ROWS, "second": ROWS[::-1], "schedule": CELLS}
        result = run("--audit", raw(data))
        self.assertEqual(result.returncode, 0)
        self.assertEqual(json.loads(result.stdout), {"stage":"pre-source", "first_only":[], "second_only":[],
                                                     "neither":[], "missing":[], "extra":[]})
        self.assertEqual(run("--audit", raw({key: value[::-1] for key,value in data.items()})).stdout, result.stdout)

    def test_delete_each_cell_and_substitute_an_unlisted_variant(self):
        for i, row in enumerate(CELLS):
            self.assertEqual(audit(CELLS[:i] + CELLS[i+1:])["missing"], [tuple(row)])
        alien = [NEW, "10000000000040008000000000000003", "partial"]
        result = audit(CELLS[1:] + [alien])
        self.assertEqual(result["missing"], [tuple(CELLS[0])])
        self.assertEqual(result["extra"], [tuple(alien)])

    def test_malformed_and_unauthorized_states(self):
        for rows in (CELLS+[CELLS[0]], [], [["3.13", A, "accepted"]], [[OLD, A, "supported"]],
                     [[NEW, A.upper().replace("1", "F"), "deferred"]], [[NEW, True, "accepted"]],
                     [[OLD, FRAME["anchors"][0]["id"], "partial"]], [[NEW, A]], [None]):
            if rows:
                with self.assertRaises(ValueError):
                    audit(rows)
            else:
                self.assertEqual(len(audit(rows)["missing"]), len(CELLS))
        for data in (b'{"first": [], "first": [], "second": []}', b'{}', b'\xff',
                     raw({"first":[], "second":ROWS}), raw({"first":ROWS, "second":ROWS, "approved": True})):
            with self.assertRaises(ValueError):
                CODE["reconcile"](FRAME, data, audit=False)
        self.assertEqual(run("--audit", b'{}').returncode, 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
