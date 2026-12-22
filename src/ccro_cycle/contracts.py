"""Federated CC–RO semantic review contract.

A review record is not an RGO finding. Only an explicitly actionable
RO disposition may reference a separately created RGO finding.
"""
from __future__ import annotations

import re
from pathlib import Path
from typing import Any, Callable, NotRequired, TypedDict

from .horizon import validate_target_completion

CCRO_REVIEW_SCHEMA_VERSION = "1.0.0"
ACTIONABILITY_STATES = {
    "ACTIONABLE",
    "NON_ACTIONABLE",
    "INFORMATIONAL",
    "INCONCLUSIVE",
    "UNDETERMINED",
}
RO_DISPOSITIONS = {
    "PRESERVE",
    "NO_CHANGE",
    "CORRECT",
    "REUSE",
    "IMPROVE",
    "FUSE",
    "CREATE",
    "ESCALATE_TO_RGO",
    "INFORMATIONAL",
    "INDETERMINATE",
    "BLOCKED",
}


class ReviewTarget(TypedDict):
    target_id: str
    target_type: str
    label: str


class AuthorityTrace(TypedDict):
    originator_id: str
    authenticated_actor_id: str
    authorization_ref: str
    scope_id: str
    capability: str
    delegation_chain: list[str]


class ProvenanceTrace(TypedDict):
    origin: str
    source_revision: str
    input_hash: str
    parent_record_ids: list[str]


class CCROReviewRecord(TypedDict):
    schema_version: str
    record_type: str
    review_id: str
    horizon_id: str
    target: ReviewTarget
    source_manifest_id: str
    source_refs: list[str]
    authority: AuthorityTrace
    provenance: ProvenanceTrace
    cc: dict[str, Any]
    ro: dict[str, Any]
    actionability: dict[str, Any]
    reciprocal_return: dict[str, Any]
    time_review: dict[str, Any]
    releveling_3d: dict[str, Any]
    horizon_update: dict[str, Any]
    evidence_refs: list[dict[str, str]]
    rgo_finding_ref: NotRequired[dict[str, str] | None]


def _nonempty(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def validate_ccro_review_record(
    record: dict[str, Any],
    source_registry: list[dict[str, Any]],
    evidence_dir: Path,
    authority_verifier: Callable[[dict[str, Any]], bool] | None = None,
) -> dict[str, Any]:
    """Validate identity, authority, provenance, CC/RO completion and escalation boundary.

    Completion is derived from the evidence-gated horizon validator. A supplied
    status or cycle_executed flag is never accepted as proof.
    """
    findings: list[str] = []
    if not isinstance(record, dict):
        return {
            "cycle_executed": False,
            "status": "PENDING_CC_RO_INTEGRATED_REVIEW",
            "findings": ["REVIEW_RECORD_NOT_OBJECT"],
        }

    if record.get("schema_version") != CCRO_REVIEW_SCHEMA_VERSION:
        findings.append("REVIEW_SCHEMA_VERSION_UNSUPPORTED")
    if record.get("record_type") != "CCRO_REVIEW_RECORD":
        findings.append("REVIEW_RECORD_TYPE_INVALID")
    if "cycle_executed" in record or "status" in record:
        findings.append("REVIEW_COMPLETION_FIELDS_MUST_BE_DERIVED")

    for key in ("review_id", "horizon_id", "source_manifest_id"):
        if not _nonempty(record.get(key)):
            findings.append(f"REVIEW_IDENTITY_MISSING:{key}")

    target = record.get("target")
    if not isinstance(target, dict):
        findings.append("REVIEW_TARGET_MISSING")
        target = {}
    for key in ("target_id", "target_type", "label"):
        if not _nonempty(target.get(key)):
            findings.append(f"REVIEW_TARGET_FIELD_MISSING:{key}")

    source_refs = record.get("source_refs")
    if (
        not isinstance(source_refs, list)
        or not source_refs
        or any(not _nonempty(ref) for ref in source_refs)
    ):
        findings.append("REVIEW_SOURCE_REFS_MISSING_OR_INVALID")
        source_refs = []
    elif len(set(source_refs)) != len(source_refs):
        findings.append("REVIEW_SOURCE_REFS_DUPLICATED")

    registry_ids = [
        item.get("source_id")
        for item in source_registry
        if isinstance(item, dict)
    ] if isinstance(source_registry, list) else []
    if (
        not isinstance(source_registry, list)
        or len(registry_ids) != len(source_registry)
        or any(not _nonempty(source_id) for source_id in registry_ids)
    ):
        findings.append("REVIEW_SOURCE_REGISTRY_INVALID")
        registry_ids = []
    elif len(set(registry_ids)) != len(registry_ids):
        findings.append("REVIEW_SOURCE_REGISTRY_DUPLICATED")
    unknown_sources = sorted(set(source_refs) - set(registry_ids))
    if unknown_sources:
        findings.append("REVIEW_SOURCE_REF_UNKNOWN:" + ",".join(unknown_sources))

    authority = record.get("authority")
    if not isinstance(authority, dict):
        findings.append("REVIEW_AUTHORITY_TRACE_MISSING")
        authority = {}
    for key in (
        "originator_id",
        "authenticated_actor_id",
        "authorization_ref",
        "scope_id",
        "capability",
    ):
        if not _nonempty(authority.get(key)):
            findings.append(f"REVIEW_AUTHORITY_FIELD_MISSING:{key}")
    delegation = authority.get("delegation_chain", [])
    if not isinstance(delegation, list) or any(not _nonempty(item) for item in delegation):
        findings.append("REVIEW_DELEGATION_CHAIN_INVALID")
    if authority_verifier is None:
        findings.append("AUTHORITY_VERIFIER_NOT_CONNECTED")
    else:
        try:
            if authority_verifier(record) is not True:
                findings.append("AUTHORITY_VERIFICATION_FAILED")
        except Exception:
            findings.append("AUTHORITY_VERIFIER_ERROR")

    provenance = record.get("provenance")
    if not isinstance(provenance, dict):
        findings.append("REVIEW_PROVENANCE_MISSING")
        provenance = {}
    for key in ("origin", "source_revision"):
        if not _nonempty(provenance.get(key)):
            findings.append(f"REVIEW_PROVENANCE_FIELD_MISSING:{key}")
    input_hash = provenance.get("input_hash")
    if not isinstance(input_hash, str) or not re.fullmatch(r"[0-9a-fA-F]{64}", input_hash):
        findings.append("REVIEW_INPUT_HASH_INVALID")
    parent_ids = provenance.get("parent_record_ids", [])
    if not isinstance(parent_ids, list) or any(not _nonempty(item) for item in parent_ids):
        findings.append("REVIEW_PARENT_RECORD_IDS_INVALID")

    cc = record.get("cc")
    ro = record.get("ro")
    if not isinstance(cc, dict):
        findings.append("CC_RESULT_MISSING")
        cc = {}
    if not isinstance(ro, dict):
        findings.append("RO_RESULT_MISSING")
        ro = {}

    actionability = record.get("actionability")
    if not isinstance(actionability, dict):
        findings.append("ACTIONABILITY_MISSING")
        actionability = {}
    actionability_state = actionability.get("status")
    if not isinstance(actionability_state, str) or actionability_state not in ACTIONABILITY_STATES:
        findings.append("ACTIONABILITY_STATE_INVALID")
    if not _nonempty(actionability.get("rationale")):
        findings.append("ACTIONABILITY_RATIONALE_MISSING")

    disposition = ro.get("disposition")
    if not isinstance(disposition, str) or disposition not in RO_DISPOSITIONS:
        findings.append("RO_DISPOSITION_INVALID")
    rgo_ref = record.get("rgo_finding_ref")
    if disposition == "ESCALATE_TO_RGO":
        if actionability_state != "ACTIONABLE":
            findings.append("RGO_ESCALATION_REQUIRES_ACTIONABLE_FINDING")
        if not isinstance(rgo_ref, dict) or not _nonempty(rgo_ref.get("finding_id")) or not _nonempty(rgo_ref.get("contract_version")):
            findings.append("RGO_FINDING_REFERENCE_REQUIRED")
    elif rgo_ref is not None:
        findings.append("RGO_REFERENCE_WITHOUT_ESCALATION_DISPOSITION")

    reciprocal = record.get("reciprocal_return")
    if not isinstance(reciprocal, dict) or reciprocal.get("status") != "COMPLETED":
        findings.append("RECIPROCAL_RETURN_INCOMPLETE")
    else:
        from .engine_v2 import verify_evidence_refs
        ok, reason = verify_evidence_refs(reciprocal.get("evidence_refs"), evidence_dir)
        if not ok:
            findings.append("RECIPROCAL_RETURN_EVIDENCE_INVALID:" + reason)

    time_review = record.get("time_review")
    if not isinstance(time_review, dict):
        findings.append("TIME_REVIEW_MISSING")
        time_review = {}
    releveling = record.get("releveling_3d")
    if not isinstance(releveling, dict):
        findings.append("THREE_D_RELEVELING_MISSING")
        releveling = {}

    horizon_update = record.get("horizon_update")
    if not isinstance(horizon_update, dict):
        findings.append("HORIZON_UPDATE_MISSING")
        horizon_update = {}
    normalized_update = dict(horizon_update)
    if not isinstance(normalized_update.get("time_review"), dict):
        normalized_update["time_review"] = time_review
    if not isinstance(normalized_update.get("releveling_3d"), dict):
        normalized_update["releveling_3d"] = releveling

    item_record = {
        "target_id": target.get("target_id"),
        "horizon_id": record.get("horizon_id"),
        "time_review": time_review,
        "releveling_3d": releveling,
    }
    evidence_refs = record.get("evidence_refs")
    completion = validate_target_completion(
        item_record, cc, ro, normalized_update, evidence_refs, evidence_dir
    )
    findings.extend(completion["findings"])

    return {
        "review_id": record.get("review_id"),
        "target_id": target.get("target_id"),
        "cycle_executed": not findings,
        "status": "CC_RO_INTEGRATED_CYCLE_COMPLETED" if not findings else "PENDING_CC_RO_INTEGRATED_REVIEW",
        "findings": findings,
        "rgo_finding_ref": rgo_ref if disposition == "ESCALATE_TO_RGO" and not findings else None,
    }
