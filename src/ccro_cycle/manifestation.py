"""Evidence-gated manifestation of CC–RO knowledge elements as capabilities.

A formulated foundation, principle, law, rule, ability, or mechanism is not
automatically a capability. This module preserves the governed element refs
and assesses the strongest manifestation state supported by verified evidence.
It reuses engine_v2.verify_evidence_refs; labels and claims alone are not proof.
"""
from __future__ import annotations

from copy import deepcopy
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


INPUT_CLASSES = (
    "error",
    "failure",
    "success",
    "neutral_information",
    "discovery",
    "new_perspective",
    "relationship",
    "question",
    "context",
    "experience",
    "unclassified",
)

ELEMENT_KINDS = frozenset({
    "FOUNDATION",
    "PRINCIPLE",
    "LAW",
    "RULE",
    "ABILITY",
    "SKILL",
    "MECHANISM",
})

COMPREHENSION_FIELDS = ("meaning", "boundaries", "relationships")
MECHANISM_FIELDS = (
    "trigger",
    "preconditions",
    "inputs",
    "operation",
    "outputs",
    "observable_output",
    "owner_module",
    "authorization",
    "failure_modes",
    "timeout_policy",
    "rollback_policy",
)


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _require_text(value: Any, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be non-empty text")
    return value.strip()


def _nonempty(value: Any) -> bool:
    if isinstance(value, str):
        return bool(value.strip())
    if isinstance(value, (dict, list, tuple)):
        return len(value) > 0
    return False


def _normalize_element_refs(
    element_refs: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    if not isinstance(element_refs, list) or not element_refs:
        raise ValueError("element_refs must be a non-empty list")
    normalized: list[dict[str, Any]] = []
    seen: set[tuple[str, str]] = set()
    for index, raw in enumerate(element_refs):
        if not isinstance(raw, dict):
            raise ValueError(f"element_refs[{index}] must be a mapping")
        kind = _require_text(raw.get("kind"), f"element_refs[{index}].kind").upper()
        element_id = _require_text(raw.get("id"), f"element_refs[{index}].id")
        if kind not in ELEMENT_KINDS:
            raise ValueError(f"unsupported element kind: {kind}")
        key = (kind, element_id)
        if key in seen:
            raise ValueError(f"duplicate governed element: {kind}:{element_id}")
        seen.add(key)
        item = deepcopy(raw)
        item["kind"] = kind
        item["id"] = element_id
        normalized.append(item)
    return normalized


def create_capability_record(
    *,
    purpose: str,
    rule_id: str | None = None,
    rule_statement: str | None = None,
    element_refs: list[dict[str, Any]] | None = None,
    capability_id: str | None = None,
    mechanism: dict[str, Any] | None = None,
    comprehension: dict[str, Any] | None = None,
    artifact_id: str | None = None,
    observed_behavior: str | None = None,
    evidence_refs: list[dict[str, Any]] | None = None,
    tests: dict[str, Any] | None = None,
    runtime_observation: dict[str, Any] | None = None,
    primary_module: str | None = None,
    secondary_modules: list[str] | None = None,
) -> dict[str, Any]:
    """Create a provenance-preserving capability record.

    The legacy rule_id/rule_statement pair remains accepted. New records may
    govern one or more typed foundations, principles, laws, rules, abilities,
    skills, or mechanisms. A multi-element capability needs an explicit ID.
    """
    purpose = _require_text(purpose, "purpose")
    if element_refs is None:
        if rule_id is None or rule_statement is None:
            raise ValueError("provide element_refs or both rule_id and rule_statement")
        rule_id = _require_text(rule_id, "rule_id")
        rule_statement = _require_text(rule_statement, "rule_statement")
        normalized_refs = [{
            "kind": "RULE",
            "id": rule_id,
            "definition": rule_statement,
        }]
    else:
        normalized_refs = _normalize_element_refs(element_refs)
        if rule_id is not None:
            raise ValueError("use element_refs instead of mixing legacy rule_id")
        if len(normalized_refs) > 1 and not capability_id:
            raise ValueError("capability_id is required for a multi-element capability")

    if capability_id is None:
        capability_id = f"CAP-{rule_id}"
    capability_id = _require_text(capability_id, "capability_id")

    record = {
        "schema_version": "1.1.0",
        "capability_id": capability_id,
        "rule_id": rule_id,
        "rule_statement": rule_statement,
        "governed_elements": normalized_refs,
        "purpose": purpose,
        "primary_module": primary_module,
        "secondary_modules": list(secondary_modules or []),
        "accepted_input_classes": list(INPUT_CLASSES),
        "acceptance_is_not_truth_or_execution": True,
        "comprehension": deepcopy(comprehension),
        "mechanism": deepcopy(mechanism),
        "artifact_id": artifact_id,
        "observed_behavior": observed_behavior,
        "evidence_refs": deepcopy(evidence_refs or []),
        "tests": deepcopy(tests),
        "runtime_observation": deepcopy(runtime_observation),
        "history": [{
            "event_id": "EVENT-001",
            "event_type": "ELEMENTS_GOVERNED",
            "content": capability_id,
            "provenance": "INITIAL_RECORD",
            "recorded_at": _now(),
        }],
        "invariants": [
            "FORMULATION_ALONE_IS_NOT_A_CAPABILITY",
            "ALL_GOVERNED_ELEMENTS_RETAIN_TYPED_IDENTITY",
            "COMPREHENSION_REQUIRES_MEANING_BOUNDARIES_AND_RELATIONSHIPS",
            "PROJECTION_REQUIRES_COMPLETE_COMPREHENSION_AND_MECHANISM_CONTRACT",
            "A_PROPOSED_EVENT_ALONE_IS_NOT_A_SPECIFIED_MECHANISM",
            "MANIFESTATION_REQUIRES_ARTIFACT_OBSERVED_BEHAVIOR_AND_VERIFIED_EVIDENCE",
            "VERIFICATION_REQUIRES_PASSED_TESTS_AND_VERIFIED_EVIDENCE",
            "RUNTIME_OPERATION_REQUIRES_RUNTIME_OBSERVATION_AND_VERIFIED_EVIDENCE",
            "ACCEPTING_INPUT_DOES_NOT_ASSERT_TRUTH_OR_AUTHORIZE_EXECUTION",
            "HISTORY_IS_APPEND_ONLY",
        ],
    }
    return record


def append_manifestation_event(
    record: dict[str, Any],
    *,
    event_type: str,
    content: str,
    provenance: str,
    evidence_refs: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Append an event without modifying or removing any prior event."""
    result = deepcopy(record)
    event_type = _require_text(event_type, "event_type")
    content = _require_text(content, "content")
    provenance = _require_text(provenance, "provenance")
    history = result.get("history")
    if not isinstance(history, list):
        raise ValueError("history must be a list")
    result["history"].append({
        "event_id": f"EVENT-{len(history) + 1:03d}",
        "event_type": event_type,
        "content": content,
        "provenance": provenance,
        "evidence_refs": deepcopy(evidence_refs or []),
        "recorded_at": _now(),
    })
    return result


def _verify_refs(
    refs: Any,
    evidence_dir: Path | None,
    field: str,
) -> tuple[bool, str]:
    if evidence_dir is None:
        return False, f"{field}: EVIDENCE_DIRECTORY_REQUIRED"
    try:
        from .engine_v2 import verify_evidence_refs
        return verify_evidence_refs(refs, Path(evidence_dir))
    except (OSError, TypeError, ValueError) as exc:
        return False, f"{field}: evidence verification failed: {exc}"


def assess_manifestation(
    record: dict[str, Any],
    evidence_dir: Path | None = None,
) -> dict[str, Any]:
    """Return only the strongest state supported by complete contracts/evidence."""
    findings: list[str] = []
    history = record.get("history", [])
    if not isinstance(history, list):
        history = []
        findings.append("HISTORY_INVALID")

    comprehension = record.get("comprehension")
    understood = isinstance(comprehension, dict) and all(
        isinstance(comprehension.get(field), str) and comprehension[field].strip()
        for field in COMPREHENSION_FIELDS
    )
    state = "COMPREENDIDA" if understood else "FORMULADA"
    if not understood:
        findings.append("COMPREHENSION_INCOMPLETE")

    mechanism = record.get("mechanism")
    has_mechanism = isinstance(mechanism, dict) and all(
        _nonempty(mechanism.get(field)) for field in MECHANISM_FIELDS
    )
    proposed_event = any(
        isinstance(event, dict) and event.get("event_type") == "MECHANISM_PROPOSED"
        for event in history
    )

    if has_mechanism and understood:
        state = "PROJETADA"
    elif has_mechanism and not understood:
        findings.append("COMPREHENSION_REQUIRED_BEFORE_PROJECTION")
    elif proposed_event:
        findings.append("MECHANISM_SPECIFICATION_INCOMPLETE")
    else:
        findings.append("MECHANISM_NOT_SPECIFIED")

    artifact_id = record.get("artifact_id")
    observed_behavior = record.get("observed_behavior")
    evidence_refs = record.get("evidence_refs")
    artifact_present = (
        isinstance(artifact_id, str) and bool(artifact_id.strip())
        and isinstance(observed_behavior, str) and bool(observed_behavior.strip())
    )
    if state == "PROJETADA" and artifact_present:
        evidence_ok, evidence_reason = _verify_refs(
            evidence_refs, evidence_dir, "manifestation"
        )
        if evidence_ok:
            state = "MANIFESTADA"
        else:
            findings.append("MANIFESTATION_EVIDENCE_UNVERIFIED")
            findings.append(evidence_reason)
    elif state == "PROJETADA":
        findings.append("MANIFESTATION_ARTIFACT_OR_OBSERVATION_MISSING")

    tests = record.get("tests")
    if state == "MANIFESTADA":
        tests_ok = isinstance(tests, dict) and tests.get("status") == "PASSED"
        if tests_ok:
            tests_evidence_ok, tests_reason = _verify_refs(
                tests.get("evidence_refs"), evidence_dir, "tests"
            )
            if tests_evidence_ok:
                state = "VERIFICADA"
            else:
                findings.append("TEST_EVIDENCE_UNVERIFIED")
                findings.append(tests_reason)
        else:
            findings.append("TEST_VERIFICATION_MISSING")

    runtime = record.get("runtime_observation")
    if state == "VERIFICADA":
        runtime_ok = isinstance(runtime, dict) and runtime.get("status") == "OBSERVED"
        if runtime_ok:
            runtime_evidence_ok, runtime_reason = _verify_refs(
                runtime.get("evidence_refs"), evidence_dir, "runtime"
            )
            if runtime_evidence_ok:
                state = "OPERANTE"
            else:
                findings.append("RUNTIME_EVIDENCE_UNVERIFIED")
                findings.append(runtime_reason)
        else:
            findings.append("RUNTIME_OPERATION_NOT_DEMONSTRATED")

    return {
        "capability_id": record.get("capability_id"),
        "rule_id": record.get("rule_id"),
        "governed_elements": deepcopy(record.get("governed_elements", [])),
        "state": state,
        "findings": findings,
        "capability_claim_allowed": state in {"VERIFICADA", "OPERANTE"},
        "runtime_operating_claim_allowed": state == "OPERANTE",
        "accepted_input_classes": list(record.get("accepted_input_classes", [])),
        "acceptance_is_not_truth_or_execution": record.get(
            "acceptance_is_not_truth_or_execution"
        ) is True,
        "history_event_count": len(history),
    }
