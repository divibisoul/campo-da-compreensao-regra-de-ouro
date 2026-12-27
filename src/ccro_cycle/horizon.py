"""Integrated CC–RO horizon queue.

This module creates one record per target while keeping every record inside
one shared horizon. Queue creation is not semantic execution. A target can
only be marked executed after both CC investigation and RO metabolization,
their reciprocal return, horizon re-leveling, and evidence verification.
"""
from __future__ import annotations

from collections import Counter
import hashlib
import json
import os
import re
from pathlib import Path
from typing import Any

from .engine_v2 import verify_evidence_refs
from .relational_core import RECURSIVE_MODE_CONTRACT, validate_core_model
from .rung_ladder import append_rung, enrich_rung, validate_ladder

PENDING = "PENDING_CC_RO_INTEGRATED_REVIEW"


def _load_relational_core_preflight(model_path: Path | None = None) -> dict[str, Any]:
    """Load, validate and provenance-check the shared relational-core artifact."""
    repository_root = Path(__file__).resolve().parents[2]
    candidate = Path(model_path) if model_path is not None else repository_root / "data" / "relational-core.v1.json"
    if not candidate.is_absolute():
        if ".." in candidate.parts:
            return {
                "status": "BLOCKED",
                "source_ref": {"path": str(candidate), "sha256": None},
                "findings": [{"code": "RELATIONAL_CORE_MODEL_PATH_UNSAFE", "path": str(candidate), "message": "Model path cannot traverse directories."}],
            }
        candidate = repository_root / candidate
    try:
        resolved_candidate = candidate.resolve()
        relative_candidate = resolved_candidate.relative_to(repository_root.resolve())
        if not relative_candidate.parts or relative_candidate.parts[0] != "data":
            return {
                "status": "BLOCKED",
                "source_ref": {"path": str(resolved_candidate), "sha256": None},
                "findings": [{"code": "RELATIONAL_CORE_MODEL_PATH_UNSAFE", "path": str(resolved_candidate), "message": "Relational core model must resolve inside repository data/."}],
            }
    except (OSError, RuntimeError, ValueError) as exc:
        return {
            "status": "BLOCKED",
            "source_ref": {"path": str(candidate), "sha256": None},
            "findings": [{"code": "RELATIONAL_CORE_MODEL_PATH_UNSAFE", "path": str(candidate), "message": str(exc)}],
        }
    candidate = resolved_candidate
    try:
        raw = candidate.read_bytes()
    except (OSError, ValueError) as exc:
        return {
            "status": "BLOCKED",
            "source_ref": {"path": str(candidate), "sha256": None},
            "findings": [{"code": "RELATIONAL_CORE_MODEL_UNREADABLE", "path": str(candidate), "message": str(exc)}],
        }

    try:
        model = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        return {
            "status": "BLOCKED",
            "source_ref": {"path": str(candidate), "sha256": hashlib.sha256(raw).hexdigest()},
            "findings": [{"code": "RELATIONAL_CORE_MODEL_MALFORMED", "path": str(candidate), "message": str(exc)}],
        }

    validation = validate_core_model(model)
    source_findings: list[dict[str, str]] = []
    source_refs = model.get("source_refs") if isinstance(model, dict) else None
    if isinstance(source_refs, list):
        for index, source_ref in enumerate(source_refs):
            if not isinstance(source_ref, dict):
                continue
            relative_path = source_ref.get("path")
            expected_blob = source_ref.get("git_blob_sha1")
            if not isinstance(relative_path, str) or not relative_path:
                continue
            if "\x00" in relative_path:
                source_findings.append({
                    "code": "RELATIONAL_CORE_SOURCE_PATH_UNSAFE",
                    "path": f"source_refs[{index}].path",
                    "message": "Source reference contains a null byte.",
                })
                continue
            relative_parts = Path(relative_path).parts
            if Path(relative_path).is_absolute() or ".." in relative_parts or not relative_parts or relative_parts[0] not in {"data", "docs", "schemas", "src", "tests"}:
                source_findings.append({
                    "code": "RELATIONAL_CORE_SOURCE_PATH_UNSAFE",
                    "path": f"source_refs[{index}].path",
                    "message": "Source references must stay within data/, docs/, src/ or tests/ and cannot traverse directories.",
                })
                continue
            source_path = (repository_root / relative_path).resolve()
            if repository_root.resolve() not in source_path.parents:
                source_findings.append({
                    "code": "RELATIONAL_CORE_SOURCE_PATH_ESCAPE",
                    "path": f"source_refs[{index}].path",
                    "message": "Source reference escapes the repository root.",
                })
                continue
            try:
                payload = source_path.read_bytes()
            except (OSError, ValueError) as exc:
                source_findings.append({
                    "code": "RELATIONAL_CORE_SOURCE_MISSING",
                    "path": relative_path,
                    "message": str(exc),
                })
                continue
            git_blob_payload = b"blob " + str(len(payload)).encode("ascii") + b"\0" + payload
            actual_blob = hashlib.sha1(git_blob_payload).hexdigest()
            if actual_blob != expected_blob:
                source_findings.append({
                    "code": "RELATIONAL_CORE_SOURCE_HASH_MISMATCH",
                    "path": relative_path,
                    "message": f"Expected {expected_blob}; found {actual_blob}.",
                })

    validation_findings = validation.get("findings", []) if isinstance(validation, dict) else []
    findings = list(validation_findings) + source_findings
    valid = isinstance(validation, dict) and validation.get("valid") is True and not source_findings
    try:
        model_path_label = str(candidate.resolve().relative_to(repository_root.resolve()))
    except ValueError:
        model_path_label = str(candidate.resolve())
    return {
        "status": "PASS" if valid else "BLOCKED",
        "source_ref": {
            "path": model_path_label,
            "sha256": hashlib.sha256(raw).hexdigest(),
        },
        "schema_version": validation.get("schema_version") if isinstance(validation, dict) else None,
        "nucleus_count": validation.get("nucleus_count", 0) if isinstance(validation, dict) else 0,
        "identity_count": validation.get("identity_count", 0) if isinstance(validation, dict) else 0,
        "relation_count": validation.get("relation_count", 0) if isinstance(validation, dict) else 0,
        "center_count": validation.get("center_count", 0) if isinstance(validation, dict) else 0,
        "recursive_mode_count": validation.get("recursive_mode_count", 0) if isinstance(validation, dict) else 0,
        "source_ref_count": validation.get("source_ref_count", 0) if isinstance(validation, dict) else 0,
        "findings": findings,
    }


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
    items = []
    for target in raw_targets:
        items.append({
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
                "length": "PENDING",
                "height_responsibility": "PENDING",
                "depth": "PENDING",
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
        })
    return {
        "schema_version": "1.0.0",
        "horizon_id": horizon_id,
        "source_cycle_id": cycle_result.get("cycle_id"),
        "reapplication_id": reapplication.get("reapplication_id"),
        "cycle_status": "QUEUE_CREATED_NOT_SEMANTICALLY_EXECUTED",
        "operating_contract": {
            "campo_da_compreensao": "investigate_identity_source_context_causes_relations_and_gaps",
            "regra_de_ouro": "universally_absorb_all_input_classes_and_metabolize_findings_without_hierarchizing_perspectives",
            "universal_assimilation": "errors_failures_successes_neutral_information_new_perspectives_relations_and_discoveries_are_all_evolutionary_inputs",
            "reciprocal_operations": ["CCxRO", "ROxCC", "CCxCC", "ROxRO"],
            "recursive_self_application": ["formula", "CC", "RO", "executor", "evidence-validator", "horizon", "series"],
            "reciprocal_return": "append_new_understanding_to_the_affected_rung_and_relations_without_reexecuting_every_global_target",
            "relationship": "ANALYTICAL_DISTINCTION_WITH_OPERATIONAL_INSEPARABILITY",
            "progression": "ASCEND_ONE_RUNG_AT_A_TIME_IN_AN_INVERTED_PYRAMID",
            "each_rung_relevels_the_whole_system": False,
            "each_rung_updates_only_relevant_relations": True,
            "global_horizon_accumulates_step_results": True,
        },
        "manifest": manifest,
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
    """Validate a target result without trusting nested caller-provided shapes."""
    findings: list[str] = []
    if not isinstance(item_record, dict):
        findings.append("TARGET_RECORD_INVALID")
        item_record = {}
    if not isinstance(cc_result, dict):
        findings.append("CC_RESULT_INVALID")
        cc_result = {}
    if not isinstance(ro_result, dict):
        findings.append("RO_RESULT_INVALID")
        ro_result = {}
    if not isinstance(horizon_update, dict):
        findings.append("HORIZON_UPDATE_INVALID")
        horizon_update = {}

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
    if not isinstance(related, list) or any(not _nonempty_text(value) for value in related):
        findings.append("RECIPROCAL_TARGETS_INVALID")
        related = []
    if item_record.get("target_id") not in related:
        findings.append("RECIPROCAL_SCOPE_REVIEW_MISSING")

    time_review = horizon_update.get("time_review", {})
    if not isinstance(time_review, dict):
        findings.append("TIME_REVIEW_INVALID")
        time_review = {}
    if item_record.get("shared_scope") == "LADDER_STEP":
        review_scope = horizon_update.get("review_scope", {})
        temporal_axes = review_scope.get("temporal_axes", []) if isinstance(review_scope, dict) else None
        spatial_axes = review_scope.get("spatial_axes", []) if isinstance(review_scope, dict) else None
        if not _string_list(temporal_axes, allow_empty=True) or not set(temporal_axes).issubset({"past", "present", "future"}):
            findings.append("LADDER_STEP_TEMPORAL_SCOPE_INVALID")
            temporal_axes = []
        if not _string_list(spatial_axes, allow_empty=True) or not set(spatial_axes).issubset({"height", "length", "depth"}):
            findings.append("LADDER_STEP_SPATIAL_SCOPE_INVALID")
            spatial_axes = []
        for key in temporal_axes:
            if time_review.get(key) != "REVIEWED":
                findings.append(f"TIME_REVIEW_INCOMPLETE:{key}")
        ladder_3d = horizon_update.get("ladder_3d", {})
        if not isinstance(ladder_3d, dict):
            findings.append("LADDER_STEP_3D_SCOPE_MISSING")
        else:
            for key in spatial_axes:
                if ladder_3d.get(key) != "REVIEWED":
                    findings.append(f"LADDER_STEP_3D_AXIS_NOT_REVIEWED:{key}")
    else:
        for key in ("past", "present", "future"):
            if time_review.get(key) != "REVIEWED":
                findings.append(f"TIME_REVIEW_INCOMPLETE:{key}")
        axes = horizon_update.get("releveling_3d", {})
        if not isinstance(axes, dict):
            findings.append("THREE_D_RELEVELING_INVALID")
            axes = {}
        for key in ("length", "height_responsibility", "depth"):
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
    if not isinstance(queue, dict):
        return {
            "cycle_executed": False,
            "status": "HORIZON_INCOMPLETE",
            "completed_target_count": 0,
            "target_count": 0,
            "findings": ["HORIZON_RECORD_INVALID"],
        }
    items = queue.get("items")
    if not isinstance(items, list):
        return {
            "cycle_executed": False,
            "status": "HORIZON_INCOMPLETE",
            "completed_target_count": 0,
            "target_count": 0,
            "findings": ["HORIZON_ITEMS_MISSING"],
        }

    findings: list[str] = []
    target_ids: list[str] = []
    for index, item in enumerate(items):
        if not isinstance(item, dict):
            findings.append(f"HORIZON_TARGET_RECORD_INVALID:{index}")
            continue
        target_id = item.get("target_id")
        if not _nonempty_text(target_id):
            findings.append(f"HORIZON_TARGET_ID_INVALID:{index}")
            continue
        target_ids.append(target_id)

    if len(target_ids) != len(items) or len(set(target_ids)) != len(target_ids):
        findings.append("HORIZON_TARGET_IDENTITIES_INVALID")
    manifest = queue.get("manifest")
    if not isinstance(manifest, dict):
        findings.append("HORIZON_MANIFEST_INVALID")
        expected = None
    else:
        expected = manifest.get("target_count")
    if expected != len(items):
        findings.append("HORIZON_MANIFEST_COUNT_MISMATCH")
    known_ids = set(target_ids)
    horizon_id = queue.get("horizon_id")
    completed = 0

    for index, item in enumerate(items):
        if not isinstance(item, dict):
            continue
        target_id = item.get("target_id")
        if item.get("horizon_id") != horizon_id:
            findings.append(f"HORIZON_ID_MISMATCH:{target_id}")
        validation_findings = item.get("validation_findings", [])
        if isinstance(validation_findings, list) and "TARGET_RESULT_MISSING" in validation_findings:
            continue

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
        reciprocal_return = item.get("reciprocal_return", {})
        if not isinstance(reciprocal_return, dict) or reciprocal_return.get("status") != "COMPLETED":
            findings.append(f"RETURN_NOT_COMPLETE:{target_id}")
        horizon_update = item.get("horizon_update", {})
        related = horizon_update.get("related_targets_reviewed") if isinstance(horizon_update, dict) else None
        if related is not None:
            if not isinstance(related, list) or any(not _nonempty_text(value) for value in related):
                findings.append(f"RELATED_TARGETS_INVALID:{target_id}")
            else:
                unknown_links = sorted(set(related) - known_ids)
                if unknown_links:
                    findings.append(f"RELATED_TARGETS_UNKNOWN:{target_id}:{','.join(unknown_links)}")
        if (
            result["cycle_executed"]
            and item.get("cycle_executed") is True
            and item.get("status") == "CC_RO_INTEGRATED_CYCLE_COMPLETED"
            and isinstance(reciprocal_return, dict)
            and reciprocal_return.get("status") == "COMPLETED"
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
    result.update({
        "cc": cc_result,
        "ro": ro_result,
        "reciprocal_return": {"required": True, "status": "COMPLETED" if validation["cycle_executed"] else "PENDING"},
        "horizon_update": horizon_update,
        "evidence_refs": evidence_refs if isinstance(evidence_refs, list) else [],
        "cycle_executed": validation["cycle_executed"],
        "status": validation["status"],
        "validation_findings": validation["findings"],
    })
    return result


# The universal assimilation contract extends the original failure-oriented C2:
# every input is material for evolution; errors are one class of input, not the
# condition that makes a cycle meaningful.
MAX_SEMANTIC_CYCLES = 150
FORMULA_STAGES = ("object_profile", "constants", "audit", "inventory", "transmutation", "fusion")
RECIPROCAL_OPERATIONS = tuple(RECURSIVE_MODE_CONTRACT)
ABSORPTION_CLASSES = {
    "ERROR", "FAILURE", "CONTRADICTION", "GAP", "SUCCESS", "NEUTRAL",
    "NEW_PERSPECTIVE", "RELATION", "OBSERVATION", "DISCOVERY", "CONTEXT", "OTHER",
}
ADVANCE_TRIGGERS = {
    "NEW_FINDING", "VALIDATION_FAILURE", "NEW_EVIDENCE", "SCOPE_EXPANSION",
    "NEW_PERSPECTIVE", "NON_ERROR_INPUT", "SUCCESS_SIGNAL", "NEUTRAL_SIGNAL",
    "RELATION_DISCOVERED", "OBSERVATION", "DISCOVERY", "CONTEXT_CHANGE",
}
CANONICAL_PREFLIGHT_CHECKS = (
    "THREE_GATE_CRITERIA",
    "NINE_SDTAN_PHASES",
    "FOURTEEN_AUDIT_DIMENSION_CRITERIA",
    "EIGHT_STATE_DEFINITIONS",
    "SIX_CLASS_DEFINITIONS",
    "ENR_MRO_RE_SCHEMAS",
    "TWENTY_SEVEN_POSITION_MAPPING",
    "THIRTY_MODE_REGISTRY",
    "RULE_INVENTORY_RECONCILED",
)

# Partial trust registry. Only the 27-position structural mapping was
# recovered from the RO-CICLO-05 primary project manual and formalized in a
# separately versioned artifact. Operational criteria/calibration remain open.
# All other prerequisites stay untrusted until their own canonical source and
# SHA-256 are recovered. User-provided PASS claims cannot populate this map.
TRUSTED_CANONICAL_DEFINITION_SHAS: dict[str, dict[str, str]] = {
    "TWENTY_SEVEN_POSITION_MAPPING": {
        "docs/CCRO-27-POSICOES-MATRIZ-RECOBRADA.md":
            "9771fbc7438752d65496dadfd2494d36b804a67cce32eede1df8cfe2a7d91aaa",
    },
}

CONSTANT_APPLICATION_SITES = ("A", "I", "T", "F")


def _nonempty_text(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _string_list(value: Any, *, allow_empty: bool = False) -> bool:
    return (
        isinstance(value, list)
        and (allow_empty or bool(value))
        and all(_nonempty_text(item) for item in value)
    )


def _verify_refs(refs: Any, evidence_dir: Path, label: str, findings: list[str]) -> None:
    ok, reason = verify_evidence_refs(refs, evidence_dir)
    if not ok:
        findings.append(f"EVIDENCE_INVALID:{label}:{reason}")


def _validate_formula_trace(
    target_id: str,
    target_type: str,
    trace: Any,
    evidence_dir: Path,
) -> tuple[list[str], str | None]:
    """Validate O/C/A/I/T/F plus universal absorption, the four recursive products,
    and explicit self-application. This validates supplied work/evidence; it does
    not generate or pretend to have generated semantic reasoning.
    """
    findings: list[str] = []
    if not isinstance(trace, dict):
        return ["FORMULA_TRACE_MISSING"], None

    for stage in FORMULA_STAGES:
        if not isinstance(trace.get(stage), dict):
            findings.append(f"FORMULA_STAGE_MISSING:{stage}")

    object_profile = trace.get("object_profile", {})
    if isinstance(object_profile, dict):
        if object_profile.get("object_id") != target_id:
            findings.append("OBJECT_IDENTITY_MISMATCH")
        if object_profile.get("object_type") != target_type:
            findings.append("OBJECT_TYPE_MISMATCH")
        for key in ("scope", "context"):
            if not _nonempty_text(object_profile.get(key)):
                findings.append(f"OBJECT_PROFILE_MISSING:{key}")
        for key in ("source_refs", "dependencies", "constraints"):
            if not _string_list(object_profile.get(key), allow_empty=(key == "dependencies")):
                findings.append(f"OBJECT_PROFILE_INVALID:{key}")

    constants = trace.get("constants", {})
    c1 = constants.get("C1") if isinstance(constants, dict) else None
    c2 = constants.get("C2") if isinstance(constants, dict) else None
    if not isinstance(c1, dict) or c1.get("status") not in {"PASS", "PRESERVED"}:
        findings.append("C1_PRESERVATION_NOT_CONFIRMED")
    else:
        if not _nonempty_text(c1.get("reason")):
            findings.append("C1_REASON_MISSING")
        _verify_refs(c1.get("evidence_refs"), evidence_dir, f"{target_id}:C1", findings)

    if not isinstance(c2, dict):
        findings.append("C2_ASSIMILATION_NOT_RECORDED")
    else:
        c2_status = c2.get("status")
        allowed_c2 = {
            "CONVERTED", "ABSORBED", "RETAINED_AS_CONTEXT",
            "EXPANSION_DERIVED", "JUSTIFIED_NO_CHANGE",
        }
        if c2_status not in allowed_c2:
            findings.append("C2_STATUS_INVALID")
        if not _nonempty_text(c2.get("reason")):
            findings.append("C2_REASON_MISSING")
        _verify_refs(c2.get("evidence_refs"), evidence_dir, f"{target_id}:C2", findings)

    # The historical formula contains C at every nesting level:
    # A(O,C), I(A,C), T(I,C), F(T,C). One global C1/C2 declaration is not
    # sufficient; both constants must be shown operating at all four sites.
    constant_applications = trace.get("constant_applications")
    if not isinstance(constant_applications, dict):
        findings.append("CONSTANT_APPLICATIONS_MISSING")
    else:
        for site in CONSTANT_APPLICATION_SITES:
            site_record = constant_applications.get(site)
            if not isinstance(site_record, dict):
                findings.append(f"CONSTANT_APPLICATION_MISSING:{site}")
                continue
            for constant_name in ("C1", "C2"):
                applied = site_record.get(constant_name)
                if not isinstance(applied, dict) or applied.get("status") != "APPLIED":
                    findings.append(f"CONSTANT_NOT_APPLIED:{site}:{constant_name}")
                    continue
                if not _nonempty_text(applied.get("result")):
                    findings.append(f"CONSTANT_APPLICATION_RESULT_MISSING:{site}:{constant_name}")
                _verify_refs(
                    applied.get("evidence_refs"),
                    evidence_dir,
                    f"{target_id}:constant:{site}:{constant_name}",
                    findings,
                )

    absorption = trace.get("absorption")
    if not isinstance(absorption, dict):
        findings.append("UNIVERSAL_ABSORPTION_MISSING")
        input_class = None
    else:
        input_class = absorption.get("input_class")
        if input_class not in ABSORPTION_CLASSES:
            findings.append("ABSORPTION_INPUT_CLASS_INVALID")
        for key in ("absorbed_content", "evolutionary_effect"):
            if not _nonempty_text(absorption.get(key)):
                findings.append(f"ABSORPTION_MISSING:{key}")
        if not _string_list(absorption.get("affected_relations"), allow_empty=True):
            findings.append("ABSORPTION_RELATIONS_INVALID")
        _verify_refs(absorption.get("evidence_refs"), evidence_dir, f"{target_id}:absorption", findings)

    audit = trace.get("audit", {})
    audit_findings = audit.get("findings") if isinstance(audit, dict) else None
    if not isinstance(audit_findings, list):
        findings.append("AUDIT_FINDINGS_INVALID")
        audit_findings = []
    if isinstance(audit, dict):
        if not _nonempty_text(audit.get("cause_analysis")):
            findings.append("AUDIT_CAUSE_ANALYSIS_MISSING")
        _verify_refs(audit.get("evidence_refs"), evidence_dir, f"{target_id}:audit", findings)
    actionable_ids: set[str] = set()
    for index, finding in enumerate(audit_findings):
        if not isinstance(finding, dict) or not _nonempty_text(finding.get("finding_id")):
            findings.append(f"AUDIT_FINDING_INVALID:{index}")
            continue
        if finding.get("actionable", True) is True:
            actionable_ids.add(finding["finding_id"])

    if actionable_ids and (not isinstance(c2, dict) or c2.get("status") != "CONVERTED"):
        findings.append("C2_ACTIONABLE_FINDING_NOT_CONVERTED")
    if not actionable_ids and isinstance(c2, dict) and c2.get("status") == "CONVERTED":
        findings.append("C2_CONVERSION_WITHOUT_ACTIONABLE_FINDING")

    inventory = trace.get("inventory", {})
    if isinstance(inventory, dict):
        for key in ("source_refs", "items"):
            if not _string_list(inventory.get(key)):
                findings.append(f"INVENTORY_INVALID:{key}")
        if not _string_list(inventory.get("dependencies"), allow_empty=True):
            findings.append("INVENTORY_INVALID:dependencies")
        if not isinstance(inventory.get("coverage"), dict) or inventory["coverage"].get("status") != "REVIEWED":
            findings.append("INVENTORY_COVERAGE_NOT_REVIEWED")

    transmutation = trace.get("transmutation", {})
    duals = transmutation.get("duals") if isinstance(transmutation, dict) else None
    if not isinstance(duals, list):
        findings.append("TRANSMUTATION_DUALS_INVALID")
        duals = []
    dual_ids = {
        item.get("finding_id") for item in duals
        if isinstance(item, dict) and item.get("status") == "DERIVED"
    }
    for finding_id in sorted(actionable_ids - dual_ids):
        findings.append(f"DUAL_NOT_DERIVED:{finding_id}")

    if isinstance(transmutation, dict):
        decision = transmutation.get("capacity_decision")
        if not isinstance(decision, dict) or decision.get("strategy") not in {
            "REUSE", "IMPROVE", "MERGE", "CREATE", "JUSTIFIED_NONE"
        }:
            findings.append("CAPABILITY_DECISION_INVALID")
        elif not _nonempty_text(decision.get("reason")):
            findings.append("CAPABILITY_DECISION_REASON_MISSING")
        elif not _string_list(decision.get("capability_ids"), allow_empty=(decision.get("strategy") == "JUSTIFIED_NONE")):
            findings.append("CAPABILITY_DECISION_IDS_INVALID")

        application = transmutation.get("application")
        if not isinstance(application, dict) or application.get("status") not in {"APPLIED", "NO_CHANGE_JUSTIFIED"}:
            findings.append("TRANSMUTATION_APPLICATION_INCOMPLETE")
        else:
            _verify_refs(application.get("evidence_refs"), evidence_dir, f"{target_id}:transmutation:application", findings)

        tests = transmutation.get("tests")
        if not isinstance(tests, list) or not tests:
            findings.append("TRANSMUTATION_TESTS_MISSING")
        else:
            for index, test in enumerate(tests):
                if not isinstance(test, dict) or test.get("status") != "PASS" or not _nonempty_text(test.get("name")):
                    findings.append(f"TRANSMUTATION_TEST_NOT_PASSED:{index}")
                    continue
                _verify_refs(test.get("evidence_refs"), evidence_dir, f"{target_id}:transmutation:test:{index}", findings)

        validation = transmutation.get("validation")
        if not isinstance(validation, dict) or validation.get("status") != "PASS":
            findings.append("TRANSMUTATION_VALIDATION_NOT_PASSED")
        else:
            _verify_refs(validation.get("evidence_refs"), evidence_dir, f"{target_id}:transmutation:validation", findings)

    fusion = trace.get("fusion", {})
    if isinstance(fusion, dict):
        if not _nonempty_text(fusion.get("merge_decision")):
            findings.append("FUSION_DECISION_MISSING")
        if not _string_list(fusion.get("capability_ids"), allow_empty=True):
            findings.append("FUSION_CAPABILITY_IDS_INVALID")
        if not _string_list(fusion.get("relations"), allow_empty=True):
            findings.append("FUSION_RELATIONS_MISSING")
        if not _string_list(fusion.get("effects"), allow_empty=True):
            findings.append("FUSION_EFFECTS_MISSING")
        if not _string_list(fusion.get("costs_and_risks"), allow_empty=True):
            findings.append("FUSION_COSTS_AND_RISKS_MISSING")
        if not _string_list(fusion.get("residual_gaps"), allow_empty=True):
            findings.append("FUSION_RESIDUAL_GAPS_INVALID")
        propagation = fusion.get("propagation_assessment")
        if not isinstance(propagation, dict) or propagation.get("status") != "REVIEWED":
            findings.append("FUSION_PROPAGATION_NOT_REVIEWED")
        elif not _string_list(propagation.get("contexts"), allow_empty=True):
            findings.append("FUSION_PROPAGATION_CONTEXTS_INVALID")
        next_state = fusion.get("next_state")
        if not isinstance(next_state, dict) or next_state.get("status") != "DERIVED":
            findings.append("FUSION_SUCCESSOR_STATE_MISSING")
        else:
            for key in ("what_remains", "what_changes", "what_expands", "what_remains_indeterminate", "next_cycle_basis"):
                if not _nonempty_text(next_state.get(key)):
                    findings.append(f"FUSION_SUCCESSOR_STATE_MISSING:{key}")
            _verify_refs(next_state.get("evidence_refs"), evidence_dir, f"{target_id}:fusion:next_state", findings)
        _verify_refs(fusion.get("evidence_refs"), evidence_dir, f"{target_id}:fusion", findings)

    operations = trace.get("reciprocal_operations")
    if not isinstance(operations, dict):
        findings.append("RECIPROCAL_OPERATIONS_MISSING")
        operations = {}
    for operation in RECIPROCAL_OPERATIONS:
        result = operations.get(operation)
        if not isinstance(result, dict) or result.get("status") != "COMPLETED" or not _nonempty_text(result.get("result")):
            findings.append(f"RECIPROCAL_OPERATION_MISSING:{operation}")
            continue
        _verify_refs(result.get("evidence_refs"), evidence_dir, f"{target_id}:{operation}", findings)
        recursive = result.get("recursive_application")
        if not isinstance(recursive, dict) or recursive.get("status") != "COMPLETED":
            findings.append(f"RECURSIVE_OPERATION_SELF_APPLICATION_MISSING:{operation}")
        else:
            if not _nonempty_text(recursive.get("result")):
                findings.append(f"RECURSIVE_OPERATION_RESULT_MISSING:{operation}")
            _verify_refs(recursive.get("evidence_refs"), evidence_dir, f"{target_id}:{operation}:recursive", findings)

    self_application = trace.get("self_application")
    if not isinstance(self_application, dict) or self_application.get("status") != "COMPLETED":
        findings.append("SELF_APPLICATION_MISSING")
    else:
        required_self_targets = {"formula", "CC", "RO", "executor", "evidence-validator", "horizon", "series"}
        targets = set(self_application.get("targeted_objects", [])) if isinstance(self_application.get("targeted_objects"), list) else set()
        if not required_self_targets.issubset(targets):
            findings.append("SELF_APPLICATION_SCOPE_INCOMPLETE")
        if not _nonempty_text(self_application.get("result")):
            findings.append("SELF_APPLICATION_RESULT_MISSING")
        _verify_refs(self_application.get("evidence_refs"), evidence_dir, f"{target_id}:self_application", findings)

    _verify_refs(trace.get("evidence_refs"), evidence_dir, f"{target_id}:formula", findings)
    return findings, input_class



CYCLE_ABSORPTION_DISPOSITIONS = {
    "INTEGRATED", "PRESERVED_CONTEXT", "EXPANSION_TRIGGERED",
    "SUCCESS_MECHANISM_RETAINED", "NO_CHANGE_JUSTIFIED",
}


def _validate_cycle_input_absorptions(
    inputs: Any,
    evidence_dir: Path,
) -> tuple[list[str], Counter[str]]:
    """Assimilate cycle-level incoming material independently of target completion.

    This permits a new perspective or successful/neutral input to be genuinely
    preserved and metabolized even while the full 364-target horizon remains
    blocked. It never promotes the whole horizon by itself.
    """
    findings: list[str] = []
    classes: Counter[str] = Counter()
    if not isinstance(inputs, list) or not inputs:
        return ["CYCLE_INPUT_ABSORPTION_MISSING"], classes
    seen_ids: set[str] = set()
    for index, item in enumerate(inputs):
        if not isinstance(item, dict):
            findings.append(f"CYCLE_INPUT_ABSORPTION_INVALID:{index}")
            continue
        input_id = item.get("input_id")
        input_class = item.get("input_class")
        if not _nonempty_text(input_id) or input_id in seen_ids:
            findings.append(f"CYCLE_INPUT_ID_INVALID:{index}")
        else:
            seen_ids.add(input_id)
        if input_class not in ABSORPTION_CLASSES:
            findings.append(f"CYCLE_INPUT_CLASS_INVALID:{index}")
        else:
            classes[input_class] += 1
        for key in ("absorbed_content", "evolutionary_effect", "reason"):
            if not _nonempty_text(item.get(key)):
                findings.append(f"CYCLE_INPUT_MISSING:{index}:{key}")
        if item.get("disposition") not in CYCLE_ABSORPTION_DISPOSITIONS:
            findings.append(f"CYCLE_INPUT_DISPOSITION_INVALID:{index}")
        if not _string_list(item.get("affected_relations"), allow_empty=True):
            findings.append(f"CYCLE_INPUT_RELATIONS_INVALID:{index}")
        if not _string_list(item.get("source_refs")):
            findings.append(f"CYCLE_INPUT_SOURCES_MISSING:{index}")
        _verify_refs(item.get("evidence_refs"), evidence_dir, f"cycle-input:{input_id or index}", findings)
    return findings, classes


def _validate_canonical_preflight(preflight: Any, evidence_dir: Path) -> list[str]:
    """Expose every blocked canonical definition instead of collapsing the gate to one opaque finding."""
    findings: list[str] = []
    if not isinstance(preflight, dict):
        return ["CANONICAL_PREFLIGHT_MISSING"]
    status = preflight.get("status")
    if status not in {"PASS", "BLOCKED"}:
        return ["CANONICAL_PREFLIGHT_STATUS_INVALID"]
    checks = preflight.get("checks")
    if not isinstance(checks, dict):
        return ["CANONICAL_PREFLIGHT_CHECKS_MISSING"]

    expected_checks = set(CANONICAL_PREFLIGHT_CHECKS)
    if set(checks) != expected_checks:
        findings.append("CANONICAL_PREFLIGHT_CHECK_SET_MISMATCH")
    blocked_count = 0
    if status == "BLOCKED":
        findings.append("CANONICAL_PREFLIGHT_BLOCKED")

    for check_id in CANONICAL_PREFLIGHT_CHECKS:
        item = checks.get(check_id)
        if not isinstance(item, dict):
            findings.append(f"CANONICAL_DEFINITION_UNRECOVERED:{check_id}")
            blocked_count += 1
            continue

        if item.get("status") != "PASS":
            findings.append(f"CANONICAL_DEFINITION_UNRECOVERED:{check_id}")
            blocked_count += 1
            _verify_refs(
                item.get("evidence_refs"),
                evidence_dir,
                f"canonical-preflight:{check_id}:blocked-evidence",
                findings,
            )
            continue

        trusted = TRUSTED_CANONICAL_DEFINITION_SHAS.get(check_id)
        if not isinstance(trusted, dict) or not trusted:
            findings.append(f"CANONICAL_SOURCE_NOT_TRUSTED:{check_id}")
            continue
        provided = item.get("definition_refs")
        if not isinstance(provided, dict) or provided != trusted:
            findings.append(f"CANONICAL_DEFINITION_SOURCE_MISMATCH:{check_id}")
            continue
        refs = [{"path": path, "sha256": digest} for path, digest in trusted.items()]
        _verify_refs(refs, evidence_dir, f"canonical-preflight:{check_id}", findings)
        _verify_refs(item.get("evidence_refs"), evidence_dir, f"canonical-preflight:{check_id}:audit", findings)

    _verify_refs(preflight.get("evidence_refs"), evidence_dir, "canonical-preflight:integrated", findings)
    if status == "PASS" and blocked_count:
        findings.append("CANONICAL_PREFLIGHT_STATUS_CONTRADICTS_CHECKS")
    if status == "BLOCKED" and blocked_count == 0:
        findings.append("CANONICAL_PREFLIGHT_BLOCKED_WITHOUT_BLOCKERS")
    return sorted(set(findings))

def load_relational_core_preflight(model_path: Path | None = None) -> dict[str, Any]:
    """Public preflight entry point shared by the existing engine and horizon validators."""
    return _load_relational_core_preflight(model_path)


def apply_horizon_cycle(
    queue: dict[str, Any],
    cycle_input: dict[str, Any],
    evidence_dir: Path,
    prior_cycles: list[dict[str, Any]] | None = None,
    relational_core_model_path: Path | None = None,
) -> dict[str, Any]:
    """Apply the full CC–RO formula to every target in one shared horizon.

    Every input class is assimilable, not only errors. A cycle is a genuine
    advancement only when its trigger carries new information or context.
    Failed/partial cycles remain recorded as incomplete and can be followed by
    a causally linked successor; they are never silently promoted.
    """
    prior = list(prior_cycles or [])
    findings: list[str] = []
    if not isinstance(queue, dict) or not isinstance(cycle_input, dict):
        raise TypeError("queue and cycle_input must be dictionaries")

    relational_core_preflight = _load_relational_core_preflight(relational_core_model_path)
    relational_core_passed = relational_core_preflight.get("status") == "PASS"
    if not relational_core_passed:
        findings.extend(
            f"RELATIONAL_CORE_PREFLIGHT:{item.get('code', 'UNKNOWN')}"
            for item in relational_core_preflight.get("findings", [])
            if isinstance(item, dict)
        )

    series_id = cycle_input.get("series_id")
    cycle_number = cycle_input.get("cycle_number")
    cycle_id = cycle_input.get("cycle_id")
    previous_cycle_id = cycle_input.get("previous_cycle_id")
    if not _nonempty_text(series_id) or not _nonempty_text(cycle_id):
        findings.append("SERIES_IDENTITY_MISSING")
    if not isinstance(cycle_number, int) or isinstance(cycle_number, bool) or not (1 <= cycle_number <= MAX_SEMANTIC_CYCLES):
        findings.append("CYCLE_NUMBER_OUT_OF_RANGE")
    if any(not isinstance(item, dict) for item in prior):
        findings.append("PRIOR_CYCLE_RECORD_INVALID")
    prior_ids = [item.get("cycle_id") for item in prior if isinstance(item, dict)]
    prior_numbers = [item.get("cycle_number") for item in prior if isinstance(item, dict)]
    if len(prior_ids) != len(set(prior_ids)) or len(prior_numbers) != len(set(prior_numbers)):
        findings.append("PRIOR_CYCLE_SEQUENCE_HAS_DUPLICATES")

    if not prior:
        if cycle_number != 1 or previous_cycle_id is not None:
            findings.append("PREDECESSOR_MISSING_FOR_INITIAL_CYCLE")
    else:
        ordered_prior = sorted(prior, key=lambda item: item.get("cycle_number", 0) if isinstance(item, dict) else 0)
        expected_numbers = list(range(1, len(ordered_prior) + 1))
        actual_numbers = [item.get("cycle_number") for item in ordered_prior if isinstance(item, dict)]
        if actual_numbers != expected_numbers:
            findings.append("PRIOR_CYCLE_SEQUENCE_HAS_GAPS")
        previous_id = None
        for index, prior_record in enumerate(ordered_prior):
            if not isinstance(prior_record, dict):
                continue
            if prior_record.get("series_id") != series_id:
                findings.append(f"PRIOR_CYCLE_SERIES_MISMATCH:{index + 1}")
            if not _nonempty_text(prior_record.get("cycle_id")):
                findings.append(f"PRIOR_CYCLE_ID_MISSING:{index + 1}")
            if prior_record.get("previous_cycle_id") != previous_id:
                findings.append(f"PRIOR_CYCLE_LINK_INVALID:{index + 1}")
            previous_id = prior_record.get("cycle_id")
        latest = ordered_prior[-1]
        if isinstance(cycle_number, int) and not isinstance(cycle_number, bool) and cycle_number != latest.get("cycle_number", 0) + 1:
            findings.append("PREDECESSOR_SEQUENCE_GAP")
        if previous_cycle_id != latest.get("cycle_id"):
            findings.append("PREDECESSOR_ID_MISMATCH")

    trigger = cycle_input.get("trigger")
    if not isinstance(trigger, dict) or trigger.get("type") not in ADVANCE_TRIGGERS or not _nonempty_text(trigger.get("reason")):
        findings.append("TRIGGER_NOT_ACTIONABLE")
    else:
        _verify_refs(trigger.get("evidence_refs"), evidence_dir, "cycle:trigger", findings)

    cycle_input_absorption_findings, cycle_input_classes = _validate_cycle_input_absorptions(
        cycle_input.get("input_absorptions"), evidence_dir
    )
    findings.extend(cycle_input_absorption_findings)

    predecessor_state_sha256 = cycle_input.get("predecessor_state_sha256")
    inherited_context = cycle_input.get("inherited_context")
    if cycle_number == 1:
        if predecessor_state_sha256 is not None or inherited_context is not None:
            findings.append("INITIAL_CYCLE_HAS_UNEXPECTED_PREDECESSOR_STATE")
    elif prior:
        latest_for_state = max(prior, key=lambda item: item.get("cycle_number", 0))
        expected_predecessor_state = latest_for_state.get("successor_state_sha256")
        if not _nonempty_text(expected_predecessor_state):
            findings.append("PREDECESSOR_SUCCESSOR_STATE_MISSING")
        if predecessor_state_sha256 != expected_predecessor_state:
            findings.append("PREDECESSOR_SUCCESSOR_STATE_MISMATCH")
        if not _nonempty_text(inherited_context):
            findings.append("PREDECESSOR_CONTEXT_NOT_INHERITED")
    else:
        if not _nonempty_text(predecessor_state_sha256) or not _nonempty_text(inherited_context):
            findings.append("PREDECESSOR_CONTEXT_NOT_INHERITED")

    canonical_preflight_findings = _validate_canonical_preflight(
        cycle_input.get("canonical_preflight"), evidence_dir
    )
    findings.extend(canonical_preflight_findings)

    queue_items = queue.get("items")
    manifest = queue.get("manifest")
    if not isinstance(queue_items, list) or not queue_items:
        findings.append("HORIZON_ITEMS_MISSING")
        queue_items = []
    if not isinstance(manifest, dict):
        findings.append("HORIZON_MANIFEST_MISSING")
        manifest = {}
    manifest_ids = []
    for index, item in enumerate(queue_items):
        if not isinstance(item, dict) or not _nonempty_text(item.get("target_id")):
            findings.append(f"HORIZON_TARGET_ID_INVALID:{index}")
            continue
        manifest_ids.append(item["target_id"])
    if len(manifest_ids) != len(queue_items) or len(set(manifest_ids)) != len(manifest_ids):
        findings.append("HORIZON_TARGET_IDENTITIES_INVALID")
    if manifest.get("target_count") != len(queue_items) or manifest.get("unique_target_count") != len(set(manifest_ids)):
        findings.append("HORIZON_MANIFEST_COUNT_MISMATCH")

    target_results = cycle_input.get("target_results")
    if not isinstance(target_results, list):
        findings.append("TARGET_RESULTS_MISSING")
        target_results = []
    result_ids = []
    if isinstance(target_results, list):
        for index, item in enumerate(target_results):
            if not isinstance(item, dict) or not _nonempty_text(item.get("target_id")):
                findings.append(f"TARGET_RESULT_ID_INVALID:{index}")
                continue
            result_ids.append(item["target_id"])
    if len(result_ids) != len(target_results) or len(result_ids) != len(set(result_ids)):
        findings.append("TARGET_RESULT_IDENTITIES_INVALID")
    if set(result_ids) != set(manifest_ids) or len(result_ids) != len(manifest_ids):
        findings.append("TARGET_COVERAGE_MISMATCH")

    by_id = {item["target_id"]: item for item in target_results if isinstance(item, dict) and _nonempty_text(item.get("target_id"))}
    updated_items: list[dict[str, Any]] = []
    input_classes: Counter[str] = Counter()
    absorbed_input_count = 0

    for item in queue_items:
        if not isinstance(item, dict):
            findings.append("HORIZON_TARGET_RECORD_INVALID")
            continue
        target_id = item.get("target_id")
        target_result = by_id.get(target_id)
        if not relational_core_passed:
            pending = dict(item)
            pending["cycle_executed"] = False
            pending["status"] = PENDING
            pending["validation_findings"] = ["RELATIONAL_CORE_PREFLIGHT_BLOCKED"]
            if isinstance(target_result, dict) and isinstance(target_result.get("formula_trace"), dict):
                pending["proposed_formula_trace"] = target_result.get("formula_trace")
            updated_items.append(pending)
            continue
        if target_result is None:
            pending = dict(item)
            pending["cycle_executed"] = False
            pending["status"] = PENDING
            pending["validation_findings"] = ["TARGET_RESULT_MISSING"]
            updated_items.append(pending)
            continue

        formula_findings, input_class = _validate_formula_trace(
            target_id,
            item.get("target_type", "UNCLASSIFIED"),
            target_result.get("formula_trace"),
            evidence_dir,
        )
        if input_class is not None and not formula_findings:
            input_classes[input_class] += 1
            absorbed_input_count += 1

        cc_result = target_result.get("cc_result", {})
        ro_result = target_result.get("ro_result", {})
        horizon_update = target_result.get("horizon_update", {})
        evidence_refs = target_result.get("evidence_refs")
        completed = apply_target_completion(
            item, cc_result, ro_result, horizon_update, evidence_refs, evidence_dir
        )
        if formula_findings:
            completed["cycle_executed"] = False
            completed["status"] = PENDING
            completed["reciprocal_return"] = {"required": True, "status": "PENDING"}
            completed["validation_findings"] = sorted(set(completed.get("validation_findings", []) + formula_findings))
        completed["formula_trace"] = target_result.get("formula_trace")
        completed["assimilation_class"] = input_class
        updated_items.append(completed)

    updated_queue = dict(queue)
    updated_queue["items"] = updated_items
    updated_queue["completed_target_count"] = sum(1 for item in updated_items if item.get("cycle_executed") is True)
    horizon_validation = validate_horizon_completion(updated_queue, evidence_dir)
    findings.extend(horizon_validation.get("findings", []))
    if any(item.get("validation_findings") for item in updated_items):
        findings.extend(
            f"{item.get('target_id')}:{finding}"
            for item in updated_items
            for finding in item.get("validation_findings", [])
        )

    passed = (
        not findings
        and horizon_validation.get("cycle_executed") is True
        and len(target_results) == len(queue_items)
        and absorbed_input_count == len(queue_items)
    )
    updated_queue["cycle_executed"] = passed
    updated_queue["cycle_status"] = (
        "WHOLE_HORIZON_CC_RO_COMPLETED" if passed else "HORIZON_INCOMPLETE"
    )

    successor_states = [
        item.get("formula_trace", {}).get("fusion", {}).get("next_state")
        for item in updated_items
        if isinstance(item.get("formula_trace"), dict)
        and isinstance(item.get("formula_trace", {}).get("fusion"), dict)
        and isinstance(item.get("formula_trace", {}).get("fusion", {}).get("next_state"), dict)
    ]
    successor_state_sha256 = hashlib.sha256(_canonical_json(successor_states)).hexdigest() if len(successor_states) == len(updated_items) and successor_states else None

    cycle_record = {
        "schema_version": "1.0.0",
        "series_id": series_id,
        "cycle_number": cycle_number,
        "cycle_id": cycle_id,
        "attempt_id": cycle_input.get("attempt_id") or cycle_id,
        "previous_cycle_id": previous_cycle_id,
        "predecessor_state_sha256": predecessor_state_sha256,
        "successor_state_sha256": successor_state_sha256,
        "inherited_context": inherited_context,
        "horizon_id": queue.get("horizon_id"),
        "trigger": trigger,
        "formula": "R(n+1)=F(T(I(A(O,C),C),C),C)",
        "formula_stages": list(FORMULA_STAGES),
        "canonical_preflight_checks": list(CANONICAL_PREFLIGHT_CHECKS),
        "canonical_preflight_state": "PASS" if not canonical_preflight_findings else "BLOCKED",
        "canonical_preflight_findings": canonical_preflight_findings,
        "relational_core_preflight_state": relational_core_preflight.get("status"),
        "relational_core_preflight": relational_core_preflight,
        "reciprocal_operations": list(RECIPROCAL_OPERATIONS),
        "universal_absorption": True,
        "incoming_input_count": sum(cycle_input_classes.values()),
        "incoming_input_classes": dict(sorted(cycle_input_classes.items())),
        "cycle_input_absorption_findings": cycle_input_absorption_findings,
        "target_count": len(queue_items),
        "completed_target_count": updated_queue["completed_target_count"],
        "absorbed_input_count": absorbed_input_count,
        "absorbed_input_classes": dict(sorted(input_classes.items())),
        "cycle_executed": passed,
        "status": updated_queue["cycle_status"],
        "findings": sorted(set(findings)),
        "target_summaries": [
            {
                "target_id": item.get("target_id"),
                "cycle_executed": item.get("cycle_executed") is True,
                "assimilation_class": item.get("assimilation_class"),
                "findings": item.get("validation_findings", []),
            }
            for item in updated_items
        ],
        "target_application_record_count": sum(
            1 for item in updated_items if isinstance(item.get("formula_trace"), dict)
        ),
        "blocked_target_proposals": [
            {
                "target_id": item.get("target_id"),
                "status": "NOT_APPLIED",
                "formula_trace": item.get("proposed_formula_trace"),
            }
            for item in updated_items
            if isinstance(item.get("proposed_formula_trace"), dict)
        ],
        "target_application_records": [
            {
                "target_id": item.get("target_id"),
                "cycle_executed": item.get("cycle_executed") is True,
                "assimilation_class": item.get("assimilation_class"),
                "cc": item.get("cc"),
                "ro": item.get("ro"),
                "reciprocal_return": item.get("reciprocal_return"),
                "horizon_update": item.get("horizon_update"),
                "evidence_refs": item.get("evidence_refs"),
                "formula_trace": item.get("formula_trace"),
                "validation_findings": item.get("validation_findings", []),
            }
            for item in updated_items
            if isinstance(item.get("formula_trace"), dict)
        ],
    }
    return {
        "cycle_record": cycle_record,
        "updated_queue": updated_queue,
        "horizon_validation": horizon_validation,
    }


def apply_ladder_step_cycle(
    queue: dict[str, Any],
    ladder: dict[str, Any],
    cycle_input: dict[str, Any],
    evidence_dir: Path,
    prior_cycles: list[dict[str, Any]] | None = None,
    relational_core_model_path: Path | None = None,
) -> dict[str, Any]:
    """Apply one complete CC–RO pass to one rung and its explicitly related targets.

    The global horizon remains cumulative. Unselected targets are preserved
    byte-for-byte at the item level and are not treated as failed or unreviewed
    findings in the local step. A completed local step never implies global
    horizon completion.
    """
    if not isinstance(queue, dict) or not isinstance(ladder, dict) or not isinstance(cycle_input, dict):
        raise TypeError("queue, ladder and cycle_input must be dictionaries")

    rung_pass = cycle_input.get("rung_pass")
    if not isinstance(rung_pass, dict):
        raise ValueError("rung_pass is required for ladder-scoped execution")

    action = rung_pass.get("action")
    direction = rung_pass.get("traversal_direction")
    if action not in {"APPEND_NEXT_RUNG", "REVISIT_EXISTING_RUNG"}:
        raise ValueError("Invalid rung_pass action")
    if direction not in {"ASCENDING", "DESCENDING"}:
        raise ValueError("Invalid rung_pass traversal_direction")

    findings = validate_ladder(ladder)
    if findings:
        raise ValueError(f"Invalid ladder state: {findings}")

    target_ids = rung_pass.get("target_ids")
    if not _string_list(target_ids):
        raise ValueError("rung_pass.target_ids must be a non-empty list of target IDs")
    if len(target_ids) != len(set(target_ids)):
        raise ValueError("rung_pass.target_ids must be unique")

    queue_items = queue.get("items")
    manifest = queue.get("manifest")
    if not isinstance(queue_items, list) or not isinstance(manifest, dict):
        raise ValueError("A valid global horizon queue and manifest are required")
    global_items = {
        item.get("target_id"): item
        for item in queue_items
        if isinstance(item, dict) and _nonempty_text(item.get("target_id"))
    }
    if len(global_items) != len(queue_items):
        raise ValueError("Global horizon target identities are invalid")
    if (
        manifest.get("target_count") != len(queue_items)
        or manifest.get("unique_target_count") != len(global_items)
    ):
        raise ValueError("Global horizon manifest does not match its target inventory")
    if not set(target_ids).issubset(global_items):
        raise ValueError("rung_pass contains target IDs outside the global horizon")

    for key in ("layer_content", "source_id", "provenance", "frontier_before", "frontier_after"):
        if not _nonempty_text(rung_pass.get(key)):
            raise ValueError(f"rung_pass.{key} is required")
    if not _string_list(rung_pass.get("source_refs")):
        raise ValueError("rung_pass.source_refs must be non-empty")
    rule_applications = rung_pass.get("rule_applications")
    if not isinstance(rule_applications, list) or not rule_applications:
        raise ValueError("rung_pass.rule_applications must contain triadic assessments")
    for application in rule_applications:
        if not isinstance(application, dict):
            raise ValueError("rung_pass.rule_applications entries must be mappings")
        for field in ("rule_id", "principle", "foundation", "purpose", "mechanism", "effect", "source_ref", "epistemic_status", "application_status"):
            if not _nonempty_text(application.get(field)):
                raise ValueError(f"rung_pass.rule_applications.{field} is required")
    rung_evidence_ok, rung_evidence_reason = verify_evidence_refs(
        rung_pass.get("evidence_refs"), evidence_dir
    )
    if not rung_evidence_ok:
        raise ValueError(f"rung_pass evidence is invalid: {rung_evidence_reason}")

    frontier = ladder.get("current_rung_id")
    if rung_pass.get("frontier_before") != frontier:
        raise ValueError("rung_pass frontier_before does not match the current ladder frontier")

    rung_id = rung_pass.get("rung_id")
    rung_ordinal = rung_pass.get("rung_ordinal")
    if not _nonempty_text(rung_id) or not isinstance(rung_ordinal, int) or isinstance(rung_ordinal, bool):
        raise ValueError("rung_pass rung identity and ordinal are required")

    axis_additions = rung_pass.get("axis_additions", {})
    relations_added = rung_pass.get("relations_added", [])
    if not isinstance(axis_additions, dict) or not isinstance(relations_added, list):
        raise ValueError("rung_pass axis_additions and relations_added have invalid shapes")

    if action == "APPEND_NEXT_RUNG":
        expected_ordinal = ladder["known_rung_count"] + 1
        expected_id = f"JACOB-{expected_ordinal:04d}"
        if direction != "ASCENDING":
            raise ValueError("A new rung can only be appended in ASCENDING direction")
        if rung_ordinal != expected_ordinal or rung_id != expected_id:
            raise ValueError(f"Only the immediate next rung may be appended: expected {expected_id}")
        if rung_pass.get("frontier_after") != rung_id:
            raise ValueError("An appended rung must become the new frontier")
        proposed_ladder = append_rung(
            ladder,
            rung_id=rung_id,
            label=rung_pass.get("label") or rung_pass["layer_content"],
            source_id=rung_pass["source_id"],
            content=rung_pass["layer_content"],
            provenance=rung_pass["provenance"],
            rule_applications=rule_applications,
        )
        if axis_additions or relations_added:
            proposed_ladder = enrich_rung(
                proposed_ladder,
                rung_id=rung_id,
                content="Initial axis/relationship additions for the newly discovered rung.",
                provenance=rung_pass["provenance"],
                pass_type="INITIAL_RUNG_RELATIONS",
                direction="ASCENDING",
                axis_additions=axis_additions,
                relations=relations_added,
            )
    else:
        existing = next(
            (item for item in ladder["rungs"] if item.get("rung_id") == rung_id),
            None,
        )
        if existing is None or existing.get("ordinal") != rung_ordinal:
            raise ValueError("REVISIT_EXISTING_RUNG must identify an existing rung and its ordinal")
        frontier_ordinal = ladder["rungs"][-1]["ordinal"]
        if direction == "DESCENDING" and rung_ordinal >= frontier_ordinal:
            raise ValueError("DESCENDING revisit must move to a lower existing rung")
        if direction == "ASCENDING" and rung_ordinal != frontier_ordinal:
            raise ValueError("ASCENDING revisit must remain on the current highest rung")
        if rung_pass.get("frontier_after") != frontier:
            raise ValueError("A revisit cannot move the highest reached frontier")
        proposed_ladder = enrich_rung(
            ladder,
            rung_id=rung_id,
            content=rung_pass["layer_content"],
            provenance=rung_pass["provenance"],
            pass_type="REVISIT",
            direction=direction,
            axis_additions=axis_additions,
            relations=relations_added,
            rule_applications=rule_applications,
        )

    ladder_findings = validate_ladder(proposed_ladder)
    if ladder_findings:
        raise ValueError(f"Proposed ladder state is invalid: {ladder_findings}")

    selected_items = [
        dict(global_items[target_id], shared_scope="LADDER_STEP")
        for target_id in target_ids
    ]
    target_results = cycle_input.get("target_results")
    result_ids = [
        item.get("target_id") for item in target_results
        if isinstance(item, dict)
    ] if isinstance(target_results, list) else []
    if (
        not isinstance(target_results, list)
        or len(result_ids) != len(target_results)
        or len(result_ids) != len(set(result_ids))
        or set(result_ids) != set(target_ids)
    ):
        raise ValueError("target_results must cover exactly the rung_pass target_ids")

    temporal_axes = rung_pass.get("temporal_axes", [])
    if (
        not _string_list(temporal_axes, allow_empty=True)
        or len(temporal_axes) != len(set(temporal_axes))
        or not set(temporal_axes).issubset({"past", "present", "future"})
    ):
        raise ValueError("rung_pass.temporal_axes must contain only past, present and/or future")
    spatial_axes = list(axis_additions)
    position_scope = rung_pass.get("position_scope", [])
    if not isinstance(position_scope, list):
        raise ValueError("rung_pass.position_scope must be a list")
    valid_times = {"PASSADO", "PRESENTE", "FUTURO"}
    valid_dimensions = {"ALTURA", "COMPRIMENTO", "PROFUNDIDADE"}
    valid_aspects = {"UNIDADE", "DIFERENCIAÇÃO", "RELAÇÃO"}
    valid_position_states = {"ASSESSED", "NOT_APPLICABLE", "UNASSESSED"}
    seen_positions = set()
    for index, position in enumerate(position_scope):
        if not isinstance(position, dict):
            raise ValueError(f"position_scope[{index}] must be an object")
        key = (
            position.get("time"),
            position.get("dimension"),
            position.get("aspect"),
        )
        if (
            key[0] not in valid_times
            or key[1] not in valid_dimensions
            or key[2] not in valid_aspects
        ):
            raise ValueError(f"position_scope[{index}] has an unknown 27-position coordinate")
        if key in seen_positions:
            raise ValueError("position_scope contains a duplicate 27-position coordinate")
        seen_positions.add(key)
        state = position.get("status")
        if state not in valid_position_states:
            raise ValueError(f"position_scope[{index}] has an invalid epistemic coverage state")
        if state == "ASSESSED":
            ok, reason = verify_evidence_refs(position.get("evidence_refs"), evidence_dir)
            if not ok:
                raise ValueError(f"position_scope[{index}] evidence is invalid: {reason}")
        elif state == "NOT_APPLICABLE" and not _nonempty_text(position.get("reason")):
            raise ValueError(f"position_scope[{index}] requires a reason for NOT_APPLICABLE")

    scoped_results = []
    for target_result in target_results:
        scoped_result = dict(target_result)
        horizon_update = dict(scoped_result.get("horizon_update", {}))
        horizon_update["review_scope"] = {
            "temporal_axes": list(temporal_axes),
            "spatial_axes": spatial_axes,
        }
        ladder_3d = dict(horizon_update.get("ladder_3d", {}))
        for axis in spatial_axes:
            ladder_3d[axis] = "REVIEWED"
        horizon_update["ladder_3d"] = ladder_3d
        scoped_result["horizon_update"] = horizon_update
        scoped_results.append(scoped_result)

    local_queue = dict(queue)
    local_queue["items"] = selected_items
    local_queue["manifest"] = build_category_manifest(selected_items)
    local_queue["completed_target_count"] = sum(
        1 for item in selected_items if item.get("cycle_executed") is True
    )
    local_queue["cycle_executed"] = False
    local_cycle_input = dict(cycle_input)
    local_cycle_input["target_results"] = scoped_results

    local_result = apply_horizon_cycle(
        local_queue,
        local_cycle_input,
        evidence_dir,
        prior_cycles=prior_cycles,
        relational_core_model_path=relational_core_model_path,
    )
    cycle_record = dict(local_result["cycle_record"])
    step_completed = cycle_record.get("cycle_executed") is True

    if step_completed:
        updated_ladder = proposed_ladder
        local_result_by_id = {
            item["target_id"]: item
            for item in scoped_results
        }
        updated_items = []
        for item in queue_items:
            target_id = item.get("target_id")
            if target_id not in target_ids:
                updated_items.append(item)
                continue
            global_item = dict(item)
            history = list(global_item.get("ladder_step_history", []))
            result_for_target = local_result_by_id[target_id]
            formula_trace = result_for_target.get("formula_trace", {})
            history_entry = {
                "cycle_id": cycle_input.get("cycle_id"),
                "cycle_number": cycle_input.get("cycle_number"),
                "rung_id": rung_id,
                "rung_ordinal": rung_ordinal,
                "traversal_direction": direction,
                "status": "LADDER_STEP_CC_RO_COMPLETED",
                "formula_trace_sha256": hashlib.sha256(_canonical_json(formula_trace)).hexdigest(),
            }
            history.append(history_entry)
            global_item["ladder_step_history"] = history
            global_item["last_ladder_step"] = history_entry
            updated_items.append(global_item)
    else:
        updated_ladder = ladder
        updated_items = queue_items

    updated_queue = dict(queue)
    updated_queue["items"] = updated_items
    global_validation = validate_horizon_completion(updated_queue, evidence_dir)
    updated_queue["completed_target_count"] = global_validation.get("completed_target_count", 0)
    updated_queue["cycle_executed"] = global_validation.get("cycle_executed") is True
    updated_queue["cycle_status"] = global_validation.get("status", "HORIZON_INCOMPLETE")

    rung_state_before_sha256 = hashlib.sha256(_canonical_json(ladder)).hexdigest()
    rung_state_after_sha256 = hashlib.sha256(_canonical_json(updated_ladder)).hexdigest()
    proposed_rung_state_sha256 = hashlib.sha256(_canonical_json(proposed_ladder)).hexdigest()
    target_state_projection = [
        {
            "target_id": item.get("target_id"),
            "cycle_executed": item.get("cycle_executed") is True,
            "status": item.get("status"),
            "last_ladder_step": item.get("last_ladder_step"),
        }
        for item in updated_items
    ]
    successor_state_sha256 = hashlib.sha256(
        _canonical_json({
            "ladder_state_sha256": rung_state_after_sha256,
            "global_target_states": target_state_projection,
        })
    ).hexdigest()

    cycle_record.update({
        "scope_type": "LADDER_STEP",
        "status": "LADDER_STEP_CC_RO_COMPLETED" if step_completed else "HORIZON_INCOMPLETE",
        "cycle_executed": step_completed,
        "rung_pass": rung_pass,
        "rung_state_before_sha256": rung_state_before_sha256,
        "rung_state_after_sha256": rung_state_after_sha256,
        "rung_state_snapshot": updated_ladder,
        "proposed_rung_state_snapshot": proposed_ladder,
        "proposed_rung_state_sha256": proposed_rung_state_sha256,
        "horizon_target_count": len(queue_items),
        "horizon_completed_target_count": global_validation.get("completed_target_count", 0),
        "global_horizon_status": global_validation.get("status"),
        "global_horizon_cycle_executed": global_validation.get("cycle_executed") is True,
        "horizon_progress": {
            "target_count": len(queue_items),
            "completed_target_count": updated_queue["completed_target_count"],
            "status": global_validation.get("status"),
        },
        "successor_state_sha256": successor_state_sha256,
    })
    return {
        "cycle_record": cycle_record,
        "updated_queue": updated_queue,
        "updated_ladder": updated_ladder,
        "horizon_validation": global_validation,
    }


def _canonical_json(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def _verify_event_chain(ledger_path: Path) -> tuple[list[dict[str, Any]], str]:
    if not ledger_path.exists():
        return [], "GENESIS"
    events: list[dict[str, Any]] = []
    expected_previous = "GENESIS"
    with ledger_path.open("r", encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, 1):
            if not line.strip():
                continue
            try:
                event = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"Invalid event ledger JSON at line {line_number}") from exc
            if not isinstance(event, dict):
                raise ValueError(f"Invalid event record at line {line_number}")
            event_hash = event.get("event_sha256")
            previous_hash = event.get("previous_event_sha256")
            body = {key: value for key, value in event.items() if key != "event_sha256"}
            if previous_hash != expected_previous:
                raise ValueError(f"Broken event-chain predecessor at line {line_number}")
            calculated = hashlib.sha256(_canonical_json(body)).hexdigest()
            if event_hash != calculated:
                raise ValueError(f"Event-chain digest mismatch at line {line_number}")
            embedded_record = event.get("cycle_record")
            if not isinstance(embedded_record, dict):
                raise ValueError(f"Cycle record missing from event at line {line_number}")
            embedded_digest = hashlib.sha256(_canonical_json(embedded_record)).hexdigest()
            if event.get("cycle_sha256") != embedded_digest:
                raise ValueError(f"Cycle record digest mismatch at line {line_number}")
            if event.get("series_id") != embedded_record.get("series_id"):
                raise ValueError(f"Cycle series identity mismatch at line {line_number}")
            if event.get("cycle_id") != embedded_record.get("cycle_id"):
                raise ValueError(f"Cycle identity mismatch at line {line_number}")
            if event.get("cycle_number") != embedded_record.get("cycle_number"):
                raise ValueError(f"Cycle number mismatch at line {line_number}")
            if event.get("cycle_executed") is not embedded_record.get("cycle_executed"):
                raise ValueError(f"Cycle execution-state mismatch at line {line_number}")
            events.append(event)
            expected_previous = event_hash
    return events, expected_previous


def persist_horizon_cycle(cycle_record: dict[str, Any], output_dir: Path) -> dict[str, Any]:
    """Persist every attempt append-only and hash-chain the event history.

    An incomplete cycle may be persisted, but it cannot be promoted by storage.
    The JSONL event ledger carries the complete cycle record and is the durable
    source; the individual JSON file is a convenient immutable projection.
    """
    if not isinstance(cycle_record, dict):
        raise TypeError("cycle_record must be a dictionary")
    series_id = cycle_record.get("series_id")
    cycle_id = cycle_record.get("cycle_id")
    cycle_number = cycle_record.get("cycle_number")
    safe_component = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,127}$")
    if not isinstance(series_id, str) or not safe_component.fullmatch(series_id) or ".." in series_id:
        raise ValueError("Invalid series_id path component")
    if not isinstance(cycle_id, str) or not safe_component.fullmatch(cycle_id) or ".." in cycle_id:
        raise ValueError("Invalid cycle_id path component")
    if not isinstance(cycle_number, int) or isinstance(cycle_number, bool) or not (1 <= cycle_number <= MAX_SEMANTIC_CYCLES):
        raise ValueError("cycle_number must be in the range 1..150")
    if not isinstance(cycle_record.get("cycle_executed"), bool):
        raise ValueError("cycle_executed must be an explicit boolean")
    if not cycle_record["cycle_executed"]:
        if cycle_record.get("status") != "HORIZON_INCOMPLETE":
            raise ValueError("Incomplete attempt has inconsistent status")
        target_summaries = cycle_record.get("target_summaries", [])
        application_records = cycle_record.get("target_application_records", [])
        summary_by_id = {
            item.get("target_id"): item for item in target_summaries
            if isinstance(item, dict) and _nonempty_text(item.get("target_id"))
        } if isinstance(target_summaries, list) else {}
        completed_target_ids = {
            target_id for target_id, item in summary_by_id.items()
            if item.get("cycle_executed") is True
        }
        detailed_records = {
            item.get("target_id"): item for item in application_records
            if isinstance(item, dict) and _nonempty_text(item.get("target_id"))
        } if isinstance(application_records, list) else {}
        if len(detailed_records) != len(application_records) if isinstance(application_records, list) else bool(application_records):
            raise ValueError("Target application records contain invalid or duplicate identities")
        if not completed_target_ids.issubset(set(detailed_records)):
            raise ValueError("Every locally completed target must have one persisted full application record")
        if not set(detailed_records).issubset(set(summary_by_id)):
            raise ValueError("A target application record has no corresponding target summary")
        if cycle_record.get("scope_type") == "LADDER_STEP":
            rung_pass = cycle_record.get("rung_pass")
            proposed_snapshot = cycle_record.get("proposed_rung_state_snapshot")
            if not isinstance(rung_pass, dict) or not isinstance(proposed_snapshot, dict):
                raise ValueError("Incomplete ladder-step attempt must preserve its proposed rung state")
            proposed_findings = validate_ladder(proposed_snapshot)
            if proposed_findings:
                raise ValueError(f"Proposed rung state is invalid: {proposed_findings}")
            proposed_digest = hashlib.sha256(_canonical_json(proposed_snapshot)).hexdigest()
            if cycle_record.get("proposed_rung_state_sha256") != proposed_digest:
                raise ValueError("Proposed rung state digest does not match")
        for target_id, detailed in detailed_records.items():
            summary = summary_by_id[target_id]
            if detailed.get("cycle_executed") is not summary.get("cycle_executed"):
                raise ValueError("Target application state differs from its target summary")
            if not isinstance(detailed.get("formula_trace"), dict):
                raise ValueError("A target application record must preserve its formula trace")
        attempt_id = cycle_record.get("attempt_id") or cycle_id
        if not isinstance(attempt_id, str) or not safe_component.fullmatch(attempt_id) or ".." in attempt_id:
            raise ValueError("Invalid attempt_id path component")
        attempts_dir = output_dir / series_id / "attempts"
        attempts_dir.mkdir(parents=True, exist_ok=True)
        attempts_ledger = attempts_dir / "events.jsonl"
        attempt_path = attempts_dir / f"{cycle_number:03d}-{attempt_id}.json"
        prior_attempts, previous_attempt_hash = _verify_event_chain(attempts_ledger)
        if any(event.get("attempt_id") == attempt_id for event in prior_attempts) or attempt_path.exists():
            raise FileExistsError("Attempt ID already exists in the append-only attempt ledger")
        attempt_digest = hashlib.sha256(_canonical_json(cycle_record)).hexdigest()
        attempt_event = {
            "event_type": "CCRO_SEMANTIC_CYCLE_ATTEMPT_RECORDED",
            "series_id": series_id,
            "cycle_number": cycle_number,
            "cycle_id": cycle_id,
            "attempt_id": attempt_id,
            "cycle_sha256": attempt_digest,
            "cycle_executed": False,
            "previous_event_sha256": previous_attempt_hash,
            "cycle_record": cycle_record,
        }
        attempt_event["event_sha256"] = hashlib.sha256(_canonical_json(attempt_event)).hexdigest()
        with attempts_ledger.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(attempt_event, ensure_ascii=False, sort_keys=True) + "\n")
            handle.flush()
            os.fsync(handle.fileno())
        with attempt_path.open("x", encoding="utf-8") as handle:
            json.dump(cycle_record, handle, ensure_ascii=False, indent=2, sort_keys=True)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        return {
            "persisted": True,
            "persistence_state": "ATTEMPT_ONLY_NOT_COUNTED",
            "attempt_id": attempt_id,
            "cycle_path": str(attempt_path),
            "ledger_path": str(attempts_ledger),
            "cycle_sha256": attempt_digest,
            "event_sha256": attempt_event["event_sha256"],
            "previous_event_sha256": previous_attempt_hash,
        }

    if cycle_record["cycle_executed"]:
        target_count = cycle_record.get("target_count")
        completed_count = cycle_record.get("completed_target_count")
        absorbed_count = cycle_record.get("absorbed_input_count")
        summaries = cycle_record.get("target_summaries")
        if cycle_record.get("canonical_preflight_state") != "PASS":
            raise ValueError("Executed cycle lacks a passing canonical preflight")
        if not isinstance(target_count, int) or target_count <= 0 or completed_count != target_count or absorbed_count != target_count:
            raise ValueError("Executed cycle lacks full scoped target completion and assimilation")
        if not isinstance(summaries, list) or len(summaries) != target_count or any(not isinstance(item, dict) or item.get("cycle_executed") is not True for item in summaries):
            raise ValueError("Executed cycle target summaries are incomplete")
        application_records = cycle_record.get("target_application_records")
        if not isinstance(application_records, list) or len(application_records) != target_count:
            raise ValueError("Executed cycle lacks one full application record per scoped target")
        application_ids = [item.get("target_id") for item in application_records if isinstance(item, dict)]
        if len(application_ids) != target_count or len(set(application_ids)) != target_count or set(application_ids) != {item.get("target_id") for item in summaries}:
            raise ValueError("Executed cycle application-record coverage is incomplete")
        if any(item.get("cycle_executed") is not True or not isinstance(item.get("formula_trace"), dict) for item in application_records):
            raise ValueError("Executed cycle has an incomplete target application record")
        successor_hash = cycle_record.get("successor_state_sha256")
        if not isinstance(successor_hash, str) or len(successor_hash) != 64:
            raise ValueError("Executed cycle lacks a successor-state digest")
        if cycle_record.get("findings"):
            raise ValueError("Executed cycle cannot contain unresolved findings")

        if cycle_record.get("scope_type") == "LADDER_STEP":
            if cycle_record.get("status") != "LADDER_STEP_CC_RO_COMPLETED":
                raise ValueError("Completed ladder step has inconsistent status")
            rung_pass = cycle_record.get("rung_pass")
            if not isinstance(rung_pass, dict):
                raise ValueError("Completed ladder step lacks rung_pass")
            scoped_ids = rung_pass.get("target_ids")
            if not isinstance(scoped_ids, list) or len(scoped_ids) != target_count or set(scoped_ids) != set(application_ids):
                raise ValueError("Completed ladder step target scope is inconsistent")
            if cycle_record.get("global_horizon_cycle_executed") not in {True, False}:
                raise ValueError("Ladder step must state global horizon completion separately")
            ladder_snapshot = cycle_record.get("rung_state_snapshot")
            ladder_findings = validate_ladder(ladder_snapshot) if isinstance(ladder_snapshot, dict) else ["RUNG_STATE_SNAPSHOT_MISSING"]
            if ladder_findings:
                raise ValueError(f"Completed ladder step has invalid ladder snapshot: {ladder_findings}")
            ladder_digest = hashlib.sha256(_canonical_json(ladder_snapshot)).hexdigest()
            if cycle_record.get("rung_state_after_sha256") != ladder_digest:
                raise ValueError("Ladder state snapshot digest does not match")
            if not isinstance(cycle_record.get("horizon_target_count"), int) or cycle_record["horizon_target_count"] < target_count:
                raise ValueError("Ladder step global horizon target count is invalid")
            if cycle_record.get("global_horizon_status") not in {"HORIZON_INCOMPLETE", "WHOLE_HORIZON_CC_RO_COMPLETED"}:
                raise ValueError("Ladder step global horizon status is invalid")
        elif cycle_record.get("status") != "WHOLE_HORIZON_CC_RO_COMPLETED":
            raise ValueError("Executed full-horizon cycle has inconsistent status")
    elif cycle_record.get("status") != "HORIZON_INCOMPLETE":
        raise ValueError("Incomplete cycle has inconsistent status")

    series_dir = output_dir / series_id
    series_dir.mkdir(parents=True, exist_ok=True)
    ledger_path = series_dir / "events.jsonl"
    cycle_path = series_dir / f"{cycle_number:03d}-{cycle_id}.json"
    events, previous_hash = _verify_event_chain(ledger_path)
    if any(event.get("cycle_id") == cycle_id or event.get("cycle_number") == cycle_number for event in events):
        raise FileExistsError("Cycle ID or number already exists in the append-only ledger")
    if cycle_path.exists():
        raise FileExistsError(f"Cycle snapshot already exists: {cycle_path}")
    if not events:
        if cycle_number != 1 or cycle_record.get("previous_cycle_id") is not None:
            raise ValueError("The first persisted cycle must be number 1 with no predecessor")
    else:
        latest = events[-1]
        if latest.get("series_id") != series_id:
            raise ValueError("Append-only ledger belongs to a different cycle series")
        if cycle_number != latest.get("cycle_number", 0) + 1:
            raise ValueError("Persisted cycle numbers must be strictly sequential")
        if cycle_record.get("previous_cycle_id") != latest.get("cycle_id"):
            raise ValueError("previous_cycle_id must point to the latest persisted cycle")
        latest_record = latest.get("cycle_record", {})
        if cycle_record.get("predecessor_state_sha256") != latest_record.get("successor_state_sha256"):
            raise ValueError("The new cycle must inherit the previous cycle successor state")
        if not _nonempty_text(cycle_record.get("inherited_context")):
            raise ValueError("The new cycle must describe how the predecessor state was assimilated")

    cycle_digest = hashlib.sha256(_canonical_json(cycle_record)).hexdigest()
    event = {
        "event_type": "CCRO_SEMANTIC_CYCLE_RECORDED",
        "series_id": series_id,
        "cycle_number": cycle_number,
        "cycle_id": cycle_id,
        "cycle_sha256": cycle_digest,
        "cycle_executed": cycle_record["cycle_executed"],
        "previous_event_sha256": previous_hash,
        "cycle_record": cycle_record,
    }
    event["event_sha256"] = hashlib.sha256(_canonical_json(event)).hexdigest()

    with ledger_path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(event, ensure_ascii=False, sort_keys=True) + "\n")
        handle.flush()
        os.fsync(handle.fileno())

    snapshot_created = False
    try:
        with cycle_path.open("x", encoding="utf-8") as handle:
            json.dump(cycle_record, handle, ensure_ascii=False, indent=2, sort_keys=True)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        snapshot_created = True
    except OSError:
        # The event ledger already durably contains the full record; the
        # projection can be reconstructed without mutating the event history.
        snapshot_created = False

    return {
        "persisted": True,
        "persistence_state": "LEDGER_AND_SNAPSHOT" if snapshot_created else "LEDGER_ONLY_SNAPSHOT_RECOVERY_REQUIRED",
        "cycle_path": str(cycle_path),
        "ledger_path": str(ledger_path),
        "cycle_sha256": cycle_digest,
        "event_sha256": event["event_sha256"],
        "previous_event_sha256": previous_hash,
    }
