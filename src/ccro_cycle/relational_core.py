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





KNOWLEDGE_STATE_ORDER = ("IDENTIFIED", "INVESTIGATED", "ASSIMILATED", "PROJECTED", "APPLIED", "TESTED", "VALIDATED")
KNOWLEDGE_STATE_MEANINGS = {
    "IDENTIFIED": "recognized_without_assimilation",
    "INVESTIGATED": "relations_and_conditions_examined",
    "ASSIMILATED": "integrated_with_coherence",
    "PROJECTED": "capability_designed_not_yet_applied",
    "APPLIED": "used_in_concrete_operation",
    "TESTED": "outputs_examined_against_criteria",
    "VALIDATED": "evidence_bounded",
}
KNOWLEDGE_TRANSITION_REQUIREMENTS = {
    ("IDENTIFIED", "INVESTIGATED"): ("identity", "origin", "provenance", "relations", "conditions", "limits", "possibilities", "effects", "history"),
    ("INVESTIGATED", "ASSIMILATED"): ("foundation_refs", "coherence_review", "unresolved_gaps"),
    ("ASSIMILATED", "PROJECTED"): ("design_scope", "failure_modes", "acceptance_criteria"),
    ("PROJECTED", "APPLIED"): ("owner", "authorization", "preconditions", "rollback_plan"),
    ("APPLIED", "TESTED"): ("test_definition", "observed_outputs", "test_results"),
    ("TESTED", "VALIDATED"): ("test_results", "evidence_refs", "validation_scope", "limitations", "independent_review"),
}


def _has_nonempty_evidence(value: Any) -> bool:
    if isinstance(value, str):
        return bool(value.strip())
    if isinstance(value, (list, tuple, set)):
        return bool(value) and all(_has_nonempty_evidence(item) for item in value)
    if isinstance(value, dict):
        return bool(value) and all(_has_nonempty_evidence(item) for item in value.values())
    if isinstance(value, bool):
        return value
    return value is not None


def validate_knowledge_state_transition(state_machine: Any, current_state: Any, next_state: Any, evidence: Any) -> dict[str, Any]:
    """Validate one evidence-backed adjacent epistemic-state transition."""
    findings: list[dict[str, str]] = []
    path = "generation_contract.knowledge_state_machine"
    if not isinstance(state_machine, dict):
        return {"valid": False, "from_state": current_state, "to_state": next_state, "validation_scope_unbounded": False,
                "findings": [_finding("KNOWLEDGE_STATE_MACHINE_REQUIRED", path, "A state-machine contract is required.")]}
    states = state_machine.get("states")
    if not isinstance(states, list) or tuple(states) != KNOWLEDGE_STATE_ORDER:
        findings.append(_finding("KNOWLEDGE_STATE_ORDER_INVALID", f"{path}.states", "The seven epistemic states must remain in their declared order."))
        states = list(KNOWLEDGE_STATE_ORDER)
    expected_transitions = [
        {"from": source, "to": target, "required_evidence": list(requirements)}
        for (source, target), requirements in KNOWLEDGE_TRANSITION_REQUIREMENTS.items()
    ]
    if state_machine.get("state_meanings") != KNOWLEDGE_STATE_MEANINGS:
        findings.append(_finding("KNOWLEDGE_STATE_MEANINGS_INVALID", f"{path}.state_meanings", "Recognition, investigation, assimilation, projection, application, testing and scoped validation must remain distinct."))
    if state_machine.get("transitions") != expected_transitions or state_machine.get("no_skipped_states") is not True or state_machine.get("validated_scope_bound") is not True or state_machine.get("validation_does_not_imply_global_truth") is not True:
        findings.append(_finding("KNOWLEDGE_STATE_MACHINE_POLICY_INVALID", path, "The complete adjacent transition sequence and bounded-validation policy are required."))
    required: tuple[str, ...] = ()
    if current_state not in states or next_state not in states:
        findings.append(_finding("KNOWLEDGE_STATE_UNKNOWN", path, "Both transition states must belong to the declared state machine."))
    elif states.index(next_state) != states.index(current_state) + 1:
        findings.append(_finding("KNOWLEDGE_STATE_TRANSITION_NOT_ADJACENT", path, "A transition may advance exactly one state; skipped states are forbidden."))
    else:
        required = KNOWLEDGE_TRANSITION_REQUIREMENTS.get((current_state, next_state), ())
    transitions = state_machine.get("transitions")
    declared = next((item for item in transitions if isinstance(item, dict) and item.get("from") == current_state and item.get("to") == next_state), None) if isinstance(transitions, list) else None
    if declared is None or declared.get("required_evidence") != list(required) or not required:
        findings.append(_finding("KNOWLEDGE_STATE_TRANSITION_CONTRACT_INVALID", path, "The transition must resolve to its exact declared evidence gate."))
    if not isinstance(evidence, dict):
        findings.append(_finding("KNOWLEDGE_STATE_EVIDENCE_REQUIRED", f"{path}.evidence", "Transition evidence must be an object."))
        evidence = {}
    for key in required:
        if not _has_nonempty_evidence(evidence.get(key)):
            findings.append(_finding("KNOWLEDGE_STATE_EVIDENCE_MISSING", f"{path}.evidence.{key}", f"Required evidence '{key}' is missing or empty."))
    return {"valid": not findings, "from_state": current_state, "to_state": next_state, "required_evidence": list(required),
            "validation_scope_unbounded": False, "findings": findings}


def validate_knowledge_state_reopening(state_machine: Any, current_state: Any, target_state: Any, reason: Any, provenance: Any) -> dict[str, Any]:
    """Reopen a prior epistemic state without erasing its history."""
    findings: list[dict[str, str]] = []
    path = "generation_contract.knowledge_state_machine.reopening_policy"
    if not isinstance(state_machine, dict):
        return {"valid": False, "append_only_history_required": True,
                "findings": [_finding("KNOWLEDGE_STATE_MACHINE_REQUIRED", path, "A state-machine contract is required.")]}
    states, policy = state_machine.get("states"), state_machine.get("reopening_policy")
    if not isinstance(states, list) or tuple(states) != KNOWLEDGE_STATE_ORDER:
        findings.append(_finding("KNOWLEDGE_STATE_ORDER_INVALID", f"{path}.states", "Reopening requires the canonical seven-state order."))
    elif current_state not in states or target_state not in states:
        findings.append(_finding("KNOWLEDGE_STATE_UNKNOWN", path, "Reopening states must belong to the declared state machine."))
    elif states.index(target_state) >= states.index(current_state):
        findings.append(_finding("KNOWLEDGE_STATE_REOPENING_DIRECTION_INVALID", path, "Reopening must return to an earlier state."))
    if not isinstance(policy, dict) or policy.get("allowed") is not True or policy.get("requires_reason") is not True or policy.get("requires_provenance") is not True or policy.get("history_policy") != "APPEND_ONLY":
        findings.append(_finding("KNOWLEDGE_STATE_REOPENING_POLICY_INVALID", path, "Reopening requires reason, provenance and append-only history."))
    if not _has_nonempty_evidence(reason) or not _has_nonempty_evidence(provenance):
        findings.append(_finding("KNOWLEDGE_STATE_REOPENING_UNSUPPORTED", path, "Reopening requires an explicit reason and provenance."))
    return {"valid": not findings, "from_state": current_state, "to_state": target_state, "append_only_history_required": True, "findings": findings}



def _validate_mechanism_recursivity_contract(contract: Any, registry: dict[str, Any], mechanism_refs: Any) -> dict[str, Any]:
    """Require recursive, reciprocal audit coverage for every registered mechanism."""
    findings: list[dict[str, str]] = []
    path = "generation_contract.mechanism_recursivity"
    if not isinstance(contract, dict):
        return {"valid": False, "audited_mechanism_count": 0,
                "findings": [_finding("MECHANISM_RECURSIVITY_REQUIRED", path, "Recursive mechanism audit contract is required.")]}
    mechanisms = registry.get("mechanisms", [])
    expected_ids = {item.get("id") for item in mechanisms if isinstance(item, dict) and isinstance(item.get("id"), str)} if isinstance(mechanisms, list) else set()
    refs = contract.get("audited_mechanism_refs")
    refs_valid = isinstance(refs, list) and all(isinstance(value, str) and value for value in refs)
    if not refs_valid or len(refs) != len(set(refs)) or set(refs) != expected_ids:
        findings.append(_finding("MECHANISM_AUDIT_COVERAGE_INCOMPLETE", f"{path}.audited_mechanism_refs", "Every registered mechanism, including audit mechanisms, must be covered exactly once."))
        refs = refs if isinstance(refs, list) else []
    if not isinstance(mechanism_refs, dict):
        mechanism_refs = {}
    for category, key in (("preventive", "preventive_mechanism_refs"), ("generative", "generative_mechanism_refs")):
        declared = contract.get(key)
        expected = mechanism_refs.get(category)
        if not isinstance(declared, list) or not all(isinstance(value, str) for value in declared) or not isinstance(expected, list) or declared != expected or any(value not in expected_ids for value in declared):
            findings.append(_finding("MECHANISM_AUDIT_CATEGORY_REFS_INVALID", f"{path}.{key}", f"{category} audit references must match the registered generation-contract category."))
    if contract.get("proposal_status") != "PROPOSED_NOT_CANONIZED":
        findings.append(_finding("MECHANISM_RULE_PREMATURELY_CANONIZED", f"{path}.proposal_status", "The derived rule must remain a non-canonized proposal."))
    if contract.get("audit_scope") != "ALL_REGISTERED_MECHANISMS" or contract.get("self_audit_required") is not True or contract.get("cross_audit_required") is not True or contract.get("no_mechanism_exempt_from_audit") is not True:
        findings.append(_finding("MECHANISM_RECURSIVITY_SCOPE_INVALID", path, "All mechanisms must audit themselves and each other; no audit mechanism is exempt."))
    matrix = contract.get("reciprocal_audit_matrix")
    required_matrix = {
        "preventive_audits_preventive", "preventive_audits_generative",
        "generative_audits_preventive", "generative_audits_generative",
    }
    if not isinstance(matrix, dict) or any(matrix.get(key) is not True for key in required_matrix):
        findings.append(_finding("MECHANISM_RECIPROCAL_MATRIX_INCOMPLETE", f"{path}.reciprocal_audit_matrix", "Preventive and generative mechanisms must audit both their own class and the other class."))
    dimensions = contract.get("audit_dimensions")
    required_dimensions = {"IDENTITY", "ORIGIN", "PURPOSE", "INPUTS", "PRECONDITIONS", "OPERATION", "OUTPUTS", "OBSERVED_EFFECTS", "UNINTENDED_EFFECTS", "FAILURE_MODES", "PROVENANCE", "TESTS", "ROLLBACK"}
    if not isinstance(dimensions, list) or not all(isinstance(value, str) for value in dimensions) or not required_dimensions.issubset(set(dimensions)):
        findings.append(_finding("MECHANISM_AUDIT_DIMENSIONS_INCOMPLETE", f"{path}.audit_dimensions", "Audit dimensions must include identity, origin, purpose, operation, effects, evidence and rollback."))
    preventive = contract.get("preventive_failure_checks")
    if not isinstance(preventive, list) or not all(isinstance(value, str) for value in preventive) or not {"OVERRESTRICTION", "FALSE_POSITIVE", "LEGITIMATE_POSSIBILITY_SUPPRESSION"}.issubset(set(preventive)):
        findings.append(_finding("PREVENTIVE_MECHANISM_AUDIT_INCOMPLETE", f"{path}.preventive_failure_checks", "Preventive mechanisms must test rigidity, false positives and suppression of legitimate possibilities."))
    generative = contract.get("generative_failure_checks")
    if not isinstance(generative, list) or not all(isinstance(value, str) for value in generative) or not {"UNSUSTAINED_CHANGE", "INSTABILITY", "SEMANTIC_DRIFT", "UNBOUNDED_MUTATION"}.issubset(set(generative)):
        findings.append(_finding("GENERATIVE_MECHANISM_AUDIT_INCOMPLETE", f"{path}.generative_failure_checks", "Generative mechanisms must test unsupported change, instability, drift and unbounded mutation."))
    resume = contract.get("resume_requires")
    required_resume = {"ROOT_CAUSE_REVIEW", "REVISED_CONDITIONS", "REGRESSION_TESTS", "EVIDENCE_REVIEW", "PROVENANCE"}
    if contract.get("pause_affected_mechanism_on_unsupported_or_harmful_effect") is not True or not isinstance(resume, list) or not all(isinstance(value, str) for value in resume) or not required_resume.issubset(set(resume)):
        findings.append(_finding("MECHANISM_PAUSE_RESUME_GATE_INVALID", path, "Affected mechanisms pause and resume only after cause review, revised conditions, tests, evidence and provenance."))
    feedback = contract.get("fruit_feedback_targets")
    required_feedback = {"MECHANISM", "FOUNDATIONS", "PRINCIPLES", "SITUATED_RULES", "RELATED_FRUITS"}
    if not isinstance(feedback, list) or not all(isinstance(value, str) for value in feedback) or not required_feedback.issubset(set(feedback)) or contract.get("fruit_feedback_reopens_audit") is not True:
        findings.append(_finding("MECHANISM_FRUIT_FEEDBACK_INCOMPLETE", path, "Mechanism fruits must reopen audits of mechanisms and sustaining layers."))
    if contract.get("no_unbounded_self_modification") is not True:
        findings.append(_finding("MECHANISM_SELF_MODIFICATION_UNBOUNDED", path, "Recursive evolution must remain bounded, authorized and evidence-gated."))
    return {"valid": not findings, "audited_mechanism_count": len(refs), "findings": findings}


def _validate_generation_contract(contract: Any, registry: dict[str, Any], records: dict[str, dict[str, Any]], fruit_ref: Any) -> dict[str, Any]:
    """Validate the generative genealogy, pause gate, triadic participation and transversal DRNDO."""
    findings: list[dict[str, str]] = []
    if not isinstance(contract, dict):
        return {"valid": False, "stage_count": 0, "findings": [_finding("GENERATION_CONTRACT_REQUIRED", "domain_registry.generation_contract", "The generative genealogy contract must be an object.")]}

    if contract.get("schema_version") != "1.0.0":
        findings.append(_finding("GENERATION_SCHEMA_UNSUPPORTED", "generation_contract.schema_version", "Expected generation contract schema 1.0.0."))

    operation = contract.get("generative_operation")
    if not isinstance(operation, dict):
        findings.append(_finding("GENERATION_OPERATION_REQUIRED", "generation_contract.generative_operation", "Acceptance and welcome must be declared as the generating operation."))
    else:
        if operation.get("acceptance") != "UNIVERSAL_ACCEPTANCE" or operation.get("welcome") != "INFINITE_WELCOME":
            findings.append(_finding("GENERATION_OPERATION_INCOMPLETE", "generation_contract.generative_operation", "The generating operation must preserve universal acceptance and infinite welcome."))
        if operation.get("validation_implied") is not False or operation.get("premature_discard") is not False:
            findings.append(_finding("GENERATION_OPERATION_BOUNDARY_INVALID", "generation_contract.generative_operation", "Welcome must not imply validation and must prohibit premature discard."))

    inquiry = contract.get("open_ended_inquiry")
    if not isinstance(inquiry, dict) or inquiry.get("universal_acceptance") != "NO_ELEMENT_PRECLUDED_FROM_INVESTIGATION_IN_ADVANCE" or inquiry.get("infinite_welcome") != "NO_ARBITRARY_FINAL_EPISTEMIC_CEILING" or inquiry.get("discernment") != "WELCOME_DOES_NOT_ASSERT_TRUTH" or inquiry.get("absorption") != "INVESTIGATE_RELATE_AND_ASSIMILATE_INTO_POSSIBLE_NEW_FOUNDATIONS":
        findings.append(_finding("OPEN_INQUIRY_CONTRACT_INCOMPLETE", "generation_contract.open_ended_inquiry", "Universal acceptance, infinite welcome, discernment and absorption must remain distinct and explicit."))
    if not isinstance(inquiry, dict) or inquiry.get("runtime_execution_is_bounded") is not True or inquiry.get("continuation_requires_checkpoint_and_resources") is not True or inquiry.get("no_infinite_runtime_loop") is not True:
        findings.append(_finding("OPEN_INQUIRY_EXECUTION_BOUNDARY_INVALID", "generation_contract.open_ended_inquiry", "Epistemic openness must not create unbounded execution; require bounded runs and resumable checkpoints."))

    expected_stages = ["FOUNDATIONS", "PRINCIPLES", "LAWS", "SITUATED_RULES", "MECHANISMS", "MANIFESTATION", "FRUITS"]
    stages = contract.get("genealogy")
    if not isinstance(stages, list):
        stages = []
        findings.append(_finding("GENEALOGY_STAGES_REQUIRED", "generation_contract.genealogy", "Genealogy must be an ordered list of stages."))
    stage_ids = [item.get("id") for item in stages if isinstance(item, dict)]
    if stage_ids != expected_stages:
        findings.append(_finding("GENEALOGY_ORDER_INVALID", "generation_contract.genealogy", "Required order: foundations, principles, laws, situated rules, mechanisms, manifestation and fruits."))

    continuous_welcome = contract.get("continuous_welcome")
    reopen_triggers = continuous_welcome.get("reopen_triggers", []) if isinstance(continuous_welcome, dict) else []
    required_reopen_triggers = {"NEW_RELATION", "NEW_EVIDENCE", "NEW_EFFECT", "CONTRADICTION", "NEW_LIMIT"}
    if not isinstance(continuous_welcome, dict) or not isinstance(reopen_triggers, list) or not all(isinstance(value, str) for value in reopen_triggers) or continuous_welcome.get("active_through_all_stages") is not True or continuous_welcome.get("reopen_on_new_relations") is not True or continuous_welcome.get("reopen_on_new_evidence") is not True or continuous_welcome.get("reopen_on_new_effects") is not True or continuous_welcome.get("investigation_does_not_end_at_intake") is not True or continuous_welcome.get("accumulation_without_investigation_allowed") is not False or continuous_welcome.get("history_preserved") is not True or continuous_welcome.get("no_final_inquiry_closure") is not True or not required_reopen_triggers.issubset(set(reopen_triggers)):
        findings.append(_finding("CONTINUOUS_WELCOME_INCOMPLETE", "generation_contract.continuous_welcome", "Welcome must remain active and reopen inquiry on new relations, evidence, effects, contradictions and limits."))
    elif continuous_welcome.get("stage_refs") != expected_stages:
        findings.append(_finding("CONTINUOUS_WELCOME_STAGE_COVERAGE_INVALID", "generation_contract.continuous_welcome.stage_refs", "Continuous welcome must cover all seven genealogical stages in order."))

    knowledge_machine = contract.get("knowledge_state_machine")
    if not isinstance(knowledge_machine, dict) or knowledge_machine.get("states") != list(KNOWLEDGE_STATE_ORDER):
        findings.append(_finding("KNOWLEDGE_STATE_MACHINE_INCOMPLETE", "generation_contract.knowledge_state_machine", "The seven epistemic states must be explicit and ordered."))
    else:
        expected_transitions = [
            {"from": source, "to": target, "required_evidence": list(requirements)}
            for (source, target), requirements in KNOWLEDGE_TRANSITION_REQUIREMENTS.items()
        ]
        if knowledge_machine.get("state_meanings") != KNOWLEDGE_STATE_MEANINGS or knowledge_machine.get("transitions") != expected_transitions or knowledge_machine.get("no_skipped_states") is not True or knowledge_machine.get("validated_scope_bound") is not True or knowledge_machine.get("validation_does_not_imply_global_truth") is not True:
            findings.append(_finding("KNOWLEDGE_STATE_TRANSITIONS_INVALID", "generation_contract.knowledge_state_machine.transitions", "Each adjacent transition requires its exact evidence gate; validation remains scope-bound."))
        reopen_policy = knowledge_machine.get("reopening_policy")
        if not isinstance(reopen_policy, dict) or reopen_policy.get("allowed") is not True or reopen_policy.get("requires_reason") is not True or reopen_policy.get("requires_provenance") is not True or reopen_policy.get("history_policy") != "APPEND_ONLY":
            findings.append(_finding("KNOWLEDGE_STATE_REOPENING_POLICY_INVALID", "generation_contract.knowledge_state_machine.reopening_policy", "Reassessment must preserve history and require reason plus provenance."))


    collection_map = {
        "FOUNDATIONS": "foundations", "PRINCIPLES": "principles", "LAWS": "laws",
        "SITUATED_RULES": "situated_rules", "MECHANISMS": "mechanisms",
    }
    for index, stage in enumerate(stages):
        path = f"generation_contract.genealogy[{index}]"
        if not isinstance(stage, dict):
            findings.append(_finding("GENEALOGY_STAGE_INVALID", path, "Stage must be an object."))
            continue
        stage_id = stage.get("id")
        refs = stage.get("record_refs", [])
        if not isinstance(refs, list) or any(not isinstance(value, str) for value in refs):
            findings.append(_finding("GENEALOGY_STAGE_REFS_INVALID", f"{path}.record_refs", "Stage references must be a list of IDs."))
            refs = []
        collection = collection_map.get(stage_id) if isinstance(stage_id, str) else None
        if collection:
            valid_ids = {item.get("id") for item in registry.get(collection, []) if isinstance(item, dict)}
            if not refs or any(value not in valid_ids for value in refs):
                findings.append(_finding("GENEALOGY_STAGE_REF_UNRESOLVED", f"{path}.record_refs", f"Every reference must resolve in {collection}."))
        if stage_id == "MANIFESTATION" and stage.get("state") not in {"PROPOSED_NOT_IMPLEMENTED", "IMPLEMENTED_UNVERIFIED", "TESTED", "VALIDATED"}:
            findings.append(_finding("MANIFESTATION_STATE_INVALID", f"{path}.state", "Manifestation state must distinguish proposal, implementation and validation."))
        if stage_id == "FRUITS" and stage.get("fruit_ref") != fruit_ref:
            findings.append(_finding("GENEALOGY_FRUIT_REF_MISMATCH", f"{path}.fruit_ref", "Fruit stage must reference the distinct fruit identity."))

    expected_nuclei = set(EXPECTED_NUCLEI)
    participation = contract.get("stage_participation")
    if not isinstance(participation, list) or len(participation) != len(expected_stages):
        findings.append(_finding("TRIAD_PARTICIPATION_INCOMPLETE", "generation_contract.stage_participation", "Every genealogical stage must include all three dual nuclei."))
        participation = []
    seen_participation: set[str] = set()
    for index, item in enumerate(participation):
        path = f"generation_contract.stage_participation[{index}]"
        if not isinstance(item, dict):
            findings.append(_finding("TRIAD_PARTICIPATION_INVALID", path, "Participation record must be an object."))
            continue
        stage_id = item.get("stage_id")
        refs = item.get("nucleus_refs")
        if not isinstance(stage_id, str) or stage_id not in expected_stages or stage_id in seen_participation:
            findings.append(_finding("TRIAD_STAGE_ID_INVALID", f"{path}.stage_id", "Stage participation ID must be unique and known."))
        else:
            seen_participation.add(stage_id)
        if not isinstance(refs, list) or any(not isinstance(value, str) for value in refs) or set(refs) != expected_nuclei or len(refs) != 3:
            findings.append(_finding("TRIAD_NUCLEI_NOT_SIMULTANEOUS", f"{path}.nucleus_refs", "All three dual nuclei must remain present at every stage."))
        roles = item.get("roles")
        if not isinstance(roles, dict) or set(roles) != expected_nuclei or any(not isinstance(value, str) or not value.strip() for value in roles.values()):
            findings.append(_finding("TRIAD_STAGE_ROLES_INCOMPLETE", f"{path}.roles", "Each nucleus requires a distinct functional role at every stage."))

    gate = contract.get("golden_rule_gate")
    if not isinstance(gate, dict):
        findings.append(_finding("GOLDEN_RULE_GATE_REQUIRED", "generation_contract.golden_rule_gate", "The passage delimiter must be explicit."))
    else:
        rule_ref = gate.get("rule_ref")
        if rule_ref not in records or records.get(rule_ref, {}).get("id") != rule_ref:
            findings.append(_finding("GOLDEN_RULE_REF_UNRESOLVED", "generation_contract.golden_rule_gate.rule_ref", "Pause gate must reference a registered situated rule."))
        if gate.get("insufficient_support_action") != "PAUSE_AFFECTED_OPERATION" or gate.get("resume_point") != "SAME_CHECKPOINT_AFTER_REVIEW" or gate.get("bypass_allowed") is not False:
            findings.append(_finding("GOLDEN_RULE_GATE_BYPASS", "generation_contract.golden_rule_gate", "Insufficient support must pause the affected operation and resume from the same checkpoint; bypass is forbidden."))

    mechanism_refs = contract.get("mechanism_refs")
    if not isinstance(mechanism_refs, dict):
        findings.append(_finding("GENERATION_MECHANISMS_REQUIRED", "generation_contract.mechanism_refs", "Preventive and generative mechanisms must be distinguished."))
    else:
        valid_mechanisms = {item.get("id") for item in registry.get("mechanisms", []) if isinstance(item, dict)}
        for key in ("preventive", "generative"):
            values = mechanism_refs.get(key)
            if not isinstance(values, list) or not values or any(value not in valid_mechanisms for value in values):
                findings.append(_finding("GENERATION_MECHANISM_REF_INVALID", f"generation_contract.mechanism_refs.{key}", "Each mechanism category must resolve to registered mechanisms."))

    mechanism_audit = _validate_mechanism_recursivity_contract(contract.get("mechanism_recursivity"), registry, contract.get("mechanism_refs"))
    findings.extend(mechanism_audit["findings"])

    drndo = contract.get("drndo")
    if not isinstance(drndo, dict) or drndo.get("transversal") is not True or drndo.get("covers") != expected_stages or drndo.get("measurement_state") not in {"PROPOSED_NOT_MEASURED", "MEASURED_WITH_EVIDENCE"}:
        findings.append(_finding("DRNDO_NOT_TRANSVERSAL", "generation_contract.drndo", "DRNDO must traverse every stage and preserve its measurement boundary."))

    fruit = contract.get("fruit_relations")
    feedback_record = registry.get("fruit_feedback")
    expected_feedback_targets = feedback_record.get("feeds_back_to") if isinstance(feedback_record, dict) else None
    if not isinstance(fruit, dict) or fruit.get("fruit_is_relation") is not False or fruit.get("feedback_targets") != expected_feedback_targets:
        findings.append(_finding("FRUIT_RELATION_CONTRACT_INVALID", "generation_contract.fruit_relations", "Fruit must remain distinct from relation and preserve explicit feedback targets."))
    else:
        interactions = fruit.get("interactions")
        if not isinstance(interactions, list) or not interactions:
            findings.append(_finding("FRUIT_INTERACTIONS_REQUIRED", "generation_contract.fruit_relations.interactions", "Fruit-to-element and fruit-to-fruit interactions must be represented, even when unobserved."))
        else:
            interaction_targets: set[str] = set()
            expected_fruit_ref = feedback_record.get("fruit_ref") if isinstance(feedback_record, dict) else None
            for index, interaction in enumerate(interactions):
                interaction_path = f"generation_contract.fruit_relations.interactions[{index}]"
                if not isinstance(interaction, dict):
                    findings.append(_finding("FRUIT_INTERACTION_STATE_INVALID", interaction_path, "Each fruit interaction requires an object and explicit epistemic state."))
                    continue
                if interaction.get("status") not in {"NOT_OBSERVED", "HYPOTHESIS", "OBSERVED", "VALIDATED"}:
                    findings.append(_finding("FRUIT_INTERACTION_STATE_INVALID", interaction_path, "Each fruit interaction requires an explicit epistemic state."))
                if interaction.get("fruit_ref") != expected_fruit_ref:
                    findings.append(_finding("FRUIT_INTERACTION_SOURCE_MISMATCH", interaction_path + ".fruit_ref", "Every interaction must preserve the registered fruit identity."))
                target_ref = interaction.get("target_ref")
                if isinstance(target_ref, str) and target_ref.strip():
                    interaction_targets.add(target_ref)
            expected_target_set = {
                value for value in expected_feedback_targets
                if isinstance(value, str) and value.strip()
            } if isinstance(expected_feedback_targets, list) else set()
            missing_targets = expected_target_set - interaction_targets
            if missing_targets:
                findings.append(_finding(
                    "FRUIT_FEEDBACK_INTERACTION_COVERAGE_INCOMPLETE",
                    "generation_contract.fruit_relations.interactions",
                    "Every explicit feedback target requires a corresponding fruit interaction: " + ", ".join(sorted(missing_targets)) + ".",
                ))

    ladder = contract.get("jacob_ladder")
    if not isinstance(ladder, dict) or ladder.get("first_rung_id") != "JACOB-0001" or ladder.get("first_rung_label") != "Óvulo fecundado" or ladder.get("append_only") is not True or ladder.get("future_rungs_prefilled") is not False or ladder.get("revisit_without_reversal") is not True:
        findings.append(_finding("JACOB_LADDER_CUMULATIVE_CONTRACT_INVALID", "generation_contract.jacob_ladder", "Preserve the first symbolic rung, append-only growth and revisitation without reversing progression."))

    return {
        "valid": not findings,
        "stage_count": len(stage_ids),
        "continuous_welcome_stage_count": len(continuous_welcome.get("stage_refs", [])) if isinstance(continuous_welcome, dict) and isinstance(continuous_welcome.get("stage_refs"), list) else 0,
        "knowledge_transition_count": len(knowledge_machine.get("transitions", [])) if isinstance(knowledge_machine, dict) and isinstance(knowledge_machine.get("transitions"), list) else 0,
        "mechanism_audit_count": mechanism_audit["audited_mechanism_count"],
        "findings": findings,
    }

def _validate_causal_reciprocity_contract(contract: Any) -> dict[str, Any]:
    """Validate causal identity, feedback, participant self-audit and epistemic boundaries."""
    findings: list[dict[str, str]] = []
    path = "generation_contract.causal_reciprocity"
    if not isinstance(contract, dict):
        return {"valid": False, "cycle_count": 0, "findings": [_finding("CAUSAL_RECIPROCITY_REQUIRED", path, "Causal reciprocity contract must be an object.")]}
    if contract.get("schema_version") != "1.0.0":
        findings.append(_finding("CAUSAL_SCHEMA_UNSUPPORTED", f"{path}.schema_version", "Expected causal reciprocity schema 1.0.0."))
    triad = contract.get("causal_triad")
    expected_components = ["CONTEXT", "MECHANISM", "TIME", "CONTINUITY", "MANIFESTATION_CONDITIONS"]
    if not isinstance(triad, dict) or any(triad.get(key) != "DISTINCT" for key in ("cause_identity", "relation_identity", "effect_identity")) or triad.get("relation_components") != expected_components:
        findings.append(_finding("CAUSAL_TRIAD_IDENTITY_INVALID", f"{path}.causal_triad", "Cause, relation and effect must remain distinct; relation components must be explicit."))
    expected_chain = ["INITIAL_CONTEXT_CAUSE", "PARTICIPANT_INTERACTION_RELATION", "RESPONSE_EFFECT", "RETURNING_FEEDBACK_EFFECT", "NEXT_RESPONSE_CONDITIONS"]
    if contract.get("feedback_chain") != expected_chain:
        findings.append(_finding("CAUSAL_FEEDBACK_CHAIN_INVALID", f"{path}.feedback_chain", "Causal feedback chain is incomplete or out of order."))
    cycles = contract.get("causal_cycles")
    if not isinstance(cycles, list) or not cycles:
        findings.append(_finding("CAUSAL_CYCLES_REQUIRED", f"{path}.causal_cycles", "At least one causal-cycle template is required."))
        cycles = []
    for index, cycle in enumerate(cycles):
        item_path = f"{path}.causal_cycles[{index}]"
        if not isinstance(cycle, dict):
            findings.append(_finding("CAUSAL_CYCLE_INVALID", item_path, "Causal cycle must be an object."))
            continue
        if cycle.get("cause_ref") != "INITIAL_CONTEXT_CAUSE" or cycle.get("relation_ref") != "PARTICIPANT_INTERACTION_RELATION" or cycle.get("effect_ref") != "RESPONSE_EFFECT":
            findings.append(_finding("CAUSAL_CYCLE_REFERENCES_INVALID", item_path, "Cycle must preserve distinct cause, relation and effect references."))
        if cycle.get("feedback_target") != "NEXT_RESPONSE_CONDITIONS" or cycle.get("status") not in {"PROPOSED_NOT_OBSERVED", "OBSERVED", "TESTED", "VALIDATED"}:
            findings.append(_finding("CAUSAL_FEEDBACK_STATE_INVALID", item_path, "Feedback target and epistemic state must be explicit."))
        if cycle.get("single_deterministic_effect") is not False:
            findings.append(_finding("CAUSAL_DETERMINISM_ASSUMED", item_path, "The model must not assume one deterministic effect per cause."))
    expansion = contract.get("participatory_expansion")
    if not isinstance(expansion, dict) or expansion.get("participant_position") != "WITHIN_TRANSFORMING_REALITY" or expansion.get("participation_mode") != "FUNCTIONAL_AND_RELATIONAL" or expansion.get("cosmological_causation_claim") is not False or expansion.get("metaphysical_interpretation_is_separate") is not True:
        findings.append(_finding("PARTICIPATORY_EXPANSION_BOUNDARY_INVALID", f"{path}.participatory_expansion", "Participation must be represented as a functional/relational model perspective without asserting unsupported cosmological causation."))
    if not isinstance(expansion, dict) or expansion.get("feedback_changes_future_conditions") is not True or expansion.get("external_observer_assumption") is not False:
        findings.append(_finding("PARTICIPATORY_FEEDBACK_INCOMPLETE", f"{path}.participatory_expansion", "The model must represent feedback as changing future conditions and reject an exclusively external-observer framing."))
    participant = contract.get("participant_self_audit")
    if not isinstance(participant, dict) or any(participant.get(key) is not True for key in ("agent_is_participant", "response_is_effect", "audit_own_effects", "update_next_response_conditions")) or participant.get("subjective_consciousness_claim") is not False:
        findings.append(_finding("PARTICIPANT_SELF_AUDIT_INCOMPLETE", f"{path}.participant_self_audit", "Agent participation and response-effect audit are required without asserting subjective consciousness."))
    roles = contract.get("nucleus_roles")
    if not isinstance(roles, dict) or set(roles) != set(EXPECTED_NUCLEI) or any(not isinstance(value, str) or not value.strip() for value in roles.values()):
        findings.append(_finding("CAUSAL_NUCLEUS_ROLES_INCOMPLETE", f"{path}.nucleus_roles", "All three dual nuclei require explicit functional roles."))
    gate = contract.get("causal_evidence_gate")
    if not isinstance(gate, dict) or gate.get("insufficient_evidence_action") != "PAUSE_AFFECTED_CAUSAL_CLAIM" or gate.get("promote_unobserved_feedback") is not False or gate.get("require_provenance") is not True:
        findings.append(_finding("CAUSAL_EVIDENCE_GATE_INVALID", f"{path}.causal_evidence_gate", "Unobserved feedback cannot be promoted; pause unsupported claims and preserve provenance."))
    epistemic = contract.get("epistemic_boundaries")
    if not isinstance(epistemic, dict) or epistemic.get("causal_model_status") != "CONCEPTUAL_MODEL" or epistemic.get("metaphysical_purpose_status") != "METAPHYSICAL_PREMISE" or epistemic.get("cosmological_expansion_status") != "OBSERVATIONAL_SCIENCE_DISTINCT_FROM_INTERPRETATION":
        findings.append(_finding("CAUSAL_EPISTEMIC_BOUNDARIES_INVALID", f"{path}.epistemic_boundaries", "Keep causal model, metaphysical purpose and observational cosmology distinct."))
    return {"valid": not findings, "cycle_count": len(cycles), "findings": findings}







FOUNDATION_GENEALOGY_COVERAGE_STATES = {
    "COMPLETE", "REGISTERED_PARTIAL", "BLOCKED_SOURCE", "NOT_ASSESSED",
}
FOUNDATION_GENEALOGY_RELATION_STATES = {
    "PROPOSED_NOT_VALIDATED", "OBSERVED", "VALIDATED", "BLOCKED",
}


def _validate_recursive_foundation_registry(
    contract: Any,
    registry: dict[str, Any],
    records: dict[str, dict[str, Any]],
    id_collections: dict[str, str],
) -> dict[str, Any]:
    """Validate each foundation's own four-layer genealogy and dual-triune relations."""
    findings: list[dict[str, str]] = []
    path = "domain_registry.recursive_foundation_registry"
    foundations = {
        item.get("id"): item
        for item in registry.get("foundations", [])
        if isinstance(item, dict) and isinstance(item.get("id"), str)
    }
    expected_nuclei = set(EXPECTED_NUCLEI)
    expected_aspects = set().union(*EXPECTED_NUCLEI.values())
    expected_pairs = {
        frozenset((left, right))
        for index, left in enumerate(sorted(foundations))
        for right in sorted(foundations)[index + 1:]
    }

    if not isinstance(contract, dict):
        return {
            "valid": False, "record_count": 0, "relation_count": 0,
            "blocked_slot_count": 0,
            "findings": [_finding("FOUNDATION_GENEALOGY_REQUIRED", path,
                                  "Every registered foundation requires an explicit recursive genealogy record.")],
        }
    if contract.get("schema_version") != "1.0.0" or contract.get("registry_id") != "CCRO-FOUNDATION-GENEALOGY-001":
        findings.append(_finding("FOUNDATION_GENEALOGY_IDENTITY_INVALID", path,
                                 "Foundation genealogy requires its declared version and stable registry identity."))

    unresolved_slots = contract.get("unresolved_root_slots")
    expected_slots = [f"CORE-{index:02d}" for index in range(1, 14)]
    if (
        contract.get("coverage_state") != "PARTIAL_WITH_EXPLICIT_BLOCKERS"
        or unresolved_slots != expected_slots
    ):
        findings.append(_finding("FOUNDATION_ROOT_GAPS_NOT_EXPLICIT", f"{path}.unresolved_root_slots",
                                 "Unrecovered CORE-01..CORE-13 roots must remain explicit blockers; do not invent their identities."))

    required_layers = ["foundations", "principles", "laws", "situated_rules"]
    if contract.get("required_layers") != required_layers:
        findings.append(_finding("FOUNDATION_GENEALOGY_LAYER_ORDER_INVALID", f"{path}.required_layers",
                                 "Every foundation must declare its own foundations, principles, laws and situated rules in order."))

    entries = contract.get("records")
    if not isinstance(entries, list):
        entries = []
        findings.append(_finding("FOUNDATION_GENEALOGY_RECORDS_REQUIRED", f"{path}.records",
                                 "Foundation genealogy records must be a list."))
    by_foundation: dict[str, dict[str, Any]] = {}
    for index, entry in enumerate(entries):
        entry_path = f"{path}.records[{index}]"
        if not isinstance(entry, dict):
            findings.append(_finding("FOUNDATION_GENEALOGY_RECORD_INVALID", entry_path,
                                     "Each foundation genealogy record must be an object."))
            continue
        foundation_ref = entry.get("foundation_ref")
        if not isinstance(foundation_ref, str) or foundation_ref not in foundations:
            findings.append(_finding("FOUNDATION_GENEALOGY_FOUNDATION_UNRESOLVED", f"{entry_path}.foundation_ref",
                                     "Foundation genealogy must resolve to a registered foundation."))
            continue
        if foundation_ref in by_foundation:
            findings.append(_finding("FOUNDATION_GENEALOGY_DUPLICATED", f"{entry_path}.foundation_ref",
                                     "Each foundation must have exactly one genealogy record."))
        else:
            by_foundation[foundation_ref] = entry

        genealogy = entry.get("internal_genealogy")
        if not isinstance(genealogy, dict):
            findings.append(_finding("FOUNDATION_INTERNAL_GENEALOGY_REQUIRED", f"{entry_path}.internal_genealogy",
                                     "Each foundation must declare its own four genealogical layers."))
            continue
        for layer in required_layers:
            layer_path = f"{entry_path}.internal_genealogy.{layer}"
            layer_entry = genealogy.get(layer)
            if not isinstance(layer_entry, dict):
                findings.append(_finding("FOUNDATION_INTERNAL_LAYER_REQUIRED", layer_path,
                                         f"Internal {layer} layer must be explicit, even when its source is blocked."))
                continue
            refs = layer_entry.get("refs")
            if not isinstance(refs, list) or any(not isinstance(ref, str) or not ref for ref in refs):
                findings.append(_finding("FOUNDATION_INTERNAL_LAYER_REFS_INVALID", f"{layer_path}.refs",
                                         "Layer references must be a list of stable IDs."))
                refs = []
            if len(refs) != len(set(refs)):
                findings.append(_finding("FOUNDATION_INTERNAL_LAYER_DUPLICATE_REF", f"{layer_path}.refs",
                                         "A layer cannot repeat the same record reference."))
            expected_collection = {
                "foundations": "foundations",
                "principles": "principles",
                "laws": "laws",
                "situated_rules": "situated_rules",
            }[layer]
            for ref in refs:
                if id_collections.get(ref) != expected_collection:
                    findings.append(_finding("FOUNDATION_INTERNAL_LAYER_REF_UNRESOLVED", f"{layer_path}.refs",
                                             f"Reference {ref!r} does not resolve to {expected_collection}."))
            coverage = layer_entry.get("coverage_state")
            if coverage not in FOUNDATION_GENEALOGY_COVERAGE_STATES:
                findings.append(_finding("FOUNDATION_INTERNAL_COVERAGE_INVALID", f"{layer_path}.coverage_state",
                                         "Coverage must distinguish complete, partial, blocked-source and not-assessed states."))
            gaps = layer_entry.get("unresolved_slots")
            if not isinstance(gaps, list) or any(not isinstance(gap, str) or not gap.strip() for gap in gaps):
                findings.append(_finding("FOUNDATION_INTERNAL_GAPS_INVALID", f"{layer_path}.unresolved_slots",
                                         "Unresolved source slots must be explicit strings."))
                gaps = []
            if not refs and (coverage != "BLOCKED_SOURCE" or not gaps):
                findings.append(_finding("FOUNDATION_EMPTY_LAYER_WITHOUT_BLOCKER", layer_path,
                                         "An empty layer is permitted only when its source is explicitly blocked and the missing slots are named."))
            if refs and coverage == "BLOCKED_SOURCE":
                findings.append(_finding("FOUNDATION_REFERENCED_LAYER_MARKED_BLOCKED", layer_path,
                                         "A layer with resolved references cannot be classified as wholly source-blocked."))
            if coverage == "REGISTERED_PARTIAL" and not gaps:
                findings.append(_finding("FOUNDATION_PARTIAL_LAYER_WITHOUT_GAPS", layer_path,
                                         "A partial layer must name the unreconciled portion of its inventory."))

        topology = entry.get("relational_topology")
        if not isinstance(topology, dict):
            findings.append(_finding("FOUNDATION_DUAL_TRIUNE_TOPOLOGY_REQUIRED", f"{entry_path}.relational_topology",
                                     "Every foundation must declare its dual-triune relational topology."))
        else:
            for key, expected in (("nucleus_refs", expected_nuclei), ("dual_pair_refs", expected_nuclei),
                                  ("aspect_refs", expected_aspects)):
                value = topology.get(key)
                if not isinstance(value, list) or set(value) != expected or len(value) != len(expected):
                    findings.append(_finding("FOUNDATION_DUAL_TRIUNE_COVERAGE_INCOMPLETE", f"{entry_path}.relational_topology.{key}",
                                             f"{key} must preserve all {len(expected)} declared identities without substitution or omission."))
            for key in ("simultaneous", "preserve_pair_identity", "preserve_all_six_identities", "triune_participation"):
                if topology.get(key) is not True:
                    findings.append(_finding("FOUNDATION_RELATIONAL_INVARIANT_INVALID", f"{entry_path}.relational_topology.{key}",
                                             "Dual identity and simultaneous triune participation must remain explicit."))

        provenance = entry.get("provenance")
        if not isinstance(provenance, dict):
            findings.append(_finding("FOUNDATION_PROVENANCE_REQUIRED", f"{entry_path}.provenance",
                                     "Every foundation genealogy must retain source references and epistemic status."))
        else:
            source_refs = provenance.get("source_record_refs")
            if not isinstance(source_refs, list) or not source_refs or any(ref not in records for ref in source_refs):
                findings.append(_finding("FOUNDATION_PROVENANCE_REFS_INVALID", f"{entry_path}.provenance.source_record_refs",
                                         "Foundation genealogy provenance must resolve to existing domain records."))
            if provenance.get("epistemic_status") != foundations[foundation_ref].get("epistemic_status"):
                findings.append(_finding("FOUNDATION_EPISTEMIC_PROVENANCE_DRIFT", f"{entry_path}.provenance.epistemic_status",
                                         "The genealogy must preserve the foundation's declared epistemic status."))

        relation_refs = entry.get("relation_refs")
        if not isinstance(relation_refs, list) or any(not isinstance(ref, str) or not ref for ref in relation_refs):
            findings.append(_finding("FOUNDATION_RELATION_REFS_INVALID", f"{entry_path}.relation_refs",
                                     "Each foundation must declare its cross-foundation relation references."))

    if set(by_foundation) != set(foundations):
        missing = sorted(set(foundations) - set(by_foundation))
        extra = sorted(set(by_foundation) - set(foundations))
        findings.append(_finding("FOUNDATION_GENEALOGY_COVERAGE_INCOMPLETE", f"{path}.records",
                                 f"Every foundation requires one genealogy record; missing={missing}, extra={extra}."))

    # Containment is a finite acyclic reference graph; reciprocal relations are
    # stored separately and may be cyclic without creating recursive expansion.
    graph: dict[str, set[str]] = {key: set() for key in foundations}
    for foundation_ref, entry in by_foundation.items():
        genealogy = entry.get("internal_genealogy", {})
        layer = genealogy.get("foundations", {}) if isinstance(genealogy, dict) else {}
        refs = layer.get("refs", []) if isinstance(layer, dict) else []
        for ref in refs if isinstance(refs, list) else []:
            if ref in graph:
                graph[foundation_ref].add(ref)
                if ref == foundation_ref:
                    findings.append(_finding("FOUNDATION_CONTAINMENT_SELF_REFERENCE", f"{path}.records",
                                             "A foundation cannot contain itself as a child foundation."))
    visiting: set[str] = set()
    visited: set[str] = set()
    def visit(node: str) -> None:
        if node in visiting:
            findings.append(_finding("FOUNDATION_CONTAINMENT_CYCLE", f"{path}.records",
                                     "Foundation containment must be acyclic; reciprocal relations belong in cross_foundation_relations."))
            return
        if node in visited:
            return
        visiting.add(node)
        for child in graph.get(node, set()):
            visit(child)
        visiting.remove(node)
        visited.add(node)
    for node in graph:
        visit(node)

    relations = contract.get("cross_foundation_relations")
    if not isinstance(relations, list):
        relations = []
        findings.append(_finding("FOUNDATION_CROSS_RELATIONS_REQUIRED", f"{path}.cross_foundation_relations",
                                 "Cross-foundation relations must be explicit and separately identified."))
    relation_ids: set[str] = set()
    actual_pairs: set[frozenset[str]] = set()
    for index, relation in enumerate(relations):
        relation_path = f"{path}.cross_foundation_relations[{index}]"
        if not isinstance(relation, dict):
            findings.append(_finding("FOUNDATION_CROSS_RELATION_INVALID", relation_path,
                                     "Cross-foundation relation must be an object."))
            continue
        relation_id = relation.get("id")
        if not isinstance(relation_id, str) or not relation_id or relation_id in relation_ids:
            findings.append(_finding("FOUNDATION_CROSS_RELATION_ID_INVALID", f"{relation_path}.id",
                                     "Cross-foundation relation IDs must be unique and non-empty."))
        else:
            relation_ids.add(relation_id)
        left, right = relation.get("from_ref"), relation.get("to_ref")
        if left not in foundations or right not in foundations or left == right:
            findings.append(_finding("FOUNDATION_CROSS_RELATION_ENDPOINT_INVALID", relation_path,
                                     "Cross-foundation relations must connect two distinct registered foundations."))
        else:
            actual_pairs.add(frozenset((left, right)))
        if not isinstance(relation.get("relation_kind"), str) or not relation["relation_kind"].strip():
            findings.append(_finding("FOUNDATION_CROSS_RELATION_KIND_REQUIRED", f"{relation_path}.relation_kind",
                                     "Cross-foundation relation kind must be explicit."))
        if relation.get("reciprocal") is not True:
            findings.append(_finding("FOUNDATION_CROSS_RELATION_RECIPROCITY_REQUIRED", f"{relation_path}.reciprocal",
                                     "Foundation relations must preserve reciprocal participation."))
        if relation.get("status") not in FOUNDATION_GENEALOGY_RELATION_STATES:
            findings.append(_finding("FOUNDATION_CROSS_RELATION_STATUS_INVALID", f"{relation_path}.status",
                                     "Relation state must distinguish proposal, observation, validation and blocking."))
        if relation.get("epistemic_status") not in ALLOWED_DOMAIN_EPISTEMIC_STATES:
            findings.append(_finding("FOUNDATION_CROSS_RELATION_EPISTEMIC_STATUS_INVALID", f"{relation_path}.epistemic_status",
                                     "Cross-foundation relation epistemic status must remain explicit."))
    if actual_pairs != expected_pairs:
        findings.append(_finding("FOUNDATION_CROSS_RELATION_COVERAGE_INCOMPLETE", f"{path}.cross_foundation_relations",
                                 "Every pair of registered foundations must have an explicit relation; relation status may remain proposed."))

    for foundation_ref, entry in by_foundation.items():
        declared = entry.get("relation_refs", [])
        if isinstance(declared, list) and any(ref not in relation_ids for ref in declared):
            findings.append(_finding("FOUNDATION_RELATION_REF_UNRESOLVED", f"{path}.records",
                                     f"Foundation {foundation_ref} references an unregistered cross-foundation relation."))

    return {
        "valid": not findings,
        "record_count": len(by_foundation),
        "relation_count": len(relation_ids),
        "blocked_slot_count": len(unresolved_slots) if isinstance(unresolved_slots, list) else 0,
        "findings": findings,
    }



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
    full_model_requires_genealogy = (
        registry.get("recursive_foundation_registry") is not None
        or (isinstance(model, dict) and model.get("record_id") == "CCRO-RELATIONAL-CORE-001")
    )
    if full_model_requires_genealogy:
        foundation_genealogy_result = _validate_recursive_foundation_registry(
            registry.get("recursive_foundation_registry"), registry, records, ids
        )
        findings.extend(foundation_genealogy_result["findings"])
    else:
        # Component fixtures may validate the four base layers independently.
        # The full canonical model is still required to carry the recursive registry.
        foundation_genealogy_result = {
            "valid": True, "record_count": 0, "relation_count": 0,
            "blocked_slot_count": 0, "findings": [],
        }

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

    generation_contract = registry.get("generation_contract")
    if generation_contract is not None:
        generation_result = _validate_generation_contract(generation_contract, registry, records, fruit_feedback_ref)
        findings.extend(generation_result["findings"])
        causal_result = _validate_causal_reciprocity_contract(generation_contract.get("causal_reciprocity"))
        findings.extend(causal_result["findings"])
    else:
        generation_result = {"valid": True, "stage_count": 0, "continuous_welcome_stage_count": 0, "knowledge_transition_count": 0, "mechanism_audit_count": 0, "findings": []}
        causal_result = {"valid": True, "cycle_count": 0, "findings": []}

    return {
        "valid": not findings,
        "counts": {
            "foundations": len(foundation_ids),
            "principles": len(principle_ids),
            "laws": len(law_ids),
            "situated_rules": len(rule_ids),
            "mechanisms": len(mechanism_ids),
            "foundation_genealogy_records": foundation_genealogy_result["record_count"],
            "foundation_cross_relations": foundation_genealogy_result["relation_count"],
            "foundation_blocked_root_slots": foundation_genealogy_result["blocked_slot_count"],
            "layer_relations": len(layer_relation_ids),
            "generation_stages": generation_result["stage_count"],
            "continuous_welcome_stages": generation_result.get("continuous_welcome_stage_count", 0),
            "knowledge_state_transitions": generation_result.get("knowledge_transition_count", 0),
            "audited_mechanisms": generation_result.get("mechanism_audit_count", 0),
            "causal_cycles": causal_result["cycle_count"],
        },
        "findings": findings,
    }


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


"""Recursive dual-polarity / triune-cycle contracts for the canonical CC–RO relational core.

Extends the existing six-identity, three-dual-nucleus model. No second relation
engine is created. Relational cycles are allowed; containment nesting is acyclic.
"""
from itertools import product
from typing import Any, Mapping

TEMPORAL_AXIS = ("PAST", "PRESENT", "FUTURE")
SPATIAL_AXIS = ("HEIGHT", "LENGTH", "DEPTH")
PROCESS_AXIS = ("BEGINNING", "MIDDLE", "END")
TRIUNE_MODES = ("CREATE", "PRESERVE", "TRANSFORM")
DUAL_DIRECTIONS = ("A_TO_B", "B_TO_A")


def enumerate_3x3x3_cells() -> list[dict[str, str]]:
    """Return 27 coordinate cells; this is a finite frame, not an exhaustive ontology."""
    return [
        {"temporal": t, "spatial": s, "process": p}
        for t, s, p in product(TEMPORAL_AXIS, SPATIAL_AXIS, PROCESS_AXIS)
    ]


def _cycle_finding(code: str, path: str, detail: str, severity: str = "ERROR") -> dict[str, str]:
    return {"code": code, "path": path, "detail": detail, "severity": severity}


def _cycle_text(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _validate_perspective_exchange(exchange: Any) -> dict[str, Any]:
    """Validate reciprocal exchange without collapsing or prematurely promoting perspectives."""
    findings: list[dict[str, str]] = []
    path = "perspective_exchange"
    if not isinstance(exchange, Mapping):
        return {"valid": False, "findings": [_cycle_finding(
            "PERSPECTIVE_EXCHANGE_REQUIRED", path,
            "A perspective-comparison cycle requires an explicit exchange record.",
        )]}

    if exchange.get("proposal_status") != "PROPOSED_NOT_CANONIZED":
        findings.append(_cycle_finding(
            "PERSPECTIVE_PROPOSAL_PREMATURELY_CANONIZED", path + ".proposal_status",
            "The exchange remains a proposal until historical reconciliation and evidence-backed review.",
        ))
    scope_relation = exchange.get("scope_relation")
    if not isinstance(scope_relation, str) or scope_relation not in {"NESTED", "PARTIAL_OVERLAP", "INCOMPARABLE", "UNASSESSED"}:
        findings.append(_cycle_finding(
            "PERSPECTIVE_SCOPE_RELATION_INVALID", path + ".scope_relation",
            "Scope relation must be explicit without assuming that every pair is hierarchically comparable.",
        ))

    perspectives = exchange.get("perspectives")
    perspective_ids: list[str] = []
    if not isinstance(perspectives, list) or len(perspectives) != 2:
        findings.append(_cycle_finding(
            "PERSPECTIVE_PAIR_REQUIRED", path + ".perspectives",
            "A pairwise comparison requires exactly two separately identified perspectives.",
        ))
        perspectives = perspectives if isinstance(perspectives, list) else []
    required_text = ("id", "origin_ref", "context", "scope")
    required_lists = ("foundation_refs", "claim_refs", "evidence_refs", "limitations", "unknowns")
    allowed_relative_scopes = {"NARROWER", "BROADER", "INCOMPARABLE"}
    for index, perspective in enumerate(perspectives):
        item_path = path + ".perspectives[" + str(index) + "]"
        if not isinstance(perspective, Mapping):
            findings.append(_cycle_finding(
                "PERSPECTIVE_RECORD_INVALID", item_path,
                "Perspective entries must be objects; malformed entries are rejected without exceptions.",
            ))
            continue
        for key in required_text:
            if not _cycle_text(perspective.get(key)):
                findings.append(_cycle_finding(
                    "PERSPECTIVE_FIELD_REQUIRED", item_path + "." + key,
                    key + " must be a non-empty string.",
                ))
        pid = perspective.get("id")
        if _cycle_text(pid):
            perspective_ids.append(pid)
        relative_scope = perspective.get("relative_scope")
        if not isinstance(relative_scope, str) or relative_scope not in allowed_relative_scopes:
            findings.append(_cycle_finding(
                "PERSPECTIVE_RELATIVE_SCOPE_INVALID", item_path + ".relative_scope",
                "Relative scope must be NARROWER, BROADER or INCOMPARABLE.",
            ))
        epistemic_status = perspective.get("epistemic_status")
        if not isinstance(epistemic_status, str) or epistemic_status not in ALLOWED_DOMAIN_EPISTEMIC_STATES:
            findings.append(_cycle_finding(
                "PERSPECTIVE_EPISTEMIC_STATUS_INVALID", item_path + ".epistemic_status",
                "Perspective epistemic status must use an explicit domain state.",
            ))
        for key in required_lists:
            values = perspective.get(key)
            if not isinstance(values, list) or any(not isinstance(value, str) or not value.strip() for value in values):
                findings.append(_cycle_finding(
                    "PERSPECTIVE_LIST_INVALID", item_path + "." + key,
                    key + " must be an array of non-empty strings; an empty array is explicit, not missing.",
                ))
    if len(perspective_ids) != len(set(perspective_ids)):
        findings.append(_cycle_finding(
            "PERSPECTIVE_IDENTITIES_COLLAPSED", path + ".perspectives",
            "The two perspectives must retain distinct stable identities.",
        ))
    if exchange.get("scope_relation") == "NESTED":
        scopes = [item.get("relative_scope") for item in perspectives if isinstance(item, Mapping) and isinstance(item.get("relative_scope"), str)]
        if set(scopes) != {"NARROWER", "BROADER"}:
            findings.append(_cycle_finding(
                "NESTED_PERSPECTIVE_ORDER_UNRESOLVED", path + ".perspectives",
                "A nested comparison must identify one narrower and one broader perspective.",
            ))

    for key, expected in (
        ("preserve_both_identities", True),
        ("discard_before_investigation", False),
        ("automatic_equivalence", False),
        ("automatic_merge", False),
        ("feedback_updates_both", True),
    ):
        if exchange.get(key) is not expected:
            findings.append(_cycle_finding(
                "PERSPECTIVE_RECIPROCITY_POLICY_INVALID", path + "." + key,
                "Perspective exchange must preserve identity, avoid premature discard/equivalence/merge and update both directions.",
            ))

    comparison = exchange.get("comparison")
    if not isinstance(comparison, Mapping):
        findings.append(_cycle_finding(
            "PERSPECTIVE_COMPARISON_REQUIRED", path + ".comparison",
            "Both directional assessments are required.",
        ))
        comparison = {}
    for direction in ("A_TO_B", "B_TO_A"):
        item = comparison.get(direction)
        item_path = path + ".comparison." + direction
        if not isinstance(item, Mapping):
            findings.append(_cycle_finding(
                "PERSPECTIVE_DIRECTION_ASSESSMENT_REQUIRED", item_path,
                "Each direction must be assessed or explicitly marked not applicable with a reason.",
            ))
            continue
        status = item.get("status")
        if not isinstance(status, str) or status not in {"ASSESSED", "NOT_APPLICABLE_WITH_REASON"}:
            findings.append(_cycle_finding(
                "PERSPECTIVE_DIRECTION_STATUS_INVALID", item_path + ".status",
                "Directional status must be ASSESSED or NOT_APPLICABLE_WITH_REASON.",
            ))
        if status == "ASSESSED" and not _cycle_text(item.get("result")):
            findings.append(_cycle_finding(
                "PERSPECTIVE_ASSESSMENT_RESULT_REQUIRED", item_path + ".result",
                "An assessed direction requires an explicit result, including when it finds no new contribution.",
            ))
        if status == "NOT_APPLICABLE_WITH_REASON" and not _cycle_text(item.get("reason")):
            findings.append(_cycle_finding(
                "PERSPECTIVE_NOT_APPLICABLE_REASON_REQUIRED", item_path + ".reason",
                "A non-applicable direction requires a reason.",
            ))
        for key in (
            "new_observations", "candidate_foundation_refs", "candidate_principle_refs",
            "candidate_law_refs", "candidate_rule_refs", "candidate_affected_rung_refs",
        ):
            values = item.get(key)
            if not isinstance(values, list) or any(not isinstance(value, str) or not value.strip() for value in values):
                findings.append(_cycle_finding(
                    "PERSPECTIVE_ASSESSMENT_LIST_INVALID", item_path + "." + key,
                    key + " must be an explicit array of non-empty strings.",
                ))

    if not _cycle_text(exchange.get("fruit_ref")):
        findings.append(_cycle_finding(
            "PERSPECTIVE_THIRD_ELEMENT_REQUIRED", path + ".fruit_ref",
            "The relation must reserve an independent third-element/fruit identity.",
        ))
    fruit_status = exchange.get("fruit_status")
    if not isinstance(fruit_status, str) or fruit_status not in ALLOWED_FRUIT_STATUSES:
        findings.append(_cycle_finding(
            "PERSPECTIVE_FRUIT_STATUS_INVALID", path + ".fruit_status",
            "Fruit status must distinguish hypothesis, observation, validation and non-observation.",
        ))
    fruit_evidence = exchange.get("fruit_evidence_refs")
    if not isinstance(fruit_evidence, list) or any(not isinstance(value, str) or not value.strip() for value in fruit_evidence):
        findings.append(_cycle_finding(
            "PERSPECTIVE_FRUIT_EVIDENCE_INVALID", path + ".fruit_evidence_refs",
            "Fruit evidence references must be an explicit array of non-empty strings.",
        ))
    elif fruit_status == "VALIDATED" and not fruit_evidence:
        findings.append(_cycle_finding(
            "PERSPECTIVE_VALIDATED_FRUIT_WITHOUT_EVIDENCE", path + ".fruit_evidence_refs",
            "A validated fruit requires evidence references.",
        ))
    provenance = exchange.get("provenance_refs")
    if not isinstance(provenance, list) or not provenance or any(not isinstance(value, str) or not value.strip() for value in provenance):
        findings.append(_cycle_finding(
            "PERSPECTIVE_PROVENANCE_REQUIRED", path + ".provenance_refs",
            "Perspective comparison requires source provenance.",
        ))
    errors = [item for item in findings if item["severity"] == "ERROR"]
    return {"valid": not errors, "error_count": len(errors), "findings": findings}


def validate_dual_triad_cycle(cycle: Any, max_depth: int = 64) -> dict[str, Any]:
    """Validate two distinct poles, their first-class relation and three simultaneous modes."""
    findings: list[dict[str, str]] = []
    if not isinstance(max_depth, int) or isinstance(max_depth, bool) or max_depth < 1:
        return {"valid": False, "findings": [_cycle_finding("MAX_DEPTH_INVALID", "max_depth", "Maximum recursion depth must be a positive integer.")], "cell_count": 27}
    if not isinstance(cycle, Mapping):
        return {"valid": False, "findings": [_cycle_finding("CYCLE_NOT_OBJECT", "cycle", "Cycle must be an object.")], "cell_count": 0}
    for key in ("id", "scale", "domain"):
        if not _cycle_text(cycle.get(key)):
            findings.append(_cycle_finding("CYCLE_FIELD_REQUIRED", key, key + " must be a non-empty string."))
    if cycle.get("simultaneous") is not True:
        findings.append(_cycle_finding("TRIUNE_NOT_SIMULTANEOUS", "simultaneous", "Create, preserve and transform coexist in the same cycle."))
    depth = cycle.get("depth", 0)
    if not isinstance(depth, int) or isinstance(depth, bool) or depth < 0 or depth > max_depth:
        findings.append(_cycle_finding("CYCLE_DEPTH_OUT_OF_BOUNDS", "depth", "Depth must be an integer within the configured recursion bound."))

    poles = cycle.get("poles")
    pole_ids: list[str] = []
    if not isinstance(poles, list) or len(poles) != 2:
        findings.append(_cycle_finding("DUAL_POLES_REQUIRED", "poles", "A dual cycle requires exactly two distinct poles."))
    else:
        for i, pole in enumerate(poles):
            path = "poles[" + str(i) + "]"
            if not isinstance(pole, Mapping):
                findings.append(_cycle_finding("DUAL_POLE_INVALID", path, "Pole must be an object."))
                continue
            pid = pole.get("id")
            if not _cycle_text(pid):
                findings.append(_cycle_finding("DUAL_POLE_ID_REQUIRED", path + ".id", "Stable pole identity is required."))
            else:
                pole_ids.append(pid)
            if not _cycle_text(pole.get("identity_ref")):
                findings.append(_cycle_finding("DUAL_POLE_IDENTITY_REF_REQUIRED", path + ".identity_ref", "Pole must resolve to an identity or source-backed pending reference."))
            if not _cycle_text(pole.get("role")):
                findings.append(_cycle_finding("DUAL_POLE_ROLE_REQUIRED", path + ".role", "Pole role must be contextual and explicit."))
    if len(pole_ids) == 2 and pole_ids[0] == pole_ids[1]:
        findings.append(_cycle_finding("DUAL_POLES_NOT_DISTINCT", "poles", "The poles must retain distinct identities."))

    relation = cycle.get("relation")
    if not isinstance(relation, Mapping):
        findings.append(_cycle_finding("RELATION_REQUIRED", "relation", "Relation is a first-class part of 3×1."))
    else:
        if not _cycle_text(relation.get("id")):
            findings.append(_cycle_finding("RELATION_ID_REQUIRED", "relation.id", "Relation needs its own stable identity."))
        if not _cycle_text(relation.get("kind")):
            findings.append(_cycle_finding("RELATION_KIND_REQUIRED", "relation.kind", "Relation kind must be explicit."))
        directions = relation.get("directions")
        pattern = relation.get("interaction_pattern", "RECIPROCAL")
        allowed_patterns = {"RECIPROCAL", "A_TO_B", "B_TO_A", "ASYMMETRIC_WITH_FEEDBACK", "OBSERVATIONAL_WITH_FEEDBACK", "PROPOSED"}
        valid_directions = isinstance(directions, list) and bool(directions) and all(isinstance(x, str) and x in DUAL_DIRECTIONS for x in directions)
        if not valid_directions:
            findings.append(_cycle_finding("RELATION_DIRECTIONS_INVALID", "relation.directions", "At least one valid influence direction is required."))
        elif pattern not in allowed_patterns:
            findings.append(_cycle_finding("RELATION_INTERACTION_PATTERN_INVALID", "relation.interaction_pattern", "Interaction pattern must be explicitly supported."))
        elif pattern == "RECIPROCAL" and set(directions) != set(DUAL_DIRECTIONS):
            findings.append(_cycle_finding("RECIPROCAL_DIRECTIONS_REQUIRED", "relation.directions", "RECIPROCAL pattern requires both directions; asymmetric patterns may use one direction with feedback."))
        elif pattern == "A_TO_B" and set(directions) != {"A_TO_B"}:
            findings.append(_cycle_finding("RELATION_DIRECTION_PATTERN_MISMATCH", "relation.directions", "A_TO_B pattern must declare only A_TO_B."))
        elif pattern == "B_TO_A" and set(directions) != {"B_TO_A"}:
            findings.append(_cycle_finding("RELATION_DIRECTION_PATTERN_MISMATCH", "relation.directions", "B_TO_A pattern must declare only B_TO_A."))
        feedback_state = relation.get("feedback_state")
        if feedback_state is not None and feedback_state not in {"PENDING_OWNER_REVIEW", "PROPOSED_NOT_IMPLEMENTED", "DELAYED_FEEDBACK", "OBSERVATIONAL_FEEDBACK", "OBSERVED"}:
            findings.append(_cycle_finding("RELATION_FEEDBACK_STATE_INVALID", "relation.feedback_state", "Feedback state must use a supported evidence state."))
        if relation.get("feedback_enabled") is not True:
            findings.append(_cycle_finding("RELATIONAL_FEEDBACK_REQUIRED", "relation.feedback_enabled", "A bounded feedback path is required."))
        if not _cycle_text(relation.get("fruit_ref")):
            findings.append(_cycle_finding("RELATIONAL_FRUIT_REF_REQUIRED", "relation.fruit_ref", "Reserve an independent fruit identity, even when not observed."))

    modes = cycle.get("triune_modes")
    mode_ids: set[str] = set()
    if not isinstance(modes, list):
        findings.append(_cycle_finding("TRIUNE_MODES_REQUIRED", "triune_modes", "Triune modes must be an array."))
    else:
        for i, mode in enumerate(modes):
            path = "triune_modes[" + str(i) + "]"
            if not isinstance(mode, Mapping):
                findings.append(_cycle_finding("TRIUNE_MODE_INVALID", path, "Mode must be an object."))
                continue
            mode_id = mode.get("mode")
            if mode_id not in TRIUNE_MODES:
                findings.append(_cycle_finding("TRIUNE_MODE_UNKNOWN", path + ".mode", "Only CREATE, PRESERVE and TRANSFORM are canonical modes."))
            else:
                mode_ids.add(mode_id)
            if mode.get("simultaneous") is not True:
                findings.append(_cycle_finding("TRIUNE_MODE_NOT_SIMULTANEOUS", path + ".simultaneous", "Each mode participates simultaneously, not as an exclusive phase."))
            if not _cycle_text(mode.get("mechanism_ref")):
                findings.append(_cycle_finding("TRIUNE_MECHANISM_REF_REQUIRED", path + ".mechanism_ref", "Mode must reference an owner mechanism or explicit pending slot."))
        if mode_ids != set(TRIUNE_MODES):
            findings.append(_cycle_finding("TRIUNE_MODE_SET_INCOMPLETE", "triune_modes", "All three simultaneous modes are required as a set."))

    axes = cycle.get("axes")
    expected = {"temporal": set(TEMPORAL_AXIS), "spatial": set(SPATIAL_AXIS), "process": set(PROCESS_AXIS)}
    if not isinstance(axes, Mapping):
        findings.append(_cycle_finding("THREE_AXES_REQUIRED", "axes", "Temporal, spatial and process axes are required."))
    else:
        for axis, values in expected.items():
            actual = axes.get(axis)
            if not isinstance(actual, list) or any(not isinstance(x, str) for x in actual) or set(actual) != values:
                findings.append(_cycle_finding("AXIS_FRAME_INVALID", "axes." + axis, "Axis must preserve its canonical three coordinates."))

    perspective_exchange_valid: bool | None = None
    if cycle.get("domain") == "perspective_comparison":
        exchange = cycle.get("perspective_exchange")
        perspective_result = _validate_perspective_exchange(exchange)
        perspective_exchange_valid = perspective_result["valid"]
        findings.extend(
            {**item, "path": "perspective_exchange." + item["path"]}
            for item in perspective_result["findings"]
        )
        if isinstance(exchange, Mapping):
            perspectives = exchange.get("perspectives")
            poles = cycle.get("poles")
            if isinstance(perspectives, list) and len(perspectives) == 2 and all(isinstance(item, Mapping) for item in perspectives):
                perspective_ids = [item.get("id") for item in perspectives]
                pole_ids = [item.get("id") for item in poles] if isinstance(poles, list) and all(isinstance(item, Mapping) for item in poles) else []
                if all(_cycle_text(value) for value in perspective_ids) and perspective_ids != pole_ids:
                    findings.append(_cycle_finding(
                        "PERSPECTIVE_POLE_IDENTITY_MISMATCH", "perspective_exchange.perspectives",
                        "Perspective A/B identities must match the dual-cycle pole order A/B.",
                    ))
                origins = [item.get("origin_ref") for item in perspectives]
                provenance = exchange.get("provenance_refs")
                if all(_cycle_text(value) for value in origins) and isinstance(provenance, list) and not set(origins).issubset(set(value for value in provenance if isinstance(value, str))):
                    findings.append(_cycle_finding(
                        "PERSPECTIVE_ORIGIN_PROVENANCE_INCOMPLETE", "perspective_exchange.provenance_refs",
                        "Provenance must include the origin of both perspectives.",
                    ))
            relation = cycle.get("relation")
            if isinstance(relation, Mapping):
                directions = relation.get("directions")
                if not isinstance(directions, list) or set(value for value in directions if isinstance(value, str)) != set(DUAL_DIRECTIONS):
                    findings.append(_cycle_finding(
                        "PERSPECTIVE_RELATION_NOT_RECIPROCAL", "relation.directions",
                        "A perspective-comparison relation must preserve both A_TO_B and B_TO_A directions.",
                    ))
                if relation.get("fruit_ref") != exchange.get("fruit_ref"):
                    findings.append(_cycle_finding(
                        "PERSPECTIVE_THIRD_ELEMENT_REF_MISMATCH", "perspective_exchange.fruit_ref",
                        "The perspective relation and dual-cycle relation must reference the same third element.",
                    ))
    elif "perspective_exchange" in cycle:
        findings.append(_cycle_finding(
            "PERSPECTIVE_DOMAIN_MISMATCH", "perspective_exchange",
            "Perspective exchange metadata is only accepted on a perspective_comparison cycle.",
        ))

    coordinates = cycle.get("active_coordinates", [])
    if not isinstance(coordinates, list):
        findings.append(_cycle_finding("ACTIVE_COORDINATES_INVALID", "active_coordinates", "Active coordinates must be an array."))
    else:
        for i, item in enumerate(coordinates):
            if not isinstance(item, Mapping) or any(not isinstance(item.get(k), str) or item.get(k) not in expected[k] for k in expected):
                findings.append(_cycle_finding("ACTIVE_COORDINATE_OUT_OF_FRAME", "active_coordinates[" + str(i) + "]", "Coordinate must resolve on all three axes."))
    if not isinstance(cycle.get("nested_cycle_refs", []), list):
        findings.append(_cycle_finding("NESTED_CYCLE_REFS_INVALID", "nested_cycle_refs", "Nested cycle references must be an array."))
    if not _cycle_text(cycle.get("epistemic_status")):
        findings.append(_cycle_finding("CYCLE_EPISTEMIC_STATUS_REQUIRED", "epistemic_status", "Epistemic status must be explicit."))
    errors = [x for x in findings if x["severity"] == "ERROR"]
    return {"valid": not errors, "error_count": len(errors), "warning_count": len(findings)-len(errors), "findings": findings, "cell_count": 27, "perspective_exchange_valid": perspective_exchange_valid}


def validate_dual_triad_fabric(fabric: Any, max_depth: int = 64) -> dict[str, Any]:
    """Validate Trimurti center, all nine owners and nested cycles; allow relational feedback loops."""
    findings: list[dict[str, str]] = []
    if not isinstance(max_depth, int) or isinstance(max_depth, bool) or max_depth < 1:
        return {"valid": False, "findings": [_cycle_finding("MAX_DEPTH_INVALID", "max_depth", "Maximum recursion depth must be a positive integer.")], "cycle_count": 0}
    if not isinstance(fabric, Mapping):
        return {"valid": False, "findings": [_cycle_finding("FABRIC_NOT_OBJECT", "fabric", "Fabric must be an object.")], "cycle_count": 0}
    expected_nuclei = {"BRAHMA_SARASWATI", "VISHNU_LAKSHMI", "SHIVA_SHAKTI"}
    expected_ids = {"BRAHMA", "SARASWATI", "VISHNU", "LAKSHMI", "SHIVA", "SHAKTI"}
    center = fabric.get("center", fabric.get("central_core"))
    if not isinstance(center, Mapping):
        findings.append(_cycle_finding("TRIMURTI_CENTER_REQUIRED", "center", "Central Trimurti model is required."))
    else:
        if center.get("simultaneous") is not True:
            findings.append(_cycle_finding("TRIMURTI_CENTER_NOT_SIMULTANEOUS", "center.simultaneous", "Three dual nuclei participate simultaneously."))
        nucleus_refs = center.get("nucleus_refs", [])
        if not isinstance(nucleus_refs, list) or any(not isinstance(x, str) for x in nucleus_refs) or set(nucleus_refs) != expected_nuclei:
            findings.append(_cycle_finding("TRIMURTI_NUCLEI_INCOMPLETE", "center.nucleus_refs", "Three canonical dual nuclei must be preserved."))
        identity_refs = center.get("identity_refs", [])
        if not isinstance(identity_refs, list) or any(not isinstance(x, str) for x in identity_refs) or set(identity_refs) != expected_ids:
            findings.append(_cycle_finding("TRIMURTI_IDENTITIES_INCOMPLETE", "center.identity_refs", "All six identities must remain distinct."))

    required = {"N01","N02","N03","N04","N05","N06","N07","SARA","CCRO"}
    profiles = fabric.get("nucleus_profiles")
    owners: set[str] = set()
    if not isinstance(profiles, list):
        findings.append(_cycle_finding("NUCLEUS_PROFILES_REQUIRED", "nucleus_profiles", "All nucleus profiles are required."))
        profiles = []
    for i, profile in enumerate(profiles):
        path = "nucleus_profiles[" + str(i) + "]"
        if not isinstance(profile, Mapping):
            findings.append(_cycle_finding("NUCLEUS_PROFILE_INVALID", path, "Profile must be an object."))
            continue
        owner = profile.get("owner")
        if not _cycle_text(owner):
            findings.append(_cycle_finding("NUCLEUS_OWNER_REQUIRED", path + ".owner", "Owner is required."))
        elif owner in owners:
            findings.append(_cycle_finding("NUCLEUS_OWNER_DUPLICATE", path + ".owner", "Owner must appear once."))
        else:
            owners.add(owner)
        if not _cycle_text(profile.get("repository")):
            findings.append(_cycle_finding("NUCLEUS_REPOSITORY_REQUIRED", path + ".repository", "Repository is required."))
        if profile.get("pair_inventory_state") not in {"SOURCE_REVIEW_PENDING","PARTIALLY_MAPPED","SOURCE_VERIFIED"}:
            findings.append(_cycle_finding("PAIR_INVENTORY_STATE_INVALID", path + ".pair_inventory_state", "Pair inventory evidence state is required."))
        if not isinstance(profile.get("dual_pairs"), list):
            findings.append(_cycle_finding("DUAL_PAIR_INVENTORY_INVALID", path + ".dual_pairs", "Do not infer missing pairs."))
        if profile.get("center_relation") != "RADIAL_FEDERATED_SPOKE":
            findings.append(_cycle_finding("CENTER_RELATION_INVALID", path + ".center_relation", "Each nucleus is a federated spoke."))
        if profile.get("ownership_transfer") is not False:
            findings.append(_cycle_finding("OWNERSHIP_TRANSFER_FORBIDDEN", path + ".ownership_transfer", "Center cannot absorb native ownership."))
    for missing in sorted(required - owners):
        findings.append(_cycle_finding("NUCLEUS_PROFILE_MISSING", "nucleus_profiles", "Missing owner: " + missing))

    cycles = fabric.get("cycles")
    if not isinstance(cycles, list):
        findings.append(_cycle_finding("CYCLE_COLLECTION_REQUIRED", "cycles", "Cycle collection is required."))
        cycles = []
    by_id: dict[str, Mapping[str, Any]] = {}
    for i, cycle in enumerate(cycles):
        result = validate_dual_triad_cycle(cycle, max_depth)
        findings.extend({**item, "path": "cycles[" + str(i) + "]." + item["path"]} for item in result["findings"])
        if isinstance(cycle, Mapping) and _cycle_text(cycle.get("id")):
            cid = cycle["id"]
            if cid in by_id:
                findings.append(_cycle_finding("CYCLE_ID_DUPLICATE", "cycles[" + str(i) + "].id", "Cycle IDs must be unique."))
            by_id[cid] = cycle

    parents: dict[str, str] = {}
    for cid, cycle in by_id.items():
        parent = cycle.get("parent_cycle_ref")
        if parent is not None:
            if not isinstance(parent, str) or parent not in by_id:
                findings.append(_cycle_finding("PARENT_CYCLE_UNRESOLVED", cid + ".parent_cycle_ref", "Parent reference must be a resolvable cycle ID."))
            else:
                parents[cid] = parent
        children = cycle.get("nested_cycle_refs", [])
        if isinstance(children, list):
            for child in children:
                if not isinstance(child, str) or child not in by_id:
                    findings.append(_cycle_finding("NESTED_CYCLE_UNRESOLVED", cid + ".nested_cycle_refs", "Child reference must resolve to a cycle ID."))
                elif by_id[child].get("parent_cycle_ref") != cid:
                    findings.append(_cycle_finding("NESTED_CYCLE_PARENT_MISMATCH", cid + ".nested_cycle_refs", "Child must point back to its parent."))

    for start in by_id:
        seen: set[str] = set()
        current = start
        depth = 0
        while current in parents:
            if current in seen:
                findings.append(_cycle_finding("CONTAINMENT_CYCLE_FORBIDDEN", start, "Containment must be acyclic; relational feedback cycles remain allowed."))
                break
            seen.add(current)
            current = parents[current]
            depth += 1
            if depth > max_depth:
                findings.append(_cycle_finding("CONTAINMENT_DEPTH_EXCEEDED", start, "Containment exceeds configured maximum depth."))
                break
    errors = [x for x in findings if x["severity"] == "ERROR"]
    return {"valid": not errors, "error_count": len(errors), "warning_count": len(findings)-len(errors), "findings": findings, "cycle_count": len(by_id), "owner_count": len(owners), "required_owner_count": len(required), "coordinate_cell_count": 27, "relational_cycles_allowed": True, "containment_cycles_allowed": False}
