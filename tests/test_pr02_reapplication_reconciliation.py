"""Regression tests: real source bytes, additive lineage and non-promotion."""
import json
import unittest
from copy import deepcopy
from pathlib import Path

from ccro_cycle.genealogy_graph import validate_genealogy_graph
from ccro_cycle.reapplication_reconciliation import reconcile_pr02, git_blob_sha

ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "records/PR02-FORENSIC-REAPPLICATION-RECONCILIATION-20261229.json"
GRAPH = ROOT / "data/ccro-prompt-v4-candidate-genealogy.v1.json"


class PR02ReapplicationReconciliationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.record = json.loads(RECORD.read_text(encoding="utf-8"))
        cls.graph = json.loads(GRAPH.read_text(encoding="utf-8"))

    def test_real_source_reconciliation_and_no_state_promotion(self):
        result = reconcile_pr02(ROOT, self.record, self.graph)
        self.assertTrue(result["valid"], result["findings"])
        self.assertEqual(result["counts"]["triad_unique_targets"], 46)
        self.assertEqual(result["counts"]["rg_targets"], 39)
        self.assertEqual(result["counts"]["in_pr01_horizon"], 27)
        self.assertEqual(result["counts"]["outside_pr01_horizon"], 19)
        self.assertEqual(result["ledger_remaining"], 352)
        self.assertFalse(result["global_cycle_closed"])
        self.assertFalse(result["operational_execution_demonstrated"])

    def test_exact_original_git_blobs_and_source_commit(self):
        for ref in self.record["source_refs"]:
            self.assertEqual(git_blob_sha((ROOT / ref["archived_path"]).read_bytes()), ref["blob_sha"])
            self.assertEqual(ref["commit"], self.record["pr02"]["head"])

    def test_mutated_original_semantic_finding_rejected(self):
        modified = deepcopy(self.record)
        modified["rows"][0]["cc_ro_semantic_ledger"]["cc"] = "alterado"
        self.assertIn("ALTERED_LEDGER_ENTRY:RG-147", reconcile_pr02(ROOT, modified, self.graph)["findings"])

    def test_duplicate_and_false_execution_rejected(self):
        modified = deepcopy(self.record)
        modified["rows"].append(deepcopy(modified["rows"][0]))
        modified["rows"][0]["runtime_execution_verified_in_this_audit"] = True
        findings = reconcile_pr02(ROOT, modified, self.graph)["findings"]
        self.assertIn("DUPLICATE_TARGET", findings)
        self.assertIn("FALSE_EXECUTION_OR_LINK_PROMOTION:RG-147", findings)

    def test_reverse_index_and_reciprocal_edges_are_required(self):
        modified = deepcopy(self.record)
        modified["reverse_fplr_index"].clear()
        graph = deepcopy(self.graph)
        row = modified["rows"][0]
        graph["edges"] = [e for e in graph["edges"] if not (
            e["source_id"] == row["existing_graph_refs"][0] and e["target_id"] == row["graph_receipt_id"]
            and e["relation"] == "FEEDS_NEXT_CYCLE")]
        findings = reconcile_pr02(ROOT, modified, graph)["findings"]
        self.assertIn("REVERSE_FPLR_INDEX", findings)
        self.assertTrue(any(x.startswith("RECIPROCAL_GRAPH_EDGE:RG-147") for x in findings))

    def test_genealogy_validator_and_layer_scope(self):
        result = validate_genealogy_graph(self.graph)
        self.assertTrue(result["valid"], result["findings"])
        layer = next(x for x in self.graph["layers"] if x["layer_id"] == "PR02-FORENSIC-REAPPLICATION-20261229")
        self.assertEqual(len(layer["added_node_ids"]), 47)
        self.assertEqual(self.graph["state"], "PROPOSED_NOT_CANONIZED")
        self.assertTrue(all(n["status"] == "REGISTERED" for n in self.graph["nodes"] if n["id"] in layer["added_node_ids"]))
        self.assertTrue(all(e["status"] == "PROPOSED" for e in self.graph["edges"] if e["id"] in layer["added_edge_ids"]))


if __name__ == "__main__":
    unittest.main()
