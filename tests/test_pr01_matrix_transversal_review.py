"""Structural regression checks for the PR #1 evidence crosswalk; not semantic or runtime proof."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "records/PR01-MATRIX-TRANSVERSAL-REVIEW-20261229.json"
GRAPH = ROOT / "data/ccro-prompt-v4-candidate-genealogy.v1.json"


class TestPR01MatrixTransversalReview(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.record = json.loads(RECORD.read_text(encoding="utf-8"))
        cls.graph = json.loads(GRAPH.read_text(encoding="utf-8"))
        cls.fplr = {row["source_id"]: row for row in cls.record["fplr_received_crosswalk"]}
        cls.rg = {row["id"]: row for row in cls.record["pr01_inventory"]["records"]}

    def test_historical_gaps_and_provenance(self):
        self.assertEqual(len(self.rg), 149)
        self.assertEqual(len(self.record["pr01_inventory"]["records"]), 149)
        missing = {"RG-31", "RG-32", "RG-99", "RG-100", "RG-101", "RG-102"}
        actual = {k for k, v in self.rg.items() if v["source_state"] == "ORIGINAL_FORMULATION_MISSING"}
        self.assertEqual(actual, missing)
        for k in missing:
            self.assertFalse(self.rg[k]["candidate_current_fplr_refs"])
            self.assertEqual(self.rg[k]["review_state"], "BLOQUEADO")
        for k, v in self.rg.items():
            self.assertFalse(v["historical_cycle_executed"])
            self.assertEqual(v["source_ref"]["ref"], self.record["source_scope"]["origin_head"])
            if k not in missing:
                self.assertTrue(v["candidate_current_fplr_refs"] or v["candidate_family_refs"])
        self.assertEqual(set(self.record["pr01_inventory"]["unregistered_references"]), {"RG-135", "RG-136", "RG-137", "RG-138"})

    def test_bidirectional_crosswalk(self):
        self.assertEqual(len(self.fplr), 40)
        valid_nodes = {node["id"] for node in self.graph["nodes"]}
        for k, row in self.fplr.items():
            self.assertTrue(set(row["candidate_genealogical_refs"]) <= valid_nodes)
            self.assertTrue(set(row["candidate_support"]) <= self.fplr.keys())
            for ref in row["pr01_rg_refs"]:
                self.assertIn(k, self.rg[ref]["candidate_current_fplr_refs"])
        for k, row in self.rg.items():
            for ref in row["candidate_current_fplr_refs"]:
                self.assertIn(k, self.fplr[ref]["pr01_rg_refs"])
        for k in ("L_RO-08", "R_RO-05"):
            self.assertEqual(self.fplr[k]["state"], "BLOQUEADO")

    def test_three_scales_and_reverse_coordinates(self):
        a = self.record["architecture"]
        for rows, count in ((a["first_scale"], 18), (a["second_scale"], 9),
                            (a["third_scale"]["coordinates"], 27), (a["nine_ccro_perspectives"], 9)):
            coordinates = {tuple(x["coordinate"]) for x in rows}
            self.assertEqual(len(rows), count)
            self.assertEqual(len(coordinates), count)
            for row in rows:
                self.assertIn(tuple(row["reciprocal"]), coordinates)
                self.assertTrue(set(row.get("candidate_fplr_refs", [])) <= self.fplr.keys())
                self.assertIn(row["state"] if "state" in row else row["status"], ("HIPÓTESE", "PROJETADO"))
        self.assertEqual(a["third_scale"]["status"], "HIPÓTESE")
        self.assertEqual(a["pr52_legacy"]["position_count"], 27)
        self.assertEqual(a["dual_triune_execution"]["third"], "CCRO-OP-EXECUTION")

    def test_prompt_summary_is_not_literal(self):
        p = self.record["prompt_inventory"]
        self.assertEqual(p["literal_messages_recovered"], 0)
        self.assertEqual(len(p["records"]), 54)
        self.assertEqual({x["prompt_index"] for x in p["records"]}, set(range(1, 55)))
        for row in p["records"]:
            self.assertFalse(row["literal_source_recovered"])
            self.assertTrue(row["candidate_current_fplr_refs"])
            self.assertTrue(set(row["candidate_current_fplr_refs"]) <= self.fplr.keys())


if __name__ == "__main__":
    unittest.main()
