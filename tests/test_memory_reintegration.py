from __future__ import annotations

import unittest

from ccro_cycle.memory_reintegration import validate_memory_reintegration_record


def base_record(**updates):
    record = {
        "record_id": "MEM-001",
        "target_id": "decision-42",
        "target_type": "COMMITMENT",
        "observer_id": "agent-a",
        "relationship_id": "task-thread-9",
        "discovery": {
            "trigger": "commitment absent from current response",
            "detected_at": "2026-12-25T12:00:00Z",
        },
        "checked_scopes": [
            {"scope": "current_conversation", "state": "CHECKED", "result": "relevant messages reviewed"},
            {"scope": "external_memory", "state": "NOT_AVAILABLE"},
        ],
        "knowledge": {
            "known_facts": ["a commitment was previously recorded"],
            "unknowns": ["whether the external runtime persisted it"],
            "source_refs": ["conversation:prior-message-1"],
        },
        "impact": "possible omission of an active responsibility",
        "active_responsibilities": [
            {"description": "reconcile the pending commitment", "status": "OPEN"},
        ],
        "next_action": "recover the original commitment and verify its status",
        "triune_review": {
            "creation_knowledge": {"state": "REVIEWED", "notes": "origin and wording identified"},
            "continuity_responsibility": {"state": "REVIEWED", "notes": "responsibility remains open"},
            "transformation_manifestation": {"state": "OPEN", "notes": "recovery mechanism still needs review"},
        },
        "recovery_disposition": "PENDING",
        "resolution": {
            "recovered": False, "understood": False, "reintegrated": False,
            "repaired": False, "verified": False,
        },
        "recovery_evidence_refs": [],
        "understanding_evidence_refs": [],
        "reintegration_evidence_refs": [],
        "repair_evidence_refs": [],
        "verification_refs": [],
    }
    record.update(updates)
    return record


class MemoryReintegrationTests(unittest.TestCase):
    def test_forgotten_item_is_open_not_treated_as_nonexistent(self):
        result = validate_memory_reintegration_record(base_record())
        self.assertEqual(result["status"], "OPEN_OR_UNVERIFIED")
        self.assertFalse(result["eligible_for_closure"])
        self.assertGreater(result["open_responsibility_count"], 0)

    def test_unchecked_scopes_cannot_support_recovery(self):
        record = base_record(checked_scopes=[
            {"scope": "external_memory", "state": "NOT_AVAILABLE"},
            {"scope": "repository", "state": "NOT_IN_SCOPE"},
        ])
        result = validate_memory_reintegration_record(record)
        self.assertIn("NO_SOURCE_SCOPE_ACTUALLY_CHECKED", result["findings"])
        self.assertFalse(result["eligible_for_closure"])

    def test_checked_scope_requires_actual_result(self):
        record = base_record(checked_scopes=[
            {"scope": "current_conversation", "state": "CHECKED", "result": ""},
        ])
        result = validate_memory_reintegration_record(record)
        self.assertIn("CHECKED_SCOPE_RESULT_MISSING:0", result["findings"])

    def test_unrecoverable_content_requires_reason_and_preserved_unknowns(self):
        record = base_record(recovery_disposition="UNRECOVERABLE_DOCUMENTED")
        record["knowledge"]["unknowns"] = []
        result = validate_memory_reintegration_record(record)
        self.assertIn("UNRECOVERABLE_REASON_MISSING", result["findings"])
        self.assertIn("UNRECOVERABLE_GAPS_NOT_PRESERVED", result["findings"])

    def test_each_positive_resolution_flag_requires_its_own_evidence(self):
        record = base_record()
        record["resolution"]["recovered"] = True
        record["recovery_disposition"] = "RECOVERED"
        result = validate_memory_reintegration_record(record)
        self.assertIn("RESOLUTION_EVIDENCE_MISSING:recovered", result["findings"])

    def test_verified_record_cannot_leave_responsibilities_open(self):
        record = base_record(recovery_disposition="RECOVERED")
        record["resolution"] = {
            "recovered": True, "understood": True, "reintegrated": True,
            "repaired": True, "verified": True,
        }
        record["recovery_evidence_refs"] = ["evidence:recovery-1"]
        record["understanding_evidence_refs"] = ["evidence:understanding-1"]
        record["reintegration_evidence_refs"] = ["evidence:integration-1"]
        record["repair_evidence_refs"] = ["evidence:repair-1"]
        record["verification_refs"] = ["evidence:verification-1"]
        record["active_responsibilities"] = [
            {"description": "still pending", "status": "OPEN"},
        ]
        result = validate_memory_reintegration_record(record)
        self.assertIn("OPEN_RESPONSIBILITIES_REMAIN", result["findings"])
        self.assertFalse(result["eligible_for_closure"])

    def test_verified_record_requires_all_three_lenses(self):
        record = base_record(recovery_disposition="RECOVERED")
        record["resolution"] = {
            "recovered": True, "understood": True, "reintegrated": True,
            "repaired": True, "verified": True,
        }
        for key in (
            "recovery_evidence_refs", "understanding_evidence_refs",
            "reintegration_evidence_refs", "repair_evidence_refs",
            "verification_refs",
        ):
            record[key] = ["evidence:" + key]
        record["active_responsibilities"] = []
        record["triune_review"]["transformation_manifestation"]["state"] = "OPEN"
        result = validate_memory_reintegration_record(record)
        self.assertIn("TRIUNE_REVIEW_INCOMPLETE", result["findings"])
        self.assertFalse(result["eligible_for_closure"])

    def test_verified_closed_requires_full_evidence_and_no_open_work(self):
        record = base_record(recovery_disposition="RECOVERED")
        record["resolution"] = {
            "recovered": True, "understood": True, "reintegrated": True,
            "repaired": True, "verified": True,
        }
        for key in (
            "recovery_evidence_refs", "understanding_evidence_refs",
            "reintegration_evidence_refs", "repair_evidence_refs",
            "verification_refs",
        ):
            record[key] = ["evidence:" + key]
        record["active_responsibilities"] = []
        record["triune_review"]["transformation_manifestation"]["state"] = "REVIEWED"
        result = validate_memory_reintegration_record(record)
        self.assertTrue(result["valid"])
        self.assertTrue(result["eligible_for_closure"])
        self.assertEqual(result["status"], "VERIFIED_CLOSED")


if __name__ == "__main__":
    unittest.main()


class MemoryLedgerPersistenceTests(unittest.TestCase):
    def test_open_record_is_durably_persisted_and_hash_chained(self):
        import tempfile
        from pathlib import Path
        from ccro_cycle.memory_reintegration import (
            persist_memory_reintegration_record,
            verify_memory_reintegration_ledger,
        )

        with tempfile.TemporaryDirectory() as tmp:
            record = base_record()
            result = persist_memory_reintegration_record(record, Path(tmp))
            self.assertTrue(result["persisted"])
            self.assertEqual(result["persistence_state"], "LEDGER_AND_SNAPSHOT")
            self.assertFalse(result["eligible_for_closure"])
            verification = verify_memory_reintegration_ledger(Path(tmp) / "events.jsonl")
            self.assertTrue(verification["valid"])
            self.assertEqual(verification["record_ids"], ["MEM-001"])

    def test_duplicate_record_id_is_rejected_without_second_event(self):
        import tempfile
        from pathlib import Path
        from ccro_cycle.memory_reintegration import (
            persist_memory_reintegration_record,
            verify_memory_reintegration_ledger,
        )

        with tempfile.TemporaryDirectory() as tmp:
            persist_memory_reintegration_record(base_record(), Path(tmp))
            with self.assertRaises(FileExistsError):
                persist_memory_reintegration_record(base_record(), Path(tmp))
            verification = verify_memory_reintegration_ledger(Path(tmp) / "events.jsonl")
            self.assertTrue(verification["valid"])
            self.assertEqual(verification["event_count"], 1)

    def test_tampered_record_or_event_breaks_ledger_integrity(self):
        import tempfile
        from pathlib import Path
        from ccro_cycle.memory_reintegration import (
            persist_memory_reintegration_record,
            verify_memory_reintegration_ledger,
        )

        with tempfile.TemporaryDirectory() as tmp:
            persist_memory_reintegration_record(base_record(), Path(tmp))
            ledger = Path(tmp) / "events.jsonl"
            ledger.write_text(
                ledger.read_text(encoding="utf-8").replace(
                    "commitment was previously recorded",
                    "commitment was silently rewritten",
                ),
                encoding="utf-8",
            )
            verification = verify_memory_reintegration_ledger(ledger)
            self.assertFalse(verification["valid"])
            self.assertTrue(any("HASH_MISMATCH" in item for item in verification["findings"]))

    def test_missing_snapshot_is_reconstructed_from_verified_ledger(self):
        import tempfile
        from pathlib import Path
        from ccro_cycle.memory_reintegration import (
            persist_memory_reintegration_record,
            recover_memory_reintegration_snapshots,
        )

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            persist_memory_reintegration_record(base_record(), root)
            snapshot = root / "records" / "MEM-001.json"
            snapshot.unlink()
            result = recover_memory_reintegration_snapshots(root / "events.jsonl", root)
            self.assertEqual(result["recovered_count"], 1)
            self.assertTrue(snapshot.exists())
            self.assertIn("MEM-001", snapshot.read_text(encoding="utf-8"))

    def test_invalid_record_is_not_persisted(self):
        import tempfile
        from pathlib import Path
        from ccro_cycle.memory_reintegration import (
            persist_memory_reintegration_record,
            verify_memory_reintegration_ledger,
        )

        with tempfile.TemporaryDirectory() as tmp:
            record = base_record()
            record["record_id"] = "../escape"
            with self.assertRaises(ValueError):
                persist_memory_reintegration_record(record, Path(tmp))
            self.assertFalse((Path(tmp) / "events.jsonl").exists())

    def test_second_record_links_to_first_event(self):
        import json
        import tempfile
        from pathlib import Path
        from ccro_cycle.memory_reintegration import (
            persist_memory_reintegration_record,
            verify_memory_reintegration_ledger,
        )

        with tempfile.TemporaryDirectory() as tmp:
            first = base_record()
            second = base_record(
                record_id="MEM-002",
                target_id="decision-43",
                relationship_id="task-thread-10",
            )
            first_result = persist_memory_reintegration_record(first, Path(tmp))
            second_result = persist_memory_reintegration_record(second, Path(tmp))
            self.assertEqual(
                second_result["previous_event_sha256"],
                first_result["event_sha256"],
            )
            verification = verify_memory_reintegration_ledger(Path(tmp) / "events.jsonl")
            self.assertTrue(verification["valid"])
            self.assertEqual(verification["event_count"], 2)


if __name__ == "__main__":
    unittest.main()
