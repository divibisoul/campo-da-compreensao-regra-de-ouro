import unittest

from ccro_cycle.horizon import RECIPROCAL_OPERATIONS
from ccro_cycle.relational_core import (
    RECURSIVE_MODE_CONTRACT,
    evaluate_rule,
    validate_core_model,
    validate_rule_contract,
)


def valid_model():
    return {
        "schema_version": "1.1.0",
        "epistemic_scope": "INTERNAL_CCRO_MODEL",
        "simultaneous": True,
        "nuclei": [
            {"id": "BRAHMA_SARASWATI", "members": ["BRAHMA", "SARASWATI"],
             "function": "foundation and intelligibility",
             "operational_mechanisms": ["identity registry", "semantic specification"],
             "outputs": ["intelligible_identity"]},
            {"id": "VISHNU_LAKSHMI", "members": ["VISHNU", "LAKSHMI"],
             "function": "continuity and sustenance",
             "operational_mechanisms": ["durable persistence", "integrity checks"],
             "outputs": ["continuity_capacity"]},
            {"id": "SHIVA_SHAKTI", "members": ["SHIVA", "SHAKTI"],
             "function": "transformation and manifestation",
             "operational_mechanisms": ["policy evaluation", "versioned change"],
             "outputs": ["manifested_change"]},
        ],
        "relational_actors": [
            {"id": "CC", "kind": "CAPABILITY"},
            {"id": "RO", "kind": "CAPABILITY"},
        ],
        "center_fields": [{
            "id": "CC_RO_GOVERNANCE",
            "purpose": "CC_RO_GOVERNANCE",
            "participants": ["CC", "RO"],
            "relation_ref": "R-CCRO",
            "simultaneous": True,
            "recursive_modes": [
                {"id": "CCxCC", "source": "CC", "target": "CC", "relation_ref": "R-CCxCC", "fruit_ref": "F-CCxCC", "status": "NOT_RUN"},
                {"id": "ROxRO", "source": "RO", "target": "RO", "relation_ref": "R-ROxRO", "fruit_ref": "F-ROxRO", "status": "NOT_RUN"},
                {"id": "CCxRO", "source": "CC", "target": "RO", "relation_ref": "R-CCxRO", "fruit_ref": "F-CCxRO", "status": "NOT_RUN"},
                {"id": "ROxCC", "source": "RO", "target": "CC", "relation_ref": "R-ROxCC", "fruit_ref": "F-ROxCC", "status": "NOT_RUN"},
            ],
        }],
        "relations": [
            {"id": "R-BS", "scope": "PAIR_INTERNAL", "participants": ["BRAHMA", "SARASWATI"],
             "conditions": ["identity and expression are linked"], "fruit_ref": "F-BS"},
            {"id": "R-VL", "scope": "PAIR_INTERNAL", "participants": ["VISHNU", "LAKSHMI"],
             "conditions": ["continuity and sustenance are linked"], "fruit_ref": "F-VL"},
            {"id": "R-SS", "scope": "PAIR_INTERNAL", "participants": ["SHIVA", "SHAKTI"],
             "conditions": ["transformation and manifestation are linked"], "fruit_ref": "F-SS"},
            {"id": "R-BSVL", "scope": "CROSS_NUCLEUS", "participants": ["BRAHMA", "LAKSHMI"],
             "conditions": ["constitution requires sustaining conditions"], "fruit_ref": "F-BSVL"},
            {"id": "R-VLSS", "scope": "CROSS_NUCLEUS", "participants": ["VISHNU", "SHAKTI"],
             "conditions": ["continuity must permit transformation"], "fruit_ref": "F-VLSS"},
            {"id": "R-SSBS", "scope": "CROSS_NUCLEUS", "participants": ["SHIVA", "SARASWATI"],
             "conditions": ["manifestation must be intelligible and traceable"], "fruit_ref": "F-SSBS"},
            {"id": "R-CCRO", "scope": "CENTER_FIELD", "participants": ["CC", "RO"], "center_ref": "CC_RO_GOVERNANCE",
             "conditions": ["CC and RO remain distinct and operationally inseparable"], "fruit_ref": "F-CCRO"},
            {"id": "R-CCxCC", "scope": "SELF_REFLEXIVE", "participants": ["CC"], "center_ref": "CC_RO_GOVERNANCE", "mode_ref": "CCxCC",
             "conditions": ["CC audits its own definitions, sources and inferences"], "fruit_ref": "F-CCxCC"},
            {"id": "R-ROxRO", "scope": "SELF_REFLEXIVE", "participants": ["RO"], "center_ref": "CC_RO_GOVERNANCE", "mode_ref": "ROxRO",
             "conditions": ["RO audits its own reception, metabolization and correction"], "fruit_ref": "F-ROxRO"},
            {"id": "R-CCxRO", "scope": "CENTER_FIELD", "participants": ["CC", "RO"], "center_ref": "CC_RO_GOVERNANCE", "mode_ref": "CCxRO",
             "conditions": ["CC examines what RO metabolizes"], "fruit_ref": "F-CCxRO"},
            {"id": "R-ROxCC", "scope": "CENTER_FIELD", "participants": ["RO", "CC"], "center_ref": "CC_RO_GOVERNANCE", "mode_ref": "ROxCC",
             "conditions": ["RO metabolizes findings from CC and returns learning"], "fruit_ref": "F-ROxCC"},
        ],
    }


def valid_rule():
    return {
        "id": "RULE-EXAMPLE",
        "kind": "RULE",
        "definition": "Allow a change only when its origin is recorded.",
        "source_refs": ["SRC-001"],
        "scope": ["change_request"],
        "preconditions": [{"path": "provenance.source_id", "op": "exists"}],
        "inputs": ["change_request"],
        "outputs": ["decision"],
        "invalid_states": ["MISSING_PROVENANCE"],
        "timeout_policy": "Return REQUIRE_REVIEW; do not execute.",
        "rollback_policy": "No side effect occurs during predicate evaluation.",
        "operational_mechanism": "Deterministic data-only predicate evaluator.",
        "tests": ["test_rule_allows_when_source_exists"],
        "epistemic_state": "MODEL_INTERPRETATION",
        "engineering_state": "TESTED",
        "foundation_ref": "F-IDENTITY",
        "principle_ref": "P-PROVENANCE",
        "law_ref": "L-INTEGRITY",
        "situated_rule": "Require source_id for change requests.",
        "relation_refs": ["REL-CHANGE-PROVENANCE"],
        "fruit_ref": "FRUIT-CHANGE-DECISION",
        "effect": "ALLOW",
        "on_precondition_failure": "REQUIRE_REVIEW",
    }


class RelationalCoreTests(unittest.TestCase):
    def test_valid_three_dual_nuclei_and_cross_relations(self):
        result = validate_core_model(valid_model())
        self.assertTrue(result["valid"], result["findings"])
        self.assertEqual(result["nucleus_count"], 3)
        self.assertEqual(result["identity_count"], 6)

    def test_rejects_missing_dual_identity(self):
        model = valid_model()
        model["nuclei"][0]["members"] = ["BRAHMA"]
        result = validate_core_model(model)
        self.assertFalse(result["valid"])
        self.assertIn("DUAL_MEMBERSHIP_MISMATCH", {x["code"] for x in result["findings"]})

    def test_pair_relation_must_connect_both_distinct_identities(self):
        model = valid_model()
        model["relations"][0]["participants"] = ["BRAHMA", "BRAHMA"]
        result = validate_core_model(model)
        self.assertFalse(result["valid"])
        codes = {x["code"] for x in result["findings"]}
        self.assertIn("RELATION_PARTICIPANT_DUPLICATED", codes)
        self.assertIn("PAIR_RELATION_MISSING", codes)

    def test_rejects_missing_cross_nucleus_relation(self):
        model = valid_model()
        model["relations"] = [r for r in model["relations"] if r["id"] != "R-SSBS"]
        result = validate_core_model(model)
        self.assertFalse(result["valid"])
        self.assertIn("CROSS_NUCLEUS_RELATION_MISSING",
                      {x["code"] for x in result["findings"]})

    def test_malformed_member_type_returns_findings_not_exception(self):
        model = valid_model()
        model["nuclei"][0]["members"] = 7
        result = validate_core_model(model)
        self.assertFalse(result["valid"])
        self.assertIn("DUAL_MEMBERSHIP_MISMATCH", {x["code"] for x in result["findings"]})

    def test_rejects_non_simultaneous_model(self):
        model = valid_model()
        model["simultaneous"] = False
        result = validate_core_model(model)
        self.assertIn("SIMULTANEITY_NOT_DECLARED", {x["code"] for x in result["findings"]})

    def test_malformed_nucleus_and_relation_types_return_findings(self):
        model = valid_model()
        model["nuclei"][0]["id"] = []
        model["relations"][0]["scope"] = {}
        result = validate_core_model(model)
        self.assertFalse(result["valid"])
        codes = {x["code"] for x in result["findings"]}
        self.assertIn("UNKNOWN_NUCLEUS", codes)
        self.assertIn("RELATION_SCOPE_INVALID", codes)

    def test_rule_contract_requires_all_four_domain_layers(self):
        rule = valid_rule()
        for field in ("foundation_ref", "principle_ref", "law_ref", "situated_rule"):
            rule.pop(field)
        result = validate_rule_contract(rule)
        self.assertFalse(result["valid"])
        self.assertGreaterEqual(len(result["findings"]), 4)

    def test_empty_preconditions_are_not_promoted_to_executable_rule(self):
        rule = valid_rule()
        rule["preconditions"] = []
        result = evaluate_rule(rule, {"provenance": {"source_id": "SRC-001"}})
        self.assertEqual(result["decision"], "REQUIRE_REVIEW")
        self.assertEqual(result["status"], "INVALID_CONTRACT")

    def test_rule_evaluation_is_deterministic_and_allows_valid_context(self):
        rule = valid_rule()
        context = {"provenance": {"source_id": "SRC-001"}}
        first = evaluate_rule(rule, context)
        second = evaluate_rule(rule, context)
        self.assertEqual(first, second)
        self.assertEqual(first["decision"], "ALLOW")

    def test_missing_precondition_requires_review_without_side_effect(self):
        result = evaluate_rule(valid_rule(), {"provenance": {}})
        self.assertEqual(result["decision"], "REQUIRE_REVIEW")
        self.assertEqual(result["status"], "PRECONDITION_FAILED")

    def test_malformed_effect_type_requires_review(self):
        rule = valid_rule()
        rule["effect"] = {}
        result = evaluate_rule(rule, {"provenance": {"source_id": "SRC-001"}})
        self.assertEqual(result["decision"], "REQUIRE_REVIEW")
        self.assertEqual(result["status"], "EFFECT_UNSUPPORTED")

    def test_unsupported_effect_cannot_be_executed(self):
        rule = valid_rule()
        rule["effect"] = "RUN_ARBITRARY_CODE"
        result = evaluate_rule(rule, {"provenance": {"source_id": "SRC-001"}})
        self.assertEqual(result["decision"], "REQUIRE_REVIEW")
        self.assertEqual(result["status"], "EFFECT_UNSUPPORTED")


    def test_cc_ro_center_requires_all_four_recursive_modes(self):
        result = validate_core_model(valid_model())
        self.assertTrue(result["valid"], result["findings"])
        self.assertEqual(result["center_count"], 1)
        self.assertEqual(result["recursive_mode_count"], 4)
        self.assertEqual(result["nucleus_count"], 3)

    def test_missing_recursive_mode_is_not_assumed(self):
        model = valid_model()
        model["center_fields"][0]["recursive_modes"] = [
            mode for mode in model["center_fields"][0]["recursive_modes"] if mode["id"] != "ROxCC"
        ]
        result = validate_core_model(model)
        codes = {item["code"] for item in result["findings"]}
        self.assertIn("RECURSIVE_MODE_MISSING", codes)
        self.assertIn("RECURSIVE_MODE_SET_MISMATCH", codes)

    def test_recursive_mode_direction_must_be_preserved(self):
        model = valid_model()
        mode = next(item for item in model["center_fields"][0]["recursive_modes"] if item["id"] == "CCxRO")
        mode["source"], mode["target"] = "RO", "CC"
        result = validate_core_model(model)
        self.assertIn("RECURSIVE_MODE_DIRECTION_INVALID", {item["code"] for item in result["findings"]})

    def test_center_is_not_a_fourth_divine_nucleus(self):
        model = valid_model()
        model["nuclei"].append({
            "id": "CC_RO_GOVERNANCE",
            "members": ["CC", "RO"],
            "function": "governance",
            "operational_mechanisms": ["reciprocal audit"],
            "outputs": ["learning"],
        })
        result = validate_core_model(model)
        codes = {item["code"] for item in result["findings"]}
        self.assertIn("UNKNOWN_NUCLEUS", codes)
        self.assertEqual(result["nucleus_count"], 3)

    def test_self_reflexive_relation_requires_one_actor(self):
        model = valid_model()
        relation = next(item for item in model["relations"] if item["id"] == "R-CCxCC")
        relation["participants"] = ["CC", "RO"]
        result = validate_core_model(model)
        self.assertIn("SELF_REFLEXIVE_PARTICIPANT_INVALID",
                      {item["code"] for item in result["findings"]})

    def test_assessed_recursive_mode_requires_evidence_reference(self):
        model = valid_model()
        mode = next(item for item in model["center_fields"][0]["recursive_modes"] if item["id"] == "CCxCC")
        mode["status"] = "ASSESSED"
        result = validate_core_model(model)
        self.assertIn("RECURSIVE_MODE_EVIDENCE_MISSING",
                      {item["code"] for item in result["findings"]})

    def test_invalid_center_shape_returns_findings_not_exception(self):
        model = valid_model()
        model["center_fields"] = [None]
        result = validate_core_model(model)
        self.assertFalse(result["valid"])
        self.assertIn("CENTER_FIELD_NOT_OBJECT", {item["code"] for item in result["findings"]})


    def test_malformed_cc_ro_center_participants_return_findings(self):
        model = valid_model()
        model["center_fields"][0]["participants"] = None
        result = validate_core_model(model)
        self.assertFalse(result["valid"])
        self.assertIn("CENTER_FIELD_PARTICIPANTS_INVALID",
                      {item["code"] for item in result["findings"]})
        self.assertIn("CC_RO_CENTER_MEMBERSHIP_INVALID",
                      {item["code"] for item in result["findings"]})


    def test_horizon_reuses_the_canonical_recursive_mode_contract(self):
        self.assertEqual(RECIPROCAL_OPERATIONS, tuple(RECURSIVE_MODE_CONTRACT))


if __name__ == "__main__":
    unittest.main()
