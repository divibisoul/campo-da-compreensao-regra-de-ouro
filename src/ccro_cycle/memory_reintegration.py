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


def _canonical_bytes(value: Any) -> bytes:
    import json
    return json.dumps(
        value, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")


def _lock_file(handle: Any, exclusive: bool) -> None:
    """Serialize ledger readers/writers on POSIX runtimes (Linux/Android/CI)."""
    try:
        import fcntl
    except ImportError as exc:  # pragma: no cover - supported runtime is POSIX
        raise RuntimeError(
            "Durable memory ledger requires POSIX file locking; "
            "use a supported Linux/Android runtime."
        ) from exc
    fcntl.flock(handle.fileno(), fcntl.LOCK_EX if exclusive else fcntl.LOCK_SH)


def _read_verified_memory_events(handle: Any) -> tuple[list[dict[str, Any]], list[str], str | None]:
    import hashlib
    import json

    handle.seek(0)
    events: list[dict[str, Any]] = []
    findings: list[str] = []
    previous_hash: str | None = None
    seen_record_ids: set[str] = set()

    for line_number, line in enumerate(handle, 1):
        if not line.strip():
            continue
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            findings.append(f"INVALID_JSONL:{line_number}")
            break
        if not isinstance(event, dict):
            findings.append(f"EVENT_NOT_OBJECT:{line_number}")
            break

        claimed_event_hash = event.get("event_sha256")
        event_without_hash = dict(event)
        event_without_hash.pop("event_sha256", None)
        actual_event_hash = hashlib.sha256(_canonical_bytes(event_without_hash)).hexdigest()
        if claimed_event_hash != actual_event_hash:
            findings.append(f"EVENT_HASH_MISMATCH:{line_number}")

        if event.get("event_type") != "CCRO_MEMORY_REINTEGRATION_RECORDED":
            findings.append(f"EVENT_TYPE_INVALID:{line_number}")
        if event.get("previous_event_sha256") != previous_hash:
            findings.append(f"CHAIN_LINK_MISMATCH:{line_number}")

        record = event.get("record")
        if not isinstance(record, dict):
            findings.append(f"RECORD_INVALID:{line_number}")
        else:
            record_id = record.get("record_id")
            record_hash = hashlib.sha256(_canonical_bytes(record)).hexdigest()
            if event.get("record_sha256") != record_hash:
                findings.append(f"RECORD_HASH_MISMATCH:{line_number}")
            if event.get("record_id") != record_id or not _nonempty(record_id):
                findings.append(f"RECORD_ID_MISMATCH:{line_number}")
            elif record_id in seen_record_ids:
                findings.append(f"DUPLICATE_RECORD_ID:{record_id}")
            else:
                seen_record_ids.add(record_id)
            validation = validate_memory_reintegration_record(record)
            if not validation.get("valid"):
                findings.append(f"RECORD_SCHEMA_INVALID:{line_number}")

        events.append(event)
        previous_hash = claimed_event_hash if isinstance(claimed_event_hash, str) else None

    return events, findings, previous_hash


def verify_memory_reintegration_ledger(ledger_path: Any) -> dict[str, Any]:
    """Verify the append-only hash chain and every embedded memory record."""
    from pathlib import Path

    path = Path(ledger_path)
    if not path.exists():
        return {
            "valid": True,
            "event_count": 0,
            "record_ids": [],
            "last_event_sha256": None,
            "findings": [],
            "status": "EMPTY_LEDGER",
        }

    with path.open("r", encoding="utf-8") as handle:
        _lock_file(handle, exclusive=False)
        events, findings, last_hash = _read_verified_memory_events(handle)

    return {
        "valid": not findings,
        "event_count": len(events),
        "record_ids": [
            event.get("record_id") for event in events
            if isinstance(event.get("record_id"), str)
        ],
        "last_event_sha256": last_hash,
        "findings": findings,
        "status": "VERIFIED" if not findings else "INTEGRITY_FAILURE",
    }


def persist_memory_reintegration_record(record: dict[str, Any], output_dir: Any) -> dict[str, Any]:
    """Persist a valid open or resolved memory record in an append-only hash chain.

    The event ledger is canonical. Per-record JSON files are recoverable
    projections; a missing projection never erases the ledger event.
    """
    import hashlib
    import json
    import os
    import re
    import uuid
    from pathlib import Path

    validation = validate_memory_reintegration_record(record)
    if not validation.get("valid"):
        raise ValueError(f"Invalid memory record: {validation.get('findings', [])}")

    record_id = record["record_id"]
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,127}", record_id) or ".." in record_id:
        raise ValueError("record_id is not a safe path component")

    root = Path(output_dir)
    records_dir = root / "records"
    records_dir.mkdir(parents=True, exist_ok=True)
    ledger_path = root / "events.jsonl"
    snapshot_path = records_dir / f"{record_id}.json"

    with ledger_path.open("a+", encoding="utf-8") as handle:
        _lock_file(handle, exclusive=True)
        events, findings, previous_hash = _read_verified_memory_events(handle)
        if findings:
            raise ValueError(f"Memory ledger integrity failure: {findings}")
        if any(event.get("record_id") == record_id for event in events):
            raise FileExistsError(f"Memory record already exists: {record_id}")
        if snapshot_path.exists():
            raise FileExistsError(f"Memory snapshot already exists: {snapshot_path}")

        record_hash = hashlib.sha256(_canonical_bytes(record)).hexdigest()
        event = {
            "event_type": "CCRO_MEMORY_REINTEGRATION_RECORDED",
            "record_id": record_id,
            "record_sha256": record_hash,
            "previous_event_sha256": previous_hash,
            "record": record,
        }
        event["event_sha256"] = hashlib.sha256(_canonical_bytes(event)).hexdigest()

        handle.seek(0, os.SEEK_END)
        handle.write(json.dumps(event, ensure_ascii=False, sort_keys=True) + "\n")
        handle.flush()
        os.fsync(handle.fileno())

        temp_path = records_dir / f".{record_id}.{uuid.uuid4().hex}.tmp"
        snapshot_written = False
        try:
            with temp_path.open("x", encoding="utf-8") as snapshot:
                json.dump(record, snapshot, ensure_ascii=False, indent=2, sort_keys=True)
                snapshot.write("\n")
                snapshot.flush()
                os.fsync(snapshot.fileno())
            os.replace(temp_path, snapshot_path)
            snapshot_written = True
        except OSError:
            if temp_path.exists():
                temp_path.unlink()

    return {
        "persisted": True,
        "record_id": record_id,
        "record_sha256": record_hash,
        "event_sha256": event["event_sha256"],
        "previous_event_sha256": previous_hash,
        "ledger_path": str(ledger_path),
        "snapshot_path": str(snapshot_path) if snapshot_written else None,
        "persistence_state": (
            "LEDGER_AND_SNAPSHOT"
            if snapshot_written
            else "LEDGER_ONLY_SNAPSHOT_RECOVERY_REQUIRED"
        ),
        "eligible_for_closure": validation.get("eligible_for_closure", False),
    }


def recover_memory_reintegration_snapshots(ledger_path: Any, output_dir: Any) -> dict[str, Any]:
    """Rebuild missing per-record projections from a verified canonical ledger."""
    import json
    import uuid
    from pathlib import Path

    verification = verify_memory_reintegration_ledger(ledger_path)
    if not verification["valid"]:
        raise ValueError(f"Cannot recover from an invalid ledger: {verification['findings']}")

    source = Path(ledger_path)
    root = Path(output_dir)
    records_dir = root / "records"
    records_dir.mkdir(parents=True, exist_ok=True)
    recovered: list[str] = []
    existing: list[str] = []

    if not source.exists():
        return {"recovered_count": 0, "recovered_paths": [], "existing_paths": []}

    with source.open("r", encoding="utf-8") as handle:
        _lock_file(handle, exclusive=False)
        events, findings, _ = _read_verified_memory_events(handle)
    if findings:
        raise ValueError(f"Ledger changed or failed verification: {findings}")

    for event in events:
        record = event["record"]
        record_id = record["record_id"]
        snapshot_path = records_dir / f"{record_id}.json"
        if snapshot_path.exists():
            existing.append(str(snapshot_path))
            continue
        temp_path = records_dir / f".{record_id}.{uuid.uuid4().hex}.tmp"
        with temp_path.open("x", encoding="utf-8") as snapshot:
            json.dump(record, snapshot, ensure_ascii=False, indent=2, sort_keys=True)
            snapshot.write("\n")
            snapshot.flush()
            import os
            os.fsync(snapshot.fileno())
        if snapshot_path.exists():
            temp_path.unlink()
            existing.append(str(snapshot_path))
        else:
            import os
            os.replace(temp_path, snapshot_path)
            recovered.append(str(snapshot_path))

    return {
        "recovered_count": len(recovered),
        "recovered_paths": recovered,
        "existing_paths": existing,
        "ledger_verification": verification["status"],
    }
