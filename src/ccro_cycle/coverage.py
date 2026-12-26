"""Deterministic contract for the non-creating Analysis of Coverage (AC)."""
from __future__ import annotations

import json
import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .engine_v2 import verify_evidence_refs

CLASSIFICATIONS = {
    "COMPLETA": "REUSE",
    "PARCIAL": "STRENGTHEN_OR_INTEGRATE",
    "REDUNDANCIA": "DO_NOT_CREATE",
    "CONFLITO": "PRESERVE_PARALLEL",
    "LACUNA REAL": "PROPOSE_CREATE",
    "INDETERMINADO": "DEFER",
}


def validate_coverage_assessment(
    record: dict[str, Any] | None,
    known_capability_ids: set[str],
    evidence_dir: Path,
) -> dict[str, Any]:
    """Validate a supplied AC classification; never creates or mutates a capability."""
    findings: list[str] = []
    if not isinstance(record, dict):
        return {
            "valid": False,
            "classification": None,
            "recommendation": None,
            "create_proposal_allowed": False,
            "creation_performed": False,
            "findings": ["AC_REQUIRED"],
        }

    classification = record.get("classification")
    if classification not in CLASSIFICATIONS:
        findings.append("AC_CLASSIFICATION_INVALID")

    need_id = record.get("need_id")
    if not isinstance(need_id, str) or not need_id.strip():
        findings.append("AC_NEED_ID_MISSING")

    reviewed = record.get("existing_capabilities_reviewed")
    if not isinstance(reviewed, list) or not reviewed:
        findings.append("AC_INVENTORY_MISSING")
        reviewed_ids: set[str] = set()
    else:
        reviewed_ids = {x for x in reviewed if isinstance(x, str)}
        if len(reviewed_ids) != len(reviewed):
            findings.append("AC_INVENTORY_ENTRY_INVALID")
        unknown = sorted(reviewed_ids - known_capability_ids)
        if unknown:
            findings.append("AC_UNKNOWN_CAPABILITY:" + ",".join(unknown))
        missing = sorted(known_capability_ids - reviewed_ids)
        if missing and record.get("inventory_complete") is True:
            findings.append("AC_INVENTORY_SCOPE_INCOMPLETE:" + ",".join(missing))

    if record.get("inventory_complete") is not True:
        findings.append("AC_INVENTORY_NOT_DECLARED_COMPLETE")

    expected = CLASSIFICATIONS.get(classification)
    recommendation = record.get("recommendation")
    if expected is not None and recommendation != expected:
        findings.append("AC_RECOMMENDATION_MISMATCH")

    evidence_ok, evidence_reason = verify_evidence_refs(
        record.get("evidence_refs"), evidence_dir
    )
    if not evidence_ok:
        findings.append("AC_EVIDENCE_INVALID:" + evidence_reason)

    if record.get("write_target") != "ENR_AUDIT_RECORD_ONLY":
        findings.append("AC_WRITE_SCOPE_INVALID")
    if record.get("creation_performed") is True or record.get("created_rule_id"):
        findings.append("AC_MUST_NOT_CREATE")
    if record.get("merit_decision") is not None:
        findings.append("AC_MUST_NOT_DECIDE_MERIT")

    valid = not findings
    proposal_allowed = (
        valid
        and classification == "LACUNA REAL"
        and recommendation == "PROPOSE_CREATE"
    )
    return {
        "valid": valid,
        "need_id": need_id,
        "classification": classification,
        "recommendation": recommendation,
        "create_proposal_allowed": proposal_allowed,
        "creation_performed": False,
        "preserve_parallel": valid and classification == "CONFLITO",
        "findings": findings,
    }


def persist_coverage_assessment(
    record: dict[str, Any] | None,
    known_capability_ids: set[str],
    evidence_dir: Path,
    runtime_dir: Path,
) -> dict[str, Any]:
    """Append a validated classification to ENR; never create a rule or manifestation."""
    result = validate_coverage_assessment(record, known_capability_ids, evidence_dir)
    if not result["valid"]:
        raise ValueError("AC_INVALID:" + ";".join(result["findings"]))

    path = runtime_dir / "ENR" / "coverage.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    event = {
        "event_type": "AC_COVERAGE_CLASSIFIED",
        "record": record,
        "result": result,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "write_scope": "ENR_AUDIT_RECORD_ONLY",
        "creation_performed": False,
    }
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(event, ensure_ascii=False, sort_keys=True) + "\n")
        handle.flush()
        os.fsync(handle.fileno())
    return {"path": str(path), **result}
