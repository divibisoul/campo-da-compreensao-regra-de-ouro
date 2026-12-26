"""Triadic and multidimensional CC–RO operation contracts.

The module validates claims about an operation; it does not infer semantic
completion from labels, queue membership, or a passing software test.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any

TRIMURTI = {"Brahma", "Vishnu", "Shiva"}
TIME_AXES = {"past", "present", "future"}
SPACE_AXES = {"height_and_maturity", "length_and_reach", "depth_and_analysis"}
CLAIM_STATES = {
    "REAL", "PROJETADO", "HIPÓTESE", "BLOQUEADO",
    "NÃO MENSURÁVEL", "INDETERMINADO", "NÃO DEMONSTRADO", "NEGADO",
}


def _reviewed_axes(value: Any, required: set[str], prefix: str) -> list[str]:
    findings: list[str] = []
    if not isinstance(value, dict):
        return [f"{prefix}_MISSING"]
    missing = sorted(required - set(value))
    findings.extend(f"{prefix}_MISSING_AXIS:{axis}" for axis in missing)
    for axis in sorted(required & set(value)):
        entry = value[axis]
        if not isinstance(entry, dict):
            findings.append(f"{prefix}_INVALID_ENTRY:{axis}")
            continue
        if entry.get("status") != "REVIEWED":
            findings.append(f"{prefix}_NOT_REVIEWED:{axis}")
        if not isinstance(entry.get("finding"), str) or not entry["finding"].strip():
            findings.append(f"{prefix}_FINDING_MISSING:{axis}")
    return findings


def validate_state_framing(record: Any) -> list[str]:
    """T2: state is an explicit claim-framing choice, not reality itself."""
    if not isinstance(record, dict):
        return ["T2_STATE_FRAMING_MISSING"]
    findings: list[str] = []
    if record.get("claim_id") is None or not str(record.get("claim_id")).strip():
        findings.append("T2_CLAIM_ID_MISSING")
    if record.get("selected_state") not in CLAIM_STATES:
        findings.append("T2_STATE_INVALID")
    if record.get("is_framing_choice") is not True:
        findings.append("T2_CHOICE_NOT_DECLARED")
    if record.get("reality_is_separate") is not True:
        findings.append("T2_REALITY_CONFLATED_WITH_LABEL")
    if record.get("selected_state") == "BLOQUEADO":
        if not isinstance(record.get("blocking_subject"), str) or not record["blocking_subject"].strip():
            findings.append("T2_BLOCKING_SUBJECT_MISSING")
    return findings


def validate_error_transmutation(record: Any, evidence_dir: Path) -> list[str]:
    """T3: when an error exists, require error -> correction -> transfiguration -> capacity."""
    if not isinstance(record, dict):
        return ["T3_ERROR_DISPOSITION_MISSING"]
    if record.get("error_present") is False:
        if record.get("status") != "NOT_APPLICABLE":
            return ["T3_NOT_APPLICABLE_STATUS_INVALID"]
        if not isinstance(record.get("rationale"), str) or not record["rationale"].strip():
            return ["T3_NOT_APPLICABLE_RATIONALE_MISSING"]
        return []
    if record.get("error_present") is not True:
        return ["T3_ERROR_PRESENCE_UNDECLARED"]
    findings: list[str] = []
    for key in ("error_recorded", "correction_recorded", "transfiguration_recorded"):
        if record.get(key) is not True:
            findings.append(f"T3_STAGE_MISSING:{key}")
    capacity = record.get("new_capacity")
    if not isinstance(capacity, str) or not capacity.strip():
        findings.append("T3_NEW_CAPACITY_MISSING")
    if record.get("status") != "TRANSMUTED_TO_BRIGHTNESS":
        findings.append("T3_BRIGHTNESS_NOT_RECORDED")
    from .engine_v2 import verify_evidence_refs
    ok, reason = verify_evidence_refs(record.get("evidence_refs"), evidence_dir)
    if not ok:
        findings.append("T3_EVIDENCE_INVALID:" + reason)
    return findings


def validate_triadic_operation(record: Any, evidence_dir: Path) -> dict[str, Any]:
    """T1 + T2 + T3 + 3 temporal axes + 3 spatial axes for one operation."""
    if not isinstance(record, dict):
        return {
            "valid": False,
            "findings": ["TRIADIC_OPERATION_MISSING"],
            "cycle_executed": False,
        }
    findings: list[str] = []
    modes = record.get("trimurti_modes")
    if not isinstance(modes, list) or set(modes) != TRIMURTI or len(modes) != 3:
        findings.append("T1_TRIMURTI_MODES_INCOMPLETE")
    if record.get("simultaneous") is not True:
        findings.append("T1_SIMULTANEITY_NOT_DECLARED")
    if record.get("temporal_simultaneous") is not True:
        findings.append("TEMPORAL_AXES_NOT_SIMULTANEOUS")
    if record.get("spatial_simultaneous") is not True:
        findings.append("SPATIAL_AXES_NOT_SIMULTANEOUS")
    temporal = record.get("temporal_review")
    findings.extend(_reviewed_axes(temporal, TIME_AXES, "TEMPORAL"))
    expected_kinds = {
        "past": "PROVENANCE_REVIEW",
        "present": "CURRENT_STATE_REVIEW",
        "future": "PROJECTION_REVIEW",
    }
    if isinstance(temporal, dict):
        for axis, expected in expected_kinds.items():
            entry = temporal.get(axis)
            if isinstance(entry, dict) and entry.get("review_kind") != expected:
                findings.append(f"TEMPORAL_REVIEW_KIND_INVALID:{axis}")
    spatial = record.get("spatial_review")
    findings.extend(_reviewed_axes(spatial, SPACE_AXES, "SPATIAL"))
    if isinstance(spatial, dict):
        for axis in SPACE_AXES & set(spatial):
            entry = spatial[axis]
            if not isinstance(entry, dict):
                continue
            mode = entry.get("measurement_mode")
            if mode not in {"QUALITATIVE", "ORDINAL", "METRIC"}:
                findings.append(f"SPATIAL_MEASUREMENT_MODE_INVALID:{axis}")
            if mode == "METRIC":
                for field in ("instrument", "unit", "method"):
                    if not isinstance(entry.get(field), str) or not entry[field].strip():
                        findings.append(f"SPATIAL_METRIC_METADATA_MISSING:{axis}:{field}")
    findings.extend(_reviewed_axes(record.get("process_arc_review"), {"beginning", "middle", "end"}, "PROCESS_ARC"))
    findings.extend(validate_state_framing(record.get("state_framing")))
    findings.extend(validate_error_transmutation(record.get("error_transmutation"), evidence_dir))
    passed = not findings
    return {
        "valid": passed,
        "findings": findings,
        "cycle_executed": passed,
        "contract": "CCRO-TRIADIC-1-3-3-v1",
    }
