import json
import unittest
from copy import deepcopy
from pathlib import Path
from ccro_cycle.soul_lineage import index, project, impact


class LineageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from ccro_cycle.soul_structure import review_structure
        heads = Path(__file__).parents[1] / "docs/soul-lineage-heads.json"
        cls.report = review_structure(json.loads(heads.read_text()))

    def test_views(self):
        g = index(self.report)
        self.assertEqual(len(g["nodes"]), 198)
        for key in (self.report["matrix"]["identity"], "PRAKRITI_MANIFESTATION"):
            self.assertEqual({k for rel, k in g["nodes"][key]["incoming"] if rel == "DECLARED_DONOR"},
                             {"neural.Network", "SOUL.SuperAGIFabric"})
        self.assertIn(["NEW_READING", "pos-1"], g["nodes"]["pos-27"]["outgoing"])
        for a, rel, b in g["edges"]:
            self.assertIn([rel, a], g["nodes"][b]["incoming"])
            self.assertIn([rel, b], g["nodes"][a]["outgoing"])

    def test_nested(self):
        original = deepcopy(self.report)
        pair = ["matrix-six-role", "n05-native"]
        first = next(iter(project(self.report, [pair])))
        plan = [pair, pair, [first, "guarded-vagus"]]
        results = project(self.report, plan)
        self.assertEqual(len(results), 2)
        last = list(results.values())[-1]
        self.assertEqual(last["generation"], 2)
        self.assertEqual(last["review_required"], ["n05-native"])
        self.assertIsNone(last["individual_fplr"])
        self.assertFalse(last["inherited"] or last["generation_verified"])
        for refs in last["candidate_refs"].values():
            self.assertEqual(len(refs), 3)
        self.assertEqual(impact(results, "CAPABILITY-GENEALOGY:n05-native:R"), list(results))
        self.assertEqual(impact(results, "guarded-vagus"), list(results)[1:])
        self.assertEqual(self.report, original)
        with self.assertRaises(ValueError):
            project(self.report, [pair, [first, "n05-native"]])
        results[first]["inherited"] = True
        with self.assertRaises(ValueError):
            impact(results, "n05-native")

    def test_scope(self):
        for key in ("n05-native", "future", "CYCLE-1-FRUIT-R", "pos-1", "A-1-1"):
            with self.assertRaises(ValueError):
                project(self.report, [[key, "n05-native"]])

    def test_integrity(self):
        changed = deepcopy(self.report)
        changed["records"].clear()
        with self.assertRaises(ValueError):
            index(changed)
