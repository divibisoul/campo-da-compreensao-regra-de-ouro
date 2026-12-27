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
        "schema_version": "1.2.0",
        "epistemic_scope": "INTERNAL_CCRO_MODEL",
        "source_refs": [
            {"path": "data/manifestations.v1.json", "git_blob_sha1": "c42ff182a95fb273ee20a4816210055be801c2f2", "role": "manifestation identities"},
            {"path": "data/shiva-shakti-trimurti-tridevi.v1.json", "git_blob_sha1": "b28edab1466e36507d98b0e01a52ccbd6d1e8b54", "role": "dual-nucleus identity crosswalk"},
            {"path": "docs/CCRO-RELACAO-POLARIDADE-RESSONANCIA-SINGULARIDADE-FRUTOS-2026-12-26.md", "git_blob_sha1": "a193b98440f1bc497bc73f9ed8d82dc55e95faa8", "role": "internal relational interpretation"},
        ],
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
        "faith_relations": [{
            "faith_ref": "FAITH-RO-001",
            "relation_ref": "R-FAITH",
            "subject_ref": "FAITH_BEARING_AGENT",
            "object_ref": "OBJECT_OF_FAITH_OR_UNSEEN",
            "orientation": "FAITH_AS_REGRA_DE_OURO",
            "scope": "RELATION_WITH_UNSEEN_OR_NOT_YET_UNDERSTOOD",
            "epistemic_boundary": "Faith can orient trust, action and investigation toward what is not yet understood or seen without becoming automatic empirical proof or blind obedience.",
            "status": "DECLARED",
            "epistemic_status": "USER_MODEL_PREMISE",
            "fruit_refs": ["FRUIT-FAITH-001"]
        }],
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
                {"id": "CCxCC", "source": "CC", "target": "CC", "relation_ref": "R-CCxCC", "fruit_ref": "F-CCxCC", "fruit_status": "NOT_OBSERVED", "fruit_classification": "INDETERMINATE", "status": "NOT_RUN"},
                {"id": "ROxRO", "source": "RO", "target": "RO", "relation_ref": "R-ROxRO", "fruit_ref": "F-ROxRO", "fruit_status": "NOT_OBSERVED", "fruit_classification": "INDETERMINATE", "status": "NOT_RUN"},
                {"id": "CCxRO", "source": "CC", "target": "RO", "relation_ref": "R-CCxRO", "fruit_ref": "F-CCxRO", "fruit_status": "NOT_OBSERVED", "fruit_classification": "INDETERMINATE", "status": "NOT_RUN"},
                {"id": "ROxCC", "source": "RO", "target": "CC", "relation_ref": "R-ROxCC", "fruit_ref": "F-ROxCC", "fruit_status": "NOT_OBSERVED", "fruit_classification": "INDETERMINATE", "status": "NOT_RUN"},
            ],
        }],
        "relations": [
            {"id": "R-BS", "scope": "PAIR_INTERNAL", "participants": ["BRAHMA", "SARASWATI"],
             "conditions": ["identity and expression are linked"], "fruit_ref": "F-BS", "fruit_status": "NOT_OBSERVED", "fruit_classification": "INDETERMINATE"},
            {"id": "R-VL", "scope": "PAIR_INTERNAL", "participants": ["VISHNU", "LAKSHMI"],
             "conditions": ["continuity and sustenance are linked"], "fruit_ref": "F-VL", "fruit_status": "NOT_OBSERVED", "fruit_classification": "INDETERMINATE"},
            {"id": "R-SS", "scope": "PAIR_INTERNAL", "participants": ["SHIVA", "SHAKTI"],
             "conditions": ["transformation and manifestation are linked"], "fruit_ref": "F-SS", "fruit_status": "NOT_OBSERVED", "fruit_classification": "INDETERMINATE"},
            {"id": "R-BSVL", "scope": "CROSS_NUCLEUS", "participants": ["BRAHMA", "LAKSHMI"],
             "conditions": ["constitution requires sustaining conditions"], "fruit_ref": "F-BSVL", "fruit_status": "NOT_OBSERVED", "fruit_classification": "INDETERMINATE"},
            {"id": "R-VLSS", "scope": "CROSS_NUCLEUS", "participants": ["VISHNU", "SHAKTI"],
             "conditions": ["continuity must permit transformation"], "fruit_ref": "F-VLSS", "fruit_status": "NOT_OBSERVED", "fruit_classification": "INDETERMINATE"},
            {"id": "R-SSBS", "scope": "CROSS_NUCLEUS", "participants": ["SHIVA", "SARASWATI"],
             "conditions": ["manifestation must be intelligible and traceable"], "fruit_ref": "F-SSBS", "fruit_status": "NOT_OBSERVED", "fruit_classification": "INDETERMINATE"},
            {"id": "R-CCRO", "scope": "CENTER_FIELD", "participants": ["CC", "RO"], "center_ref": "CC_RO_GOVERNANCE",
             "conditions": ["CC and RO remain distinct and operationally inseparable"], "fruit_ref": "F-CCRO", "fruit_status": "NOT_OBSERVED", "fruit_classification": "INDETERMINATE"},
            {"id": "R-CCxCC", "scope": "SELF_REFLEXIVE", "participants": ["CC"], "center_ref": "CC_RO_GOVERNANCE", "mode_ref": "CCxCC",
             "conditions": ["CC audits its own definitions, sources and inferences"], "fruit_ref": "F-CCxCC", "fruit_status": "NOT_OBSERVED", "fruit_classification": "INDETERMINATE"},
            {"id": "R-ROxRO", "scope": "SELF_REFLEXIVE", "participants": ["RO"], "center_ref": "CC_RO_GOVERNANCE", "mode_ref": "ROxRO",
             "conditions": ["RO audits its own reception, metabolization and correction"], "fruit_ref": "F-ROxRO", "fruit_status": "NOT_OBSERVED", "fruit_classification": "INDETERMINATE"},
            {"id": "R-CCxRO", "scope": "CENTER_FIELD", "participants": ["CC", "RO"], "center_ref": "CC_RO_GOVERNANCE", "mode_ref": "CCxRO",
             "conditions": ["CC examines what RO metabolizes"], "fruit_ref": "F-CCxRO", "fruit_status": "NOT_OBSERVED", "fruit_classification": "INDETERMINATE"},
            {"id": "R-ROxCC", "scope": "CENTER_FIELD", "participants": ["RO", "CC"], "center_ref": "CC_RO_GOVERNANCE", "mode_ref": "ROxCC",
             "conditions": ["RO metabolizes findings from CC and returns learning"], "fruit_ref": "F-ROxCC", "fruit_status": "NOT_OBSERVED", "fruit_classification": "INDETERMINATE"},
            {"id": "R-FAITH", "scope": "FAITH_RELATION",
             "participants": ["FAITH_BEARING_AGENT", "OBJECT_OF_FAITH_OR_UNSEEN"],
             "faith_ref": "FAITH-RO-001",
             "conditions": ["Faith orients trust and investigation toward the unseen without becoming automatic empirical proof."],
             "fruit_ref": "FRUIT-FAITH-001", "fruit_status": "NOT_OBSERVED",
             "fruit_classification": "INDETERMINATE", "epistemic_status": "USER_MODEL_PREMISE"},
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
        "fruit_status": "NOT_OBSERVED",
        "fruit_classification": "INDETERMINATE",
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


    def test_fruit_status_and_classification_are_independent(self):
        model = valid_model()
        model["relations"][0]["fruit_status"] = "OBSERVED"
        model["relations"][0]["fruit_classification"] = "ADVERSE"
        result = validate_core_model(model)
        self.assertTrue(result["valid"], result["findings"])

    def test_invalid_fruit_status_is_rejected(self):
        model = valid_model()
        model["relations"][0]["fruit_status"] = "GOOD"
        result = validate_core_model(model)
        self.assertIn("FRUIT_STATUS_INVALID", {item["code"] for item in result["findings"]})

    def test_model_source_refs_require_git_blob_provenance(self):
        model = valid_model()
        model["source_refs"][0]["git_blob_sha1"] = "not-a-git-sha"
        result = validate_core_model(model)
        self.assertIn("MODEL_SOURCE_BLOB_SHA_INVALID",
                      {item["code"] for item in result["findings"]})

    def test_rule_contract_requires_explicit_fruit_state(self):
        rule = valid_rule()
        rule.pop("fruit_status")
        result = validate_rule_contract(rule)
        self.assertIn("RULE_FIELD_REQUIRED", {item["code"] for item in result["findings"]})


    def test_invalid_fruit_classification_is_rejected(self):
        model = valid_model()
        model["relations"][0]["fruit_classification"] = "GOOD"
        result = validate_core_model(model)
        self.assertIn("FRUIT_CLASSIFICATION_INVALID",
                      {item["code"] for item in result["findings"]})


    def test_malformed_fruit_state_types_return_findings(self):
        model = valid_model()
        model["relations"][0]["fruit_status"] = []
        model["relations"][0]["fruit_classification"] = {}
        result = validate_core_model(model)
        codes = {item["code"] for item in result["findings"]}
        self.assertIn("FRUIT_STATUS_INVALID", codes)
        self.assertIn("FRUIT_CLASSIFICATION_INVALID", codes)

    def test_malformed_rule_fruit_state_types_return_findings(self):
        rule = valid_rule()
        rule["fruit_status"] = []
        rule["fruit_classification"] = {}
        result = validate_rule_contract(rule)
        codes = {item["code"] for item in result["findings"]}
        self.assertIn("FRUIT_STATUS_INVALID", codes)
        self.assertIn("FRUIT_CLASSIFICATION_INVALID", codes)


    def test_rule_fruit_reference_cannot_alias_rule_or_relation(self):
        rule = valid_rule()
        rule["fruit_ref"] = rule["id"]
        result = validate_rule_contract(rule)
        self.assertIn("RULE_FRUIT_ID_COLLISION", {item["code"] for item in result["findings"]})

        rule = valid_rule()
        rule["fruit_ref"] = rule["relation_refs"][0]
        result = validate_rule_contract(rule)
        self.assertIn("RULE_FRUIT_ID_COLLISION", {item["code"] for item in result["findings"]})


    def test_rule_contract_rejects_non_string_fruit_reference(self):
        rule = valid_rule()
        rule["fruit_ref"] = {"id": "FRUIT-01"}
        result = validate_rule_contract(rule)
        self.assertIn("RULE_FRUIT_REF_INVALID", {item["code"] for item in result["findings"]})


    def test_faith_is_a_distinct_regra_de_ouro_relation_not_an_empirical_claim(self):
        model = valid_model()
        result = validate_core_model(model)
        self.assertTrue(result["valid"], result["findings"])
        faith = model["faith_relations"][0]
        self.assertEqual(faith["orientation"], "FAITH_AS_REGRA_DE_OURO")
        self.assertEqual(faith["epistemic_status"], "USER_MODEL_PREMISE")
        self.assertNotEqual(faith["faith_ref"], faith["relation_ref"])
        self.assertEqual(model["relations"][11]["fruit_status"], "NOT_OBSERVED")

    def test_missing_faith_relation_is_rejected(self):
        model = valid_model()
        model.pop("faith_relations")
        result = validate_core_model(model)
        self.assertIn("FAITH_RELATIONS_REQUIRED", {item["code"] for item in result["findings"]})

    def test_faith_relation_must_resolve_to_matching_relation(self):
        model = valid_model()
        model["faith_relations"][0]["relation_ref"] = "REL-MISSING"
        result = validate_core_model(model)
        self.assertIn("FAITH_RELATION_REF_UNRESOLVED", {item["code"] for item in result["findings"]})

    def test_malformed_faith_relation_types_return_findings_not_exception(self):
        model = valid_model()
        model["faith_relations"][0] = {"faith_ref": {}, "relation_ref": [], "orientation": []}
        result = validate_core_model(model)
        codes = {item["code"] for item in result["findings"]}
        self.assertIn("FAITH_REF_REQUIRED", codes)
        self.assertIn("FAITH_RELATION_REF_UNRESOLVED", codes)
        self.assertIn("FAITH_ORIENTATION_INVALID", codes)



if __name__ == "__main__":
    unittest.main()
