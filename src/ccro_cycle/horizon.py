"""Integrated CC–RO horizon queue.

This module creates one record per target while keeping every record inside
one shared horizon. Queue creation is not semantic execution. A target can
only be marked executed after both CC investigation and RO metabolization,
their reciprocal return, horizon re-leveling, and evidence verification.
"""
from __future__ import annotations

from collections import Counter
from pathlib import Path
from typing import Any

from .engine_v2 import verify_evidence_refs

PENDING = "PENDING_CC_RO_INTEGRATED_REVIEW"


def build_category_manifest(targets: list[dict[str, Any]]) -> dict[str, Any]:
    ids = [item.get("target_id") for item in targets]
    if any(not isinstance(value, str) or not value for value in ids):
        raise ValueError("Every target requires a non-empty target_id")
    duplicates = sorted({value for value in ids if ids.count(value) > 1})
    if duplicates:
        raise ValueError(f"Duplicate target IDs: {duplicates}")
    counts = Counter(str(item.get("target_type", "UNCLASSIFIED")) for item in targets)
    by_category = {
        key: {
            "count": counts[key],
            "target_ids": sorted(
                item["target_id"] for item in targets
                if str(item.get("target_type", "UNCLASSIFIED")) == key
            ),
        }
        for key in sorted(counts)
    }
    return {
        "target_count": len(targets),
        "unique_target_count": len(set(ids)),
        "duplicate_target_ids": duplicates,
        "category_count": len(by_category),
        "by_category": by_category,
    }


def build_horizon_queue(
    cycle_result: dict[str, Any],
    reapplication: dict[str, Any],
    horizon_id: str,
) -> dict[str, Any]:
    if not horizon_id:
        raise ValueError("horizon_id is required")
    if cycle_result.get("global_reapplication_id") != reapplication.get("reapplication_id"):
        raise ValueError("Cycle and reapplication IDs do not match")
    raw_targets = reapplication.get("targets")
    if not isinstance(raw_targets, list) or not raw_targets:
        raise ValueError("A non-empty global target manifest is required")

    manifest = build_category_manifest(raw_targets)
    external_manifests = reapplication.get("external_manifests", [])
    if not isinstance(external_manifests, list):
        raise ValueError("external_manifests must be a list")
    source_ids_by_manifest: dict[str, set[str]] = {}
    for external in external_manifests:
        if not isinstance(external, dict) or not isinstance(external.get("manifest_id"), str):
            raise ValueError("external manifest identity is invalid")
        manifest_id = external["manifest_id"]
        if manifest_id in source_ids_by_manifest:
            raise ValueError(f"duplicate external manifest: {manifest_id}")
        registry = external.get("source_registry")
        if not isinstance(registry, list) or not registry:
            raise ValueError(f"external source registry missing: {manifest_id}")
        source_ids = [item.get("source_id") for item in registry if isinstance(item, dict)]
        if len(source_ids) != len(registry) or any(not isinstance(value, str) or not value for value in source_ids):
            raise ValueError(f"external source identity invalid: {manifest_id}")
        if len(set(source_ids)) != len(source_ids):
            raise ValueError(f"duplicate external source IDs: {manifest_id}")
        source_ids_by_manifest[manifest_id] = set(source_ids)

    items = []
    for target in raw_targets:
        source_manifest_id = target.get("source_manifest_id")
        source_refs = target.get("source_refs")
        if source_manifest_id is not None:
            known_sources = source_ids_by_manifest.get(source_manifest_id)
            if known_sources is None:
                raise ValueError(f"external target manifest not attached: {target.get('target_id')}")
            if (
                not isinstance(source_refs, list)
                or not source_refs
                or any(not isinstance(ref, str) or not ref.strip() for ref in source_refs)
            ):
                raise ValueError(f"external target source refs missing or invalid: {target.get('target_id')}")
            if len(set(source_refs)) != len(source_refs):
                raise ValueError(f"external target source refs duplicated: {target.get('target_id')}")
            unknown = sorted(set(source_refs) - known_sources)
            if unknown:
                raise ValueError(f"external target source refs unknown: {target.get('target_id')}: {unknown}")
        item = {
            "target_id": target["target_id"],
            "target_type": target.get("target_type", "UNCLASSIFIED"),
            "label": target.get("label", ""),
            "horizon_id": horizon_id,
            "shared_scope": "FULL_HORIZON_NOT_ISOLATED",
            "cc": {"required": True, "status": "PENDING", "evidence_refs": []},
            "ro": {"required": True, "status": "PENDING", "evidence_refs": []},
            "reciprocal_return": {"required": True, "status": "PENDING"},
            "time_review": {
                "past": "PENDING_PRESERVE_PROVENANCE",
                "present": "PENDING_REVIEW_CURRENT_STATE",
                "future": "PENDING_MARK_AS_PROJECTION",
            },
            "releveling_3d": {
                "breadth": "PENDING",
                "height_and_responsibility": "PENDING",
                "depth_of_understanding": "PENDING",
                "measurement_semantics": "QUALITATIVE_OR_ORDINAL_NOT_METRIC",
            },
            "horizon_update": {
                "prior_horizon_preserved": True,
                "what_remains": None,
                "what_changes": None,
                "what_expands": None,
                "what_remains_indeterminate": None,
                "related_targets_reviewed": [],
            },
            "evidence_refs": [],
            "cycle_executed": False,
            "status": PENDING,
        }
        for key in ("source_refs", "source_manifest_id", "initial_observation"):
            if key in target:
                item[key] = target[key]
        items.append(item)
    return {
        "schema_version": "1.0.0",
        "horizon_id": horizon_id,
        "source_cycle_id": cycle_result.get("cycle_id"),
        "reapplication_id": reapplication.get("reapplication_id"),
        "cycle_status": "QUEUE_CREATED_NOT_SEMANTICALLY_EXECUTED",
        "operating_contract": {
            "campo_da_compreensao": "investigate_identity_source_context_causes_relations_and_gaps",
            "regra_de_ouro": "metabolize_errors_conflicts_bugs_successes_and_discoveries",
            "reciprocal_return": "reopen_the_whole_horizon_with_updated_understanding",
            "relationship": "ANALYTICAL_DISTINCTION_WITH_OPERATIONAL_INSEPARABILITY",
            "divine_abilities": {
                "CC": "DIVINE_ABILITY_IN_THE_PROJECT_MODEL",
                "RO": "DIVINE_ABILITY_IN_THE_PROJECT_MODEL",
                "temporal_presence": "PAST_PRESENT_FUTURE_SIMULTANEOUS",
                "operational_cycle": "ONE_MANIFESTATION_NOT_TOTALITY",
            },
            "time_review_boundary": "past_present_future_fields_are_an_operational_review_not_the_totality_of_either_ability",
            "each_rung_relevels_the_whole_system": True,
        },
        "manifest": manifest,
        "external_manifests": external_manifests,
        "items": items,
        "completed_target_count": 0,
        "cycle_executed": False,
        "note": (
            "Each item is a separate evidence record but not an isolated operation. "
            "All items share the same horizon_id and require both CC and RO. "
            "Queue creation does not prove semantic execution."
        ),
    }


def validate_target_completion(
    item_record: dict[str, Any],
    cc_result: dict[str, Any],
    ro_result: dict[str, Any],
    horizon_update: dict[str, Any],
    evidence_refs: Any,
    evidence_dir: Path,
) -> dict[str, Any]:
    findings = []
    if cc_result.get("status") != "COMPLETED":
        findings.append("CC_INVESTIGATION_INCOMPLETE")
    if ro_result.get("status") != "COMPLETED":
        findings.append("RO_METABOLIZATION_INCOMPLETE")
    for name, result in (("CC", cc_result), ("RO", ro_result)):
        ok, reason = verify_evidence_refs(result.get("evidence_refs"), evidence_dir)
        if not ok:
            findings.append(f"{name}_EVIDENCE_INVALID:{reason}")
    ok, reason = verify_evidence_refs(evidence_refs, evidence_dir)
    if not ok:
        findings.append(f"INTEGRATED_EVIDENCE_INVALID:{reason}")

    if horizon_update.get("prior_horizon_preserved") is not True:
        findings.append("PRIOR_HORIZON_NOT_PRESERVED")
    for key in ("what_remains", "what_changes", "what_expands", "what_remains_indeterminate"):
        if not isinstance(horizon_update.get(key), str) or not horizon_update[key].strip():
            findings.append(f"HORIZON_DELTA_MISSING:{key}")
    related = horizon_update.get("related_targets_reviewed")
    if not isinstance(related, list) or item_record.get("target_id") not in related:
        findings.append("RECIPROCAL_SCOPE_REVIEW_MISSING")
    time_review = horizon_update.get("time_review", item_record.get("time_review", {}))
    for key in ("past", "present", "future"):
        if time_review.get(key) != "REVIEWED":
            findings.append(f"TIME_REVIEW_INCOMPLETE:{key}")
    axes = horizon_update.get("releveling_3d", item_record.get("releveling_3d", {}))
    for key in ("breadth", "height_and_responsibility", "depth_of_understanding"):
        if axes.get(key) != "REVIEWED":
            findings.append(f"THREE_D_RELEVELING_INCOMPLETE:{key}")

    passed = not findings
    return {
        "target_id": item_record.get("target_id"),
        "cycle_executed": passed,
        "status": "CC_RO_INTEGRATED_CYCLE_COMPLETED" if passed else PENDING,
        "findings": findings,
        "evidence_verified": passed,
        "horizon_id": item_record.get("horizon_id"),
    }



def validate_horizon_completion(
    queue: dict[str, Any],
    evidence_dir: Path,
) -> dict[str, Any]:
    """A whole horizon completes only after every target passes the full CC–RO gate."""
    items = queue.get("items")
    if not isinstance(items, list):
        return {
            "cycle_executed": False,
            "status": "HORIZON_INCOMPLETE",
            "completed_target_count": 0,
            "target_count": 0,
            "findings": ["HORIZON_ITEMS_MISSING"],
        }

    target_ids = [item.get("target_id") for item in items if isinstance(item, dict)]
    expected = queue.get("manifest", {}).get("target_count")
    findings = []
    if len(target_ids) != len(items) or len(set(target_ids)) != len(target_ids):
        findings.append("HORIZON_TARGET_IDENTITIES_INVALID")
    if expected != len(items):
        findings.append("HORIZON_MANIFEST_COUNT_MISMATCH")
    known_ids = set(target_ids)
    horizon_id = queue.get("horizon_id")
    completed = 0

    for item in items:
        target_id = item.get("target_id")
        if item.get("horizon_id") != horizon_id:
            findings.append(f"HORIZON_ID_MISMATCH:{target_id}")
        result = validate_target_completion(
            item,
            item.get("cc", {}),
            item.get("ro", {}),
            item.get("horizon_update", {}),
            item.get("evidence_refs"),
            evidence_dir,
        )
        if not result["cycle_executed"]:
            findings.extend(f"{target_id}:{finding}" for finding in result["findings"])
        if item.get("cycle_executed") is not True:
            findings.append(f"TARGET_NOT_EXECUTED:{target_id}")
        if item.get("status") != "CC_RO_INTEGRATED_CYCLE_COMPLETED":
            findings.append(f"TARGET_NOT_COMPLETE:{target_id}")
        if item.get("reciprocal_return", {}).get("status") != "COMPLETED":
            findings.append(f"RETURN_NOT_COMPLETE:{target_id}")
        related = item.get("horizon_update", {}).get("related_targets_reviewed")
        if isinstance(related, list):
            unknown_links = sorted(set(related) - known_ids)
            if unknown_links:
                findings.append(f"RELATED_TARGETS_UNKNOWN:{target_id}:{','.join(unknown_links)}")
        if (
            result["cycle_executed"]
            and item.get("cycle_executed") is True
            and item.get("status") == "CC_RO_INTEGRATED_CYCLE_COMPLETED"
            and item.get("reciprocal_return", {}).get("status") == "COMPLETED"
        ):
            completed += 1

    passed = not findings and len(items) == expected and bool(items) and completed == len(items)
    return {
        "horizon_id": horizon_id,
        "cycle_executed": passed,
        "status": "WHOLE_HORIZON_CC_RO_COMPLETED" if passed else "HORIZON_INCOMPLETE",
        "target_count": len(items),
        "completed_target_count": completed,
        "findings": findings,
    }


def apply_target_completion(
    item_record: dict[str, Any],
    cc_result: dict[str, Any],
    ro_result: dict[str, Any],
    horizon_update: dict[str, Any],
    evidence_refs: Any,
    evidence_dir: Path,
) -> dict[str, Any]:
    validation = validate_target_completion(
        item_record, cc_result, ro_result, horizon_update, evidence_refs, evidence_dir
    )
    result = dict(item_record)
    normalized_update = dict(horizon_update)
    time_review = normalized_update.get("time_review", item_record.get("time_review", {}))
    releveling_3d = normalized_update.get("releveling_3d", item_record.get("releveling_3d", {}))
    normalized_update.setdefault("time_review", time_review)
    normalized_update.setdefault("releveling_3d", releveling_3d)
    result.update({
        "cc": cc_result,
        "ro": ro_result,
        "reciprocal_return": {"required": True, "status": "COMPLETED" if validation["cycle_executed"] else "PENDING"},
        "time_review": time_review,
        "releveling_3d": releveling_3d,
        "horizon_update": normalized_update,
        "evidence_refs": evidence_refs if isinstance(evidence_refs, list) else [],
        "cycle_executed": validation["cycle_executed"],
        "status": validation["status"],
        "validation_findings": validation["findings"],
    })
    return result
