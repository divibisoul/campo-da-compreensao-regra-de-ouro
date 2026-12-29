import json
import unittest
from pathlib import Path

from ccro_cycle.horizon import RECIPROCAL_OPERATIONS
from ccro_cycle.relational_core import (
    RECURSIVE_MODE_CONTRACT,
    evaluate_rule,
    validate_core_model,
    validate_domain_registry,
    validate_rule_contract,
)



JURIDICAL_LAW_DEFINITION = (
    "É uma norma obrigatória, escrita e formal, criada por uma autoridade competente. "
    "Serve para garantir o cumprimento dos princípios na prática, prevendo punições para quem a descumprir."
)


def valid_domain_registry():
    return {
        "schema_version": "1.0.0",
        "foundations": [
            {"id": "F-PROVENANCE-001", "name": "Proveniência", "definition": "Claims preserve source and evidence.", "scope": "SOFTWARE_GOVERNANCE", "epistemic_status": "MODEL_INTERPRETATION"}
        ],
        "principles": [
            {"id": "P-ACCUMULATIVE-001", "name": "Acumulação", "definition": "New layers preserve prior identity and provenance.", "scope": "SOFTWARE_GOVERNANCE", "epistemic_status": "MODEL_INTERPRETATION"}
        ],
        "laws": [
            {"id": "LAW-SYSTEMIC-001", "name": "Dependência sistêmica", "law_kind": "SYSTEMIC", "definition": "System constraints must be demonstrated in contracts.", "scope": "SOFTWARE_SYSTEM", "epistemic_status": "MODEL_INTERPRETATION"},
            {"id": "LAW-JURIDICAL-001", "name": "Lei jurídico-formal", "law_kind": "JURIDICAL_NORMATIVE", "definition": JURIDICAL_LAW_DEFINITION, "scope": "JURIDICAL_DOMAIN", "epistemic_status": "USER_SUPPLIED_DEFINITION"}
        ],
        "situated_rules": [
            {"id": "RULE-NONDESTRUCTIVE-001", "name": "Mudança não destrutiva", "definition": "Preserve history and provenance.", "foundation_ref": "F-PROVENANCE-001", "principle_ref": "P-ACCUMULATIVE-001", "law_refs": ["LAW-SYSTEMIC-001"], "relation_depth": "LOCAL", "mechanism_refs": ["MECH-CHANGE-001"], "epistemic_status": "MODEL_INTERPRETATION", "scope": "SOFTWARE_GOVERNANCE"}
        ],
        "mechanisms": [
            {"id": "MECH-CHANGE-001", "name": "Mudança aditiva", "definition": "Apply additive changes with provenance.", "scope": "SOFTWARE_GOVERNANCE", "epistemic_status": "MODEL_INTERPRETATION", "inputs": ["branch", "contract"], "preconditions": ["brownfield audit"], "operation": "Apply additive change.", "outputs": ["commit"], "failure_modes": ["regression"], "timeout_policy": "Stop and report.", "rollback_policy": "Compensate reversible changes only.", "owner": "ENGINEERING", "authorization": "Explicit owner approval.", "tests": ["test_change"]}
        ],
        "layer_relations": [
            {"id": "LREL-FP", "from_ref": "F-PROVENANCE-001", "to_ref": "P-ACCUMULATIVE-001", "relation_kind": "MUTUAL_CONDITIONING", "simultaneous": True},
            {"id": "LREL-PL", "from_ref": "P-ACCUMULATIVE-001", "to_ref": "LAW-SYSTEMIC-001", "relation_kind": "ORIENTATION_AND_CONSTRAINT", "simultaneous": True},
            {"id": "LREL-LR", "from_ref": "LAW-SYSTEMIC-001", "to_ref": "RULE-NONDESTRUCTIVE-001", "relation_kind": "SITUATED_MANIFESTATION", "simultaneous": True},
            {"id": "LREL-RF", "from_ref": "RULE-NONDESTRUCTIVE-001", "to_ref": "FRUIT-RELATIONAL-001", "relation_kind": "MANIFESTATION_RESULT", "simultaneous": True}
        ],
        "fruit_feedback": {"fruit_ref": "FRUIT-RELATIONAL-001", "feeds_back_to": ["F-PROVENANCE-001", "P-ACCUMULATIVE-001", "LAW-SYSTEMIC-001", "RULE-NONDESTRUCTIVE-001"], "status": "NOT_OBSERVED", "classification": "INDETERMINATE"},
        "fruit_policy": {"fruit_is_rule": False, "distinct_reference_required": True}
    }


def valid_model():
    return {
        "schema_version": "1.3.0",
        "domain_registry": valid_domain_registry(),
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
        "scope": "change_request",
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
        "foundation_ref": "F-PROVENANCE-001",
        "principle_ref": "P-ACCUMULATIVE-001",
        "law_ref": "LAW-SYSTEMIC-001",
        "situated_rule": "Require source_id for change requests.",
        "situated_rule_ref": "RULE-NONDESTRUCTIVE-001",
        "relation_refs": ["R-BS"],
        "relation_depth": "LOCAL",
        "mechanism_refs": ["MECH-CHANGE-001"],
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



    def test_domain_registry_validates_four_layers_and_mechanisms(self):
        result = validate_domain_registry(valid_domain_registry(), valid_model())
        self.assertTrue(result["valid"], result["findings"])
        self.assertEqual(result["counts"]["foundations"], 1)
        self.assertEqual(result["counts"]["principles"], 1)
        self.assertEqual(result["counts"]["laws"], 2)
        self.assertEqual(result["counts"]["situated_rules"], 1)
        self.assertEqual(result["counts"]["mechanisms"], 1)

    def test_core_model_requires_domain_registry(self):
        model = valid_model()
        del model["domain_registry"]
        result = validate_core_model(model)
        self.assertFalse(result["valid"])
        self.assertIn("DOMAIN_REGISTRY_NOT_OBJECT", {x["code"] for x in result["findings"]})

    def test_juridical_law_definition_must_remain_exact(self):
        registry = valid_domain_registry()
        registry["laws"][1]["definition"] = "A law is any natural regularity."
        result = validate_domain_registry(registry, valid_model())
        self.assertIn("JURIDICAL_LAW_DEFINITION_DRIFT", {x["code"] for x in result["findings"]})

    def test_law_categories_remain_distinct(self):
        registry = valid_domain_registry()
        registry["laws"][0]["law_kind"] = "NATURAL_PHYSICAL"
        result = validate_domain_registry(registry, valid_model())
        self.assertNotIn("DOMAIN_LAW_KIND_INVALID", {x["code"] for x in result["findings"]})
        self.assertEqual(registry["laws"][0]["id"], "LAW-SYSTEMIC-001")

    def test_layer_relation_must_be_simultaneous(self):
        registry = valid_domain_registry()
        registry["layer_relations"][0]["simultaneous"] = False
        result = validate_domain_registry(registry, valid_model())
        self.assertIn("DOMAIN_LAYER_RELATION_NOT_SIMULTANEOUS", {x["code"] for x in result["findings"]})

    def test_situated_rule_must_resolve_foundation_principle_law_and_mechanism(self):
        registry = valid_domain_registry()
        registry["situated_rules"][0]["foundation_ref"] = "MISSING"
        result = validate_domain_registry(registry, valid_model())
        self.assertIn("SITUATED_RULE_FOUNDATION_UNRESOLVED", {x["code"] for x in result["findings"]})

    def test_fruit_feedback_cannot_become_a_domain_layer(self):
        registry = valid_domain_registry()
        registry["fruit_feedback"]["fruit_ref"] = "RULE-NONDESTRUCTIVE-001"
        result = validate_domain_registry(registry, valid_model())
        self.assertIn("DOMAIN_FRUIT_IDENTITY_INVALID", {x["code"] for x in result["findings"]})

    def test_rule_contract_resolves_against_domain_registry(self):
        result = validate_rule_contract(valid_rule(), valid_model())
        self.assertTrue(result["valid"], result["findings"])

    def test_rule_contract_rejects_unresolved_domain_reference(self):
        rule = valid_rule()
        rule["foundation_ref"] = "F-MISSING"
        result = validate_rule_contract(rule, valid_model())
        self.assertIn("RULE_FOUNDATION_REF_UNRESOLVED", {x["code"] for x in result["findings"]})

    def test_rule_contract_requires_relation_depth(self):
        rule = valid_rule()
        del rule["relation_depth"]
        result = validate_rule_contract(rule)
        self.assertIn("RULE_FIELD_REQUIRED", {x["code"] for x in result["findings"]})
        self.assertIn("RULE_RELATION_DEPTH_INVALID", {x["code"] for x in result["findings"]})



    def test_foundation_or_principle_nucleus_reference_must_resolve(self):
        registry = valid_domain_registry()
        registry["foundations"][0]["nucleus_ref"] = "UNKNOWN_NUCLEUS"
        result = validate_domain_registry(registry, valid_model())
        self.assertIn("DOMAIN_NUCLEUS_REF_INVALID", {x["code"] for x in result["findings"]})

    def test_layer_relation_id_cannot_collide_with_domain_record(self):
        registry = valid_domain_registry()
        registry["layer_relations"][0]["id"] = "F-PROVENANCE-001"
        result = validate_domain_registry(registry, valid_model())
        self.assertIn("DOMAIN_LAYER_RELATION_ID_INVALID", {x["code"] for x in result["findings"]})



    def test_malformed_registry_reference_types_return_findings_not_exceptions(self):
        registry = valid_domain_registry()
        registry["situated_rules"][0]["law_refs"] = [{}]
        registry["fruit_feedback"]["status"] = {}
        result = validate_domain_registry(registry, valid_model())
        codes = {x["code"] for x in result["findings"]}
        self.assertIn("SITUATED_RULE_LAW_REFS_INVALID", codes)
        self.assertIn("DOMAIN_FRUIT_STATUS_INVALID", codes)

    def test_malformed_rule_reference_types_return_findings_not_exceptions(self):
        rule = valid_rule()
        rule["relation_depth"] = {}
        rule["mechanism_refs"] = [{}]
        result = validate_rule_contract(rule, valid_model())
        codes = {x["code"] for x in result["findings"]}
        self.assertIn("RULE_RELATION_DEPTH_INVALID", codes)
        self.assertIn("RULE_MECHANISM_REF_UNRESOLVED", codes)



class DualTriadCycleTests(unittest.TestCase):
    def valid_cycle(self, cid="C1", parent=None, children=None):
        return {
            "id": cid, "parent_cycle_ref": parent, "depth": 0 if parent is None else 1,
            "scale": "nucleus", "domain": "software_capability", "simultaneous": True,
            "poles": [
                {"id": "A", "identity_ref": "CAP-A", "role": "producer_or_source"},
                {"id": "B", "identity_ref": "CAP-B", "role": "consumer_or_counterpart"},
            ],
            "relation": {"id": "REL-C1", "kind": "reciprocal_feedback", "directions": ["A_TO_B","B_TO_A"], "feedback_enabled": True, "fruit_ref": "FRUIT-C1"},
            "triune_modes": [{"mode": m, "simultaneous": True, "mechanism_ref": "PENDING-" + m} for m in ("CREATE","PRESERVE","TRANSFORM")],
            "axes": {"temporal":["PAST","PRESENT","FUTURE"],"spatial":["HEIGHT","LENGTH","DEPTH"],"process":["BEGINNING","MIDDLE","END"]},
            "active_coordinates": [{"temporal":"PRESENT","spatial":"HEIGHT","process":"MIDDLE"}],
            "nested_cycle_refs": children or [], "epistemic_status": "PROJETADO",
        }

    def valid_perspective_exchange(self):
        return {
            "proposal_status": "PROPOSED_NOT_CANONIZED",
            "scope_relation": "NESTED",
            "perspectives": [
                {
                    "id": "A",
                    "origin_ref": "CURRENT_USER_MESSAGE",
                    "context": "The user's more limited example within the current CC-RO discussion.",
                    "scope": "A narrower interpretation of the relational model.",
                    "relative_scope": "NARROWER",
                    "epistemic_status": "USER_SUPPLIED_DEFINITION",
                    "foundation_refs": ["USER-FOUNDATION-01"],
                    "claim_refs": ["USER-CLAIM-01"],
                    "evidence_refs": ["CURRENT_USER_MESSAGE"],
                    "limitations": ["This is a supplied conceptual perspective, not an empirical proof."],
                    "unknowns": ["Historical crosswalk to all prior formulations remains open."],
                },
                {
                    "id": "B",
                    "origin_ref": "CURRENT_ASSISTANT_MESSAGE",
                    "context": "The assistant's broader functional interpretation in the current CC-RO discussion.",
                    "scope": "A broader functional interpretation of the relational model.",
                    "relative_scope": "BROADER",
                    "epistemic_status": "MODEL_INTERPRETATION",
                    "foundation_refs": ["MODEL-FOUNDATION-01"],
                    "claim_refs": ["MODEL-CLAIM-01"],
                    "evidence_refs": ["CURRENT_ASSISTANT_MESSAGE"],
                    "limitations": ["This interpretation must not be treated as the limit of Existence."],
                    "unknowns": ["Further historical and source reconciliation remains open."],
                },
            ],
            "preserve_both_identities": True,
            "discard_before_investigation": False,
            "automatic_equivalence": False,
            "automatic_merge": False,
            "feedback_updates_both": True,
            "comparison": {
                "A_TO_B": {
                    "status": "ASSESSED",
                    "result": "The narrower perspective reveals a reciprocal rule that the broader interpretation had not operationalized.",
                    "new_observations": ["A narrower perspective can expose a missing variable or foundation."],
                    "candidate_foundation_refs": [],
                    "candidate_principle_refs": [],
                    "candidate_law_refs": [],
                    "candidate_rule_refs": ["DIRECTIVE-PERSPECTIVE-RECIPROCITY-01"],
                    "candidate_affected_rung_refs": ["JACOB-0001"],
                },
                "B_TO_A": {
                    "status": "ASSESSED",
                    "result": "The broader perspective adds context and limits without invalidating the narrower perspective.",
                    "new_observations": ["A broader perspective can identify context and dependencies."],
                    "candidate_foundation_refs": [],
                    "candidate_principle_refs": [],
                    "candidate_law_refs": [],
                    "candidate_rule_refs": [],
                    "candidate_affected_rung_refs": ["JACOB-0001"],
                },
            },
            "fruit_ref": "FRUIT-C1",
            "fruit_status": "HYPOTHESIS",
            "fruit_evidence_refs": [],
            "provenance_refs": ["CURRENT_USER_MESSAGE", "CURRENT_ASSISTANT_MESSAGE"],
        }

    def fabric(self, cycles=None):
        return {
            "center": {"simultaneous":True,"nucleus_refs":["BRAHMA_SARASWATI","VISHNU_LAKSHMI","SHIVA_SHAKTI"],"identity_refs":["BRAHMA","SARASWATI","VISHNU","LAKSHMI","SHIVA","SHAKTI"]},
            "nucleus_profiles":[{"owner":o,"repository":o.lower(),"pair_inventory_state":"SOURCE_REVIEW_PENDING","dual_pairs":[],"center_relation":"RADIAL_FEDERATED_SPOKE","ownership_transfer":False} for o in ("N01","N02","N03","N04","N05","N06","N07","SARA","CCRO")],
            "cycles":cycles or [],
        }

    def test_cycle_preserves_duality_relation_and_simultaneous_triad(self):
        from ccro_cycle.relational_core import validate_dual_triad_cycle
        result=validate_dual_triad_cycle(self.valid_cycle())
        self.assertTrue(result["valid"],result["findings"])
        self.assertEqual(result["cell_count"],27)

    def test_dual_poles_must_be_distinct(self):
        from ccro_cycle.relational_core import validate_dual_triad_cycle
        cycle=self.valid_cycle(); cycle["poles"][1]["id"]="A"
        self.assertIn("DUAL_POLES_NOT_DISTINCT",{x["code"] for x in validate_dual_triad_cycle(cycle)["findings"]})

    def test_both_relation_directions_are_required(self):
        from ccro_cycle.relational_core import validate_dual_triad_cycle
        cycle=self.valid_cycle(); cycle["relation"]["directions"]=["A_TO_B"]
        self.assertIn("RECIPROCAL_DIRECTIONS_REQUIRED",{x["code"] for x in validate_dual_triad_cycle(cycle)["findings"]})

    def test_triune_modes_are_simultaneous_not_sequential(self):
        from ccro_cycle.relational_core import validate_dual_triad_cycle
        cycle=self.valid_cycle(); cycle["triune_modes"][2]["simultaneous"]=False
        self.assertIn("TRIUNE_MODE_NOT_SIMULTANEOUS",{x["code"] for x in validate_dual_triad_cycle(cycle)["findings"]})

    def test_all_three_axes_are_required(self):
        from ccro_cycle.relational_core import validate_dual_triad_cycle
        cycle=self.valid_cycle(); del cycle["axes"]["spatial"]
        self.assertIn("AXIS_FRAME_INVALID",{x["code"] for x in validate_dual_triad_cycle(cycle)["findings"]})

    def test_all_27_coordinate_cells_are_enumerable(self):
        from ccro_cycle.relational_core import enumerate_3x3x3_cells
        cells=enumerate_3x3x3_cells()
        self.assertEqual(len(cells),27)
        self.assertEqual(len({(x["temporal"],x["spatial"],x["process"]) for x in cells}),27)

    def test_nested_cycles_are_allowed_but_containment_cycles_are_rejected(self):
        from ccro_cycle.relational_core import validate_dual_triad_fabric
        parent=self.valid_cycle("PARENT",children=["CHILD"])
        child=self.valid_cycle("CHILD",parent="PARENT")
        fabric=self.fabric([parent,child])
        self.assertTrue(validate_dual_triad_fabric(fabric)["valid"])
        parent["parent_cycle_ref"]="CHILD"; child["nested_cycle_refs"]=["PARENT"]
        self.assertIn("CONTAINMENT_CYCLE_FORBIDDEN",{x["code"] for x in validate_dual_triad_fabric(fabric)["findings"]})

    def test_nine_owner_profiles_do_not_invent_missing_polarity_pairs(self):
        from ccro_cycle.relational_core import validate_dual_triad_fabric
        result=validate_dual_triad_fabric(self.fabric())
        self.assertTrue(result["valid"],result["findings"])
        self.assertEqual(result["owner_count"],9)


    def test_malformed_cycle_values_return_findings_not_exceptions(self):
        from ccro_cycle.relational_core import validate_dual_triad_cycle
        cycle=self.valid_cycle()
        cycle["relation"]["directions"]=[{}]
        cycle["axes"]["temporal"]=[{}]
        cycle["active_coordinates"]=[{"temporal":{},"spatial":"HEIGHT","process":"MIDDLE"}]
        result=validate_dual_triad_cycle(cycle)
        codes={x["code"] for x in result["findings"]}
        self.assertIn("RELATION_DIRECTIONS_INVALID",codes)
        self.assertIn("AXIS_FRAME_INVALID",codes)
        self.assertIn("ACTIVE_COORDINATE_OUT_OF_FRAME",codes)

    def test_malformed_fabric_references_return_findings_not_exceptions(self):
        from ccro_cycle.relational_core import validate_dual_triad_fabric
        fabric=self.fabric()
        fabric["center"]["nucleus_refs"]=[{}]
        fabric["cycles"]=[self.valid_cycle()]
        fabric["cycles"][0]["parent_cycle_ref"]={}
        fabric["cycles"][0]["nested_cycle_refs"]=[{}]
        result=validate_dual_triad_fabric(fabric)
        codes={x["code"] for x in result["findings"]}
        self.assertIn("TRIMURTI_NUCLEI_INCOMPLETE",codes)
        self.assertIn("PARENT_CYCLE_UNRESOLVED",codes)
        self.assertIn("NESTED_CYCLE_UNRESOLVED",codes)


    def test_canonical_dual_triad_registry_validates_as_nine_owner_federation(self):
        from ccro_cycle.relational_core import validate_dual_triad_fabric
        root=Path(__file__).resolve().parents[1]
        registry=json.loads((root/"data"/"soul-dual-triad-fabric.v1.json").read_text(encoding="utf-8"))
        result=validate_dual_triad_fabric(registry)
        self.assertTrue(result["valid"],result["findings"])
        self.assertEqual(result["owner_count"],9)
        self.assertEqual(result["cycle_count"],0)

    def test_invalid_recursion_bound_fails_closed(self):
        from ccro_cycle.relational_core import validate_dual_triad_fabric
        result=validate_dual_triad_fabric(self.fabric(),max_depth=0)
        self.assertIn("MAX_DEPTH_INVALID",{x["code"] for x in result["findings"]})


    def test_asymmetric_observational_relation_is_valid_with_delayed_feedback(self):
        from ccro_cycle.relational_core import validate_dual_triad_cycle
        cycle=self.valid_cycle()
        cycle["relation"]["directions"]=["A_TO_B"]
        cycle["relation"]["interaction_pattern"]="OBSERVATIONAL_WITH_FEEDBACK"
        cycle["relation"]["feedback_state"]="OBSERVATIONAL_FEEDBACK"
        result=validate_dual_triad_cycle(cycle)
        self.assertTrue(result["valid"],result["findings"])

    def test_reciprocal_pattern_still_requires_both_directions(self):
        from ccro_cycle.relational_core import validate_dual_triad_cycle
        cycle=self.valid_cycle()
        cycle["relation"]["directions"]=["A_TO_B"]
        cycle["relation"]["interaction_pattern"]="RECIPROCAL"
        self.assertIn("RECIPROCAL_DIRECTIONS_REQUIRED",{x["code"] for x in validate_dual_triad_cycle(cycle)["findings"]})


    def test_perspective_pair_preserves_both_directions_without_merge(self):
        from ccro_cycle.relational_core import validate_dual_triad_cycle
        cycle = self.valid_cycle()
        cycle["domain"] = "perspective_comparison"
        cycle["perspective_exchange"] = self.valid_perspective_exchange()
        result = validate_dual_triad_cycle(cycle)
        self.assertTrue(result["valid"], result["findings"])
        self.assertTrue(result["perspective_exchange_valid"])

    def test_perspective_pair_requires_both_directions(self):
        from ccro_cycle.relational_core import validate_dual_triad_cycle
        cycle = self.valid_cycle()
        cycle["domain"] = "perspective_comparison"
        exchange = self.valid_perspective_exchange()
        del exchange["comparison"]["B_TO_A"]
        cycle["perspective_exchange"] = exchange
        self.assertIn(
            "PERSPECTIVE_DIRECTION_ASSESSMENT_REQUIRED",
            {item["code"] for item in validate_dual_triad_cycle(cycle)["findings"]},
        )

    def test_nested_perspectives_require_narrower_and_broader_identity(self):
        from ccro_cycle.relational_core import validate_dual_triad_cycle
        cycle = self.valid_cycle()
        cycle["domain"] = "perspective_comparison"
        exchange = self.valid_perspective_exchange()
        exchange["perspectives"][1]["relative_scope"] = "NARROWER"
        cycle["perspective_exchange"] = exchange
        self.assertIn(
            "NESTED_PERSPECTIVE_ORDER_UNRESOLVED",
            {item["code"] for item in validate_dual_triad_cycle(cycle)["findings"]},
        )

    def test_perspective_pair_rejects_premature_discard_and_equivalence(self):
        from ccro_cycle.relational_core import validate_dual_triad_cycle
        cycle = self.valid_cycle()
        cycle["domain"] = "perspective_comparison"
        exchange = self.valid_perspective_exchange()
        exchange["discard_before_investigation"] = True
        exchange["automatic_equivalence"] = True
        cycle["perspective_exchange"] = exchange
        codes = {item["code"] for item in validate_dual_triad_cycle(cycle)["findings"]}
        self.assertIn("PERSPECTIVE_RECIPROCITY_POLICY_INVALID", codes)

    def test_not_applicable_perspective_direction_requires_reason(self):
        from ccro_cycle.relational_core import validate_dual_triad_cycle
        cycle = self.valid_cycle()
        cycle["domain"] = "perspective_comparison"
        exchange = self.valid_perspective_exchange()
        exchange["comparison"]["A_TO_B"]["status"] = "NOT_APPLICABLE_WITH_REASON"
        cycle["perspective_exchange"] = exchange
        self.assertIn(
            "PERSPECTIVE_NOT_APPLICABLE_REASON_REQUIRED",
            {item["code"] for item in validate_dual_triad_cycle(cycle)["findings"]},
        )

    def test_validated_perspective_fruit_requires_evidence(self):
        from ccro_cycle.relational_core import validate_dual_triad_cycle
        cycle = self.valid_cycle()
        cycle["domain"] = "perspective_comparison"
        exchange = self.valid_perspective_exchange()
        exchange["fruit_status"] = "VALIDATED"
        cycle["perspective_exchange"] = exchange
        self.assertIn(
            "PERSPECTIVE_VALIDATED_FRUIT_WITHOUT_EVIDENCE",
            {item["code"] for item in validate_dual_triad_cycle(cycle)["findings"]},
        )

    def test_malformed_perspective_entries_fail_closed_without_exception(self):
        from ccro_cycle.relational_core import validate_dual_triad_cycle
        cycle = self.valid_cycle()
        cycle["domain"] = "perspective_comparison"
        exchange = self.valid_perspective_exchange()
        exchange["perspectives"][0] = "malformed"
        cycle["perspective_exchange"] = exchange
        self.assertIn(
            "PERSPECTIVE_RECORD_INVALID",
            {item["code"] for item in validate_dual_triad_cycle(cycle)["findings"]},
        )

    def test_perspective_exchange_requires_matching_cycle_domain(self):
        from ccro_cycle.relational_core import validate_dual_triad_cycle
        cycle = self.valid_cycle()
        cycle["perspective_exchange"] = self.valid_perspective_exchange()
        self.assertIn(
            "PERSPECTIVE_DOMAIN_MISMATCH",
            {item["code"] for item in validate_dual_triad_cycle(cycle)["findings"]},
        )

    def test_perspective_identities_and_third_element_match_the_dual_cycle(self):
        from ccro_cycle.relational_core import validate_dual_triad_cycle
        cycle = self.valid_cycle()
        cycle["domain"] = "perspective_comparison"
        exchange = self.valid_perspective_exchange()
        cycle["poles"][0]["id"] = "OTHER"
        cycle["relation"]["fruit_ref"] = "OTHER-FRUIT"
        cycle["perspective_exchange"] = exchange
        codes = {item["code"] for item in validate_dual_triad_cycle(cycle)["findings"]}
        self.assertIn("PERSPECTIVE_POLE_IDENTITY_MISMATCH", codes)
        self.assertIn("PERSPECTIVE_THIRD_ELEMENT_REF_MISMATCH", codes)

    def test_perspective_provenance_must_cover_both_origins(self):
        from ccro_cycle.relational_core import validate_dual_triad_cycle
        cycle = self.valid_cycle()
        cycle["domain"] = "perspective_comparison"
        exchange = self.valid_perspective_exchange()
        exchange["provenance_refs"] = ["CURRENT_USER_MESSAGE"]
        cycle["perspective_exchange"] = exchange
        self.assertIn(
            "PERSPECTIVE_ORIGIN_PROVENANCE_INCOMPLETE",
            {item["code"] for item in validate_dual_triad_cycle(cycle)["findings"]},
        )

    def test_perspective_relation_requires_both_influence_directions(self):
        from ccro_cycle.relational_core import validate_dual_triad_cycle
        cycle = self.valid_cycle()
        cycle["domain"] = "perspective_comparison"
        cycle["relation"]["directions"] = ["A_TO_B"]
        cycle["relation"]["interaction_pattern"] = "A_TO_B"
        cycle["perspective_exchange"] = self.valid_perspective_exchange()
        self.assertIn(
            "PERSPECTIVE_RELATION_NOT_RECIPROCAL",
            {item["code"] for item in validate_dual_triad_cycle(cycle)["findings"]},
        )

    def test_malformed_perspective_enum_values_fail_closed_without_exception(self):
        from ccro_cycle.relational_core import validate_dual_triad_cycle
        cycle = self.valid_cycle()
        cycle["domain"] = "perspective_comparison"
        exchange = self.valid_perspective_exchange()
        exchange["scope_relation"] = []
        exchange["perspectives"][0]["relative_scope"] = []
        exchange["perspectives"][1]["epistemic_status"] = {}
        exchange["comparison"]["A_TO_B"]["status"] = []
        exchange["fruit_status"] = []
        cycle["perspective_exchange"] = exchange
        result = validate_dual_triad_cycle(cycle)
        codes = {item["code"] for item in result["findings"]}
        self.assertIn("PERSPECTIVE_SCOPE_RELATION_INVALID", codes)
        self.assertIn("PERSPECTIVE_RELATIVE_SCOPE_INVALID", codes)
        self.assertIn("PERSPECTIVE_EPISTEMIC_STATUS_INVALID", codes)
        self.assertIn("PERSPECTIVE_DIRECTION_STATUS_INVALID", codes)
        self.assertIn("PERSPECTIVE_FRUIT_STATUS_INVALID", codes)


if __name__ == "__main__":
    unittest.main()
