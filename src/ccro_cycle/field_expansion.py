"""Recursive, preventive integrity review for the CC–RO field sphere.

This is an auditable contract, not a claim that a metaphysical field or
external runtime has changed. The caller supplies observations and evidence.
"""
from __future__ import annotations

from typing import Any

_SUBJECTS = ("object", "observer", "relationship", "rule", "field")
_LENSES = (
    "creation_knowledge",
    "continuity_responsibility",
    "transformation_manifestation",
)


def validate_field_expansion_review(record: dict[str, Any]) -> dict[str, Any]:
    findings: list[str] = []
    if not isinstance(record, dict):
        return {
            "valid": False,
            "eligible_for_promotion": False,
            "status": "OPEN_OR_UNVERIFIED",
            "findings": ["REVIEW_MUST_BE_AN_OBJECT"],
        }

    for key in ("review_id", "version", "scope_boundary", "trigger"):
        if not isinstance(record.get(key), str) or not record[key].strip():
            findings.append(f"IDENTITY_OR_SCOPE_MISSING:{key}")

    subjects = record.get("subjects")
    if not isinstance(subjects, dict):
        findings.append("SUBJECTS_MISSING")
        subjects = {}
    for subject in _SUBJECTS:
        item = subjects.get(subject)
        if not isinstance(item, dict):
            findings.append(f"SUBJECT_REVIEW_MISSING:{subject}")
            continue
        if item.get("status") not in {"REVIEWED", "OPEN", "NOT_IN_SCOPE"}:
            findings.append(f"SUBJECT_STATUS_INVALID:{subject}")
        if not isinstance(item.get("finding"), str) or not item["finding"].strip():
            findings.append(f"SUBJECT_FINDING_MISSING:{subject}")
        if item.get("status") == "NOT_IN_SCOPE" and not (
            isinstance(item.get("reason"), str) and item["reason"].strip()
        ):
            findings.append(f"SUBJECT_SCOPE_REASON_MISSING:{subject}")

    lenses = record.get("triune_review")
    if not isinstance(lenses, dict):
        findings.append("TRIUNE_REVIEW_MISSING")
        lenses = {}
    for lens in _LENSES:
        item = lenses.get(lens)
        if not isinstance(item, dict):
            findings.append(f"TRIUNE_LENS_MISSING:{lens}")
            continue
        if item.get("status") not in {"REVIEWED", "OPEN", "NOT_APPLICABLE"}:
            findings.append(f"TRIUNE_LENS_STATUS_INVALID:{lens}")
        if not isinstance(item.get("finding"), str) or not item["finding"].strip():
            findings.append(f"TRIUNE_LENS_FINDING_MISSING:{lens}")
        if item.get("status") == "NOT_APPLICABLE" and not (
            isinstance(item.get("reason"), str) and item["reason"].strip()
        ):
            findings.append(f"TRIUNE_LENS_REASON_MISSING:{lens}")

    for key in ("preventive_controls", "evolution_fruits", "known_limits", "evidence_refs"):
        value = record.get(key)
        if not isinstance(value, list) or any(
            not isinstance(entry, str) or not entry.strip() for entry in value
        ):
            findings.append(f"LIST_INVALID:{key}")

    controls = record.get("preventive_controls", [])
    if not controls:
        findings.append("NO_PREVENTIVE_CONTROL_DOCUMENTED")
    fruits = record.get("evolution_fruits", [])
    if not fruits:
        findings.append("NO_EVOLUTION_FRUIT_DOCUMENTED")
    limits = record.get("known_limits", [])
    if not limits:
        findings.append("NO_LIMIT_OR_UNCERTAINTY_RECORDED")
    evidence = record.get("evidence_refs", [])
    if not evidence:
        findings.append("NO_EVIDENCE_REFERENCES")

    protection = record.get("protection_review")
    if not isinstance(protection, dict):
        findings.append("PROTECTION_REVIEW_MISSING")
        protection = {}
    for key in ("threat_model", "false_positive_risk", "diversity_preserved", "appeal_or_recovery_path"):
        if not isinstance(protection.get(key), str) or not protection[key].strip():
            findings.append(f"PROTECTION_REVIEW_MISSING:{key}")

    if record.get("promotion_requested") is True:
        if any(
            not isinstance(subjects.get(subject), dict)
            or subjects[subject].get("status") != "REVIEWED"
            for subject in _SUBJECTS
        ):
            findings.append("PROMOTION_REQUIRES_ALL_SUBJECTS_REVIEWED")
        if any(
            not isinstance(lenses.get(lens), dict)
            or lenses[lens].get("status") not in {"REVIEWED", "NOT_APPLICABLE"}
            for lens in _LENSES
        ):
            findings.append("PROMOTION_REQUIRES_TRIUNE_REVIEW")
        if not evidence:
            findings.append("PROMOTION_REQUIRES_EVIDENCE")

    eligible = record.get("promotion_requested") is True and not findings
    structural = any(
        item.startswith((
            "IDENTITY_OR_SCOPE_", "SUBJECT_", "TRIUNE_", "LIST_INVALID:",
            "PROTECTION_REVIEW_MISSING",
        ))
        for item in findings
    )
    return {
        "valid": not structural,
        "eligible_for_promotion": eligible,
        "status": "REVIEWED_FOR_PROMOTION" if eligible else "OPEN_OR_UNVERIFIED",
        "findings": findings,
        "subjects_reviewed": sum(
            1 for subject in _SUBJECTS
            if isinstance(subjects.get(subject), dict)
            and subjects[subject].get("status") == "REVIEWED"
        ),
        "triune_lenses_reviewed": sum(
            1 for lens in _LENSES
            if isinstance(lenses.get(lens), dict)
            and lenses[lens].get("status") == "REVIEWED"
        ),
    }
