"""Evidence-gated mechanism for turning a CC–RO rule into a manifested capability.

A sentence can be formulated or understood without being a capability. This
module records the progression from formulation to a concrete mechanism,
observable manifestation, verification, and runtime operation. Every event is
append-only; accepting an input never means treating it as true or executing it.
"""
from __future__ import annotations

from copy import deepcopy
from datetime import datetime, timezone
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

MECHANISM_FIELDS = ("trigger", "operation", "observable_output")
COMPREHENSION_FIELDS = ("meaning", "boundaries", "relationships")


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _require_text(value: Any, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be non-empty text")
    return value.strip()


def create_capability_record(
    *,
    rule_id: str,
    rule_statement: str,
    purpose: str,
    mechanism: dict[str, Any] | None = None,
    comprehension: dict[str, Any] | None = None,
    artifact_id: str | None = None,
    observed_behavior: str | None = None,
    evidence_refs: list[str] | None = None,
    tests: dict[str, Any] | None = None,
    runtime_observation: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Create a provenance-preserving record; never infer manifestation."""
    record = {
        "schema_version": "1.0.0",
        "capability_id": f"CAP-{_require_text(rule_id, 'rule_id')}",
        "rule_id": rule_id,
        "rule_statement": _require_text(rule_statement, "rule_statement"),
        "purpose": _require_text(purpose, "purpose"),
        "accepted_input_classes": list(INPUT_CLASSES),
        "acceptance_is_not_truth_or_execution": True,
        "comprehension": deepcopy(comprehension),
        "mechanism": deepcopy(mechanism),
        "artifact_id": artifact_id,
        "observed_behavior": observed_behavior,
        "evidence_refs": list(evidence_refs or []),
        "tests": deepcopy(tests),
        "runtime_observation": deepcopy(runtime_observation),
        "history": [{
            "event_id": "EVENT-001",
            "event_type": "RULE_FORMULATED",
            "content": rule_statement,
            "provenance": "INITIAL_RECORD",
            "recorded_at": _now(),
        }],
        "invariants": [
            "FORMULATION_ALONE_IS_NOT_A_CAPABILITY",
            "COMPREHENSION_REQUIRES_MEANING_BOUNDARIES_AND_RELATIONSHIPS",
            "A_PROPOSED_MECHANISM_IS_NOT_A_MANIFESTED_MECHANISM",
            "MANIFESTATION_REQUIRES_AN_IDENTIFIABLE_ARTIFACT_AND_OBSERVED_BEHAVIOR",
            "VERIFICATION_REQUIRES_PASSED_TESTS_AND_EVIDENCE",
            "RUNTIME_OPERATION_REQUIRES_RUNTIME_OBSERVATION_AND_EVIDENCE",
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
    evidence_refs: list[str] | None = None,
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
        "evidence_refs": list(evidence_refs or []),
        "recorded_at": _now(),
    })
    return result


def assess_manifestation(record: dict[str, Any]) -> dict[str, Any]:
    """Return the strongest evidence-supported state, never a desired state."""
    findings: list[str] = []
    mechanism = record.get("mechanism")
    history = record.get("history", [])
    proposed_event = any(
        isinstance(event, dict) and event.get("event_type") == "MECHANISM_PROPOSED"
        for event in history
    )

    has_mechanism = isinstance(mechanism, dict) and all(
        isinstance(mechanism.get(field), str) and mechanism[field].strip()
        for field in MECHANISM_FIELDS
    )
    state = "FORMULADA"
    comprehension = record.get("comprehension")
    understood = isinstance(comprehension, dict) and all(
        isinstance(comprehension.get(field), str) and comprehension[field].strip()
        for field in COMPREHENSION_FIELDS
    )
    if understood:
        state = "COMPREENDIDA"
    if not has_mechanism:
        if not proposed_event:
            findings.append("MECHANISM_NOT_SPECIFIED")
        else:
            state = "PROJETADA"
            findings.append("MECHANISM_SPECIFICATION_INCOMPLETE")
    else:
        state = "PROJETADA"

    artifact_id = record.get("artifact_id")
    observed_behavior = record.get("observed_behavior")
    evidence_refs = record.get("evidence_refs")
    manifested = (
        isinstance(artifact_id, str) and bool(artifact_id.strip())
        and isinstance(observed_behavior, str) and bool(observed_behavior.strip())
        and isinstance(evidence_refs, list) and len(evidence_refs) > 0
        and all(isinstance(ref, str) and ref.strip() for ref in evidence_refs)
    )
    if state == "PROJETADA" and manifested:
        state = "MANIFESTADA"
    elif state == "PROJETADA":
        findings.append("MANIFESTATION_EVIDENCE_INCOMPLETE")

    tests = record.get("tests")
    verified = (
        state == "MANIFESTADA"
        and isinstance(tests, dict)
        and tests.get("status") == "PASSED"
        and isinstance(tests.get("evidence_ref"), str)
        and bool(tests["evidence_ref"].strip())
    )
    if verified:
        state = "VERIFICADA"
    elif state == "MANIFESTADA":
        findings.append("TEST_VERIFICATION_MISSING")

    runtime = record.get("runtime_observation")
    operating = (
        state == "VERIFICADA"
        and isinstance(runtime, dict)
        and runtime.get("status") == "OBSERVED"
        and isinstance(runtime.get("evidence_ref"), str)
        and bool(runtime["evidence_ref"].strip())
    )
    if operating:
        state = "OPERANTE"
    elif state == "VERIFICADA":
        findings.append("RUNTIME_OPERATION_NOT_DEMONSTRATED")

    return {
        "capability_id": record.get("capability_id"),
        "rule_id": record.get("rule_id"),
        "state": state,
        "findings": findings,
        "capability_claim_allowed": state in {"VERIFICADA", "OPERANTE"},
        "runtime_operating_claim_allowed": state == "OPERANTE",
        "accepted_input_classes": list(record.get("accepted_input_classes", [])),
        "acceptance_is_not_truth_or_execution": record.get(
            "acceptance_is_not_truth_or_execution"
        ) is True,
        "history_event_count": len(history) if isinstance(history, list) else 0,
    }
