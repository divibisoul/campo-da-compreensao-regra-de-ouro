import hashlib
import tempfile
import unittest
from pathlib import Path

from ccro_cycle.horizon import apply_horizon_cycle, persist_horizon_cycle


class SemanticCycleTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.evidence = self.root / "evidence"
        self.evidence.mkdir()
        self.source = self.evidence / "source.txt"
        self.source.write_text("inspectable source evidence\n", encoding="utf-8")
        self.digest = hashlib.sha256(self.source.read_bytes()).hexdigest()
        self.refs = [{"path": "source.txt", "sha256": self.digest}]

    def tearDown(self):
        self.tmp.cleanup()

    def valid_item(self):
        target_id = "TARGET-001"
        item = {
            "target_id": target_id,
            "target_type": "test_target",
            "label": "Semantic cycle test target",
            "horizon_id": "HORIZON-TEST-001",
            "shared_scope": "FULL_HORIZON_NOT_ISOLATED",
            "cc": {"required": True, "status": "PENDING", "evidence_refs": []},
            "ro": {"required": True, "status": "PENDING", "evidence_refs": []},
            "reciprocal_return": {"required": True, "status": "PENDING"},
            "time_review": {
                "past": "PENDING_PRESERVE_PROVENANCE",
                "present": "PENDING_REVIEW_CURRENT_STATE",
                "future": "PENDING_MARK_AS_PROJECTION",
            },
            "releveling_3d": {
                "breadth": "PENDING",
                "height_and_responsibility": "PENDING",
                "depth_of_understanding": "PENDING",
                "measurement_semantics": "QUALITATIVE_OR_ORDINAL_NOT_METRIC",
            },
            "horizon_update": {
                "prior_horizon_preserved": True,
                "what_remains": None,
                "what_changes": None,
                "what_expands": None,
                "what_remains_indeterminate": None,
                "related_targets_reviewed": [],
            },
            "evidence_refs": [],
            "cycle_executed": False,
            "status": "PENDING_CC_RO_INTEGRATED_REVIEW",
        }
        queue = {
            "horizon_id": "HORIZON-TEST-001",
            "manifest": {"target_count": 1, "unique_target_count": 1},
            "items": [item],
            "completed_target_count": 0,
            "cycle_executed": False,
        }
        formula_trace = {
            "object_profile": {
                "object_id": target_id,
                "object_type": "test_target",
                "source_refs": ["SRC-TEST-001"],
                "scope": "single test target",
                "context": "unit test",
                "dependencies": [],
                "constraints": ["preserve source"],
            },
            "constants": {
                "C1": {"status": "PASS", "evidence_refs": self.refs},
                "C2": {"status": "CONVERTED", "evidence_refs": self.refs},
            },
            "audit": {
                "findings": [{"finding_id": "F-TEST-001", "description": "test finding"}],
                "cause_analysis": "The test fixture identifies an input-level cause.",
                "evidence_refs": self.refs,
            },
            "inventory": {
                "source_refs": ["SRC-TEST-001"],
                "items": ["target identity", "input", "output"],
                "dependencies": [],
                "coverage": {"status": "REVIEWED"},
            },
            "transmutation": {
                "duals": [{"finding_id": "F-TEST-001", "dual_function": "evidence gate"}],
                "capacity_decision": {
                    "strategy": "REUSE",
                    "capability_ids": ["M04-EVIDENCE-VALIDATOR"],
                    "reason": "The existing evidence validator is sufficient.",
                },
                "application": {"status": "APPLIED", "evidence_refs": self.refs},
                "tests": [{"name": "evidence verification", "status": "PASS", "evidence_refs": self.refs}],
                "validation": {"status": "PASS", "evidence_refs": self.refs},
            },
            "fusion": {
                "merge_decision": "REUSE_EXISTING",
                "capability_ids": ["M04-EVIDENCE-VALIDATOR"],
                "propagation_assessment": {"status": "REVIEWED", "contexts": ["test"]},
                "effects": ["invalid evidence is rejected"],
                "residual_gaps": [],
                "evidence_refs": self.refs,
            },
            "evidence_refs": self.refs,
        }
        horizon_update = {
            "prior_horizon_preserved": True,
            "what_remains": "Historical source remains unchanged.",
            "what_changes": "Evidence status becomes verified.",
            "what_expands": "Evidence-gated cycle application is now represented.",
            "what_remains_indeterminate": "No claim is made about other targets.",
            "related_targets_reviewed": [target_id],
            "time_review": {"past": "REVIEWED", "present": "REVIEWED", "future": "REVIEWED"},
            "releveling_3d": {
                "breadth": "REVIEWED",
                "height_and_responsibility": "REVIEWED",
                "depth_of_understanding": "REVIEWED",
            },
        }
        target_result = {
            "target_id": target_id,
            "cc_result": {"status": "COMPLETED", "evidence_refs": self.refs},
            "ro_result": {"status": "COMPLETED", "evidence_refs": self.refs},
            "horizon_update": horizon_update,
            "evidence_refs": self.refs,
            "formula_trace": formula_trace,
        }
        cycle_input = {
            "series_id": "CCRO-150",
            "cycle_number": 1,
            "cycle_id": "CCRO-150-C001",
            "previous_cycle_id": None,
            "trigger": {
                "type": "NEW_FINDING",
                "reason": "A test-level finding requires a verified correction.",
                "evidence_refs": self.refs,
            },
            "target_results": [target_result],
        }
        return queue, cycle_input

    def test_applies_full_formula_and_completes_only_after_global_validation(self):
        queue, cycle_input = self.valid_item()
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertTrue(result["cycle_record"]["cycle_executed"])
        self.assertEqual(result["cycle_record"]["completed_target_count"], 1)
        self.assertEqual(
            result["updated_queue"]["items"][0]["status"],
            "CC_RO_INTEGRATED_CYCLE_COMPLETED",
        )

    def test_missing_target_prevents_cycle_completion(self):
        queue, cycle_input = self.valid_item()
        cycle_input["target_results"] = []
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertIn("TARGET_COVERAGE_MISMATCH", result["cycle_record"]["findings"])
        self.assertFalse(queue["cycle_executed"])

    def test_missing_formula_stage_prevents_cycle_completion(self):
        queue, cycle_input = self.valid_item()
        cycle_input["target_results"][0]["formula_trace"].pop("fusion")
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertTrue(any("FORMULA_STAGE_MISSING:fusion" in item for item in result["cycle_record"]["findings"]))

    def test_invalid_evidence_prevents_cycle_completion(self):
        queue, cycle_input = self.valid_item()
        cycle_input["target_results"][0]["formula_trace"]["evidence_refs"][0]["sha256"] = "0" * 64
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertTrue(any("EVIDENCE_INVALID" in item for item in result["cycle_record"]["findings"]))

    def test_cycle_series_requires_sequential_predecessor_and_caps_at_150(self):
        queue, cycle_input = self.valid_item()
        cycle_input["cycle_number"] = 2
        cycle_input["cycle_id"] = "CCRO-150-C002"
        cycle_input["previous_cycle_id"] = "CCRO-150-C001"
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertTrue(any("PREDECESSOR" in item for item in result["cycle_record"]["findings"]))

        cycle_input["cycle_number"] = 151
        result = apply_horizon_cycle(queue, cycle_input, self.evidence, prior_cycles=[
            {"series_id": "CCRO-150", "cycle_number": 150, "cycle_id": "CCRO-150-C150", "cycle_executed": True}
        ])
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertIn("CYCLE_NUMBER_OUT_OF_RANGE", result["cycle_record"]["findings"])

    def test_rejects_cycle_without_a_real_advance_trigger(self):
        queue, cycle_input = self.valid_item()
        cycle_input["trigger"] = {
            "type": "EMPTY_REPETITION",
            "reason": "No new finding, failed validation, evidence, or scope expansion.",
            "evidence_refs": self.refs,
        }
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertIn("TRIGGER_NOT_ACTIONABLE", result["cycle_record"]["findings"])

    def test_persistence_is_append_only_and_rejects_duplicate_cycle_file(self):
        queue, cycle_input = self.valid_item()
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        output_dir = self.root / "runtime"
        saved = persist_horizon_cycle(result["cycle_record"], output_dir)
        self.assertTrue(Path(saved["cycle_path"]).is_file())
        self.assertTrue(Path(saved["ledger_path"]).is_file())
        with self.assertRaises(FileExistsError):
            persist_horizon_cycle(result["cycle_record"], output_dir)


if __name__ == "__main__":
    unittest.main()
