import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from ccro_cycle import horizon as horizon_module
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
        self.production_trusted_sources = dict(horizon_module.TRUSTED_CANONICAL_DEFINITION_SHAS)
        self.trusted_sources = {
            key: {"source.txt": self.digest}
            for key in horizon_module.CANONICAL_PREFLIGHT_CHECKS
        }
        self.trusted_patch = patch.dict(
            horizon_module.TRUSTED_CANONICAL_DEFINITION_SHAS,
            self.trusted_sources,
            clear=True,
        )
        self.trusted_patch.start()
        self.addCleanup(self.trusted_patch.stop)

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
                "C1": {"status": "PASS", "reason": "Source provenance and history are preserved.", "evidence_refs": self.refs},
                "C2": {"status": "CONVERTED", "reason": "The actionable finding is converted into a reusable evidence gate.", "evidence_refs": self.refs},
            },
            "constant_applications": {
                site: {
                    "C1": {"status": "APPLIED", "result": f"Preservation C1 applied at {site}.", "evidence_refs": self.refs},
                    "C2": {"status": "APPLIED", "result": f"Assimilation C2 applied at {site}.", "evidence_refs": self.refs},
                }
                for site in ["A", "I", "T", "F"]
            },
            "absorption": {
                "input_class": "ERROR",
                "absorbed_content": "An actionable evidence-validation defect.",
                "evolutionary_effect": "The evidence gate becomes an explicit reusable capability.",
                "affected_relations": ["target-to-evidence-validator"],
                "evidence_refs": self.refs,
            },
            "reciprocal_operations": {
                "CCxRO": {"status": "COMPLETED", "result": "Investigation was metabolized.", "evidence_refs": self.refs, "recursive_application": {"status": "COMPLETED", "result": "This operation was reapplied to its own output.", "evidence_refs": self.refs}},
                "ROxCC": {"status": "COMPLETED", "result": "Metabolization reopened investigation.", "evidence_refs": self.refs, "recursive_application": {"status": "COMPLETED", "result": "This operation was reapplied to its own output.", "evidence_refs": self.refs}},
                "CCxCC": {"status": "COMPLETED", "result": "The investigation examined itself.", "evidence_refs": self.refs, "recursive_application": {"status": "COMPLETED", "result": "This operation was reapplied to its own output.", "evidence_refs": self.refs}},
                "ROxRO": {"status": "COMPLETED", "result": "The golden rule metabolized its own application.", "evidence_refs": self.refs, "recursive_application": {"status": "COMPLETED", "result": "This operation was reapplied to its own output.", "evidence_refs": self.refs}},
            },
            "self_application": {
                "status": "COMPLETED",
                "targeted_objects": ["formula", "cycle-engine", "evidence-validator", "series"],
                "result": "The application contract was re-audited recursively.",
                "evidence_refs": self.refs,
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
                "duals": [{"finding_id": "F-TEST-001", "dual_function": "evidence gate", "status": "DERIVED"}],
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
                "relations": ["target-to-evidence-validator"],
                "propagation_assessment": {"status": "REVIEWED", "contexts": ["test"]},
                "effects": ["invalid evidence is rejected"],
                "costs_and_risks": ["Evidence storage and digest maintenance remain necessary."],
                "residual_gaps": [],
                "next_state": {
                    "status": "DERIVED",
                    "what_remains": "Historical source and provenance remain intact.",
                    "what_changes": "Evidence gate is now explicit.",
                    "what_expands": "The next review can reuse the evidence gate.",
                    "what_remains_indeterminate": "No claim is made about all other contexts.",
                    "next_cycle_basis": "Carry the validated evidence-gate result into the next full-horizon review.",
                    "evidence_refs": self.refs,
                },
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
            "input_absorptions": [{
                "input_id": "CYCLE-INPUT-TEST-001",
                "input_class": "ERROR",
                "absorbed_content": "A cycle-level input is preserved and integrated.",
                "evolutionary_effect": "The global cycle context is expanded by the received input.",
                "reason": "Every incoming material is eligible for assimilation.",
                "disposition": "INTEGRATED",
                "source_refs": ["SRC-TEST-001"],
                "affected_relations": ["cycle-input-to-horizon"],
                "evidence_refs": self.refs,
            }],
            "canonical_preflight": {
                "status": "PASS",
                "evidence_refs": self.refs,
                "checks": {
                    key: {
                        "status": "PASS",
                        "definition_refs": {"source.txt": self.digest},
                        "evidence_refs": self.refs,
                    }
                    for key in [
                        "THREE_GATE_CRITERIA",
                        "NINE_SDTAN_PHASES",
                        "FOURTEEN_AUDIT_DIMENSION_CRITERIA",
                        "EIGHT_STATE_DEFINITIONS",
                        "SIX_CLASS_DEFINITIONS",
                        "ENR_MRO_RE_SCHEMAS",
                        "TWENTY_SEVEN_POSITION_MAPPING",
                        "THIRTY_MODE_REGISTRY",
                        "RULE_INVENTORY_RECONCILED",
                    ]
                },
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

    def test_untrusted_or_changed_canonical_source_cannot_be_self_declared(self):
        queue, cycle_input = self.valid_item()
        cycle_input["canonical_preflight"]["checks"]["NINE_SDTAN_PHASES"]["definition_refs"] = {
            "invented_definition.txt": self.digest
        }
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertTrue(any(
            "CANONICAL_DEFINITION_SOURCE_MISMATCH:NINE_SDTAN_PHASES" in item
            for item in result["cycle_record"]["findings"]
        ))

    def test_missing_constant_application_at_any_formula_depth_blocks_cycle(self):
        queue, cycle_input = self.valid_item()
        cycle_input["target_results"][0]["formula_trace"]["constant_applications"].pop("T")
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertTrue(any(
            "CONSTANT_APPLICATION_MISSING:T" in item
            for item in result["cycle_record"]["findings"]
        ))

    def test_recovered_27_position_source_hash_matches_trust_registry(self):
        repo_root = Path(__file__).resolve().parents[1]
        self.assertIn("TWENTY_SEVEN_POSITION_MAPPING", self.production_trusted_sources)
        source_map = self.production_trusted_sources["TWENTY_SEVEN_POSITION_MAPPING"]
        self.assertEqual(len(source_map), 1)
        for relative_path, expected_sha256 in source_map.items():
            path = repo_root / relative_path
            self.assertTrue(path.is_file(), f"Trusted source is missing: {relative_path}")
            actual_sha256 = hashlib.sha256(path.read_bytes()).hexdigest()
            self.assertEqual(actual_sha256, expected_sha256)

    def test_partial_canonical_preflight_accepts_27_mapping_but_keeps_other_gaps(self):
        queue, cycle_input = self.valid_item()
        production_map = self.production_trusted_sources
        definition_map = production_map["TWENTY_SEVEN_POSITION_MAPPING"]
        doc_relative_path = next(iter(definition_map))
        doc_digest = definition_map[doc_relative_path]
        destination = self.evidence / doc_relative_path
        destination.parent.mkdir(parents=True, exist_ok=True)
        repo_source = Path(__file__).resolve().parents[1] / doc_relative_path
        destination.write_bytes(repo_source.read_bytes())

        cycle_input["canonical_preflight"]["checks"]["TWENTY_SEVEN_POSITION_MAPPING"]["definition_refs"] = definition_map
        with patch.dict(horizon_module.TRUSTED_CANONICAL_DEFINITION_SHAS, production_map, clear=True):
            result = apply_horizon_cycle(queue, cycle_input, self.evidence)

        preflight_findings = result["cycle_record"]["canonical_preflight_findings"]
        self.assertFalse(any("TWENTY_SEVEN_POSITION_MAPPING" in item for item in preflight_findings))
        self.assertTrue(any("CANONICAL_SOURCE_NOT_TRUSTED:THREE_GATE_CRITERIA" in item for item in preflight_findings))
        self.assertTrue(any("CANONICAL_SOURCE_NOT_TRUSTED:NINE_SDTAN_PHASES" in item for item in preflight_findings))
        self.assertEqual(result["cycle_record"]["canonical_preflight_state"], "BLOCKED")
        self.assertFalse(result["cycle_record"]["cycle_executed"])

    def test_production_default_blocks_untrusted_canonical_claims(self):
        queue, cycle_input = self.valid_item()
        with patch.dict(horizon_module.TRUSTED_CANONICAL_DEFINITION_SHAS, {}, clear=True):
            result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertTrue(any(
            "CANONICAL_SOURCE_NOT_TRUSTED:THREE_GATE_CRITERIA" in item
            for item in result["cycle_record"]["findings"]
        ))

    def test_requires_recursive_self_application_for_every_operation(self):
        queue, cycle_input = self.valid_item()
        del cycle_input["target_results"][0]["formula_trace"]["reciprocal_operations"]["ROxRO"]["recursive_application"]
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertTrue(any(
            "RECURSIVE_OPERATION_SELF_APPLICATION_MISSING:ROxRO" in item
            for item in result["cycle_record"]["findings"]
        ))

    def test_missing_canonical_definitions_block_global_cycle(self):
        queue, cycle_input = self.valid_item()
        cycle_input["canonical_preflight"]["checks"].pop("NINE_SDTAN_PHASES")
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertEqual(result["cycle_record"]["canonical_preflight_state"], "BLOCKED")
        self.assertIn(
            "CANONICAL_DEFINITION_UNRECOVERED:NINE_SDTAN_PHASES",
            result["cycle_record"]["findings"],
        )

    def test_partial_horizon_persists_full_application_trace_for_completed_target(self):
        queue, cycle_input = self.valid_item()
        second = dict(queue["items"][0])
        second["target_id"] = "TARGET-002"
        second["label"] = "Second target left pending"
        queue["items"].append(second)
        queue["manifest"]["target_count"] = 2
        queue["manifest"]["unique_target_count"] = 2

        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        record = result["cycle_record"]
        self.assertFalse(record["cycle_executed"])
        self.assertEqual(record["completed_target_count"], 1)
        self.assertEqual(record["target_application_record_count"], 1)
        detailed = record["target_application_records"][0]
        self.assertEqual(detailed["target_id"], "TARGET-001")
        self.assertTrue(detailed["cycle_executed"])
        self.assertIn("constant_applications", detailed["formula_trace"])
        self.assertEqual(set(detailed["formula_trace"]["reciprocal_operations"]), {"CCxRO", "ROxCC", "CCxCC", "ROxRO"})

        incomplete_trace_record = dict(record)
        incomplete_trace_record.pop("target_application_records")
        with self.assertRaises(ValueError):
            persist_horizon_cycle(incomplete_trace_record, self.root / "rejected-runtime")

        saved = persist_horizon_cycle(record, self.root / "partial-runtime")
        self.assertEqual(saved["persistence_state"], "ATTEMPT_ONLY_NOT_COUNTED")
        persisted = json.loads(Path(saved["cycle_path"]).read_text(encoding="utf-8"))
        self.assertEqual(len(persisted["target_application_records"]), 1)
        self.assertEqual(
            persisted["target_application_records"][0]["formula_trace"]["self_application"]["status"],
            "COMPLETED",
        )

    def test_missing_target_prevents_cycle_completion(self):
        queue, cycle_input = self.valid_item()
        cycle_input["target_results"] = []
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertIn("TARGET_COVERAGE_MISMATCH", result["cycle_record"]["findings"])
        self.assertFalse(queue["cycle_executed"])

    def test_missing_target_result_reports_primary_cause_without_cascade(self):
        queue, cycle_input = self.valid_item()
        cycle_input["target_results"] = []
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        findings = result["cycle_record"]["findings"]
        self.assertIn("TARGET_COVERAGE_MISMATCH", findings)
        self.assertIn("TARGET-001:TARGET_RESULT_MISSING", findings)
        self.assertFalse(any("EVIDENCE_INVALID" in item for item in findings))
        self.assertFalse(any("RETURN_NOT_COMPLETE" in item for item in findings))
        self.assertFalse(any("THREE_D_RELEVELING_INCOMPLETE" in item for item in findings))
        self.assertFalse(result["cycle_record"]["cycle_executed"])

    def test_absorbs_non_error_perspective_as_a_valid_evolutionary_input(self):
        queue, cycle_input = self.valid_item()
        trace = cycle_input["target_results"][0]["formula_trace"]
        trace["absorption"].update({
            "input_class": "NEW_PERSPECTIVE",
            "absorbed_content": "A new worldview adds an explanatory perspective.",
            "evolutionary_effect": "The model expands its semantic context without rejecting the incoming perspective.",
            "affected_relations": ["perspective-to-model", "model-to-relationship"],
        })
        trace["constants"]["C2"] = {
            "status": "ABSORBED",
            "reason": "The input is not a defect; it is integrated as new context.",
            "evidence_refs": self.refs,
        }
        trace["audit"]["findings"] = []
        trace["audit"]["cause_analysis"] = "No defect is asserted; the input contributes new context."
        trace["transmutation"]["duals"] = []
        trace["transmutation"]["capacity_decision"] = {
            "strategy": "REUSE",
            "capability_ids": ["M07-METACOGNITIVE-CORE"],
            "reason": "Reuse the existing self-reflective capability to assimilate the new perspective.",
        }
        cycle_input["trigger"] = {
            "type": "NEW_PERSPECTIVE",
            "reason": "A distinct non-error perspective adds relevant context.",
            "evidence_refs": self.refs,
        }
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertTrue(result["cycle_record"]["cycle_executed"])
        self.assertEqual(result["cycle_record"]["absorbed_input_count"], 1)

    def test_universal_absorption_accepts_every_input_class(self):
        trigger_for_class = {
            "ERROR": "NEW_FINDING",
            "FAILURE": "NEW_FINDING",
            "CONTRADICTION": "NEW_FINDING",
            "GAP": "NEW_FINDING",
            "SUCCESS": "SUCCESS_SIGNAL",
            "NEUTRAL": "NEUTRAL_SIGNAL",
            "NEW_PERSPECTIVE": "NEW_PERSPECTIVE",
            "RELATION": "RELATION_DISCOVERED",
            "OBSERVATION": "OBSERVATION",
            "DISCOVERY": "DISCOVERY",
            "CONTEXT": "CONTEXT_CHANGE",
            "OTHER": "NON_ERROR_INPUT",
        }
        for input_class, trigger_type in trigger_for_class.items():
            with self.subTest(input_class=input_class):
                queue, cycle_input = self.valid_item()
                trace = cycle_input["target_results"][0]["formula_trace"]
                trace["absorption"].update({
                    "input_class": input_class,
                    "absorbed_content": f"A preserved {input_class.lower()} input.",
                    "evolutionary_effect": f"The {input_class.lower()} input expands or strengthens the reusable model.",
                    "affected_relations": [f"{input_class.lower()}-to-CCRO"],
                })
                cycle_input["trigger"] = {
                    "type": trigger_type,
                    "reason": f"Assimilate the {input_class.lower()} input as evolutionary material.",
                    "evidence_refs": self.refs,
                }
                cycle_input["input_absorptions"][0].update({
                    "input_class": input_class,
                    "absorbed_content": f"A cycle-level {input_class.lower()} is preserved.",
                    "evolutionary_effect": f"The {input_class.lower()} becomes new cycle context.",
                    "reason": "Universal acolhimento applies to every input class.",
                })
                if input_class not in {"ERROR", "FAILURE", "CONTRADICTION", "GAP"}:
                    trace["audit"]["findings"] = []
                    trace["audit"]["cause_analysis"] = "No defect is asserted; the input contributes context or a successful mechanism."
                    trace["constants"]["C2"] = {
                        "status": "ABSORBED",
                        "reason": "The input is retained and integrated as material for evolution without treating it as a defect.",
                        "evidence_refs": self.refs,
                    }
                    trace["transmutation"]["duals"] = []
                    trace["transmutation"]["capacity_decision"] = {
                        "strategy": "REUSE",
                        "capability_ids": ["M07-METACOGNITIVE-CORE"],
                        "reason": "Reuse the existing metacognitive capability to assimilate non-error input.",
                    }
                result = apply_horizon_cycle(queue, cycle_input, self.evidence)
                self.assertTrue(
                    result["cycle_record"]["cycle_executed"],
                    f"{input_class}: {result['cycle_record']['findings']}",
                )
                self.assertEqual(result["cycle_record"]["absorbed_input_count"], 1)
                self.assertEqual(result["cycle_record"]["absorbed_input_classes"], {input_class: 1})
                self.assertEqual(result["cycle_record"]["incoming_input_count"], 1)
                self.assertEqual(result["cycle_record"]["incoming_input_classes"], {input_class: 1})

    def test_missing_cycle_input_absorption_blocks_advancement(self):
        queue, cycle_input = self.valid_item()
        cycle_input.pop("input_absorptions")
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertIn("CYCLE_INPUT_ABSORPTION_MISSING", result["cycle_record"]["findings"])

    def test_requires_all_four_recursive_operations_and_self_application(self):
        queue, cycle_input = self.valid_item()
        cycle_input["target_results"][0]["formula_trace"]["reciprocal_operations"].pop("ROxRO")
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertTrue(any("RECIPROCAL_OPERATION_MISSING:ROxRO" in item for item in result["cycle_record"]["findings"]))

        queue, cycle_input = self.valid_item()
        cycle_input["target_results"][0]["formula_trace"].pop("self_application")
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertTrue(any("SELF_APPLICATION_MISSING" in item for item in result["cycle_record"]["findings"]))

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

        prior_149 = [
            {
                "series_id": "CCRO-150",
                "cycle_number": number,
                "cycle_id": f"CCRO-150-C{number:03d}",
                "previous_cycle_id": None if number == 1 else f"CCRO-150-C{number - 1:03d}",
                "successor_state_sha256": self.digest,
                "cycle_executed": True,
            }
            for number in range(1, 150)
        ]
        cycle_input["predecessor_state_sha256"] = self.digest
        cycle_input["inherited_context"] = "The 150th cycle assimilates the previous cycle's verified successor state."
        cycle_input["cycle_number"] = 150
        cycle_input["cycle_id"] = "CCRO-150-C150"
        cycle_input["previous_cycle_id"] = "CCRO-150-C149"
        result = apply_horizon_cycle(queue, cycle_input, self.evidence, prior_cycles=prior_149)
        self.assertTrue(result["cycle_record"]["cycle_executed"])

        prior_150 = prior_149 + [{
            "series_id": "CCRO-150",
            "cycle_number": 150,
            "cycle_id": "CCRO-150-C150",
            "previous_cycle_id": "CCRO-150-C149",
            "successor_state_sha256": self.digest,
            "cycle_executed": True,
        }]
        cycle_input["cycle_number"] = 151
        cycle_input["cycle_id"] = "CCRO-150-C151"
        cycle_input["previous_cycle_id"] = "CCRO-150-C150"
        result = apply_horizon_cycle(queue, cycle_input, self.evidence, prior_cycles=prior_150)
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

    def test_incomplete_attempt_is_preserved_without_consuming_cycle_number(self):
        queue, cycle_input = self.valid_item()
        cycle_input["attempt_id"] = "CCRO-150-C001-TRY-001"
        cycle_input["target_results"][0]["formula_trace"].pop("fusion")
        attempt = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertFalse(attempt["cycle_record"]["cycle_executed"])
        runtime = self.root / "runtime"
        attempt_saved = persist_horizon_cycle(attempt["cycle_record"], runtime)
        self.assertEqual(attempt_saved["persistence_state"], "ATTEMPT_ONLY_NOT_COUNTED")
        self.assertTrue(Path(attempt_saved["cycle_path"]).is_file())

        queue, cycle_input = self.valid_item()
        cycle_input["attempt_id"] = "CCRO-150-C001-COMPLETED"
        completed = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertTrue(completed["cycle_record"]["cycle_executed"])
        completed_saved = persist_horizon_cycle(completed["cycle_record"], runtime)
        self.assertEqual(completed_saved["persistence_state"], "LEDGER_AND_SNAPSHOT")
        self.assertTrue(Path(completed_saved["cycle_path"]).is_file())

    def test_persistence_is_append_only_and_rejects_duplicate_cycle_file(self):
        queue, cycle_input = self.valid_item()
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        output_dir = self.root / "runtime"
        saved = persist_horizon_cycle(result["cycle_record"], output_dir)
        self.assertTrue(Path(saved["cycle_path"]).is_file())
        self.assertTrue(Path(saved["ledger_path"]).is_file())
        with self.assertRaises(FileExistsError):
            persist_horizon_cycle(result["cycle_record"], output_dir)

        second = dict(result["cycle_record"])
        second.update({
            "cycle_number": 2,
            "cycle_id": "CCRO-150-C002",
            "previous_cycle_id": "CCRO-150-C001",
            "predecessor_state_sha256": result["cycle_record"]["successor_state_sha256"],
            "inherited_context": "Carry the first cycle successor state forward.",
        })
        persist_horizon_cycle(second, output_dir)

        gap = dict(result["cycle_record"])
        gap.update({
            "cycle_number": 4,
            "cycle_id": "CCRO-150-C004",
            "previous_cycle_id": "CCRO-150-C002",
        })
        with self.assertRaises(ValueError):
            persist_horizon_cycle(gap, output_dir)

        ledger = Path(saved["ledger_path"])
        events = ledger.read_text(encoding="utf-8").splitlines()
        corrupted = json.loads(events[0])
        corrupted["cycle_sha256"] = "0" * 64
        events[0] = json.dumps(corrupted, ensure_ascii=False, sort_keys=True)
        ledger.write_text("\\n".join(events) + "\\n", encoding="utf-8")
        third = dict(result["cycle_record"])
        third.update({
            "cycle_number": 3,
            "cycle_id": "CCRO-150-C003",
            "previous_cycle_id": "CCRO-150-C002",
        })
        with self.assertRaises(ValueError):
            persist_horizon_cycle(third, output_dir)


if __name__ == "__main__":
    unittest.main()
