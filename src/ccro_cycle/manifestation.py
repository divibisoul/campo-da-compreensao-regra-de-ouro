"""Evidence-gated manifestation of CC–RO knowledge elements as capabilities.

A formulated foundation, principle, law, rule, ability, or mechanism is not
automatically a capability. Promotion requires a bound artifact, observation,
test evidence, and (for operating claims) a scoped runtime observation.

This module validates evidence and an append-only hash chain. It does not own
durable history: SARA remains the designated continuity owner. Hash integrity
does not prove that an artifact is safe, useful, or metaphysically true.
"""
from __future__ import annotations

import hashlib
import json
import re
from copy import deepcopy
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


SCHEMA_VERSION = "1.2.0"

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
RUNTIME_SCOPES = frozenset({"TEST", "STAGING", "PRODUCTION", "LOCAL"})
COMMIT_RE = re.compile(r"^(?:[a-fA-F0-9]{40}|[a-fA-F0-9]{64})$")
SHA256_RE = re.compile(r"^[a-fA-F0-9]{64}$")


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


def _valid_timestamp(value: Any) -> bool:
    if not isinstance(value, str) or not value.strip():
        return False
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
        return parsed.tzinfo is not None and parsed.utcoffset() is not None
    except ValueError:
        return False


def _canonical_json(value: dict[str, Any]) -> bytes:
    return json.dumps(
        value,
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
        allow_nan=False,
    ).encode("utf-8")


def _event_payload(event: dict[str, Any]) -> dict[str, Any]:
    return {
        "event_id": event.get("event_id"),
        "sequence": event.get("sequence"),
        "event_type": event.get("event_type"),
        "content": event.get("content"),
        "provenance": event.get("provenance"),
        "evidence_refs": event.get("evidence_refs"),
        "recorded_at": event.get("recorded_at"),
        "previous_hash": event.get("previous_hash"),
    }


def _event_hash(event: dict[str, Any]) -> str:
    return hashlib.sha256(_canonical_json(_event_payload(event))).hexdigest()


def _validate_history(history: Any) -> tuple[bool, str, str | None]:
    if not isinstance(history, list) or not history:
        return False, "HISTORY_MISSING_OR_NOT_LIST", None
    previous_hash: str | None = None
    for index, event in enumerate(history, start=1):
        if not isinstance(event, dict):
            return False, f"HISTORY_EVENT_NOT_OBJECT:{index}", None
        expected_id = f"EVENT-{index:06d}"
        if type(event.get("sequence")) is not int or event.get("sequence") != index or event.get("event_id") != expected_id:
            return False, f"HISTORY_SEQUENCE_INVALID:{index}", None
        for field in ("event_type", "content", "provenance"):
            if not isinstance(event.get(field), str) or not event[field].strip():
                return False, f"HISTORY_FIELD_INVALID:{index}:{field}", None
        if not _valid_timestamp(event.get("recorded_at")):
            return False, f"HISTORY_TIMESTAMP_INVALID:{index}", None
        refs = event.get("evidence_refs")
        if not isinstance(refs, list):
            return False, f"HISTORY_EVIDENCE_REFS_INVALID:{index}", None
        if event.get("previous_hash") != previous_hash:
            return False, f"HISTORY_PREVIOUS_HASH_MISMATCH:{index}", None
        calculated = _event_hash(event)
        if event.get("event_hash") != calculated:
            return False, f"HISTORY_EVENT_HASH_MISMATCH:{index}", None
        previous_hash = calculated
    return True, "HISTORY_CHAIN_VALID", previous_hash


def history_head_hash(record: dict[str, Any]) -> str:
    """Return the current hash-chain head for compare-and-swap persistence."""
    if not isinstance(record, dict):
        raise ValueError("record must be a mapping")
    contract = record.get("history_contract")
    if not isinstance(contract, dict) or contract.get("append_only") is not True or contract.get("compare_and_swap_required") is not True or contract.get("persistence_owner") != "SARA" or contract.get("hash_chain") != "SHA-256" or contract.get("durability_state") not in {"NOT_INTEGRATED", "NOT_CONFIGURED"}:
        raise ValueError("HISTORY_CONTRACT_INVALID")
    valid, reason, head = _validate_history(record.get("history"))
    if not valid or head is None:
        raise ValueError(reason)
    return head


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


def _read_json_evidence(path: Path) -> tuple[dict[str, Any] | None, str]:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        return None, f"EVIDENCE_JSON_INVALID:{exc}"
    if not isinstance(payload, dict):
        return None, "EVIDENCE_PAYLOAD_NOT_OBJECT"
    return payload, "EVIDENCE_JSON_VALID"


def _verify_evidence_bundle(
    refs: Any,
    evidence_dir: Path | None,
    *,
    field: str,
    evidence_kind: str,
    artifact_id: str,
    capability_id: str,
    source_commit: str,
    repository: str,
    expected_values: dict[str, Any],
) -> tuple[bool, str]:
    if not isinstance(refs, list) or not refs:
        return False, f"{field}: EVIDENCE_REFS_REQUIRED"
    if evidence_dir is None:
        return False, f"{field}: EVIDENCE_DIRECTORY_REQUIRED"
    for index, ref in enumerate(refs):
        if not isinstance(ref, dict):
            return False, f"{field}: EVIDENCE_REF_NOT_OBJECT:{index}"
        required = ("path", "sha256", "evidence_kind", "artifact_id",
                    "capability_id", "repository", "source_commit", "captured_at")
        if any(not isinstance(ref.get(key), str) or not ref[key].strip() for key in required):
            return False, f"{field}: EVIDENCE_REF_FIELDS_MISSING:{index}"
        if ref["evidence_kind"] != evidence_kind:
            return False, f"{field}: EVIDENCE_KIND_MISMATCH:{index}"
        if ref["artifact_id"] != artifact_id or ref["capability_id"] != capability_id:
            return False, f"{field}: EVIDENCE_IDENTITY_MISMATCH:{index}"
        if ref["repository"] != repository:
            return False, f"{field}: EVIDENCE_REPOSITORY_MISMATCH:{index}"
        if ref["source_commit"] != source_commit:
            return False, f"{field}: EVIDENCE_SOURCE_COMMIT_MISMATCH:{index}"
        if not SHA256_RE.fullmatch(str(ref["sha256"])):
            return False, f"{field}: EVIDENCE_HASH_FORMAT_INVALID:{index}"
        if not COMMIT_RE.fullmatch(str(ref["source_commit"])):
            return False, f"{field}: EVIDENCE_COMMIT_FORMAT_INVALID:{index}"
        if not _valid_timestamp(ref["captured_at"]):
            return False, f"{field}: EVIDENCE_TIMESTAMP_INVALID:{index}"
        verified, reason = _verify_refs(
            [{"path": ref["path"], "sha256": ref["sha256"]}],
            evidence_dir,
            field,
        )
        if not verified:
            return False, reason
        payload, payload_reason = _read_json_evidence(Path(evidence_dir) / ref["path"])
        if payload is None:
            return False, f"{field}: {payload_reason}"
        for key, expected in {
            "evidence_kind": evidence_kind,
            "artifact_id": artifact_id,
            "capability_id": capability_id,
            "repository": repository,
            "source_commit": source_commit,
            "captured_at": ref["captured_at"],
            **expected_values,
        }.items():
            if payload.get(key) != expected:
                return False, f"{field}: EVIDENCE_PAYLOAD_MISMATCH:{index}:{key}"
        if not _nonempty(payload.get("evidence_id")):
            return False, f"{field}: EVIDENCE_ID_REQUIRED:{index}"
    return True, f"{field}: EVIDENCE_BUNDLE_VERIFIED"


def _artifact_contract(
    record: dict[str, Any],
    evidence_dir: Path | None,
) -> tuple[bool, str, dict[str, Any] | None]:
    artifact_id = record.get("artifact_id")
    artifact_ref = record.get("artifact_ref")
    capability_id = record.get("capability_id")
    if not isinstance(artifact_id, str) or not artifact_id.strip():
        return False, "ARTIFACT_ID_REQUIRED", None
    if not isinstance(artifact_ref, dict):
        return False, "ARTIFACT_REF_REQUIRED", None
    required = ("artifact_id", "path", "sha256", "git_blob_sha1", "source_commit", "repository", "kind")
    if any(not isinstance(artifact_ref.get(key), str) or not artifact_ref[key].strip() for key in required):
        return False, "ARTIFACT_REF_FIELDS_MISSING", None
    if artifact_ref["artifact_id"] != artifact_id:
        return False, "ARTIFACT_IDENTITY_MISMATCH", None
    if not SHA256_RE.fullmatch(str(artifact_ref["sha256"])):
        return False, "ARTIFACT_HASH_FORMAT_INVALID", None
    if not COMMIT_RE.fullmatch(str(artifact_ref["source_commit"])):
        return False, "ARTIFACT_SOURCE_COMMIT_INVALID", None
    if not re.fullmatch(r"^[a-fA-F0-9]{40}$", str(artifact_ref["git_blob_sha1"])):
        return False, "ARTIFACT_GIT_BLOB_SHA1_INVALID", None
    verified, reason = _verify_refs(
        [{"path": artifact_ref["path"], "sha256": artifact_ref["sha256"]}],
        evidence_dir,
        "artifact",
    )
    if not verified:
        return False, reason, None
    try:
        artifact_bytes = (Path(evidence_dir) / artifact_ref["path"]).read_bytes()
    except (OSError, TypeError, ValueError) as exc:
        return False, f"ARTIFACT_READ_FAILED:{exc}", None
    git_blob_payload = f"blob {len(artifact_bytes)}\0".encode("ascii") + artifact_bytes
    actual_git_blob_sha1 = hashlib.sha1(git_blob_payload).hexdigest()
    if actual_git_blob_sha1.lower() != str(artifact_ref["git_blob_sha1"]).lower():
        return False, "ARTIFACT_GIT_BLOB_SHA1_MISMATCH", None
    return True, "ARTIFACT_REF_VERIFIED", {
        "artifact_id": artifact_id,
        "capability_id": capability_id,
        "source_commit": artifact_ref["source_commit"],
        "repository": artifact_ref["repository"],
        "source_commit_verification": "NOT_CHECKED",
        "artifact_sha256": artifact_ref["sha256"],
        "artifact_git_blob_sha1": artifact_ref["git_blob_sha1"],
        "artifact_path": artifact_ref["path"],
    }


def _initial_event(capability_id: str) -> dict[str, Any]:
    event = {
        "event_id": "EVENT-000001",
        "sequence": 1,
        "event_type": "ELEMENTS_GOVERNED",
        "content": capability_id,
        "provenance": "INITIAL_RECORD",
        "evidence_refs": [],
        "recorded_at": _now(),
        "previous_hash": None,
    }
    event["event_hash"] = _event_hash(event)
    return event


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
    artifact_ref: dict[str, Any] | None = None,
    observed_behavior: str | None = None,
    evidence_refs: list[dict[str, Any]] | None = None,
    tests: dict[str, Any] | None = None,
    runtime_observation: dict[str, Any] | None = None,
    primary_module: str | None = None,
    secondary_modules: list[str] | None = None,
) -> dict[str, Any]:
    """Create a provenance-preserving capability record."""
    purpose = _require_text(purpose, "purpose")
    if element_refs is None:
        if rule_id is None or rule_statement is None:
            raise ValueError("provide element_refs or both rule_id and rule_statement")
        rule_id = _require_text(rule_id, "rule_id")
        rule_statement = _require_text(rule_statement, "rule_statement")
        normalized_refs = [{"kind": "RULE", "id": rule_id, "definition": rule_statement}]
    else:
        normalized_refs = _normalize_element_refs(element_refs)
        if rule_id is not None:
            raise ValueError("use element_refs instead of mixing legacy rule_id")
        if not capability_id:
            raise ValueError("capability_id is required for a typed element capability")

    if capability_id is None:
        capability_id = f"CAP-{rule_id}"
    capability_id = _require_text(capability_id, "capability_id")
    if primary_module is not None:
        primary_module = _require_text(primary_module, "primary_module")
    if secondary_modules is not None and (
        not isinstance(secondary_modules, list)
        or any(not isinstance(module, str) or not module.strip() for module in secondary_modules)
    ):
        raise ValueError("secondary_modules must be a list of non-empty strings")
    history = [_initial_event(capability_id)]
    return {
        "schema_version": SCHEMA_VERSION,
        "capability_id": capability_id,
        "rule_id": rule_id,
        "rule_statement": rule_statement,
        "governed_elements": normalized_refs,
        "purpose": purpose,
        "primary_module": primary_module,
        "secondary_modules": list(secondary_modules or []),
        "accepted_input_classes": list(INPUT_CLASSES),
        "acceptance_is_not_truth_or_execution": True,
        "epistemic_state": "PROJETADO",
        "engineering_state": "NOT_RUN",
        "comprehension": deepcopy(comprehension),
        "mechanism": deepcopy(mechanism),
        "artifact_id": artifact_id,
        "artifact_ref": deepcopy(artifact_ref),
        "observed_behavior": observed_behavior,
        "evidence_refs": deepcopy(evidence_refs or []),
        "tests": deepcopy(tests),
        "runtime_observation": deepcopy(runtime_observation),
        "history": history,
        "history_contract": {
            "append_only": True,
            "hash_chain": "SHA-256",
            "compare_and_swap_required": True,
            "persistence_owner": "SARA",
            "durability_state": "NOT_INTEGRATED",
        },
        "invariants": [
            "FORMULATION_ALONE_IS_NOT_A_CAPABILITY",
            "ALL_GOVERNED_ELEMENTS_RETAIN_TYPED_IDENTITY",
            "COMPREHENSION_REQUIRES_MEANING_BOUNDARIES_AND_RELATIONSHIPS",
            "PROJECTION_REQUIRES_COMPLETE_COMPREHENSION_AND_MECHANISM_CONTRACT",
            "A_PROPOSED_EVENT_ALONE_IS_NOT_A_SPECIFIED_MECHANISM",
            "MANIFESTATION_REQUIRES_ARTIFACT_OBSERVED_BEHAVIOR_AND_BOUND_EVIDENCE",
            "VERIFICATION_REQUIRES_PASSED_TESTS_AND_BOUND_TEST_LOG",
            "RUNTIME_OPERATION_REQUIRES_SCOPED_RUNTIME_OBSERVATION_AND_BOUND_RESULT",
            "ACCEPTING_INPUT_DOES_NOT_ASSERT_TRUTH_OR_AUTHORIZE_EXECUTION",
            "HISTORY_IS_APPEND_ONLY_AND_HASH_CHAINED",
            "SARA_OWNS_DURABLE_HISTORY_AFTER_INTEGRATION",
        ],
    }


def append_manifestation_event(
    record: dict[str, Any],
    *,
    event_type: str,
    content: str,
    provenance: str,
    expected_previous_hash: str,
    evidence_refs: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Append an event using a compare-and-swap token from history_head_hash."""
    if not isinstance(record, dict):
        raise ValueError("record must be a mapping")
    contract = record.get("history_contract")
    if (
        not isinstance(contract, dict)
        or contract.get("append_only") is not True
        or contract.get("compare_and_swap_required") is not True
        or contract.get("persistence_owner") != "SARA"
        or contract.get("hash_chain") != "SHA-256"
        or contract.get("durability_state") not in {"NOT_INTEGRATED", "NOT_CONFIGURED"}
    ):
        raise ValueError("HISTORY_CONTRACT_INVALID")
    valid, reason, head = _validate_history(record.get("history"))
    if not valid or head is None:
        raise ValueError(reason)
    if not isinstance(expected_previous_hash, str) or expected_previous_hash != head:
        raise ValueError("HISTORY_HEAD_CONFLICT_OR_CAS_TOKEN_REQUIRED")
    refs = evidence_refs if evidence_refs is not None else []
    if not isinstance(refs, list) or any(
        not isinstance(ref, dict)
        or not _nonempty(ref.get("path"))
        or not SHA256_RE.fullmatch(str(ref.get("sha256", "")))
        for ref in refs
    ):
        raise ValueError("HISTORY_EVIDENCE_REFS_INVALID")
    result = deepcopy(record)
    history = result["history"]
    sequence = len(history) + 1
    event = {
        "event_id": f"EVENT-{sequence:06d}",
        "sequence": sequence,
        "event_type": _require_text(event_type, "event_type"),
        "content": _require_text(content, "content"),
        "provenance": _require_text(provenance, "provenance"),
        "evidence_refs": deepcopy(evidence_refs or []),
        "recorded_at": _now(),
        "previous_hash": head,
    }
    try:
        event["event_hash"] = _event_hash(event)
    except (TypeError, ValueError) as exc:
        raise ValueError("HISTORY_EVENT_NOT_SERIALIZABLE") from exc
    result["history"].append(event)
    return result


def _verify_artifact(record: dict[str, Any], evidence_dir: Path | None) -> tuple[bool, str, dict[str, Any] | None]:
    return _artifact_contract(record, evidence_dir)


def _verify_manifestation_evidence(
    record: dict[str, Any],
    evidence_dir: Path | None,
    artifact: dict[str, Any],
) -> tuple[bool, str]:
    observed = record.get("observed_behavior")
    if not isinstance(observed, str) or not observed.strip():
        return False, "OBSERVED_BEHAVIOR_REQUIRED"
    expected = {
        "artifact_sha256": artifact["artifact_sha256"],
        "artifact_git_blob_sha1": artifact["artifact_git_blob_sha1"],
        "artifact_path": artifact["artifact_path"],
        "observed_behavior_sha256": hashlib.sha256(observed.encode("utf-8")).hexdigest(),
    }
    return _verify_evidence_bundle(
        record.get("evidence_refs"),
        evidence_dir,
        field="manifestation",
        evidence_kind="MANIFESTATION",
        artifact_id=artifact["artifact_id"],
        capability_id=artifact["capability_id"],
        source_commit=artifact["source_commit"],
        repository=artifact["repository"],
        expected_values=expected,
    )


def _verify_test_contract(
    tests: Any,
    evidence_dir: Path | None,
    artifact: dict[str, Any],
) -> tuple[bool, str]:
    if not isinstance(tests, dict) or tests.get("status") != "PASSED":
        return False, "TEST_VERIFICATION_MISSING"
    required = ("test_run_id", "commit_sha", "suite", "passed_count", "failed_count",
                "runner", "log_ref", "log_sha256", "captured_at", "evidence_refs")
    if any(key not in tests for key in required):
        return False, "TEST_CONTRACT_INCOMPLETE"
    if tests.get("commit_sha") != artifact["source_commit"]:
        return False, "TEST_COMMIT_DOES_NOT_MATCH_ARTIFACT"
    if type(tests.get("passed_count")) is not int or tests["passed_count"] < 1:
        return False, "TEST_PASS_COUNT_INVALID"
    if type(tests.get("failed_count")) is not int or tests["failed_count"] != 0:
        return False, "TEST_FAILURES_PRESENT"
    if not all(isinstance(tests.get(key), str) and tests[key].strip() for key in ("test_run_id", "suite", "runner", "log_ref")):
        return False, "TEST_CONTRACT_INCOMPLETE"
    if not SHA256_RE.fullmatch(str(tests.get("log_sha256", ""))):
        return False, "TEST_LOG_HASH_INVALID"
    if not _valid_timestamp(tests.get("captured_at")):
        return False, "TEST_TIMESTAMP_INVALID"
    log_ok, log_reason = _verify_refs(
        [{"path": tests["log_ref"], "sha256": tests["log_sha256"]}],
        evidence_dir,
        "test-log",
    )
    if not log_ok:
        return False, log_reason
    expected = {
        "test_run_id": tests["test_run_id"],
        "commit_sha": tests["commit_sha"],
        "repository": artifact["repository"],
        "suite": tests["suite"],
        "status": "PASSED",
        "passed_count": tests["passed_count"],
        "failed_count": 0,
        "runner": tests["runner"],
        "captured_at": tests["captured_at"],
        "log_ref": tests["log_ref"],
        "log_sha256": tests["log_sha256"],
    }
    return _verify_evidence_bundle(
        tests["evidence_refs"],
        evidence_dir,
        field="tests",
        evidence_kind="TEST_RESULT",
        artifact_id=artifact["artifact_id"],
        capability_id=artifact["capability_id"],
        source_commit=artifact["source_commit"],
        repository=artifact["repository"],
        expected_values=expected,
    )


def _verify_runtime_contract(
    runtime: Any,
    evidence_dir: Path | None,
    artifact: dict[str, Any],
) -> tuple[bool, str, str | None]:
    if not isinstance(runtime, dict) or runtime.get("status") != "OBSERVED":
        return False, "RUNTIME_OPERATION_NOT_DEMONSTRATED", None
    required = ("process_id", "environment", "trace_id", "peer_ref", "result_ref",
                "result_sha256", "scope", "observed_at", "evidence_refs")
    if any(key not in runtime for key in required):
        return False, "RUNTIME_CONTRACT_INCOMPLETE", None
    if runtime.get("source_commit") != artifact["source_commit"]:
        return False, "RUNTIME_COMMIT_DOES_NOT_MATCH_ARTIFACT", None
    if not isinstance(runtime.get("scope"), str) or runtime.get("scope") not in RUNTIME_SCOPES:
        return False, "RUNTIME_SCOPE_INVALID", None
    if not all(isinstance(runtime.get(key), str) and runtime[key].strip() for key in ("process_id", "environment", "trace_id", "peer_ref", "result_ref")):
        return False, "RUNTIME_CONTRACT_INCOMPLETE", None
    if not SHA256_RE.fullmatch(str(runtime.get("result_sha256", ""))):
        return False, "RUNTIME_RESULT_HASH_INVALID", None
    if not _valid_timestamp(runtime.get("observed_at")):
        return False, "RUNTIME_TIMESTAMP_INVALID", None
    result_ok, result_reason = _verify_refs(
        [{"path": runtime["result_ref"], "sha256": runtime["result_sha256"]}],
        evidence_dir,
        "runtime-result",
    )
    if not result_ok:
        return False, result_reason, None
    expected = {
        "process_id": runtime["process_id"],
        "environment": runtime["environment"],
        "trace_id": runtime["trace_id"],
        "peer_ref": runtime["peer_ref"],
        "result_ref": runtime["result_ref"],
        "result_sha256": runtime["result_sha256"],
        "scope": runtime["scope"],
        "observed_at": runtime["observed_at"],
        "repository": artifact["repository"],
        "status": "OBSERVED",
    }
    verified, reason = _verify_evidence_bundle(
        runtime["evidence_refs"],
        evidence_dir,
        field="runtime",
        evidence_kind="RUNTIME_OBSERVATION",
        artifact_id=artifact["artifact_id"],
        capability_id=artifact["capability_id"],
        source_commit=artifact["source_commit"],
        repository=artifact["repository"],
        expected_values=expected,
    )
    return verified, reason, runtime["scope"] if verified else None


def assess_manifestation(
    record: dict[str, Any],
    evidence_dir: Path | None = None,
) -> dict[str, Any]:
    """Return only the strongest state supported by a valid history and bound evidence."""
    if not isinstance(record, dict):
        return {
            "capability_id": None,
            "state": "BLOQUEADA",
            "epistemic_state": "BLOQUEADO",
            "engineering_state": "INDETERMINATE",
            "findings": ["RECORD_NOT_OBJECT"],
            "capability_claim_allowed": False,
            "runtime_operating_claim_allowed": False,
            "history_integrity": "NOT_CHECKED",
        }

    history_valid, history_reason, _ = _validate_history(record.get("history"))
    if not history_valid:
        return {
            "capability_id": record.get("capability_id"),
            "state": "BLOQUEADA",
            "epistemic_state": "BLOQUEADO",
            "engineering_state": "INDETERMINATE",
            "findings": ["HISTORY_INVALID", history_reason],
            "capability_claim_allowed": False,
            "runtime_operating_claim_allowed": False,
            "history_integrity": "FAIL",
            "history_event_count": len(record.get("history", [])) if isinstance(record.get("history"), list) else 0,
        }

    findings: list[str] = []
    history_contract = record.get("history_contract")
    if not isinstance(history_contract, dict) or history_contract.get("append_only") is not True or history_contract.get("compare_and_swap_required") is not True or history_contract.get("persistence_owner") != "SARA" or history_contract.get("hash_chain") != "SHA-256" or history_contract.get("durability_state") not in {"NOT_INTEGRATED", "NOT_CONFIGURED"}:
        return {
            "capability_id": record.get("capability_id"),
            "state": "BLOQUEADA",
            "epistemic_state": "BLOQUEADO",
            "engineering_state": "INDETERMINATE",
            "findings": ["HISTORY_CONTRACT_INVALID"],
            "capability_claim_allowed": False,
            "runtime_operating_claim_allowed": False,
            "history_integrity": "FAIL",
            "history_event_count": len(record["history"]),
        }
    if record.get("accepted_input_classes") != list(INPUT_CLASSES) or record.get("acceptance_is_not_truth_or_execution") is not True:
        return {
            "capability_id": record.get("capability_id"),
            "state": "BLOQUEADA",
            "epistemic_state": "BLOQUEADO",
            "engineering_state": "INDETERMINATE",
            "findings": ["INPUT_ACCEPTANCE_INVARIANT_BROKEN"],
            "capability_claim_allowed": False,
            "runtime_operating_claim_allowed": False,
            "history_integrity": "PASS",
            "history_event_count": len(record["history"]),
        }
    governed = record.get("governed_elements")
    try:
        governed = _normalize_element_refs(governed)
    except (TypeError, ValueError) as exc:
        findings.append(f"GOVERNED_ELEMENTS_INVALID:{exc}")
        return {
            "capability_id": record.get("capability_id"),
            "state": "BLOQUEADA",
            "epistemic_state": "BLOQUEADO",
            "engineering_state": "INDETERMINATE",
            "findings": findings,
            "capability_claim_allowed": False,
            "runtime_operating_claim_allowed": False,
            "history_integrity": "PASS",
            "history_event_count": len(record["history"]),
        }

    # S4 is an additional negative gate, never a new promotion authority.
    # Explicit governed IDs and historical rule_id both participate; unrelated
    # claims continue through the existing mechanism/evidence/runtime checks.
    from .genealogy_graph import load_genealogy_graph, inspect_sandhi_promotion
    identities = [item["id"] for item in governed]
    if isinstance(record.get("rule_id"), str):
        identities.append(record["rule_id"].strip())
    try:
        sandhi_review = inspect_sandhi_promotion(load_genealogy_graph(), identities)
    except (OSError, TypeError, ValueError, KeyError, RecursionError) as exc:
        sandhi_review = {"decision": "STOP_INVALID_GENEALOGY", "conflicts": [],
                         "matched": [], "authorized": False, "findings": [type(exc).__name__]}
    if sandhi_review["decision"] != "NO_KNOWN_SANDHI_CONFLICT":
        return {"capability_id": record.get("capability_id"), "rule_id": record.get("rule_id"),
                "state": "BLOQUEADA", "epistemic_state": "BLOQUEADO",
                "engineering_state": "NOT_RUN", "findings": ["SANDHI_PROMOTION_STOP"],
                "capability_claim_allowed": False, "runtime_operating_claim_allowed": False,
                "history_integrity": "PASS", "history_event_count": len(record["history"]),
                "sandhi_review": sandhi_review}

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
        for event in record["history"]
    )

    if has_mechanism and understood:
        state = "PROJETADA"
    elif has_mechanism and not understood:
        findings.append("COMPREHENSION_REQUIRED_BEFORE_PROJECTION")
    elif proposed_event:
        findings.append("MECHANISM_SPECIFICATION_INCOMPLETE")
    else:
        findings.append("MECHANISM_NOT_SPECIFIED")

    artifact: dict[str, Any] | None = None
    if state == "PROJETADA":
        artifact_ok, artifact_reason, artifact = _verify_artifact(record, evidence_dir)
        if artifact_ok and artifact is not None:
            evidence_ok, evidence_reason = _verify_manifestation_evidence(record, evidence_dir, artifact)
            if evidence_ok:
                state = "MANIFESTADA"
            else:
                findings.extend(["MANIFESTATION_EVIDENCE_UNVERIFIED", evidence_reason])
        else:
            findings.extend(["MANIFESTATION_ARTIFACT_UNVERIFIED", artifact_reason])

    engineering_state = "NOT_RUN"
    runtime_scope: str | None = None
    if state == "MANIFESTADA":
        tests_ok, tests_reason = _verify_test_contract(record.get("tests"), evidence_dir, artifact)
        if tests_ok:
            state = "VERIFICADA"
            engineering_state = "PASS"
        else:
            if isinstance(record.get("tests"), dict) and (
                record["tests"].get("status") == "FAILED" or record["tests"].get("failed_count", 0) != 0
            ):
                engineering_state = "FAIL"
                findings.append("TESTS_FAILED")
            else:
                engineering_state = "INDETERMINATE"
                findings.append(tests_reason)

    if state == "VERIFICADA":
        runtime_ok, runtime_reason, runtime_scope = _verify_runtime_contract(
            record.get("runtime_observation"), evidence_dir, artifact
        )
        if runtime_ok:
            if runtime_scope == "PRODUCTION":
                state = "OPERANTE_EM_OBSERVACAO_NAO_ATTESTADA"
                findings.append("RUNTIME_TRUSTED_ATTESTATION_NOT_CONFIGURED")
            elif runtime_scope == "STAGING":
                state = "OPERANTE_EM_STAGING"
            elif runtime_scope == "TEST":
                state = "OPERANTE_EM_TESTE"
            else:
                state = "OPERANTE_LOCAL"
        else:
            findings.append(runtime_reason)

    epistemic_state = "PROJETADO"
    if state in {"MANIFESTADA", "VERIFICADA", "OPERANTE_EM_OBSERVACAO_NAO_ATTESTADA", "OPERANTE_EM_STAGING", "OPERANTE_EM_TESTE", "OPERANTE_LOCAL"}:
        epistemic_state = "REAL"
    elif state == "BLOQUEADA":
        epistemic_state = "BLOQUEADO"

    capability_claim_allowed = state in {
        "VERIFICADA", "OPERANTE_EM_OBSERVACAO_NAO_ATTESTADA",
        "OPERANTE_EM_STAGING", "OPERANTE_EM_TESTE", "OPERANTE_LOCAL"
    }
    return {
        "capability_id": record.get("capability_id"),
        "rule_id": record.get("rule_id"),
        "governed_elements": deepcopy(record.get("governed_elements", [])),
        "state": state,
        "epistemic_state": epistemic_state,
        "engineering_state": engineering_state,
        "findings": findings,
        "capability_claim_allowed": capability_claim_allowed,
        "runtime_operating_claim_allowed": False,
        "runtime_attestation_state": "NOT_CONFIGURED" if runtime_scope == "PRODUCTION" else "NOT_REQUIRED_FOR_NON_PRODUCTION_SCOPE",
        "accepted_input_classes": list(record.get("accepted_input_classes", [])),
        "acceptance_is_not_truth_or_execution": record.get("acceptance_is_not_truth_or_execution") is True,
        "history_integrity": "PASS",
        "history_event_count": len(record["history"]),
        "source_commit_verification": artifact.get("source_commit_verification", "NOT_CHECKED") if artifact else "NOT_CHECKED",
        "artifact_provenance_state": "LOCAL_CONTENT_AND_GIT_BLOB_VERIFIED_REMOTE_COMMIT_NOT_CHECKED" if artifact else "NOT_VERIFIED",
        "persistence_owner": "SARA",
        "durability_state": "NOT_INTEGRATED",
    }
