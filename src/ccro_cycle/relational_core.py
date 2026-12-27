"""Deterministic relational-core contracts for the CC–RO domain.

This module validates the six-identity / three-dual-nucleus model and
evaluates explicitly structured rule predicates. It does not execute external
side effects, infer metaphysical truth, or replace the existing cycle engine.
"""
from __future__ import annotations

from typing import Any

SCHEMA_VERSION = "1.0.0"

EXPECTED_NUCLEI = {
    "BRAHMA_SARASWATI": {"BRAHMA", "SARASWATI"},
    "VISHNU_LAKSHMI": {"VISHNU", "LAKSHMI"},
    "SHIVA_SHAKTI": {"SHIVA", "SHAKTI"},
}

ALLOWED_RELATION_SCOPES = {
    "PAIR_INTERNAL",
    "CROSS_NUCLEUS",
    "CENTER_FIELD",
    "SELF_REFLEXIVE",
    "RELATION_TO_FRUIT",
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


def _finding(code: str, path: str, detail: str) -> dict[str, str]:
    return {"code": code, "path": path, "detail": detail}


def validate_core_model(model: dict[str, Any]) -> dict[str, Any]:
    """Validate the structural contract without asserting theological facts."""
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

    relations = model.get("relations")
    if not isinstance(relations, list):
        relations = []
        findings.append(_finding("RELATIONS_NOT_LIST", "relations", "Expected explicit relation records."))

    relation_ids: set[str] = set()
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

        scope = relation.get("scope")
        participants = relation.get("participants")
        if not isinstance(scope, str) or scope not in ALLOWED_RELATION_SCOPES:
            findings.append(_finding("RELATION_SCOPE_INVALID", f"{path}.scope", "Unsupported relation scope."))
        if not isinstance(participants, list) or len(participants) < 2:
            findings.append(_finding("RELATION_PARTICIPANTS_INVALID", f"{path}.participants",
                                     "A relation requires at least two explicit participants."))
            participants = []
        if not relation.get("conditions"):
            findings.append(_finding("RELATION_CONDITIONS_MISSING", f"{path}.conditions",
                                     "Relation conditions must be specified."))
        fruit_ref = relation.get("fruit_ref")
        if not isinstance(fruit_ref, str) or not fruit_ref:
            findings.append(_finding("RELATIONAL_FRUIT_MISSING", f"{path}.fruit_ref",
                                     "The fruit is a separate result, not the rule or relation itself."))
        elif fruit_ref == relation_id:
            findings.append(_finding("FRUIT_RELATION_ID_COLLISION", f"{path}.fruit_ref",
                                     "A fruit must have an identity distinct from its relation."))

        known = [p for p in participants if isinstance(p, str) and p in identity_to_nucleus]
        if len(known) != len(set(known)):
            findings.append(_finding("RELATION_PARTICIPANT_DUPLICATED", f"{path}.participants",
                                     "A participant may appear only once in a relation record."))
        linked_identities.update(known)
        if scope == "PAIR_INTERNAL" and len(known) == 2 and len(set(known)) == 2:
            pair = identity_to_nucleus[known[0]]
            if identity_to_nucleus[known[1]] == pair and set(known) == EXPECTED_NUCLEI[pair]:
                pair_scopes.add(pair)
            else:
                findings.append(_finding("PAIR_RELATION_MEMBERSHIP_INVALID", path,
                                         "PAIR_INTERNAL must connect exactly the two distinct identities of one nucleus."))
        if scope == "CROSS_NUCLEUS" and len(known) >= 2:
            pair = frozenset(identity_to_nucleus[p] for p in known)
            if len(pair) >= 2:
                cross_scopes.add(pair)
            else:
                findings.append(_finding("CROSS_RELATION_NOT_CROSS_NUCLEUS", path,
                                         "CROSS_NUCLEUS must connect distinct nuclei."))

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

    if model.get("simultaneous") is not True:
        findings.append(_finding("SIMULTANEITY_NOT_DECLARED", "simultaneous",
                                 "The three nuclei must be represented as co-present, not a fixed chronology."))

    return {
        "valid": not findings,
        "schema_version": SCHEMA_VERSION,
        "nucleus_count": len(seen_nuclei),
        "identity_count": len(identity_to_nucleus),
        "relation_count": len(relation_ids),
        "findings": findings,
    }


def validate_rule_contract(contract: dict[str, Any]) -> dict[str, Any]:
    """Require the full semantic + engineering specification of a rule."""
    if not isinstance(contract, dict):
        return {"valid": False, "findings": [_finding("RULE_NOT_OBJECT", "$", "Rule must be an object.")]}

    required = {
        "id", "kind", "definition", "source_refs", "scope", "preconditions",
        "inputs", "outputs", "invalid_states", "timeout_policy", "rollback_policy",
        "operational_mechanism", "tests", "epistemic_state", "engineering_state",
        "foundation_ref", "principle_ref", "law_ref", "situated_rule", "relation_refs", "fruit_ref",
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
