"""Regression of the existing PR49 descent API, not a new ladder."""
from copy import deepcopy
import unittest

from ccro_cycle.rung_ladder import (
    append_rung, create_ladder, register_rule_definition,
    retroactively_apply_rule, validate_ladder,
)
from test_rung_ladder import all_nine_rule_applications

RULE = "TEST-RETROACTIVE-LINEAGE"

def application(rung_id):
    return {"rule_id": RULE, "principle": "Return to prior foundations",
            "foundation": "Preserve historical identity", "purpose": "Expand the earlier layer",
            "mechanism": "Inspect the affected rung", "effect": "Assess the relation to the new finding",
            "source_ref": "TEST:" + rung_id, "epistemic_status": "TEST_FIXTURE",
            "application_status": "APPLIED"}

class DescentLineageTests(unittest.TestCase):
    def setUp(self):
        ladder = create_ladder(source_id="SRC-1", source_text="Test source",
                               provenance="TEST", first_rung_rule_applications=all_nine_rule_applications("SRC-1"))
        for i in (2, 3):
            ladder = append_rung(ladder, rung_id=f"JACOB-{i:04d}", label=f"Test {i}",
                                 source_id=f"SRC-{i}", content="Test evidence scope",
                                 provenance="TEST", rule_applications=all_nine_rule_applications(f"SRC-{i}"))
        self.before = register_rule_definition(ladder, {"rule_id": RULE, "principle": "Return",
                      "foundation": "Preserve", "purpose": "Expand", "source_ref": "TEST",
                      "epistemic_status": "TEST_FIXTURE", "status": "DOCUMENTED_PROPOSAL"})
        self.after = retroactively_apply_rule(self.before, rule_id=RULE, cycle_id="DESCENT-TEST",
                       applications_by_rung={r["rung_id"]: application(r["rung_id"]) for r in self.before["rungs"]})

    def test_traversal_is_from_highest_to_origin_and_not_progression_reversal(self):
        cycle = self.after["retroactive_cycles"][0]
        self.assertEqual(cycle["traversal_rung_ids"], ["JACOB-0003","JACOB-0002","JACOB-0001"])
        self.assertEqual(self.after["current_rung_id"], self.before["current_rung_id"])
        for rung, original in zip(self.after["rungs"], self.before["rungs"]):
            self.assertEqual(rung["layers"][:-1], original["layers"])
            self.assertEqual(rung["rule_applications"][:-1], original["rule_applications"])
        self.assertEqual(validate_ladder(self.after), [])

    def test_corrupted_claim_of_order_is_rejected(self):
        broken = deepcopy(self.after)
        broken["retroactive_cycles"][0]["traversal_rung_ids"] = ["JACOB-0001","JACOB-0002","JACOB-0003"]
        self.assertIn("RETROACTIVE_TRAVERSAL_INVALID:DESCENT-TEST", validate_ladder(broken))

    def test_corrupted_prior_layer_is_rejected(self):
        broken = deepcopy(self.after)
        broken["rungs"][0]["layers"][0]["content"] = "Rewritten history"
        self.assertTrue(any(x.startswith("RETROACTIVE_PREFIX_MISMATCH") for x in validate_ladder(broken)))

    def test_missing_cycle_record_is_detected(self):
        broken = deepcopy(self.after)
        broken["retroactive_cycles"] = []
        self.assertTrue(any(x.startswith("RETROACTIVE_ORPHAN_LAYER") for x in validate_ladder(broken)))

    def test_reopen_trigger_required_and_scope_not_promoted(self):
        broken = deepcopy(self.after)
        broken["retroactive_cycles"][0]["reopen_trigger"] = ""
        self.assertIn("RETROACTIVE_REOPEN_TRIGGER_REQUIRED:DESCENT-TEST", validate_ladder(broken))
        self.assertEqual(self.after["retroactive_cycles"][0]["evidence_scope"], "ASSESSMENT_RECORD_ONLY")

    def test_historical_cycle_can_be_read_without_falsely_upgrading_it(self):
        legacy = deepcopy(self.after)
        cycle = legacy["retroactive_cycles"][0]
        for key in ("traversal_version", "traversal_rung_ids", "visit_records",
                    "frontier_before", "frontier_after", "evidence_scope", "reopen_trigger"):
            cycle.pop(key)
        for rung in legacy["rungs"]:
            rung["layers"][-1].pop("retroactive_cycle_id")
            rung["rule_applications"][-1].pop("retroactive_cycle_id")
        self.assertEqual(validate_ladder(legacy), [])
        self.assertNotIn("traversal_version", cycle)

    def test_local_horizon_ledger_retains_and_checks_descent_lineage(self):
        # Exercise the existing horizon APIs and real file-backed ledger.
        # The fixture has controlled evidence, not production observations.
        import hashlib
        import json
        from pathlib import Path
        import test_horizon_semantic_cycles as fixtures
        from ccro_cycle.horizon import apply_ladder_step_cycle, persist_horizon_cycle
        from ccro_cycle.rung_ladder import RG77_RULE_ID

        fixture = fixtures.SemanticCycleTests("test_step_persistence_accepts_local_completion_without_global_closure")
        fixture.setUp()
        try:
            queue, data = fixture.valid_item()
            ladder = fixture.make_ladder(second_rung=True)
            assessments = {}
            for rung in ladder["rungs"]:
                a = fixtures.rung_rg77_application("SRC:" + rung["rung_id"])
                a["application_status"] = "APPLIED"
                assessments[rung["rung_id"]] = a
            descended = retroactively_apply_rule(ladder, rule_id=RG77_RULE_ID,
                         cycle_id="DESCENT-LEDGER-TEST", applications_by_rung=assessments)
            data["rung_pass"] = fixture.make_rung_pass(descended, ["TARGET-001"], direction="DESCENDING")
            result = apply_ladder_step_cycle(queue, descended, data, fixture.evidence)
            record = result["cycle_record"]
            self.assertTrue(record["cycle_executed"], record.get("findings"))
            saved = persist_horizon_cycle(record, fixture.root/"new-ledger")
            self.assertEqual(saved["persistence_state"], "LEDGER_AND_SNAPSHOT")
            event = json.loads(Path(saved["ledger_path"]).read_text().splitlines()[-1])
            cycle = event["cycle_record"]["rung_state_snapshot"]["retroactive_cycles"][0]
            self.assertEqual(cycle["traversal_rung_ids"], ["JACOB-0002", "JACOB-0001"])
            # Recalculate the outer snapshot hash: the internal genealogy still
            # rejects the corrupted traversal before creating a second ledger.
            edited = deepcopy(record)
            snap = edited["rung_state_snapshot"]
            snap["retroactive_cycles"][0]["traversal_rung_ids"].reverse()
            edited["rung_state_after_sha256"] = hashlib.sha256(
                json.dumps(snap, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
            with self.assertRaisesRegex(ValueError, "RETROACTIVE_TRAVERSAL_INVALID"):
                persist_horizon_cycle(edited, fixture.root/"rejected-ledger")
            self.assertFalse((fixture.root/"rejected-ledger").exists())
        finally:
            fixture.tearDown()
            fixture.doCleanups()

    def test_missing_existing_mechanism_relation_prevents_new_descent(self):
        from unittest.mock import patch
        from ccro_cycle.genealogy_graph import load_genealogy_graph
        graph = load_genealogy_graph()
        graph["edges"] = [e for e in graph["edges"] if e["id"] != "E-RETRO-LINEAGE-EXTENDS"]
        before = deepcopy(self.before)
        with patch("ccro_cycle.genealogy_graph.load_genealogy_graph", return_value=graph):
            with self.assertRaisesRegex(ValueError, "DESCENT_FPLR_PREDECESSOR_INVALID"):
                retroactively_apply_rule(self.before, rule_id=RULE, cycle_id="NO-PREDECESSOR",
                   applications_by_rung={r["rung_id"]: application(r["rung_id"]) for r in self.before["rungs"]})
        self.assertEqual(self.before, before)
        self.assertNotIn("retroactive_cycles", self.before)

    def test_published_and_local_predecessor_graph_records_are_preserved(self):
        import hashlib
        import json
        from ccro_cycle.genealogy_graph import load_genealogy_graph
        graph = load_genealogy_graph()
        def digest(value):
            return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()).hexdigest()
        for key, count, expected in (
            ('nodes', 405, '061ab3f818c905185d949024aabf208da8c595fb4511c2fcb5b0120775343bb9'),
            ('edges', 1095, 'ea47396dd4d2cc75c4a607dc89e614771d0fa6745e2c9c1ef43c816b61815eab'),
            ('layers', 20, 'f87bda986d4c63cffe721ac93f7f828cff25639eba573c13c9b32f1e7fea8ef7'),
            ('source_refs', 26, 'c1dd027d064613c8165f40091428dca75d6f2b1b496ac7feac99ce195b8aac91'),
        ):
            self.assertEqual(digest(graph[key][:count]), expected)
