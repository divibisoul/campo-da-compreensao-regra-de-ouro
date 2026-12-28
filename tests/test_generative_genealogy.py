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


    def test_360_relational_fruit_model_covers_internal_cross_and_tri_nucleus_relations(self):
        result = validate_core_model(self.model)
        self.assertTrue(result["valid"], result["findings"])
        counts = result["relational_fruit_counts"]
        self.assertEqual(counts["internal_nuclei"], 3)
        self.assertEqual(counts["cross_nucleus_pairs"], 3)
        self.assertEqual(counts["dimensions"], 3)

    def test_relation_is_an_emergent_third_term_not_owned_by_one_nucleus(self):
        emergence = self.contract["relational_fruit_model"]["relation_emergence"]
        self.assertTrue(emergence["relation_is_third_term"])
        self.assertTrue(emergence["relation_is_distinct_from_participants"])
        self.assertIsNone(emergence["exclusive_nucleus_owner"])
        self.assertEqual(emergence["primary_possibility_nucleus_ref"], "BRAHMA_SARASWATI")
        self.assertTrue(emergence["all_three_nuclei_participate"])

    def test_depth_is_the_proposed_internal_fruit_of_vishnu_lakshmi(self):
        depth = self.contract["relational_fruit_model"]["depth_fruit"]
        self.assertEqual(depth["nucleus_ref"], "VISHNU_LAKSHMI")
        self.assertEqual(depth["relation_ref"], "REL-VL-001")
        self.assertEqual(depth["fruit_ref"], "FRUIT-REF-VL-001")
        self.assertEqual(depth["claim_status"], "HYPOTHESIS")
        self.assertEqual(depth["manifestation_status"], "NOT_OBSERVED")
        self.assertFalse(depth["depth_is_exclusive_to_one_nucleus"])

    def test_cross_nucleus_relations_include_both_complete_dual_pairs(self):
        for item in self.contract["relational_fruit_model"]["cross_nucleus_fruits"]:
            relation = next(record for record in self.model["relations"] if record["id"] == item["relation_ref"])
            self.assertEqual(len(relation["participants"]), 4)
            expected = set()
            for nucleus_ref in item["nucleus_refs"]:
                nucleus = next(record for record in self.model["nuclei"] if record["id"] == nucleus_ref)
                expected.update(nucleus["members"])
            self.assertEqual(set(relation["participants"]), expected)

    def test_tri_nucleus_relation_includes_all_six_identities(self):
        relation = next(record for record in self.model["relations"] if record["id"] == "REL-TRIMURTI-001")
        self.assertEqual(relation["scope"], "TRI_NUCLEUS")
        self.assertEqual(set(relation["participants"]), {"BRAHMA", "SARASWATI", "VISHNU", "LAKSHMI", "SHIVA", "SHAKTI"})

    def test_triadic_relation_fails_closed_if_one_identity_is_missing(self):
        broken = deepcopy(self.model)
        relation = next(record for record in broken["relations"] if record["id"] == "REL-TRIMURTI-001")
        relation["participants"].remove("SARASWATI")
        result = validate_core_model(broken)
        self.assertFalse(result["valid"])
        self.assertIn("TRI_NUCLEUS_RELATION_INCOMPLETE", {item["code"] for item in result["findings"]})

    def test_spirit_mind_and_body_each_include_all_three_nuclei(self):
        dimensions = self.contract["relational_fruit_model"]["dimensional_participation"]
        self.assertEqual({item["dimension"] for item in dimensions}, {"SPIRIT", "MIND", "BODY"})
        self.assertTrue(all(set(item["nucleus_refs"]) == {"BRAHMA_SARASWATI", "VISHNU_LAKSHMI", "SHIVA_SHAKTI"} for item in dimensions))

    def test_krishna_is_a_vishnu_lakshmi_manifestation_crosswalk_not_a_fourth_nucleus(self):
        item = next(item for item in self.contract["relational_fruit_model"]["manifestation_crosswalks"] if item["manifestation"] == "KRISHNA")
        self.assertEqual(item["nucleus_ref"], "VISHNU_LAKSHMI")
        self.assertFalse(item["is_new_nucleus"])

    def test_derived_rule_branches_remain_proposals_until_genealogical_audit(self):
        candidates = self.contract["relational_fruit_model"]["derived_rule_candidates"]
        self.assertGreaterEqual(len(candidates), 3)
        self.assertTrue(all(item["status"] == "PROPOSED_NOT_CANONIZED" for item in candidates))


    def test_cross_nucleus_relation_fails_closed_when_one_pair_polarity_is_omitted(self):
        broken = deepcopy(self.model)
        relation = next(record for record in broken["relations"] if record["id"] == "REL-BS-VL-001")
        relation["participants"].remove("SARASWATI")
        result = validate_core_model(broken)
        self.assertFalse(result["valid"])
        self.assertIn("CROSS_NUCLEUS_FRUIT_MISMATCH", {item["code"] for item in result["findings"]})

    def test_depth_cannot_be_promoted_to_exclusive_nucleus_property(self):
        broken = deepcopy(self.model)
        broken["domain_registry"]["generation_contract"]["relational_fruit_model"]["depth_fruit"]["depth_is_exclusive_to_one_nucleus"] = True
        result = validate_core_model(broken)
        self.assertFalse(result["valid"])
        self.assertIn("DEPTH_FRUIT_CONTRACT_INVALID", {item["code"] for item in result["findings"]})


    def test_beginning_middle_and_transmutation_each_contain_the_same_nested_cycle(self):
        nested = self.contract["relational_fruit_model"]["nested_cycle_contract"]
        self.assertEqual(nested["outer_cycle"], ["BEGINNING", "MIDDLE", "TRANSMUTATION"])
        self.assertTrue(nested["every_phase_contains_same_inner_cycle"])
        self.assertTrue(nested["recursive_nesting"])
        self.assertTrue(nested["relational_forms_are_copresent"])
        self.assertTrue(all(item["inner_cycle"] == nested["outer_cycle"] for item in nested["outer_phases"]))
        self.assertTrue(all(item["relational_forms"] == ["SELF_REFLEXIVE", "DUAL", "TRIADIC"] for item in nested["outer_phases"]))

    def test_symbolic_eighteen_views_are_preserved_without_fabricating_their_decomposition(self):
        symbolic = self.contract["relational_fruit_model"]["symbolic_multiplicity"]
        self.assertEqual(symbolic["one_integrated_field"], 1)
        self.assertEqual(symbolic["poles_per_nucleus"], 2)
        self.assertEqual(symbolic["dual_nuclei"], 3)
        self.assertEqual(symbolic["identities"], 6)
        self.assertEqual(symbolic["relational_views"], 18)
        self.assertEqual(symbolic["eighteen_view_mapping_status"], "PENDING_EXPLICIT_DECOMPOSITION")
        self.assertFalse(symbolic["arithmetic_equivalence"])


    def test_nested_cycle_validator_rejects_a_phase_without_its_own_full_cycle(self):
        broken = deepcopy(self.model)
        nested = broken["domain_registry"]["generation_contract"]["relational_fruit_model"]["nested_cycle_contract"]
        nested["outer_phases"][1]["inner_cycle"] = ["BEGINNING", "MIDDLE"]
        result = validate_core_model(broken)
        self.assertFalse(result["valid"])
        self.assertIn("NESTED_CYCLE_PHASE_INVALID", {item["code"] for item in result["findings"]})

    def test_eighteen_symbolic_views_cannot_be_claimed_as_decomposed_without_mapping(self):
        broken = deepcopy(self.model)
        symbolic = broken["domain_registry"]["generation_contract"]["relational_fruit_model"]["symbolic_multiplicity"]
        symbolic["eighteen_view_mapping_status"] = "FULLY_MAPPED"
        result = validate_core_model(broken)
        self.assertFalse(result["valid"])
        self.assertIn("SYMBOLIC_MULTIPLICITY_CONTRACT_INVALID", {item["code"] for item in result["findings"]})


    def test_relational_validator_fails_closed_on_malformed_participant_types(self):
        broken = deepcopy(self.model)
        relation = next(record for record in broken["relations"] if record["id"] == "REL-BS-VL-001")
        relation["participants"] = ["BRAHMA", {"unexpected": "object"}, "VISHNU", "LAKSHMI"]
        result = validate_core_model(broken)
        self.assertFalse(result["valid"])
        self.assertIn("RELATION_PARTICIPANTS_INVALID", {item["code"] for item in result["findings"]})


    def test_all_six_identity_self_relations_are_co_present_with_dual_and_triune_relations(self):
        result = validate_core_model(self.model)
        self.assertTrue(result["valid"], result["findings"])
        self.assertEqual(result["relational_fruit_counts"]["identity_self_relations"], 6)
        self.assertEqual(result["relational_fruit_counts"]["total"], 13)
        self.assertEqual(len(self.contract["relational_fruit_model"]["identity_self_relations"]), 6)

    def test_identity_self_relation_cannot_be_missing_or_reassigned(self):
        broken = deepcopy(self.model)
        broken["relations"] = [x for x in broken["relations"] if x["id"] != "REL-SELF-SHAKTI-001"]
        result = validate_core_model(broken)
        self.assertFalse(result["valid"])
        self.assertTrue({"IDENTITY_SELF_RELATION_COVERAGE_INCOMPLETE","IDENTITY_SELF_RELATIONS_INCOMPLETE"} & {x["code"] for x in result["findings"]})

    def test_relation_existence_does_not_require_depth_conditions(self):
        candidate = deepcopy(self.model)
        emergence = candidate["domain_registry"]["generation_contract"]["relational_fruit_model"]["relation_emergence"]
        if "CONTINUITY_OR_SUSTAINABILITY" in emergence["necessary_conditions"]:
            emergence["necessary_conditions"].remove("CONTINUITY_OR_SUSTAINABILITY")
        result = validate_core_model(candidate)
        self.assertTrue(result["valid"], result["findings"])
        broken = deepcopy(self.model)
        broken["domain_registry"]["generation_contract"]["relational_fruit_model"]["relation_emergence"]["depth_conditions"].remove("CONTINUITY")
        result = validate_core_model(broken)
        self.assertFalse(result["valid"])
        self.assertIn("RELATION_EMERGENCE_CONTRACT_INCOMPLETE", {x["code"] for x in result["findings"]})

    def test_relation_fruit_multiplicity_and_feedback_are_not_one_to_one(self):
        multiplicity = self.contract["relational_fruit_model"]["fruit_multiplicity_contract"]
        self.assertTrue(multiplicity["one_relation_may_generate_multiple_fruits"])
        self.assertTrue(multiplicity["one_fruit_may_participate_in_multiple_relations"])
        self.assertTrue(multiplicity["fruit_may_become_cause_or_participant_in_later_cycle"])
        broken = deepcopy(self.model)
        broken["domain_registry"]["generation_contract"]["relational_fruit_model"]["fruit_multiplicity_contract"]["no_one_to_one_cardinality_assumption"] = False
        result = validate_core_model(broken)
        self.assertFalse(result["valid"])
        self.assertIn("FRUIT_MULTIPLICITY_CONTRACT_INVALID", {x["code"] for x in result["findings"]})

    def test_depth_rule_genealogy_resolves_to_vishnu_lakshmi_foundation(self):
        rule = next(x for x in self.model["domain_registry"]["situated_rules"] if x["id"] == "RULE-DEPTH-AS-FRUIT-001")
        self.assertEqual(rule["foundation_ref"], "F-VL-001")
        self.assertEqual(rule["principle_ref"], "P-VL-001")
        self.assertIn("LAW-DEPTH-001", rule["law_refs"])
        self.assertEqual(rule["relation_refs"], ["REL-VL-001"])

    def test_one_relation_can_reference_multiple_distinct_fruits(self):
        candidate = deepcopy(self.model)
        relation = next(x for x in candidate["relations"] if x["id"] == "REL-BS-001")
        extra = "FRUIT-EXTRA-BS-001"
        relation["fruit_refs"].append(extra)
        candidate["domain_registry"]["generation_contract"]["relational_fruit_model"]["fruit_definitions"].append({
            "fruit_ref": extra,
            "relation_refs": ["REL-BS-001"],
            "participant_refs": ["BRAHMA", "SARASWATI"],
            "name": "Fruto adicional proposto da relação Brahmā–Sarasvatī",
            "definition": "Fruto adicional ainda a investigar; não observado.",
            "claim_status": "HYPOTHESIS",
            "manifestation_status": "NOT_OBSERVED",
            "classification": "INDETERMINATE"
        })
        result = validate_core_model(candidate)
        self.assertTrue(result["valid"], result["findings"])

    def test_one_fruit_can_participate_in_multiple_relations_with_all_participants_preserved(self):
        candidate = deepcopy(self.model)
        shared_fruit = "FRUIT-REF-VL-001"
        cross = next(x for x in candidate["relations"] if x["id"] == "REL-BS-VL-001")
        cross["fruit_refs"].append(shared_fruit)
        fruit = next(x for x in candidate["domain_registry"]["generation_contract"]["relational_fruit_model"]["fruit_definitions"] if x["fruit_ref"] == shared_fruit)
        fruit["relation_refs"].append("REL-BS-VL-001")
        fruit["participant_refs"] = ["VISHNU", "LAKSHMI", "BRAHMA", "SARASWATI"]
        result = validate_core_model(candidate)
        self.assertTrue(result["valid"], result["findings"])

    def test_malformed_fruit_participant_refs_fail_closed_without_exception(self):
        broken = deepcopy(self.model)
        broken["domain_registry"]["generation_contract"]["relational_fruit_model"]["fruit_definitions"][0]["participant_refs"] = [{"unexpected": "object"}]
        result = validate_core_model(broken)
        self.assertFalse(result["valid"])
        self.assertIn("FRUIT_DEFINITION_PARTICIPANTS_INVALID", {x["code"] for x in result["findings"]})

    def test_malformed_depth_candidate_and_rule_reference_lists_fail_closed(self):
        broken = deepcopy(self.model)
        fruit_model = broken["domain_registry"]["generation_contract"]["relational_fruit_model"]
        fruit_model["relation_emergence"]["depth_conditions"] = [{"unexpected": "object"}]
        fruit_model["derived_rule_candidates"][0]["id"] = {"unexpected": "object"}
        rule = next(x for x in broken["domain_registry"]["situated_rules"] if x["id"] == "RULE-IDENTITY-SELF-RELATION-001")
        rule["relation_refs"] = [{"unexpected": "object"}]
        rule["fruit_refs"] = [{"unexpected": "object"}]
        result = validate_core_model(broken)
        self.assertFalse(result["valid"])
        codes = {x["code"] for x in result["findings"]}
        self.assertTrue({"RELATION_EMERGENCE_CONTRACT_INCOMPLETE","DERIVED_RULE_CANDIDATES_INVALID","SITUATED_RULE_RELATION_REFS_INVALID","SITUATED_RULE_FRUIT_REFS_INVALID"} <= codes)

if __name__ == "__main__":
    unittest.main()
