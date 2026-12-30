"""Cross-lineage preservation, evidence and conflict guard."""
import unittest
from ccro_cycle.genealogy_graph import load_genealogy_graph, validate_genealogy_graph


class RelationalLineageReconciliationTests(unittest.TestCase):
    def test_unverified_snapshot_must_be_rejected(self):
        graph = load_genealogy_graph()
        graph["relational_lineage_reconciliation"] = {"sources": [], "rows": []}
        result = validate_genealogy_graph(graph)
        self.assertFalse(result["valid"])
        self.assertIn("LINEAGE_RECONCILIATION_INVALID", {f["code"] for f in result["findings"]})

    def test_exact_source_classifications_preserve_both_histories(self):
        from collections import Counter
        graph = load_genealogy_graph()
        record = graph["relational_lineage_reconciliation"]
        self.assertEqual(Counter(x["classification"] for x in record["rows"].values()),
                         {"IDENTICAL_ALL": 28, "PR33_ONLY": 60, "PR54_ONLY": 6, "CONFLICT": 3})
        self.assertEqual({i for i, r in record["rows"].items() if r["classification"] == "CONFLICT"},
                         {"LAW-RELATIONAL-001", "MECH-CCRO-RECURSIVE-001", "MECH-FRUIT-001"})
        self.assertEqual(record["rows"]["LAW-RELATIONAL-001"]["changed_fields"], ["definition", "nucleus_refs"])
        self.assertTrue(validate_genealogy_graph(graph)["valid"])

    def test_dependency_conflict_blocks_transitively_without_promoting(self):
        record = load_genealogy_graph()["relational_lineage_reconciliation"]
        rows = record["rows"]
        self.assertEqual(sum(bool(r["conflict_dependencies"]) for r in rows.values()), 56)
        rule = rows["RULE-RELATION-THIRD-TERM-001"]
        self.assertIn("LAW-RELATIONAL-001", rule["conflict_dependencies"])
        self.assertIn("MECH-FRUIT-001", rule["conflict_dependencies"])
        self.assertEqual(rule["activation"], "REVIEW_REQUIRED_NO_ACTIVATION")
        self.assertTrue(all(r["activation"] == "REVIEW_REQUIRED_NO_ACTIVATION"
                            for r in rows.values() if r["classification"] in ("CONFLICT", "PR33_ONLY")))

    def test_core_absence_is_not_resolution(self):
        r = load_genealogy_graph()["relational_lineage_reconciliation"]
        self.assertIsNone(r["core_slots_by_source"]["33"])
        for p in ("40", "41", "54"):
            self.assertEqual(r["core_slots_by_source"][p], [f"CORE-{i:02}" for i in range(1,14)])

    def test_source_blob_tampering_fails_closed(self):
        graph = load_genealogy_graph()
        graph["relational_lineage_reconciliation"]["sources"]["33"]["source_text"] += " "
        self.assertFalse(validate_genealogy_graph(graph)["valid"])

    def test_forged_pin_rejected_even_when_content_intact(self):
        graph = load_genealogy_graph()
        graph["relational_lineage_reconciliation"]["sources"]["41"]["commit"] = "a"*40
        self.assertFalse(validate_genealogy_graph(graph)["valid"])

    def test_reclassified_conflict_rejected(self):
        graph = load_genealogy_graph()
        row = graph["relational_lineage_reconciliation"]["rows"]["LAW-RELATIONAL-001"]
        row["classification"] = "IDENTICAL_ALL"
        self.assertFalse(validate_genealogy_graph(graph)["valid"])

    def test_removed_conflict_edge_rejected(self):
        graph = load_genealogy_graph()
        edge = next(e for e in graph["edges"] if e["id"].startswith("LIN-20261230-") and e["relation"] == "CONFLICTS_WITH")
        graph["edges"].remove(edge)
        self.assertFalse(validate_genealogy_graph(graph)["valid"])

    def test_removed_snapshot_with_remaining_projection_rejected(self):
        graph = load_genealogy_graph()
        graph.pop("relational_lineage_reconciliation")
        self.assertFalse(validate_genealogy_graph(graph)["valid"])

    def test_active_model_drift_and_null_require_review(self):
        from ccro_cycle.genealogy_graph import validate_relational_lineage
        from importlib.resources import files
        import json
        graph = load_genealogy_graph()
        model = json.loads(files("ccro_cycle.data").joinpath("relational-core.v1.json").read_bytes())
        self.assertEqual(validate_relational_lineage(graph, active_model=model), [])
        model["domain_registry"]["laws"][0]["definition"] += " drift"
        self.assertEqual(validate_relational_lineage(graph, active_model=model)[0]["code"],
                         "LINEAGE_ACTIVE_REGISTRY_DRIFT")
        self.assertEqual(validate_relational_lineage(graph, active_model=None)[0]["code"],
                         "LINEAGE_ACTIVE_REGISTRY_DRIFT")

    def test_existing_preflight_consumes_comparison(self):
        from ccro_cycle.engine_v2 import inspect_cumulative_governance
        result = inspect_cumulative_governance()
        self.assertEqual(result["status"], "PASS")
        self.assertFalse(result["semantic_execution"])

    def test_append_cannot_overwrite_existing_genealogy_metadata(self):
        from ccro_cycle.genealogy_graph import append_genealogy_layer
        with self.assertRaises(ValueError):
            append_genealogy_layer(load_genealogy_graph(), layer_id="TEST-OVERWRITE",
                                   source_ref="test", nodes=[], edges=[],
                                   metadata_additions={"relational_lineage_reconciliation": {}})

    def test_cumulative_cycle_rejects_drift_in_actual_custom_active_model(self):
        from pathlib import Path
        from tempfile import TemporaryDirectory
        import json
        from ccro_cycle.engine_v2 import cycle
        root = Path(__file__).resolve().parents[1]
        data = root / "data"
        model = json.loads((data / "relational-core.v1.json").read_bytes())
        model["domain_registry"]["laws"][0]["definition"] += " Alternative interpretation."
        with TemporaryDirectory(dir=data) as source_dir, TemporaryDirectory() as runtime_dir:
            source = Path(source_dir) / "alternative.json"
            source.write_text(json.dumps(model, ensure_ascii=False), encoding="utf-8")
            runtime = Path(runtime_dir) / "runtime"
            result = cycle("RG-109", data/"tocha.v1.json", data/"rules.index.v1.json",
                           data/"engine-config.v1.json", data/"manifestations.v1.json",
                           runtime, data/"rg109-demo.received.json", Path(runtime_dir),
                           relational_core_model_path=source, require_cumulative_governance=True)
            self.assertEqual(result["status"],"BLOCKED_CUMULATIVE_GOVERNANCE_PREFLIGHT")
            self.assertIn("LINEAGE_ACTIVE_REGISTRY_DRIFT",
                          {f["code"] for f in result["cumulative_governance_preflight"]["findings"]})
            self.assertFalse(runtime.exists())
