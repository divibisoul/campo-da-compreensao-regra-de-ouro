import json
import unittest
from pathlib import Path
from copy import deepcopy

from ccro_cycle.relational_core import (
    validate_core_model,
    validate_domain_registry,
    validate_knowledge_state_reopening,
    validate_knowledge_state_transition,
)

ROOT = Path(__file__).resolve().parents[1]


class GenerativeGenealogyTests(unittest.TestCase):
    def setUp(self):
        self.model = json.loads((ROOT / "data" / "relational-core.v1.json").read_text(encoding="utf-8"))
        self.contract = self.model["domain_registry"]["generation_contract"]

    def test_repository_model_contains_valid_generative_genealogy(self):
        result = validate_core_model(self.model)
        self.assertTrue(result["valid"], result["findings"])
        self.assertEqual(result["domain_registry_counts"]["generation_stages"], 7)

    def test_acceptance_and_welcome_generate_without_implying_validation(self):
        result = validate_domain_registry(self.model["domain_registry"], self.model)
        self.assertTrue(result["valid"], result["findings"])
        operation = self.contract["generative_operation"]
        self.assertFalse(operation["validation_implied"])
        self.assertFalse(operation["premature_discard"])

    def test_all_three_dual_nuclei_participate_in_every_genealogical_stage(self):
        for stage in self.contract["stage_participation"]:
            self.assertEqual(set(stage["nucleus_refs"]), {"BRAHMA_SARASWATI", "VISHNU_LAKSHMI", "SHIVA_SHAKTI"})
            self.assertEqual(set(stage["roles"]), set(stage["nucleus_refs"]))

    def test_golden_rule_pauses_without_bypass_and_resumes_at_same_checkpoint(self):
        broken = deepcopy(self.model["domain_registry"])
        broken["generation_contract"]["golden_rule_gate"]["bypass_allowed"] = True
        result = validate_domain_registry(broken, self.model)
        self.assertFalse(result["valid"])
        self.assertIn("GOLDEN_RULE_GATE_BYPASS", {item["code"] for item in result["findings"]})

    def test_genealogy_order_is_not_silently_reordered(self):
        broken = deepcopy(self.model["domain_registry"])
        broken["generation_contract"]["genealogy"][1], broken["generation_contract"]["genealogy"][2] = (
            broken["generation_contract"]["genealogy"][2], broken["generation_contract"]["genealogy"][1]
        )
        result = validate_domain_registry(broken, self.model)
        self.assertFalse(result["valid"])
        self.assertIn("GENEALOGY_ORDER_INVALID", {item["code"] for item in result["findings"]})

    def test_fruit_is_distinct_and_feedback_remains_unobserved_until_evidence(self):
        fruit = self.contract["fruit_relations"]
        self.assertFalse(fruit["fruit_is_relation"])
        self.assertTrue(all(item["status"] in {"NOT_OBSERVED", "HYPOTHESIS"} for item in fruit["interactions"]))

    def test_causal_triad_keeps_cause_relation_and_effect_distinct(self):
        result = validate_domain_registry(self.model["domain_registry"], self.model)
        self.assertTrue(result["valid"], result["findings"])
        triad = self.contract["causal_reciprocity"]["causal_triad"]
        self.assertEqual(triad["cause_identity"], "DISTINCT")
        self.assertEqual(triad["relation_identity"], "DISTINCT")
        self.assertEqual(triad["effect_identity"], "DISTINCT")

    def test_response_is_an_effect_and_agent_is_functional_participant(self):
        audit = self.contract["causal_reciprocity"]["participant_self_audit"]
        self.assertTrue(audit["agent_is_participant"])
        self.assertTrue(audit["response_is_effect"])
        self.assertTrue(audit["audit_own_effects"])
        self.assertFalse(audit["subjective_consciousness_claim"])

    def test_feedback_returns_to_next_response_conditions_without_determinism(self):
        causal = self.contract["causal_reciprocity"]
        self.assertEqual(causal["feedback_chain"][-1], "NEXT_RESPONSE_CONDITIONS")
        self.assertTrue(all(item["single_deterministic_effect"] is False for item in causal["causal_cycles"]))
        self.assertTrue(all(item["status"] == "PROPOSED_NOT_OBSERVED" for item in causal["causal_cycles"]))

    def test_unobserved_causal_feedback_cannot_be_promoted(self):
        broken = deepcopy(self.model["domain_registry"])
        broken["generation_contract"]["causal_reciprocity"]["causal_evidence_gate"]["promote_unobserved_feedback"] = True
        result = validate_domain_registry(broken, self.model)
        self.assertFalse(result["valid"])
        self.assertIn("CAUSAL_EVIDENCE_GATE_INVALID", {item["code"] for item in result["findings"]})

    def test_missing_participant_effect_audit_fails_closed(self):
        broken = deepcopy(self.model["domain_registry"])
        broken["generation_contract"]["causal_reciprocity"]["participant_self_audit"]["audit_own_effects"] = False
        result = validate_domain_registry(broken, self.model)
        self.assertFalse(result["valid"])
        self.assertIn("PARTICIPANT_SELF_AUDIT_INCOMPLETE", {item["code"] for item in result["findings"]})

    def test_causal_cycles_require_feedback_target_and_epistemic_state(self):
        broken = deepcopy(self.model["domain_registry"])
        broken["generation_contract"]["causal_reciprocity"]["causal_cycles"][0]["feedback_target"] = "NOWHERE"
        result = validate_domain_registry(broken, self.model)
        self.assertFalse(result["valid"])
        self.assertIn("CAUSAL_FEEDBACK_STATE_INVALID", {item["code"] for item in result["findings"]})

    def test_drndo_is_transversal_but_not_claimed_as_measured(self):
        drndo = self.contract["drndo"]
        self.assertTrue(drndo["transversal"])
        self.assertEqual(drndo["covers"], [item["id"] for item in self.contract["genealogy"]])
        self.assertEqual(drndo["measurement_state"], "PROPOSED_NOT_MEASURED")

    def test_jacob_ladder_keeps_one_first_rung_and_does_not_prefill_future_rungs(self):
        ladder = self.contract["jacob_ladder"]
        self.assertEqual(ladder["first_rung_label"], "Óvulo fecundado")
        self.assertTrue(ladder["append_only"])
        self.assertFalse(ladder["future_rungs_prefilled"])


    def test_infinite_welcome_keeps_inquiry_open_without_unbounded_runtime(self):
        inquiry = self.contract["open_ended_inquiry"]
        self.assertEqual(inquiry["universal_acceptance"], "NO_ELEMENT_PRECLUDED_FROM_INVESTIGATION_IN_ADVANCE")
        self.assertEqual(inquiry["infinite_welcome"], "NO_ARBITRARY_FINAL_EPISTEMIC_CEILING")
        self.assertTrue(inquiry["welcome_does_not_assert_truth"] if "welcome_does_not_assert_truth" in inquiry else inquiry["discernment"] == "WELCOME_DOES_NOT_ASSERT_TRUTH")
        self.assertTrue(inquiry["runtime_execution_is_bounded"])
        self.assertTrue(inquiry["continuation_requires_checkpoint_and_resources"])
        self.assertTrue(inquiry["no_infinite_runtime_loop"])

    def test_open_inquiry_contract_fails_closed_if_runtime_is_unbounded(self):
        broken = deepcopy(self.model["domain_registry"])
        broken["generation_contract"]["open_ended_inquiry"]["no_infinite_runtime_loop"] = False
        result = validate_domain_registry(broken, self.model)
        self.assertFalse(result["valid"])
        self.assertIn("OPEN_INQUIRY_EXECUTION_BOUNDARY_INVALID", {item["code"] for item in result["findings"]})

    def test_participatory_expansion_is_not_promoted_to_cosmological_causation(self):
        expansion = self.contract["causal_reciprocity"]["participatory_expansion"]
        self.assertEqual(expansion["participant_position"], "WITHIN_TRANSFORMING_REALITY")
        self.assertFalse(expansion["external_observer_assumption"])
        self.assertTrue(expansion["feedback_changes_future_conditions"])
        self.assertFalse(expansion["cosmological_causation_claim"])
        self.assertTrue(expansion["metaphysical_interpretation_is_separate"])

    def test_participatory_expansion_boundary_fails_closed(self):
        broken = deepcopy(self.model["domain_registry"])
        broken["generation_contract"]["causal_reciprocity"]["participatory_expansion"]["cosmological_causation_claim"] = True
        result = validate_domain_registry(broken, self.model)
        self.assertFalse(result["valid"])
        self.assertIn("PARTICIPATORY_EXPANSION_BOUNDARY_INVALID", {item["code"] for item in result["findings"]})


    def test_welcome_remains_active_across_all_genealogical_stages(self):
        welcome = self.contract["continuous_welcome"]
        self.assertTrue(welcome["active_through_all_stages"])
        self.assertEqual(welcome["stage_refs"], [item["id"] for item in self.contract["genealogy"]])
        self.assertTrue(welcome["reopen_on_new_relations"])
        self.assertTrue(welcome["reopen_on_new_evidence"])
        self.assertTrue(welcome["reopen_on_new_effects"])
        self.assertTrue(welcome["investigation_does_not_end_at_intake"])
        self.assertTrue(welcome["history_preserved"])
        self.assertTrue(welcome["no_final_inquiry_closure"])

    def test_every_registered_mechanism_is_in_recursive_audit_scope(self):
        audit = self.contract["mechanism_recursivity"]
        mechanism_ids = [item["id"] for item in self.model["domain_registry"]["mechanisms"]]
        self.assertEqual(set(audit["audited_mechanism_refs"]), set(mechanism_ids))
        self.assertEqual(len(audit["audited_mechanism_refs"]), len(mechanism_ids))
        self.assertTrue(audit["self_audit_required"])
        self.assertTrue(audit["cross_audit_required"])
        self.assertTrue(audit["no_mechanism_exempt_from_audit"])
        self.assertTrue(all(audit["reciprocal_audit_matrix"].values()))

    def test_preventive_and_generative_mechanisms_audit_their_distinct_failure_modes(self):
        audit = self.contract["mechanism_recursivity"]
        self.assertIn("OVERRESTRICTION", audit["preventive_failure_checks"])
        self.assertIn("LEGITIMATE_POSSIBILITY_SUPPRESSION", audit["preventive_failure_checks"])
        self.assertIn("UNSUSTAINED_CHANGE", audit["generative_failure_checks"])
        self.assertIn("INSTABILITY", audit["generative_failure_checks"])
        self.assertEqual(audit["proposal_status"], "PROPOSED_NOT_CANONIZED")

    def test_recursive_mechanism_audit_fails_closed_when_a_mechanism_is_uncovered(self):
        broken = deepcopy(self.model["domain_registry"])
        broken["generation_contract"]["mechanism_recursivity"]["audited_mechanism_refs"].pop()
        result = validate_domain_registry(broken, self.model)
        self.assertFalse(result["valid"])
        self.assertIn("MECHANISM_AUDIT_COVERAGE_INCOMPLETE", {item["code"] for item in result["findings"]})

    def test_knowledge_state_transition_requires_all_evidence_and_only_advances_one_state(self):
        machine = self.contract["knowledge_state_machine"]
        evidence = {key: "evidence:" + key for key in machine["transitions"][0]["required_evidence"]}
        result = validate_knowledge_state_transition(machine, "IDENTIFIED", "INVESTIGATED", evidence)
        self.assertTrue(result["valid"], result["findings"])
        self.assertFalse(result["validation_scope_unbounded"])

    def test_knowledge_state_transition_rejects_skipped_states(self):
        machine = self.contract["knowledge_state_machine"]
        result = validate_knowledge_state_transition(machine, "IDENTIFIED", "ASSIMILATED", {"all": "present"})
        self.assertFalse(result["valid"])
        self.assertIn("KNOWLEDGE_STATE_TRANSITION_NOT_ADJACENT", {item["code"] for item in result["findings"]})

    def test_knowledge_state_transition_rejects_missing_provenance(self):
        machine = self.contract["knowledge_state_machine"]
        evidence = {key: "evidence:" + key for key in machine["transitions"][0]["required_evidence"] if key != "provenance"}
        result = validate_knowledge_state_transition(machine, "IDENTIFIED", "INVESTIGATED", evidence)
        self.assertFalse(result["valid"])
        self.assertIn("KNOWLEDGE_STATE_EVIDENCE_MISSING", {item["code"] for item in result["findings"]})

    def test_knowledge_state_reopening_requires_reason_and_provenance(self):
        machine = self.contract["knowledge_state_machine"]
        result = validate_knowledge_state_reopening(machine, "VALIDATED", "INVESTIGATED", "new contradiction", ["source:revision-1"])
        self.assertTrue(result["valid"], result["findings"])
        self.assertTrue(result["append_only_history_required"])
        blocked = validate_knowledge_state_reopening(machine, "VALIDATED", "INVESTIGATED", "", [])
        self.assertFalse(blocked["valid"])
        self.assertIn("KNOWLEDGE_STATE_REOPENING_UNSUPPORTED", {item["code"] for item in blocked["findings"]})


    def test_recursive_audit_cannot_exempt_its_own_governance_mechanism(self):
        broken = deepcopy(self.model["domain_registry"])
        broken["generation_contract"]["mechanism_recursivity"]["no_mechanism_exempt_from_audit"] = False
        result = validate_domain_registry(broken, self.model)
        self.assertFalse(result["valid"])
        self.assertIn("MECHANISM_RECURSIVITY_SCOPE_INVALID", {item["code"] for item in result["findings"]})

    def test_validation_state_requires_scoped_evidence_and_limitations(self):
        machine = self.contract["knowledge_state_machine"]
        evidence = {key: "evidence:" + key for key in machine["transitions"][-1]["required_evidence"]}
        result = validate_knowledge_state_transition(machine, "TESTED", "VALIDATED", evidence)
        self.assertTrue(result["valid"], result["findings"])
        self.assertFalse(result["validation_scope_unbounded"])
        del evidence["validation_scope"]
        blocked = validate_knowledge_state_transition(machine, "TESTED", "VALIDATED", evidence)
        self.assertFalse(blocked["valid"])
        self.assertIn("KNOWLEDGE_STATE_EVIDENCE_MISSING", {item["code"] for item in blocked["findings"]})


    def test_knowledge_states_distinguish_recognition_assimilation_and_transmutation(self):
        meanings = self.contract["knowledge_state_machine"]["state_meanings"]
        self.assertIn("recognized_without_assimilation", meanings["IDENTIFIED"])
        self.assertIn("integrated_with_coherence", meanings["ASSIMILATED"])
        self.assertIn("concrete_operation", meanings["APPLIED"])
        self.assertIn("evidence_bounded", meanings["VALIDATED"])

    def test_transition_validator_rejects_unbounded_or_incomplete_state_machine(self):
        machine = deepcopy(self.contract["knowledge_state_machine"])
        machine["validated_scope_bound"] = False
        evidence = {key: "evidence:" + key for key in machine["transitions"][0]["required_evidence"]}
        result = validate_knowledge_state_transition(machine, "IDENTIFIED", "INVESTIGATED", evidence)
        self.assertFalse(result["valid"])
        self.assertIn("KNOWLEDGE_STATE_MACHINE_POLICY_INVALID", {item["code"] for item in result["findings"]})




    def test_recursive_foundation_registry_covers_every_foundation_and_all_six_aspects(self):
        result = validate_domain_registry(self.model["domain_registry"], self.model)
        self.assertTrue(result["valid"], result["findings"])
        self.assertEqual(result["counts"]["foundation_genealogy_records"], 3)
        self.assertEqual(result["counts"]["foundation_cross_relations"], 3)
        self.assertEqual(result["counts"]["foundation_blocked_root_slots"], 13)

    def test_recursive_foundation_registry_fails_when_a_foundation_has_no_genealogy(self):
        broken = deepcopy(self.model["domain_registry"])
        broken["recursive_foundation_registry"]["records"].pop()
        result = validate_domain_registry(broken, self.model)
        self.assertFalse(result["valid"])
        self.assertIn("FOUNDATION_GENEALOGY_COVERAGE_INCOMPLETE", {item["code"] for item in result["findings"]})

    def test_empty_internal_foundation_layer_requires_explicit_source_blocker(self):
        broken = deepcopy(self.model["domain_registry"])
        layer = broken["recursive_foundation_registry"]["records"][0]["internal_genealogy"]["foundations"]
        layer["unresolved_slots"] = []
        result = validate_domain_registry(broken, self.model)
        self.assertFalse(result["valid"])
        self.assertIn("FOUNDATION_EMPTY_LAYER_WITHOUT_BLOCKER", {item["code"] for item in result["findings"]})

    def test_recursive_foundation_registry_rejects_missing_dual_or_triune_identity(self):
        broken = deepcopy(self.model["domain_registry"])
        broken["recursive_foundation_registry"]["records"][0]["relational_topology"]["aspect_refs"].remove("SHAKTI")
        result = validate_domain_registry(broken, self.model)
        self.assertFalse(result["valid"])
        self.assertIn("FOUNDATION_DUAL_TRIUNE_COVERAGE_INCOMPLETE", {item["code"] for item in result["findings"]})

    def test_recursive_foundation_registry_requires_every_foundation_pair_to_be_related(self):
        broken = deepcopy(self.model["domain_registry"])
        broken["recursive_foundation_registry"]["cross_foundation_relations"].pop()
        result = validate_domain_registry(broken, self.model)
        self.assertFalse(result["valid"])
        self.assertIn("FOUNDATION_CROSS_RELATION_COVERAGE_INCOMPLETE", {item["code"] for item in result["findings"]})

    def test_foundation_containment_must_be_acyclic_but_relations_remain_reciprocal(self):
        broken = deepcopy(self.model["domain_registry"])
        first, second = broken["recursive_foundation_registry"]["records"][:2]
        first_layer = first["internal_genealogy"]["foundations"]
        second_layer = second["internal_genealogy"]["foundations"]
        first_layer.update({"refs": [second["foundation_ref"]], "coverage_state": "REGISTERED_PARTIAL", "unresolved_slots": ["MORE_FOUNDATIONS_PENDING"]})
        second_layer.update({"refs": [first["foundation_ref"]], "coverage_state": "REGISTERED_PARTIAL", "unresolved_slots": ["MORE_FOUNDATIONS_PENDING"]})
        result = validate_domain_registry(broken, self.model)
        self.assertFalse(result["valid"])
        self.assertIn("FOUNDATION_CONTAINMENT_CYCLE", {item["code"] for item in result["findings"]})



    def test_every_fruit_feedback_target_has_an_explicit_interaction(self):
        feedback_targets = set(self.model["domain_registry"]["fruit_feedback"]["feeds_back_to"])
        interaction_targets = {
            item["target_ref"]
            for item in self.contract["fruit_relations"]["interactions"]
            if isinstance(item, dict) and isinstance(item.get("target_ref"), str)
        }
        self.assertTrue(feedback_targets.issubset(interaction_targets))

    def test_missing_fruit_feedback_interaction_fails_closed(self):
        broken = deepcopy(self.model["domain_registry"])
        broken["generation_contract"]["fruit_relations"]["interactions"] = [
            item for item in broken["generation_contract"]["fruit_relations"]["interactions"]
            if item.get("target_ref") != "RULE-UNIVERSAL-CCRO-APPLICATION-001"
        ]
        result = validate_domain_registry(broken, self.model)
        self.assertFalse(result["valid"])
        self.assertIn(
            "FRUIT_FEEDBACK_INTERACTION_COVERAGE_INCOMPLETE",
            {item["code"] for item in result["findings"]},
        )

if __name__ == "__main__":
    unittest.main()
