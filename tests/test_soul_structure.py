from copy import deepcopy
import json
from pathlib import Path
import unittest

from ccro_cycle.soul_structure import review_structure, trace, follow_cycles
import test_sandhi_relations as fixtures


class StructureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.heads = json.loads((Path(__file__).parents[1] / "docs/soul-reviewed-heads.json").read_text())
        cls.report = review_structure(cls.heads)

    def test_inventory_and_separate_lenses(self):
        r = self.report
        self.assertEqual([len(r[k]) for k in ("records", "relations", "fruits", "cells",
                         "positions", "routes", "repositories", "capabilities")],
                         [33, 183, 12, 27, 27, 18, 9, 16])
        self.assertFalse(r["runtime_verified"] or r["canonical_promotion"])
        self.assertEqual(review_structure(self.heads), r)

    def test_dual_sources_and_limits(self):
        for key, fruit in self.report["fruits"].items():
            self.assertEqual(len(set(fruit["poles"])), 2)
            self.assertIsNone(fruit["individual_fplr"])
            self.assertEqual(set(fruit["context_fplr"]), set("FPLR"))
            view = trace(self.report, key)
            self.assertEqual(fruit["contributors"], [e["from"] for e in view["incoming"]
                                                     if e["relation"] == "PROPOSED_FRUIT"])

    def test_return_is_a_new_reading(self):
        before = deepcopy(self.report)
        readings = follow_cycles(self.report, "F1.E", 4)
        self.assertEqual([r["inputs"] for r in readings],
                         [["F1.E"], ["F2.E", "F2.M"], ["F3.E", "F3.M"], ["F1.E", "F1.M"]])
        self.assertEqual([len(r["paths"]) for r in readings], [3, 6, 6, 6])
        for route in self.report["routes"]:
            self.assertFalse(route["generation_verified"])
            self.assertEqual([x[0] for x in route["chain"]], list("FPLRC"))
        self.assertEqual(before, self.report)

    def test_controlled_limits(self):
        for count in [0, True, 28, -1]:
            with self.assertRaises(ValueError):
                follow_cycles(self.report, "F1.M", count)
        with self.assertRaises(ValueError):
            follow_cycles(self.report, "R1.1")
        with self.assertRaises(ValueError):
            trace(self.report, "invented")

    def test_no_version_transfer(self):
        self.assertEqual({k for k, v in self.report["versions"].items()
                          if v["comparison"] == "REVIEW_REQUIRED"},
                         {"N02-75", "N03-58", "N04-59", "N05-61"})
        item = trace(self.report, "n05-native")
        self.assertFalse(item["capability"]["transfer_verified"])
        self.assertNotEqual(item["version"]["observed"], item["version"]["head"])
        self.assertTrue(all(v["comparison"] == "UNOBSERVED"
                            for v in review_structure()["versions"].values()))

    def test_reject_wrong_inputs(self):
        for bad in [{"SARA67": "fake"}, {"unknown": "0"*40}, []]:
            with self.assertRaises(ValueError):
                review_structure(bad)
        changed = deepcopy(self.report)
        changed["routes"][0]["generation_verified"] = True
        with self.assertRaisesRegex(ValueError, "REPORT_CHANGED"):
            trace(changed, "F1.E")

    def test_actual_local_reader_keeps_feedback_separate(self):
        fixture = fixtures.FruitRelationsTests()
        fixture.setUp()
        before = deepcopy(fixture.state)
        model = review_structure(raw_state=fixture.state)["matrix"]
        self.assertEqual(before, fixture.state)
        projection = model["local_fruit_projection"]
        self.assertTrue(projection["interpretive_feedback"])
        self.assertFalse(projection["causal_generation"])
        self.assertFalse(model["matrix_origin"]["self_generation_permitted"])

    def test_first_local_sandhi_is_queryable_without_imputing_ownership(self):
        from ccro_cycle.matrix_local_fruit import record_initial_matrix_local_fruit
        from ccro_cycle.matrix_initial_pilot import source_fixture_facts
        state = {"facts": source_fixture_facts(), "interpretations": [], "links": [],
                 "cursor": {"position": 1, "step_id": "matrix-initial-local", "offset": 0}}
        refs = {k: "matrix-pilot:" + k for k in ("F1.E", "F1.M", "P1.1")}
        out = record_initial_matrix_local_fruit(state, fact_refs=refs)
        report = review_structure(raw_state=out["state"])
        result = trace(report, out["summary"]["fruit_id"])
        local = result["local"]
        self.assertEqual(local["receipt"], out["fruit_receipt"])
        self.assertEqual(local["hash_factual_imutavel"], out["state"]["facts"][-1]["sha256"])
        self.assertEqual(len(result["sources"]), 33)
        self.assertIsNone(local["individual_fplr"])
        self.assertFalse(local["generation_verified"])
        out["state"]["facts"][-1]["sha256"] = "0"*64
        with self.assertRaises(ValueError):
            review_structure(raw_state=out["state"])
