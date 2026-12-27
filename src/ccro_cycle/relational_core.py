"""Deterministic relational-core contracts for the CC–RO domain.

This module validates the six-identity / three-dual-nucleus model and
evaluates explicitly structured rule predicates. It does not execute external
side effects, infer metaphysical truth, or replace the existing cycle engine.
"""
from __future__ import annotations

import re
from typing import Any

SCHEMA_VERSION = "1.3.0"

EXPECTED_NUCLEI = {
    "BRAHMA_SARASWATI": {"BRAHMA", "SARASWATI"},
    "VISHNU_LAKSHMI": {"VISHNU", "LAKSHMI"},
    "SHIVA_SHAKTI": {"SHIVA", "SHAKTI"},
}

# Shared domain contract: horizon.py consumes this same ordered set.
# Ordering is for deterministic serialization only, never a chronology.
RECURSIVE_MODE_CONTRACT = {
    "CCxRO": ("CC", "RO", "CENTER_FIELD"),
    "ROxCC": ("RO", "CC", "CENTER_FIELD"),
    "CCxCC": ("CC", "CC", "SELF_REFLEXIVE"),
    "ROxRO": ("RO", "RO", "SELF_REFLEXIVE"),
}

ALLOWED_RELATION_SCOPES = {
    "PAIR_INTERNAL",
    "CROSS_NUCLEUS",
    "CENTER_FIELD",
    "SELF_REFLEXIVE",
    "FAITH_RELATION",
}


ALLOWED_OPERATORS = {
    "exists",
    "equals",
    "not_equals",
    "in",
    "gte",
    "lte",
}

ALLOWED_EFFECTS = {"ALLOW", "DENY", "REQUIRE_REVIEW"}
ALLOWED_FRUIT_STATUSES = {"HYPOTHESIS", "OBSERVED", "VALIDATED", "UNSUPPORTED", "NOT_OBSERVED"}
ALLOWED_FRUIT_CLASSIFICATIONS = {"BENEFICIAL", "ADVERSE", "MIXED", "NEUTRAL", "INDETERMINATE"}
ALLOWED_FAITH_ORIENTATIONS = {"TRUST_IN_UNSEEN", "FAITH_AS_REGRA_DE_OURO", "FAITH_AS_RELATIONAL_CAPACITY", "OTHER"}
ALLOWED_FAITH_STATUSES = {"DECLARED", "PROPOSED", "ACTIVE", "NOT_ASSESSED", "INCONCLUSIVE", "BLOCKED"}
ALLOWED_FAITH_EPISTEMIC_STATUSES = {"USER_MODEL_PREMISE", "MODEL_INTERPRETATION", "HYPOTHESIS", "OBSERVED", "INDETERMINATE"}


ALLOWED_DOMAIN_EPISTEMIC_STATES = {
    "USER_MODEL_PREMISE", "MODEL_PREMISE", "MODEL_INTERPRETATION",
    "TRADITION_SOURCE_SUPPORTED", "SCIENTIFIC_GENERALIZATION", "FORMAL_SYSTEM",
    "USER_SUPPLIED_DEFINITION", "EMPIRICAL", "HYPOTHESIS", "UNMEASURABLE",
    "OPEN_CONFLICT", "INDETERMINATE",
}
ALLOWED_LAW_KINDS = {
    "RELATIONAL_REGULARITY", "NATURAL_PHYSICAL", "LOGICAL_MATHEMATICAL",
    "SYSTEMIC", "JURIDICAL_NORMATIVE",
}
ALLOWED_RELATION_DEPTHS = {
    "UNASSESSED", "LOCAL", "MULTI_PARTY", "CROSS_NUCLEUS", "RECURSIVE", "FEDERATED",
}
JURIDICAL_LAW_DEFINITION = (
    "É uma norma obrigatória, escrita e formal, criada por uma autoridade competente. "
    "Serve para garantir o cumprimento dos princípios na prática, prevendo punições para quem a descumprir."
)



def _finding(code: str, path: str, detail: str) -> dict[str, str]:
    return {"code": code, "path": path, "detail": detail}




def validate_domain_registry(registry: dict[str, Any], model: dict[str, Any] | None = None) -> dict[str, Any]:
    """Validate the Fundamento–Princípio–Lei–Regra registry and its mechanisms."""
    findings: list[dict[str, str]] = []
    if not isinstance(registry, dict):
        return {"valid": False, "counts": {}, "findings": [_finding("DOMAIN_REGISTRY_NOT_OBJECT", "domain_registry", "Expected a domain registry object.")]}

    if registry.get("schema_version") != "1.0.0":
        findings.append(_finding("DOMAIN_REGISTRY_SCHEMA_UNSUPPORTED", "domain_registry.schema_version", "Expected domain registry schema 1.0.0."))

    collections = ("foundations", "principles", "laws", "situated_rules", "mechanisms")
    ids: dict[str, str] = {}
    records: dict[str, dict[str, Any]] = {}
    for collection in collections:
        values = registry.get(collection)
        if not isinstance(values, list) or not values:
            findings.append(_finding("DOMAIN_REGISTRY_COLLECTION_REQUIRED", f"domain_registry.{collection}", f"{collection} must be a non-empty list."))
            continue
        for index, item in enumerate(values):
            path = f"domain_registry.{collection}[{index}]"
            if not isinstance(item, dict):
                findings.append(_finding("DOMAIN_REGISTRY_RECORD_NOT_OBJECT", path, "Registry record must be an object."))
                continue
            record_id = item.get("id")
            definition = item.get("definition")
            if not isinstance(record_id, str) or not record_id.strip():
                findings.append(_finding("DOMAIN_REGISTRY_ID_REQUIRED", f"{path}.id", "Stable record ID is required."))
                continue
            if record_id in ids:
                findings.append(_finding("DOMAIN_REGISTRY_ID_DUPLICATED", f"{path}.id", f"ID already belongs to {ids[record_id]}."))
            else:
                ids[record_id] = collection
                records[record_id] = item
            if not isinstance(definition, str) or not definition.strip():
                findings.append(_finding("DOMAIN_REGISTRY_DEFINITION_REQUIRED", f"{path}.definition", "A non-empty definition is required."))
            epistemic = item.get("epistemic_status")
            if not isinstance(epistemic, str) or epistemic not in ALLOWED_DOMAIN_EPISTEMIC_STATES:
                findings.append(_finding("DOMAIN_REGISTRY_EPISTEMIC_STATUS_INVALID", f"{path}.epistemic_status", "Epistemic status must remain explicit."))
            for key in ("name", "scope"):
                if not isinstance(item.get(key), str) or not item[key].strip():
                    findings.append(_finding("DOMAIN_REGISTRY_FIELD_REQUIRED", f"{path}.{key}", f"{key} must be a non-empty string."))

    foundation_ids = {key for key, value in ids.items() if value == "foundations"}
    principle_ids = {key for key, value in ids.items() if value == "principles"}
    for collection in ("foundations", "principles"):
        values = registry.get(collection, [])
        if isinstance(values, list):
            for index, item in enumerate(values):
                if not isinstance(item, dict):
                    continue
                nucleus_ref = item.get("nucleus_ref")
                if nucleus_ref is not None and (not isinstance(nucleus_ref, str) or nucleus_ref not in EXPECTED_NUCLEI):
                    findings.append(_finding("DOMAIN_NUCLEUS_REF_INVALID", f"domain_registry.{collection}[{index}].nucleus_ref", "Nucleus reference must resolve to one of the three declared dual nuclei."))
    law_ids = {key for key, value in ids.items() if value == "laws"}
    rule_ids = {key for key, value in ids.items() if value == "situated_rules"}
    mechanism_ids = {key for key, value in ids.items() if value == "mechanisms"}

    for index, law in enumerate(registry.get("laws", []) if isinstance(registry.get("laws"), list) else []):
        if not isinstance(law, dict):
            continue
        path = f"domain_registry.laws[{index}]"
        law_kind = law.get("law_kind")
        if not isinstance(law_kind, str) or law_kind not in ALLOWED_LAW_KINDS:
            findings.append(_finding("DOMAIN_LAW_KIND_INVALID", f"{path}.law_kind", "Unsupported law category."))
        if law_kind == "JURIDICAL_NORMATIVE" and law.get("definition") != JURIDICAL_LAW_DEFINITION:
            findings.append(_finding("JURIDICAL_LAW_DEFINITION_DRIFT", f"{path}.definition", "The formal juridical definition must be preserved exactly and remain distinct from natural/systemic law."))
        nucleus_refs = law.get("nucleus_refs", [])
        if not isinstance(nucleus_refs, list) or any(not isinstance(value, str) or value not in EXPECTED_NUCLEI for value in nucleus_refs):
            findings.append(_finding("DOMAIN_LAW_NUCLEUS_REFS_INVALID", f"{path}.nucleus_refs", "Law nucleus references must resolve to declared dual nuclei."))

    for index, rule in enumerate(registry.get("situated_rules", []) if isinstance(registry.get("situated_rules"), list) else []):
        if not isinstance(rule, dict):
            continue
        path = f"domain_registry.situated_rules[{index}]"
        if not isinstance(rule.get("foundation_ref"), str) or rule.get("foundation_ref") not in foundation_ids:
            findings.append(_finding("SITUATED_RULE_FOUNDATION_UNRESOLVED", f"{path}.foundation_ref", "Situated rule must resolve to a registered foundation."))
        if not isinstance(rule.get("principle_ref"), str) or rule.get("principle_ref") not in principle_ids:
            findings.append(_finding("SITUATED_RULE_PRINCIPLE_UNRESOLVED", f"{path}.principle_ref", "Situated rule must resolve to a registered principle."))
        law_refs = rule.get("law_refs")
        if not isinstance(law_refs, list) or not law_refs or any(not isinstance(value, str) or value not in law_ids for value in law_refs):
            findings.append(_finding("SITUATED_RULE_LAW_REFS_INVALID", f"{path}.law_refs", "Situated rule must resolve to one or more registered laws."))
        mechanism_refs = rule.get("mechanism_refs")
        if not isinstance(mechanism_refs, list) or not mechanism_refs or any(not isinstance(value, str) or value not in mechanism_ids for value in mechanism_refs):
            findings.append(_finding("SITUATED_RULE_MECHANISM_REFS_INVALID", f"{path}.mechanism_refs", "Situated rule must resolve to registered mechanisms."))
        if not isinstance(rule.get("relation_depth"), str) or rule.get("relation_depth") not in ALLOWED_RELATION_DEPTHS:
            findings.append(_finding("SITUATED_RULE_RELATION_DEPTH_INVALID", f"{path}.relation_depth", "Relation depth must be explicit."))
        faith_ref = rule.get("faith_relation_ref")
        if faith_ref is not None:
            faith_values = (model or {}).get("faith_relations", [])
            if not isinstance(faith_values, list):
                faith_values = []
            faith_ids = {
                item.get("faith_ref") for item in faith_values
                if isinstance(item, dict)
            }
            if not isinstance(faith_ref, str) or faith_ref not in faith_ids:
                findings.append(_finding("SITUATED_RULE_FAITH_REF_UNRESOLVED", f"{path}.faith_relation_ref", "Faith rule must resolve to a declared faith relation."))

    for index, mechanism in enumerate(registry.get("mechanisms", []) if isinstance(registry.get("mechanisms"), list) else []):
        if not isinstance(mechanism, dict):
            continue
        path = f"domain_registry.mechanisms[{index}]"
        for key in ("inputs", "preconditions", "outputs", "failure_modes", "tests"):
            value = mechanism.get(key)
            if not isinstance(value, list) or not value or not all(isinstance(item, str) and item.strip() for item in value):
                findings.append(_finding("DOMAIN_MECHANISM_LIST_REQUIRED", f"{path}.{key}", f"{key} must be a non-empty list of statements."))
        for key in ("operation", "owner", "authorization", "timeout_policy", "rollback_policy"):
            value = mechanism.get(key)
            if not isinstance(value, str) or not value.strip():
                findings.append(_finding("DOMAIN_MECHANISM_FIELD_REQUIRED", f"{path}.{key}", f"{key} must be explicit."))

    layer_relations = registry.get("layer_relations")
    if not isinstance(layer_relations, list) or not layer_relations:
        findings.append(_finding("DOMAIN_LAYER_RELATIONS_REQUIRED", "domain_registry.layer_relations", "Relations among the four layers must be explicit."))
        layer_relations = []
    layer_relation_ids: set[str] = set()
    fruit_feedback = registry.get("fruit_feedback")
    fruit_feedback_ref = fruit_feedback.get("fruit_ref") if isinstance(fruit_feedback, dict) else None
    for index, relation in enumerate(layer_relations):
        path = f"domain_registry.layer_relations[{index}]"
        if not isinstance(relation, dict):
            findings.append(_finding("DOMAIN_LAYER_RELATION_NOT_OBJECT", path, "Layer relation must be an object."))
            continue
        relation_id = relation.get("id")
        if not isinstance(relation_id, str) or not relation_id or relation_id in layer_relation_ids or relation_id in records:
            findings.append(_finding("DOMAIN_LAYER_RELATION_ID_INVALID", f"{path}.id", "Layer relation ID must be unique."))
        else:
            layer_relation_ids.add(relation_id)
        if not isinstance(relation.get("from_ref"), str) or relation.get("from_ref") not in records:
            findings.append(_finding("DOMAIN_LAYER_FROM_UNRESOLVED", f"{path}.from_ref", "Source layer reference is unresolved."))
        if not isinstance(relation.get("to_ref"), str) or (relation.get("to_ref") not in records and relation.get("to_ref") != fruit_feedback_ref):
            findings.append(_finding("DOMAIN_LAYER_TO_UNRESOLVED", f"{path}.to_ref", "Target must resolve to a layer record or the separate fruit feedback identity."))
        if not isinstance(relation.get("relation_kind"), str) or not relation["relation_kind"].strip():
            findings.append(_finding("DOMAIN_LAYER_RELATION_KIND_REQUIRED", f"{path}.relation_kind", "Relation kind must be explicit."))
        if relation.get("simultaneous") is not True:
            findings.append(_finding("DOMAIN_LAYER_RELATION_NOT_SIMULTANEOUS", f"{path}.simultaneous", "Layer relations are simultaneous/recursive, not a fixed chronology."))

    if not isinstance(fruit_feedback, dict):
        findings.append(_finding("DOMAIN_FRUIT_FEEDBACK_REQUIRED", "domain_registry.fruit_feedback", "Fruit feedback contract is required."))
    else:
        if not isinstance(fruit_feedback_ref, str) or not fruit_feedback_ref or fruit_feedback_ref in records or fruit_feedback_ref in layer_relation_ids:
            findings.append(_finding("DOMAIN_FRUIT_IDENTITY_INVALID", "domain_registry.fruit_feedback.fruit_ref", "Fruit must have a distinct identity, separate from all domain layers."))
        feeds_back = fruit_feedback.get("feeds_back_to")
        if (
            not isinstance(feeds_back, list)
            or not feeds_back
            or not all(isinstance(value, str) for value in feeds_back)
            or len(feeds_back) != len(set(feeds_back))
            or any(value not in records for value in feeds_back)
        ):
            findings.append(_finding("DOMAIN_FRUIT_FEEDBACK_TARGETS_INVALID", "domain_registry.fruit_feedback.feeds_back_to", "Fruit feedback must reference registered layers without becoming a layer."))
        if not isinstance(fruit_feedback.get("status"), str) or fruit_feedback.get("status") not in ALLOWED_FRUIT_STATUSES:
            findings.append(_finding("DOMAIN_FRUIT_STATUS_INVALID", "domain_registry.fruit_feedback.status", "Fruit status must be explicit."))
        if not isinstance(fruit_feedback.get("classification"), str) or fruit_feedback.get("classification") not in ALLOWED_FRUIT_CLASSIFICATIONS:
            findings.append(_finding("DOMAIN_FRUIT_CLASSIFICATION_INVALID", "domain_registry.fruit_feedback.classification", "Fruit classification must be explicit."))

    fruit_policy = registry.get("fruit_policy")
    if not isinstance(fruit_policy, dict) or fruit_policy.get("fruit_is_rule") is not False or fruit_policy.get("distinct_reference_required") is not True:
        findings.append(_finding("DOMAIN_FRUIT_POLICY_INVALID", "domain_registry.fruit_policy", "Fruit must remain distinct from rules and require its own reference."))

    return {
        "valid": not findings,
        "counts": {
            "foundations": len(foundation_ids),
            "principles": len(principle_ids),
            "laws": len(law_ids),
            "situated_rules": len(rule_ids),
            "mechanisms": len(mechanism_ids),
            "layer_relations": len(layer_relation_ids),
        },
        "findings": findings,
    }


def validate_ontological_matrix(matrix: Any, model: dict[str, Any] | None = None) -> dict[str, Any]:
    """Validate the additive 1≡2≡3≡6 matrix without asserting metaphysical truth."""
    findings: list[dict[str, str]] = []
    if not isinstance(matrix, dict):
        return {"valid": False, "aspect_count": 0, "findings": [
            _finding("ONTOLOGICAL_MATRIX_REQUIRED", "ontological_matrix",
                     "The internal six-aspect matrix must be explicit.")
        ]}
    if matrix.get("schema_version") != "2.0.0":
        findings.append(_finding("ONTOLOGICAL_MATRIX_SCHEMA_UNSUPPORTED",
                                 "ontological_matrix.schema_version", "Expected matrix schema 2.0.0."))
    if matrix.get("equation") != "1≡2≡3≡6" or matrix.get("equation_semantics") != "SYMBOLIC_SIMULTANEITY_NOT_ARITHMETIC_EQUALITY":
        findings.append(_finding("ONTOLOGICAL_EQUATION_SEMANTICS_INVALID",
                                 "ontological_matrix.equation", "The equation is symbolic simultaneity, not arithmetic equality."))
    if matrix.get("simultaneous") is not True:
        findings.append(_finding("ONTOLOGICAL_MATRIX_NOT_SIMULTANEOUS",
                                 "ontological_matrix.simultaneous", "The six aspects and three pairs are simultaneous in this model."))
    if matrix.get("epistemic_status") not in {"USER_MODEL_PREMISE", "MODEL_INTERPRETATION"}:
        findings.append(_finding("ONTOLOGICAL_MATRIX_EPISTEMIC_STATUS_INVALID",
                                 "ontological_matrix.epistemic_status", "Keep the metaphysical mapping explicitly scoped as an internal premise or interpretation."))

    expected_aspects = {
        "BRAHMA": "BRAHMA_SARASWATI",
        "SARASWATI": "BRAHMA_SARASWATI",
        "VISHNU": "VISHNU_LAKSHMI",
        "LAKSHMI": "VISHNU_LAKSHMI",
        "SHIVA": "SHIVA_SHAKTI",
        "SHAKTI": "SHIVA_SHAKTI",
    }
    aspects = matrix.get("aspects")
    if not isinstance(aspects, list):
        aspects = []
        findings.append(_finding("ONTOLOGICAL_ASPECTS_NOT_LIST", "ontological_matrix.aspects",
                                 "Exactly six individual aspect records are required."))
    seen: set[str] = set()
    relation_ids = {
        item.get("id") for item in (model or {}).get("relations", [])
        if isinstance(item, dict) and isinstance(item.get("id"), str)
    }
    for index, aspect in enumerate(aspects):
        path = f"ontological_matrix.aspects[{index}]"
        if not isinstance(aspect, dict):
            findings.append(_finding("ONTOLOGICAL_ASPECT_NOT_OBJECT", path, "Aspect must be an object."))
            continue
        identity = aspect.get("identity")
        if not isinstance(identity, str) or identity not in expected_aspects:
            findings.append(_finding("ONTOLOGICAL_ASPECT_IDENTITY_INVALID", f"{path}.identity", "Unknown individual identity."))
            continue
        if identity in seen:
            findings.append(_finding("ONTOLOGICAL_ASPECT_IDENTITY_DUPLICATED", f"{path}.identity", "Each of the six identities must occur exactly once."))
        seen.add(identity)
        if aspect.get("nucleus_ref") != expected_aspects[identity]:
            findings.append(_finding("ONTOLOGICAL_ASPECT_NUCLEUS_MISMATCH", f"{path}.nucleus_ref", "Aspect must remain attached to its original dual nucleus."))
        for field in ("role", "essence", "self_relation", "light", "shadow", "engineering_path", "audit_question", "relation_ref"):
            value = aspect.get(field)
            if not isinstance(value, str) or not value.strip():
                findings.append(_finding("ONTOLOGICAL_ASPECT_FIELD_REQUIRED", f"{path}.{field}", f"{field} must be explicit."))
        if aspect.get("relation_ref") not in relation_ids:
            findings.append(_finding("ONTOLOGICAL_ASPECT_RELATION_UNRESOLVED", f"{path}.relation_ref", "Aspect must resolve to its existing pair relation."))
        if aspect.get("epistemic_status") not in ALLOWED_DOMAIN_EPISTEMIC_STATES:
            findings.append(_finding("ONTOLOGICAL_ASPECT_EPISTEMIC_STATUS_INVALID", f"{path}.epistemic_status", "Aspect epistemic status must be explicit and allowlisted."))
    if seen != set(expected_aspects):
        findings.append(_finding("SIX_ONTOLOGICAL_ASPECTS_REQUIRED", "ontological_matrix.aspects",
                                 "All six identities must be represented exactly once."))

    field = matrix.get("field_topology")
    if not isinstance(field, dict):
        findings.append(_finding("ONTOLOGICAL_FIELD_TOPOLOGY_REQUIRED", "ontological_matrix.field_topology", "Field containment topology is required."))
    else:
        if field.get("origin") != "RELATIONAL_EXTENSION_OF_SIX_ASPECTS" or field.get("field_is_relational_extension") is not True:
            findings.append(_finding("ONTOLOGICAL_FIELD_ORIGIN_INVALID", "ontological_matrix.field_topology.origin", "Field must be modeled as a relational extension of the six aspects."))
        if field.get("field_is_external_container") is not False:
            findings.append(_finding("ONTOLOGICAL_FIELD_CONTAINER_INVERSION", "ontological_matrix.field_topology.field_is_external_container", "The field must not be modeled as an external container for the six aspects."))
        members = field.get("member_aspects")
        if not isinstance(members, list) or set(members) != set(expected_aspects) or len(members) != 6:
            findings.append(_finding("ONTOLOGICAL_FIELD_MEMBERS_INVALID", "ontological_matrix.field_topology.member_aspects", "Field membership must preserve all six distinct aspects."))
        refs = field.get("origin_relation_refs")
        if not isinstance(refs, list) or len(refs) < 6 or any(value not in relation_ids for value in refs):
            findings.append(_finding("ONTOLOGICAL_FIELD_RELATIONS_INVALID", "ontological_matrix.field_topology.origin_relation_refs", "Field origin must resolve to the three internal and three cross-nucleus relations."))
        if field.get("governance_center_is_fourth_divine_nucleus") is not False:
            findings.append(_finding("ONTOLOGICAL_GOVERNANCE_CENTER_INVERSION", "ontological_matrix.field_topology.governance_center_is_fourth_divine_nucleus", "CC–RO governance remains an operational center, not a fourth divine nucleus."))

    topology = matrix.get("law_rule_topology")
    if not isinstance(topology, dict):
        findings.append(_finding("ONTOLOGICAL_LAW_RULE_TOPOLOGY_REQUIRED", "ontological_matrix.law_rule_topology", "Law and situated-rule topology is required."))
    else:
        categories = topology.get("law_categories")
        if not isinstance(categories, list) or set(categories) != ALLOWED_LAW_KINDS or len(categories) != len(ALLOWED_LAW_KINDS):
            findings.append(_finding("ONTOLOGICAL_LAW_CATEGORIES_COLLAPSED", "ontological_matrix.law_rule_topology.law_categories", "All five law categories must remain distinct and present."))
        for field_name in ("law_role", "situated_rule_role"):
            if not isinstance(topology.get(field_name), str) or not topology[field_name].strip():
                findings.append(_finding("ONTOLOGICAL_LAW_RULE_FIELD_REQUIRED", f"ontological_matrix.law_rule_topology.{field_name}", f"{field_name} must be explicit."))
        if topology.get("rule_is_external_imposition") is not False:
            findings.append(_finding("ONTOLOGICAL_RULE_ORIGIN_INVALID", "ontological_matrix.law_rule_topology.rule_is_external_imposition", "Situated rule must be represented as contextual expression, not external imposition."))
        if topology.get("law_aspect_ref") != "SHIVA" or topology.get("situated_execution_aspect_ref") != "SHAKTI":
            findings.append(_finding("ONTOLOGICAL_LAW_RULE_ASPECT_MAPPING_INVALID", "ontological_matrix.law_rule_topology", "The model's law/limit and situated-execution mapping must remain explicit."))

    fruit = matrix.get("fruit_policy")
    if not isinstance(fruit, dict):
        findings.append(_finding("ONTOLOGICAL_FRUIT_POLICY_REQUIRED", "ontological_matrix.fruit_policy", "Fruit policy is required."))
    else:
        if fruit.get("fruit_is_distinct_from_rule_and_relation") is not True or fruit.get("no_parallel_fruit_ledger") is not True:
            findings.append(_finding("ONTOLOGICAL_FRUIT_SEPARATION_INVALID", "ontological_matrix.fruit_policy", "Fruit must remain separate and reuse existing result/feedback contracts."))
        if fruit.get("reuse_existing_contracts") != ["fusion", "horizon_update"]:
            findings.append(_finding("ONTOLOGICAL_FRUIT_CONTRACT_REUSE_INVALID", "ontological_matrix.fruit_policy.reuse_existing_contracts", "Reuse fusion and horizon_update; do not create a parallel fruit ledger."))
        if fruit.get("default_status") != "NOT_OBSERVED" or fruit.get("default_classification") != "INDETERMINATE":
            findings.append(_finding("ONTOLOGICAL_FRUIT_DEFAULT_STATE_INVALID", "ontological_matrix.fruit_policy", "Presence of a fruit reference does not assert an observed fruit."))
    return {"valid": not findings, "aspect_count": len(seen), "findings": findings}


def validate_core_model(model: dict[str, Any]) -> dict[str, Any]:
    """Validate divine dual nuclei and the operational CC–RO center contract."""
    findings: list[dict[str, str]] = []
    if not isinstance(model, dict):
        return {
            "valid": False,
            "schema_version": SCHEMA_VERSION,
            "findings": [_finding("MODEL_NOT_OBJECT", "$", "Model must be an object.")],
        }

    if model.get("schema_version") != SCHEMA_VERSION:
        findings.append(_finding("SCHEMA_VERSION_UNSUPPORTED", "schema_version",
                                 f"Expected {SCHEMA_VERSION}."))

    if model.get("epistemic_scope") != "INTERNAL_CCRO_MODEL":
        findings.append(_finding("EPISTEMIC_SCOPE_REQUIRED", "epistemic_scope",
                                 "Metaphysical correspondence must be identified as an internal model premise."))

    matrix_result = validate_ontological_matrix(model.get("ontological_matrix"), model)
    findings.extend(matrix_result["findings"])

    nuclei = model.get("nuclei")
    if not isinstance(nuclei, list):
        nuclei = []
        findings.append(_finding("NUCLEI_NOT_LIST", "nuclei", "Expected a list of three dual nuclei."))

    seen_nuclei: set[str] = set()
    identity_to_nucleus: dict[str, str] = {}
    for index, nucleus in enumerate(nuclei):
        path = f"nuclei[{index}]"
        if not isinstance(nucleus, dict):
            findings.append(_finding("NUCLEUS_NOT_OBJECT", path, "Nucleus must be an object."))
            continue
        nucleus_id = nucleus.get("id")
        members = nucleus.get("members")
        if not isinstance(nucleus_id, str) or nucleus_id not in EXPECTED_NUCLEI:
            findings.append(_finding("UNKNOWN_NUCLEUS", f"{path}.id", "Unknown nucleus identifier."))
            continue
        if nucleus_id in seen_nuclei:
            findings.append(_finding("DUPLICATE_NUCLEUS", f"{path}.id", "Nucleus identifier is duplicated."))
        seen_nuclei.add(nucleus_id)
        expected = EXPECTED_NUCLEI[nucleus_id]
        actual = set(members) if isinstance(members, list) and all(isinstance(x, str) for x in members) else set()
        if actual != expected or not isinstance(members, list) or len(members) != 2:
            findings.append(_finding("DUAL_MEMBERSHIP_MISMATCH", f"{path}.members",
                                     f"Expected exactly {sorted(expected)}."))
        for identity in actual:
            if identity in identity_to_nucleus:
                findings.append(_finding("IDENTITY_ASSIGNED_TWICE", f"{path}.members",
                                         f"{identity} already belongs to another nucleus."))
            identity_to_nucleus[identity] = nucleus_id
        for required in ("function", "operational_mechanisms", "outputs"):
            value = nucleus.get(required)
            if not value:
                findings.append(_finding("NUCLEUS_CONTRACT_INCOMPLETE", f"{path}.{required}",
                                         f"{required} must be specified."))

    if seen_nuclei != set(EXPECTED_NUCLEI):
        findings.append(_finding("THREE_DUAL_NUCLEI_REQUIRED", "nuclei",
                                 "The model must contain all three dual nuclei."))

    if set(identity_to_nucleus) != set().union(*EXPECTED_NUCLEI.values()):
        findings.append(_finding("SIX_IDENTITIES_REQUIRED", "nuclei",
                                 "All six identities must be represented exactly once."))

    actors = model.get("relational_actors")
    if not isinstance(actors, list):
        actors = []
        findings.append(_finding("RELATIONAL_ACTORS_NOT_LIST", "relational_actors",
                                 "CC and RO must be declared as operational actors, not divine nuclei."))
    actor_ids: set[str] = set()
    for index, actor in enumerate(actors):
        if not isinstance(actor, dict) or not isinstance(actor.get("id"), str) or not actor["id"]:
            findings.append(_finding("RELATIONAL_ACTOR_INVALID", f"relational_actors[{index}]",
                                     "Each relational actor requires a stable string ID."))
            continue
        if actor["id"] in actor_ids:
            findings.append(_finding("RELATIONAL_ACTOR_DUPLICATED", f"relational_actors[{index}].id",
                                     "Relational actor ID is duplicated."))
        actor_ids.add(actor["id"])
    if not {"CC", "RO"}.issubset(actor_ids):
        findings.append(_finding("CC_RO_ACTORS_REQUIRED", "relational_actors",
                                 "CC and RO must be represented as distinct operational actors."))

    centers = model.get("center_fields")
    if not isinstance(centers, list):
        centers = []
        findings.append(_finding("CENTER_FIELDS_NOT_LIST", "center_fields",
                                 "The operational relational center must be explicit."))
    center_by_id: dict[str, dict[str, Any]] = {}
    cc_ro_centers: list[dict[str, Any]] = []
    for index, center in enumerate(centers):
        path = f"center_fields[{index}]"
        if not isinstance(center, dict):
            findings.append(_finding("CENTER_FIELD_NOT_OBJECT", path, "Center field must be an object."))
            continue
        center_id = center.get("id")
        if not isinstance(center_id, str) or not center_id:
            findings.append(_finding("CENTER_FIELD_ID_REQUIRED", f"{path}.id", "Stable center field ID required."))
            continue
        if center_id in center_by_id:
            findings.append(_finding("CENTER_FIELD_ID_DUPLICATED", f"{path}.id", "Center field ID is duplicated."))
        else:
            center_by_id[center_id] = center
        if center.get("purpose") == "CC_RO_GOVERNANCE":
            cc_ro_centers.append(center)
        participants = center.get("participants")
        if not isinstance(participants, list) or len(participants) < 2 or not all(
            isinstance(value, str) and value in actor_ids for value in participants
        ):
            findings.append(_finding("CENTER_FIELD_PARTICIPANTS_INVALID", f"{path}.participants",
                                     "Center participants must reference declared relational actors."))

    if len(cc_ro_centers) != 1:
        findings.append(_finding("CC_RO_GOVERNANCE_CENTER_REQUIRED", "center_fields",
                                 "Exactly one operational CC–RO governance center is required; it is not a fourth divine nucleus."))
    for center in cc_ro_centers:
        center_participants = center.get("participants")
        if (
            not isinstance(center_participants, list)
            or not all(isinstance(value, str) for value in center_participants)
            or set(center_participants) != {"CC", "RO"}
            or len(center_participants) != 2
        ):
            findings.append(_finding("CC_RO_CENTER_MEMBERSHIP_INVALID", f"center_fields.{center.get('id')}.participants",
                                     "The CC–RO governance center must preserve CC and RO as distinct participants."))
        if center.get("simultaneous") is not True:
            findings.append(_finding("CC_RO_CENTER_NOT_SIMULTANEOUS", f"center_fields.{center.get('id')}.simultaneous",
                                     "CC and RO must be represented as simultaneous and recursively related."))

    relations = model.get("relations")
    if not isinstance(relations, list):
        relations = []
        findings.append(_finding("RELATIONS_NOT_LIST", "relations", "Expected explicit relation records."))

    relation_ids: set[str] = set()
    relation_by_id: dict[str, dict[str, Any]] = {}
    pair_scopes: set[str] = set()
    cross_scopes: set[frozenset[str]] = set()
    linked_identities: set[str] = set()
    for index, relation in enumerate(relations):
        path = f"relations[{index}]"
        if not isinstance(relation, dict):
            findings.append(_finding("RELATION_NOT_OBJECT", path, "Relation must be an object."))
            continue
        relation_id = relation.get("id")
        if not isinstance(relation_id, str) or not relation_id:
            findings.append(_finding("RELATION_ID_REQUIRED", f"{path}.id", "Stable relation ID required."))
        elif relation_id in relation_ids:
            findings.append(_finding("DUPLICATE_RELATION_ID", f"{path}.id", "Relation ID is duplicated."))
        else:
            relation_ids.add(relation_id)
            relation_by_id[relation_id] = relation

        scope = relation.get("scope")
        if not isinstance(scope, str) or scope not in ALLOWED_RELATION_SCOPES:
            findings.append(_finding("RELATION_SCOPE_INVALID", f"{path}.scope", "Unsupported relation scope."))

        participants = relation.get("participants")
        if not isinstance(participants, list) or not participants or not all(
            isinstance(value, str) and value for value in participants
        ):
            findings.append(_finding("RELATION_PARTICIPANTS_INVALID", f"{path}.participants",
                                     "A relation requires one or more explicit participant IDs."))
            participants = []
        if len(participants) != len(set(participants)):
            findings.append(_finding("RELATION_PARTICIPANT_DUPLICATED", f"{path}.participants",
                                     "A participant may appear only once in a relation record."))

        conditions = relation.get("conditions")
        if not isinstance(conditions, list) or not conditions or not all(
            isinstance(value, str) and value.strip() for value in conditions
        ):
            findings.append(_finding("RELATION_CONDITIONS_MISSING", f"{path}.conditions",
                                     "Relation conditions must be a non-empty list of explicit statements."))

        fruit_ref = relation.get("fruit_ref")
        if not isinstance(fruit_ref, str) or not fruit_ref:
            findings.append(_finding("RELATIONAL_FRUIT_MISSING", f"{path}.fruit_ref",
                                     "The fruit is a separate result, not the rule or relation itself."))
        elif isinstance(relation_id, str) and fruit_ref == relation_id:
            findings.append(_finding("FRUIT_RELATION_ID_COLLISION", f"{path}.fruit_ref",
                                     "A fruit must have an identity distinct from its relation."))
        fruit_status = relation.get("fruit_status")
        if not isinstance(fruit_status, str) or fruit_status not in ALLOWED_FRUIT_STATUSES:
            findings.append(_finding("FRUIT_STATUS_INVALID", f"{path}.fruit_status",
                                     "Fruit evidence maturity must be explicit and independent from its classification."))
        fruit_classification = relation.get("fruit_classification")
        if not isinstance(fruit_classification, str) or fruit_classification not in ALLOWED_FRUIT_CLASSIFICATIONS:
            findings.append(_finding("FRUIT_CLASSIFICATION_INVALID", f"{path}.fruit_classification",
                                     "Fruit effect classification must be explicit and independent from evidence maturity."))

        center_ref = relation.get("center_ref")
        mode_ref = relation.get("mode_ref")
        if isinstance(scope, str) and scope in {"CENTER_FIELD", "SELF_REFLEXIVE"}:
            if not isinstance(center_ref, str) or center_ref not in center_by_id:
                findings.append(_finding("RELATION_CENTER_REF_INVALID", f"{path}.center_ref",
                                         "Center-scoped relations must reference a declared center field."))

        if scope == "PAIR_INTERNAL":
            known = [value for value in participants if value in identity_to_nucleus]
            if len(known) != 2 or set(known) not in EXPECTED_NUCLEI.values():
                findings.append(_finding("PAIR_RELATION_MEMBERSHIP_INVALID", path,
                                         "PAIR_INTERNAL must connect exactly the two distinct identities of one divine nucleus."))
            else:
                pair_id = next(key for key, members in EXPECTED_NUCLEI.items() if set(known) == members)
                pair_scopes.add(pair_id)
                linked_identities.update(known)
            if any(value not in identity_to_nucleus for value in participants):
                findings.append(_finding("PAIR_RELATION_PARTICIPANT_UNKNOWN", f"{path}.participants",
                                         "PAIR_INTERNAL participants must be divine identities in the declared nuclei."))

        elif scope == "CROSS_NUCLEUS":
            known = [value for value in participants if value in identity_to_nucleus]
            nuclei_in_relation = {identity_to_nucleus[value] for value in known}
            if len(known) < 2 or len(nuclei_in_relation) < 2 or len(known) != len(participants):
                findings.append(_finding("CROSS_RELATION_NOT_CROSS_NUCLEUS", path,
                                         "CROSS_NUCLEUS must connect declared divine identities from distinct nuclei."))
            else:
                cross_scopes.add(frozenset(nuclei_in_relation))
                linked_identities.update(known)

        elif scope == "CENTER_FIELD":
            if len(participants) < 2 or any(value not in actor_ids for value in participants):
                findings.append(_finding("CENTER_RELATION_PARTICIPANTS_INVALID", f"{path}.participants",
                                         "CENTER_FIELD must connect declared relational actors."))
            if isinstance(center_ref, str) and center_ref in center_by_id:
                expected_participants = center_by_id[center_ref].get("participants")
                if (
                    not isinstance(expected_participants, list)
                    or not all(isinstance(value, str) for value in expected_participants)
                    or set(participants) != set(expected_participants)
                ):
                    findings.append(_finding("CENTER_RELATION_CENTER_MISMATCH", f"{path}.participants",
                                             "Relation participants must match the referenced center field."))

        elif scope == "SELF_REFLEXIVE":
            if len(participants) != 1 or participants[0] not in actor_ids:
                findings.append(_finding("SELF_REFLEXIVE_PARTICIPANT_INVALID", f"{path}.participants",
                                         "SELF_REFLEXIVE must name exactly one declared relational actor."))
            if not isinstance(mode_ref, str) or mode_ref not in {"CCxCC", "ROxRO"}:
                findings.append(_finding("SELF_REFLEXIVE_MODE_INVALID", f"{path}.mode_ref",
                                         "Self-reflexive relations must declare CCxCC or ROxRO."))
        elif scope == "FAITH_RELATION":
            if len(participants) != 2:
                findings.append(_finding("FAITH_RELATION_PARTICIPANTS_INVALID", f"{path}.participants",
                                         "Faith relation must preserve a distinct subject and object." ))
            faith_ref = relation.get("faith_ref")
            if not isinstance(faith_ref, str) or not faith_ref:
                findings.append(_finding("FAITH_RELATION_REF_REQUIRED", f"{path}.faith_ref",
                                         "Faith relation must reference its separate faith identity."))

    faith_relations = model.get("faith_relations")
    if not isinstance(faith_relations, list) or not faith_relations:
        findings.append(_finding("FAITH_RELATIONS_REQUIRED", "faith_relations",
                                 "Faith must be represented as its own relational capacity, not reduced to an empirical hypothesis."))
        faith_relations = []
    seen_faith_refs: set[str] = set()
    for index, faith in enumerate(faith_relations):
        path = f"faith_relations[{index}]"
        if not isinstance(faith, dict):
            findings.append(_finding("FAITH_RELATION_NOT_OBJECT", path, "Faith relation must be an object."))
            continue
        faith_ref = faith.get("faith_ref")
        relation_ref = faith.get("relation_ref")
        subject_ref = faith.get("subject_ref")
        object_ref = faith.get("object_ref")
        orientation = faith.get("orientation")
        if not isinstance(faith_ref, str) or not faith_ref:
            findings.append(_finding("FAITH_REF_REQUIRED", f"{path}.faith_ref", "Stable faith relation ID required."))
        elif faith_ref in seen_faith_refs:
            findings.append(_finding("FAITH_REF_DUPLICATED", f"{path}.faith_ref", "Faith relation ID is duplicated."))
        else:
            seen_faith_refs.add(faith_ref)
        if not isinstance(relation_ref, str) or relation_ref not in relation_by_id:
            findings.append(_finding("FAITH_RELATION_REF_UNRESOLVED", f"{path}.relation_ref",
                                     "Faith relation must resolve to an explicit relation record."))
        else:
            relation = relation_by_id[relation_ref]
            if (
                relation.get("scope") != "FAITH_RELATION"
                or relation.get("faith_ref") != faith_ref
                or relation.get("participants") != [subject_ref, object_ref]
            ):
                findings.append(_finding("FAITH_RELATION_CONTRACT_MISMATCH", f"{path}.relation_ref",
                                         "Faith identity, subject, object and relation record must agree."))
            if faith_ref == relation_ref or faith_ref == relation.get("fruit_ref"):
                findings.append(_finding("FAITH_IDENTITY_COLLISION", f"{path}.faith_ref",
                                         "Faith, relation and fruit must retain distinct identities."))
        if not isinstance(subject_ref, str) or not subject_ref or not isinstance(object_ref, str) or not object_ref or subject_ref == object_ref:
            findings.append(_finding("FAITH_SUBJECT_OBJECT_INVALID", path,
                                     "Faith must relate distinct subject and object references."))
        if not isinstance(orientation, str) or orientation not in ALLOWED_FAITH_ORIENTATIONS:
            findings.append(_finding("FAITH_ORIENTATION_INVALID", f"{path}.orientation",
                                     "Faith orientation must remain explicit and distinct from empirical claim modality."))
        for required in ("scope", "epistemic_boundary"):
            value = faith.get(required)
            if not isinstance(value, str) or not value.strip():
                findings.append(_finding("FAITH_RELATION_FIELD_REQUIRED", f"{path}.{required}",
                                         f"{required} must be an explicit non-empty statement."))
        faith_status = faith.get("status")
        if not isinstance(faith_status, str) or faith_status not in ALLOWED_FAITH_STATUSES:
            findings.append(_finding("FAITH_STATUS_INVALID", f"{path}.status",
                                     "Faith relation status must not imply unverified execution."))
        epistemic_status = faith.get("epistemic_status")
        if not isinstance(epistemic_status, str) or epistemic_status not in ALLOWED_FAITH_EPISTEMIC_STATUSES:
            findings.append(_finding("FAITH_EPISTEMIC_STATUS_INVALID", f"{path}.epistemic_status",
                                     "Faith premise must retain its own epistemic boundary."))
        fruit_refs = faith.get("fruit_refs")
        if not isinstance(fruit_refs, list) or not all(isinstance(value, str) and value for value in fruit_refs):
            findings.append(_finding("FAITH_FRUIT_REFS_INVALID", f"{path}.fruit_refs",
                                     "Faith fruits must be separate references, never faith or rule identities."))
        elif isinstance(relation_ref, str) and relation_ref in relation_by_id:
            relation_fruit = relation_by_id[relation_ref].get("fruit_ref")
            if relation_fruit not in fruit_refs:
                findings.append(_finding("FAITH_FRUIT_RELATION_MISMATCH", f"{path}.fruit_refs",
                                         "Faith fruit references must include the fruit referenced by its relation."))

    for nucleus_id in EXPECTED_NUCLEI:
        if nucleus_id not in pair_scopes:
            findings.append(_finding("PAIR_RELATION_MISSING", "relations",
                                     f"Missing internal dual relation for {nucleus_id}."))

    expected_cross = {
        frozenset({"BRAHMA_SARASWATI", "VISHNU_LAKSHMI"}),
        frozenset({"VISHNU_LAKSHMI", "SHIVA_SHAKTI"}),
        frozenset({"SHIVA_SHAKTI", "BRAHMA_SARASWATI"}),
    }
    for pair in expected_cross - cross_scopes:
        findings.append(_finding("CROSS_NUCLEUS_RELATION_MISSING", "relations",
                                 f"Missing relation between {sorted(pair)}."))

    missing_identity_links = set(identity_to_nucleus) - linked_identities
    if missing_identity_links:
        findings.append(_finding("IDENTITY_WITHOUT_RELATION", "relations",
                                 f"Identities absent from relation records: {sorted(missing_identity_links)}."))

    recursive_mode_count = 0
    required_modes = RECURSIVE_MODE_CONTRACT
    allowed_mode_states = {"NOT_RUN", "PENDING", "ASSESSED", "BLOCKED", "NOT_APPLICABLE"}
    for center in cc_ro_centers:
        center_id = center.get("id")
        center_path = f"center_fields.{center_id}"
        relation_ref = center.get("relation_ref")
        center_relation = relation_by_id.get(relation_ref) if isinstance(relation_ref, str) else None
        if not isinstance(center_relation, dict) or center_relation.get("scope") != "CENTER_FIELD" or center_relation.get("center_ref") != center_id:
            findings.append(_finding("CC_RO_CENTER_RELATION_MISSING", f"{center_path}.relation_ref",
                                     "The governance center must reference its own explicit CC–RO relation."))

        modes = center.get("recursive_modes")
        if not isinstance(modes, list):
            modes = []
            findings.append(_finding("RECURSIVE_MODES_NOT_LIST", f"{center_path}.recursive_modes",
                                     "All four recursive CC/RO modes must be represented."))
        seen_modes: set[str] = set()
        for index, mode in enumerate(modes):
            mode_path = f"{center_path}.recursive_modes[{index}]"
            if not isinstance(mode, dict):
                findings.append(_finding("RECURSIVE_MODE_NOT_OBJECT", mode_path, "Recursive mode must be an object."))
                continue
            mode_id = mode.get("id")
            if not isinstance(mode_id, str) or mode_id not in required_modes:
                findings.append(_finding("RECURSIVE_MODE_UNKNOWN", f"{mode_path}.id", "Unknown recursive CC/RO mode."))
                continue
            if mode_id in seen_modes:
                findings.append(_finding("RECURSIVE_MODE_DUPLICATED", f"{mode_path}.id", "Recursive mode is duplicated."))
            seen_modes.add(mode_id)
            expected_source, expected_target, expected_scope = required_modes[mode_id]
            if mode.get("source") != expected_source or mode.get("target") != expected_target:
                findings.append(_finding("RECURSIVE_MODE_DIRECTION_INVALID", mode_path,
                                         f"{mode_id} must preserve source={expected_source} and target={expected_target}."))
            status = mode.get("status")
            if not isinstance(status, str) or status not in allowed_mode_states:
                findings.append(_finding("RECURSIVE_MODE_STATUS_INVALID", f"{mode_path}.status",
                                         "Mode status must be explicit and must not imply unverified execution."))
            evidence_refs = mode.get("evidence_refs", [])
            if status == "ASSESSED" and (not isinstance(evidence_refs, list) or not evidence_refs):
                findings.append(_finding("RECURSIVE_MODE_EVIDENCE_MISSING", f"{mode_path}.evidence_refs",
                                         "An assessed mode requires evidence references."))
            if status == "NOT_APPLICABLE" and not (
                isinstance(mode.get("justification"), str) and mode["justification"].strip()
            ):
                findings.append(_finding("RECURSIVE_MODE_JUSTIFICATION_MISSING", f"{mode_path}.justification",
                                         "A non-applicable mode requires a reason."))

            mode_relation_ref = mode.get("relation_ref")
            mode_relation = relation_by_id.get(mode_relation_ref) if isinstance(mode_relation_ref, str) else None
            if not isinstance(mode_relation, dict):
                findings.append(_finding("RECURSIVE_MODE_RELATION_MISSING", f"{mode_path}.relation_ref",
                                         "Each recursive mode must reference an explicit relation record."))
            else:
                expected_participants = [expected_source] if expected_scope == "SELF_REFLEXIVE" else [expected_source, expected_target]
                if (
                    mode_relation.get("scope") != expected_scope
                    or mode_relation.get("center_ref") != center_id
                    or mode_relation.get("mode_ref") != mode_id
                    or mode_relation.get("participants") != expected_participants
                    or mode.get("fruit_ref") != mode_relation.get("fruit_ref")
                    or mode.get("fruit_status") != mode_relation.get("fruit_status")
                    or mode.get("fruit_classification") != mode_relation.get("fruit_classification")
                ):
                    findings.append(_finding("RECURSIVE_MODE_RELATION_MISMATCH", f"{mode_path}.relation_ref",
                                             "Mode, direction, relation, center and fruit references must agree."))

            if not isinstance(mode.get("fruit_ref"), str) or not mode.get("fruit_ref"):
                findings.append(_finding("RECURSIVE_MODE_FRUIT_MISSING", f"{mode_path}.fruit_ref",
                                         "Each recursive mode requires a distinct fruit reference."))
            if not isinstance(mode.get("fruit_status"), str) or mode.get("fruit_status") not in ALLOWED_FRUIT_STATUSES:
                findings.append(_finding("RECURSIVE_MODE_FRUIT_STATUS_INVALID", f"{mode_path}.fruit_status",
                                         "Recursive mode fruit status must be explicit."))
            if not isinstance(mode.get("fruit_classification"), str) or mode.get("fruit_classification") not in ALLOWED_FRUIT_CLASSIFICATIONS:
                findings.append(_finding("RECURSIVE_MODE_FRUIT_CLASSIFICATION_INVALID", f"{mode_path}.fruit_classification",
                                         "Recursive mode fruit classification must be explicit."))

        missing_modes = set(required_modes) - seen_modes
        for missing in sorted(missing_modes):
            findings.append(_finding("RECURSIVE_MODE_MISSING", f"{center_path}.recursive_modes",
                                     f"Missing recursive mode {missing}."))
        if len(modes) != len(required_modes):
            findings.append(_finding("RECURSIVE_MODE_SET_MISMATCH", f"{center_path}.recursive_modes",
                                     "The CC–RO center requires exactly four recursive modes."))
        recursive_mode_count += len(seen_modes)

    source_refs = model.get("source_refs")
    if not isinstance(source_refs, list) or not source_refs:
        findings.append(_finding("MODEL_SOURCE_REFS_REQUIRED", "source_refs",
                                 "The model must preserve verifiable provenance for its source artifacts."))
    else:
        for index, source_ref in enumerate(source_refs):
            source_path = f"source_refs[{index}]"
            if not isinstance(source_ref, dict):
                findings.append(_finding("MODEL_SOURCE_REF_INVALID", source_path,
                                         "Source reference must be an object."))
                continue
            if not isinstance(source_ref.get("path"), str) or not source_ref["path"]:
                findings.append(_finding("MODEL_SOURCE_PATH_REQUIRED", f"{source_path}.path",
                                         "Source path is required."))
            blob_sha = source_ref.get("git_blob_sha1")
            if not isinstance(blob_sha, str) or not re.fullmatch(r"[0-9a-f]{40}", blob_sha):
                findings.append(_finding("MODEL_SOURCE_BLOB_SHA_INVALID", f"{source_path}.git_blob_sha1",
                                         "Source provenance requires a 40-character Git blob SHA-1."))

    domain_result = validate_domain_registry(model.get("domain_registry"), model)
    findings.extend(domain_result["findings"])

    if model.get("simultaneous") is not True:
        findings.append(_finding("SIMULTANEITY_NOT_DECLARED", "simultaneous",
                                 "The three divine nuclei must be represented as co-present, not a fixed chronology."))

    return {
        "valid": not findings,
        "schema_version": SCHEMA_VERSION,
        "nucleus_count": len(seen_nuclei),
        "identity_count": len(identity_to_nucleus),
        "relation_count": len(relation_ids),
        "center_count": len(center_by_id),
        "recursive_mode_count": recursive_mode_count,
        "source_ref_count": len(source_refs) if isinstance(source_refs, list) else 0,
        "domain_registry_counts": domain_result["counts"],
        "findings": findings,
    }

def validate_rule_contract(contract: dict[str, Any], model: dict[str, Any] | None = None) -> dict[str, Any]:
    """Require the full semantic + engineering specification of a rule."""
    if not isinstance(contract, dict):
        return {"valid": False, "findings": [_finding("RULE_NOT_OBJECT", "$", "Rule must be an object.")]}

    required = {
        "id", "kind", "definition", "source_refs", "scope", "preconditions",
        "inputs", "outputs", "invalid_states", "timeout_policy", "rollback_policy",
        "operational_mechanism", "tests", "epistemic_state", "engineering_state",
        "foundation_ref", "principle_ref", "law_ref", "situated_rule", "situated_rule_ref",
        "relation_refs", "relation_depth", "mechanism_refs", "fruit_ref",
        "fruit_status", "fruit_classification",
    }
    findings = []
    for key in sorted(required):
        value = contract.get(key)
        if value is None or value == "" or value == [] or value == {}:
            findings.append(_finding("RULE_FIELD_REQUIRED", key, f"Required field '{key}' is missing."))

    if not isinstance(contract.get("kind"), str) or contract.get("kind") not in {"FOUNDATION", "PRINCIPLE", "LAW", "RULE", "SKILL", "MECHANISM"}:
        findings.append(_finding("RULE_KIND_INVALID", "kind", "Unsupported domain element kind."))

    if not isinstance(contract.get("epistemic_state"), str) or contract.get("epistemic_state") not in {
        "TRADITION_SOURCE_SUPPORTED", "MODEL_PREMISE", "MODEL_INTERPRETATION",
        "EMPIRICAL", "HYPOTHESIS", "UNMEASURABLE", "OPEN_CONFLICT",
    }:
        findings.append(_finding("EPISTEMIC_STATE_INVALID", "epistemic_state",
                                 "Epistemic state must be explicit."))

    if not isinstance(contract.get("engineering_state"), str) or contract.get("engineering_state") not in {
        "DOCUMENTED", "SPECIFIED", "IMPLEMENTED", "TESTED", "INTEGRATED", "OPERATIONAL",
        "BLOCKED", "NOT_RUN",
    }:
        findings.append(_finding("ENGINEERING_STATE_INVALID", "engineering_state",
                                 "Engineering state must be explicit and separate from epistemic state."))

    if not isinstance(contract.get("fruit_status"), str) or contract.get("fruit_status") not in ALLOWED_FRUIT_STATUSES:
        findings.append(_finding("FRUIT_STATUS_INVALID", "fruit_status",
                                 "Fruit evidence maturity must be explicit."))
    if not isinstance(contract.get("fruit_classification"), str) or contract.get("fruit_classification") not in ALLOWED_FRUIT_CLASSIFICATIONS:
        findings.append(_finding("FRUIT_CLASSIFICATION_INVALID", "fruit_classification",
                                 "Fruit effect classification must be explicit."))

    relation_refs = contract.get("relation_refs")
    if not isinstance(relation_refs, list) or not relation_refs or not all(
        isinstance(value, str) and value for value in relation_refs
    ):
        findings.append(_finding("RULE_RELATION_REFS_INVALID", "relation_refs",
                                 "A rule must reference one or more explicit relations."))
    fruit_ref = contract.get("fruit_ref")
    if not isinstance(fruit_ref, str) or not fruit_ref:
        findings.append(_finding("RULE_FRUIT_REF_INVALID", "fruit_ref",
                                 "A rule must reference a distinct relational fruit."))
    if isinstance(fruit_ref, str) and (
        fruit_ref == contract.get("id")
        or (isinstance(relation_refs, list) and fruit_ref in relation_refs)
    ):
        findings.append(_finding("RULE_FRUIT_ID_COLLISION", "fruit_ref",
                                 "A fruit reference must remain distinct from the rule and its relation references."))


    for key in ("id", "definition", "scope", "foundation_ref", "principle_ref", "law_ref", "situated_rule", "situated_rule_ref"):
        if not isinstance(contract.get(key), str) or not contract[key].strip():
            findings.append(_finding("RULE_TEXT_FIELD_INVALID", key, f"{key} must be a non-empty string."))

    if not isinstance(contract.get("relation_depth"), str) or contract.get("relation_depth") not in ALLOWED_RELATION_DEPTHS:
        findings.append(_finding("RULE_RELATION_DEPTH_INVALID", "relation_depth", "Relation depth must be explicit."))

    mechanism_refs = contract.get("mechanism_refs")
    if not isinstance(mechanism_refs, list) or not mechanism_refs or not all(
        isinstance(value, str) and value.strip() for value in mechanism_refs
    ):
        findings.append(_finding("RULE_MECHANISM_REFS_INVALID", "mechanism_refs", "Rule must reference one or more explicit mechanisms."))

    source_refs = contract.get("source_refs")
    if not isinstance(source_refs, list) or not source_refs or not all(
        isinstance(value, str) and value.strip() for value in source_refs
    ):
        findings.append(_finding("RULE_SOURCE_REFS_INVALID", "source_refs", "Rule provenance must be a non-empty list of source references."))

    if model is not None:
        registry = model.get("domain_registry") if isinstance(model, dict) else None
        if not isinstance(registry, dict):
            findings.append(_finding("RULE_DOMAIN_REGISTRY_MISSING", "model.domain_registry", "Rule reference resolution requires the domain registry."))
        else:
            def ids(collection: str) -> set[str]:
                values = registry.get(collection, [])
                return {item.get("id") for item in values if isinstance(item, dict) and isinstance(item.get("id"), str)}
            if not isinstance(contract.get("foundation_ref"), str) or contract.get("foundation_ref") not in ids("foundations"):
                findings.append(_finding("RULE_FOUNDATION_REF_UNRESOLVED", "foundation_ref", "Foundation reference does not resolve."))
            if not isinstance(contract.get("principle_ref"), str) or contract.get("principle_ref") not in ids("principles"):
                findings.append(_finding("RULE_PRINCIPLE_REF_UNRESOLVED", "principle_ref", "Principle reference does not resolve."))
            if not isinstance(contract.get("law_ref"), str) or contract.get("law_ref") not in ids("laws"):
                findings.append(_finding("RULE_LAW_REF_UNRESOLVED", "law_ref", "Law reference does not resolve."))
            if not isinstance(contract.get("situated_rule_ref"), str) or contract.get("situated_rule_ref") not in ids("situated_rules"):
                findings.append(_finding("RULE_SITUATED_RULE_REF_UNRESOLVED", "situated_rule_ref", "Situated rule reference does not resolve."))
            if isinstance(mechanism_refs, list) and any(not isinstance(value, str) or value not in ids("mechanisms") for value in mechanism_refs):
                findings.append(_finding("RULE_MECHANISM_REF_UNRESOLVED", "mechanism_refs", "One or more mechanism references do not resolve."))
            model_relations = model.get("relations", [])
            if not isinstance(model_relations, list):
                model_relations = []
            relation_ids = {
                item.get("id") for item in model_relations
                if isinstance(item, dict) and isinstance(item.get("id"), str)
            }
            if isinstance(relation_refs, list) and any(not isinstance(value, str) or value not in relation_ids for value in relation_refs):
                findings.append(_finding("RULE_RELATION_REF_UNRESOLVED", "relation_refs", "One or more relation references do not resolve."))
            registry_ids = set().union(*(ids(key) for key in ("foundations", "principles", "laws", "situated_rules", "mechanisms")))
            if isinstance(fruit_ref, str) and fruit_ref in registry_ids:
                findings.append(_finding("RULE_FRUIT_DOMAIN_ID_COLLISION", "fruit_ref", "Fruit identity must remain distinct from every domain-layer and mechanism identity."))

    preconditions = contract.get("preconditions")
    if not isinstance(preconditions, list):
        findings.append(_finding("PREDICATES_NOT_LIST", "preconditions",
                                 "Preconditions must be a list of declarative predicates."))
    else:
        for index, condition in enumerate(preconditions):
            if not isinstance(condition, dict) or not isinstance(condition.get("op"), str) or condition.get("op") not in ALLOWED_OPERATORS:
                findings.append(_finding("PREDICATE_INVALID", f"preconditions[{index}]",
                                         "Predicate must use an explicitly supported operator."))
            elif not isinstance(condition.get("path"), str) or not condition["path"]:
                findings.append(_finding("PREDICATE_PATH_REQUIRED", f"preconditions[{index}].path",
                                         "Predicate path is required."))

    return {"valid": not findings, "findings": findings}


def _read_path(context: dict[str, Any], path: str) -> tuple[bool, Any]:
    current: Any = context
    for part in path.split("."):
        if not isinstance(current, dict) or part not in current:
            return False, None
        current = current[part]
    return True, current


def evaluate_rule(contract: dict[str, Any], context: dict[str, Any]) -> dict[str, Any]:
    """Evaluate deterministic, data-only predicates; never execute arbitrary code."""
    validation = validate_rule_contract(contract)
    if not validation["valid"]:
        return {
            "rule_id": contract.get("id") if isinstance(contract, dict) else None,
            "decision": "REQUIRE_REVIEW",
            "status": "INVALID_CONTRACT",
            "findings": validation["findings"],
            "matched_predicates": [],
        }
    if not isinstance(context, dict):
        return {
            "rule_id": contract["id"],
            "decision": "REQUIRE_REVIEW",
            "status": "INVALID_CONTEXT",
            "findings": [_finding("CONTEXT_NOT_OBJECT", "context", "Context must be an object.")],
            "matched_predicates": [],
        }

    matched = []
    failed = []
    for index, predicate in enumerate(contract["preconditions"]):
        exists, actual = _read_path(context, predicate["path"])
        op = predicate["op"]
        expected = predicate.get("value")
        ok = {
            "exists": exists,
            "equals": exists and actual == expected,
            "not_equals": exists and actual != expected,
            "in": exists and isinstance(expected, list) and actual in expected,
            "gte": exists and isinstance(actual, (int, float)) and not isinstance(actual, bool)
                   and isinstance(expected, (int, float)) and not isinstance(expected, bool) and actual >= expected,
            "lte": exists and isinstance(actual, (int, float)) and not isinstance(actual, bool)
                   and isinstance(expected, (int, float)) and not isinstance(expected, bool) and actual <= expected,
        }[op]
        record = {"index": index, "path": predicate["path"], "operator": op, "matched": bool(ok)}
        (matched if ok else failed).append(record)

    if failed:
        decision = contract.get("on_precondition_failure", "REQUIRE_REVIEW")
        if decision not in {"DENY", "REQUIRE_REVIEW"}:
            decision = "REQUIRE_REVIEW"
        return {
            "rule_id": contract["id"],
            "decision": decision,
            "status": "PRECONDITION_FAILED",
            "findings": failed,
            "matched_predicates": matched,
        }

    effect = contract.get("effect")
    if not isinstance(effect, str) or effect not in ALLOWED_EFFECTS:
        return {
            "rule_id": contract["id"],
            "decision": "REQUIRE_REVIEW",
            "status": "EFFECT_UNSUPPORTED",
            "findings": [_finding("RULE_EFFECT_INVALID", "effect", "Effect is not allowlisted.")],
            "matched_predicates": matched,
        }

    return {
        "rule_id": contract["id"],
        "decision": effect,
        "status": "PREDICATES_MATCHED",
        "findings": [],
        "matched_predicates": matched,
    }
