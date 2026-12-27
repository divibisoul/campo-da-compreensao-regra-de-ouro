"""Auditable contract for responsible memory and forgetting reintegration.

This module validates caller-supplied records. It does not search conversation
history, files, repositories, or external memory and never invents recovered
content. A missing recollection remains an open finding unless its disposition
and all resulting responsibilities are explicitly evidenced.
"""
from __future__ import annotations

from typing import Any

_ALLOWED_SOURCE_STATES = {"CHECKED", "NOT_AVAILABLE", "NOT_IN_SCOPE"}
_TRIUNE_LENSES = (
    "creation_knowledge",
    "continuity_responsibility",
    "transformation_manifestation",
)
_RESOLUTION_EVIDENCE = {
    "recovered": "recovery_evidence_refs",
    "understood": "understanding_evidence_refs",
    "reintegrated": "reintegration_evidence_refs",
    "repaired": "repair_evidence_refs",
}
_ALLOWED_DISPOSITIONS = {"PENDING", "RECOVERED", "UNRECOVERABLE_DOCUMENTED"}


def _nonempty(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _string_list(value: Any) -> bool:
    return isinstance(value, list) and all(_nonempty(item) for item in value)


def validate_memory_reintegration_record(record: dict[str, Any]) -> dict[str, Any]:
    """Validate a memory-reintegration record without performing retrieval."""
    findings: list[str] = []
    if not isinstance(record, dict):
        return {"valid": False, "eligible_for_closure": False, "findings": ["RECORD_MUST_BE_AN_OBJECT"]}

    for key in ("record_id", "target_id", "target_type", "observer_id", "relationship_id"):
        if not _nonempty(record.get(key)):
            findings.append(f"IDENTITY_MISSING:{key}")

    discovery = record.get("discovery")
    if not isinstance(discovery, dict):
        findings.append("DISCOVERY_RECORD_MISSING")
        discovery = {}
    for key in ("trigger", "detected_at"):
        if not _nonempty(discovery.get(key)):
            findings.append(f"DISCOVERY_FIELD_MISSING:{key}")

    scopes = record.get("checked_scopes")
    if not isinstance(scopes, list):
        findings.append("CHECKED_SCOPES_MUST_BE_A_LIST")
        scopes = []
    checked_count = 0
    for index, scope in enumerate(scopes):
        if not isinstance(scope, dict) or not _nonempty(scope.get("scope")):
            findings.append(f"INVALID_SCOPE_RECORD:{index}")
            continue
        state = scope.get("state")
        if state not in _ALLOWED_SOURCE_STATES:
            findings.append(f"INVALID_SCOPE_STATE:{index}")
        if state == "CHECKED":
            checked_count += 1
            if not _nonempty(scope.get("result")):
                findings.append(f"CHECKED_SCOPE_RESULT_MISSING:{index}")
    if checked_count == 0:
        findings.append("NO_SOURCE_SCOPE_ACTUALLY_CHECKED")

    knowledge = record.get("knowledge")
    if not isinstance(knowledge, dict):
        findings.append("KNOWLEDGE_RECORD_MISSING")
        knowledge = {}
    for key in ("known_facts", "unknowns", "source_refs"):
        if not _string_list(knowledge.get(key)):
            findings.append(f"KNOWLEDGE_LIST_INVALID:{key}")

    if not _nonempty(record.get("impact")):
        findings.append("IMPACT_ASSESSMENT_MISSING")
    if not _nonempty(record.get("next_action")):
        findings.append("NEXT_VERIFIABLE_ACTION_MISSING")

    triune = record.get("triune_review")
    if not isinstance(triune, dict):
        findings.append("TRIUNE_REVIEW_MISSING")
        triune = {}
    for lens in _TRIUNE_LENSES:
        review = triune.get(lens)
        if not isinstance(review, dict):
            findings.append(f"TRIUNE_LENS_MISSING:{lens}")
            continue
        state = review.get("state")
        if state not in {"REVIEWED", "OPEN", "NOT_APPLICABLE"}:
            findings.append(f"TRIUNE_LENS_STATE_INVALID:{lens}")
        if not _nonempty(review.get("notes")):
            findings.append(f"TRIUNE_LENS_NOTES_MISSING:{lens}")
        if state == "NOT_APPLICABLE" and not _nonempty(review.get("reason")):
            findings.append(f"TRIUNE_LENS_NA_REASON_MISSING:{lens}")

    disposition = record.get("recovery_disposition")
    if disposition not in _ALLOWED_DISPOSITIONS:
        findings.append("RECOVERY_DISPOSITION_INVALID")
    if disposition == "UNRECOVERABLE_DOCUMENTED":
        if not _nonempty(record.get("unrecoverable_reason")):
            findings.append("UNRECOVERABLE_REASON_MISSING")
        if not _string_list(knowledge.get("unknowns")) or not knowledge.get("unknowns"):
            findings.append("UNRECOVERABLE_GAPS_NOT_PRESERVED")

    resolution = record.get("resolution")
    if not isinstance(resolution, dict):
        findings.append("RESOLUTION_RECORD_MISSING")
        resolution = {}
    for flag in ("recovered", "understood", "reintegrated", "repaired", "verified"):
        if not isinstance(resolution.get(flag), bool):
            findings.append(f"RESOLUTION_FLAG_INVALID:{flag}")

    for flag, evidence_key in _RESOLUTION_EVIDENCE.items():
        if resolution.get(flag) is True and (
            not _string_list(record.get(evidence_key)) or not record.get(evidence_key)
        ):
            findings.append(f"RESOLUTION_EVIDENCE_MISSING:{flag}")

    if disposition == "RECOVERED" and resolution.get("recovered") is not True:
        findings.append("RECOVERY_DISPOSITION_CONTRADICTS_FLAG")
    if disposition == "UNRECOVERABLE_DOCUMENTED" and resolution.get("recovered") is True:
        findings.append("UNRECOVERABLE_DISPOSITION_CONTRADICTS_FLAG")

    responsibilities = record.get("active_responsibilities")
    if not isinstance(responsibilities, list):
        findings.append("ACTIVE_RESPONSIBILITIES_MUST_BE_A_LIST")
        responsibilities = []
    open_responsibilities = []
    for index, item in enumerate(responsibilities):
        if not isinstance(item, dict) or not _nonempty(item.get("description")):
            findings.append(f"INVALID_RESPONSIBILITY:{index}")
            continue
        if item.get("status") not in {"OPEN", "IN_PROGRESS", "REPAIRED", "CLOSED", "NOT_APPLICABLE"}:
            findings.append(f"RESPONSIBILITY_STATE_INVALID:{index}")
        if item.get("status") in {"OPEN", "IN_PROGRESS"}:
            open_responsibilities.append(index)
        if item.get("status") == "NOT_APPLICABLE" and not _nonempty(item.get("reason")):
            findings.append(f"RESPONSIBILITY_NA_REASON_MISSING:{index}")

    verification_refs = record.get("verification_refs")
    if not _string_list(verification_refs):
        findings.append("VERIFICATION_REFS_INVALID")

    if resolution.get("verified") is True:
        for prerequisite in ("understood", "reintegrated", "repaired"):
            if resolution.get(prerequisite) is not True:
                findings.append(f"VERIFICATION_PREREQUISITE_MISSING:{prerequisite}")
        if disposition not in {"RECOVERED", "UNRECOVERABLE_DOCUMENTED"}:
            findings.append("VERIFICATION_RECOVERY_DISPOSITION_MISSING")
        if open_responsibilities:
            findings.append("OPEN_RESPONSIBILITIES_REMAIN")
        if not _string_list(verification_refs) or not verification_refs:
            findings.append("VERIFICATION_EVIDENCE_MISSING")
        if any(
            not isinstance(triune.get(lens), dict)
            or triune[lens].get("state") not in {"REVIEWED", "NOT_APPLICABLE"}
            for lens in _TRIUNE_LENSES
        ):
            findings.append("TRIUNE_REVIEW_INCOMPLETE")

    structural_prefixes = (
        "IDENTITY_MISSING", "DISCOVERY_", "CHECKED_", "INVALID_", "KNOWLEDGE_",
        "TRIUNE_", "RECOVERY_DISPOSITION_INVALID", "RESOLUTION_",
        "ACTIVE_RESPONSIBILITIES_", "RESPONSIBILITY_",
    )
    valid = not any(item.startswith(structural_prefixes) for item in findings)
    eligible = resolution.get("verified") is True and not findings
    return {
        "valid": valid,
        "eligible_for_closure": eligible,
        "status": "VERIFIED_CLOSED" if eligible else "OPEN_OR_UNVERIFIED",
        "findings": findings,
        "open_responsibility_count": len(open_responsibilities),
        "recovery_disposition": disposition if disposition in _ALLOWED_DISPOSITIONS else "UNCLASSIFIED",
    }
