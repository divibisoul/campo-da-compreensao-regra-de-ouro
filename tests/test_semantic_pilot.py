from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from ccro_cycle.manifestation import history_head_hash
from scripts.run_p4_semantic_pilot import run_p4_semantic_pilot


ROOT = Path(__file__).resolve().parents[1]


class P4SemanticPilotTests(unittest.TestCase):
    def test_four_target_pilot_records_maturity_and_reopening_append_only(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            output = Path(temporary) / "p4-output"
            summary = run_p4_semantic_pilot(
                ROOT,
                output,
                environ={
                    "GITHUB_RUN_ID": "TEST-UNIT-001",
                    "GITHUB_SHA": "TEST-COMMIT",
                    "P4_TEST_SUITE_PASSED": "false",
                },
            )

            self.assertEqual(
                summary["selected_target_ids"],
                ["RO-ORG-07", "GATE-1", "GATE-2", "GATE-3"],
            )
            self.assertEqual(summary["selected_target_count"], 4)
            self.assertGreater(summary["global_target_inventory_count"], 4)
            self.assertEqual(summary["global_target_execution_count"], 0)
            self.assertEqual(summary["gate1_universe_count"], 3)
            self.assertEqual(summary["gate_definition_claim_state"], "REAL")
            self.assertEqual(summary["operational_capability_claim_state"], "BLOQUEADO")
            self.assertEqual(summary["maturity_state_before_reopen"], "TESTED")
            self.assertEqual(summary["maturity_state_after_reopen"], "INVESTIGATED")
            self.assertTrue(summary["reopening_valid"])
            self.assertFalse(summary["cycle_executed"])

            state = json.loads((output / "state.json").read_text(encoding="utf-8"))
            self.assertEqual(state["federated_owner_assignment"], "PENDING")
            self.assertEqual(state["sara_durability"], "NOT_INTEGRATED")
            self.assertFalse(state["full_19_organ_execution"])
            self.assertEqual(state["global_target_execution_count"], 0)

            ledger_path = output / "ledger.jsonl"
            ledger = [
                json.loads(line)
                for line in ledger_path.read_text(encoding="utf-8").splitlines()
            ]
            record = json.loads(
                (output / "capability-record.json").read_text(encoding="utf-8")
            )
            self.assertEqual(len(ledger), summary["ledger_event_count"])
            self.assertEqual(ledger, record["history"])
            self.assertEqual(history_head_hash(record), summary["ledger_head_sha256"])

            previous_hash = None
            for index, event in enumerate(ledger, start=1):
                self.assertEqual(event["sequence"], index)
                self.assertEqual(event["event_id"], f"EVENT-{index:06d}")
                self.assertEqual(event["previous_hash"], previous_hash)
                self.assertTrue(event["event_hash"])
                previous_hash = event["event_hash"]

            self.assertEqual(ledger[-1]["event_type"], "REOPENED_TO_INVESTIGATED")

    def test_pilot_refuses_to_overwrite_existing_output(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            output = Path(temporary) / "p4-output"
            output.mkdir()
            (output / "ledger.jsonl").write_text("preserve\n", encoding="utf-8")
            with self.assertRaises(FileExistsError):
                run_p4_semantic_pilot(
                    ROOT,
                    output,
                    environ={
                        "GITHUB_RUN_ID": "TEST-UNIT-002",
                        "GITHUB_SHA": "TEST-COMMIT",
                    },
                )
            self.assertEqual(
                (output / "ledger.jsonl").read_text(encoding="utf-8"),
                "preserve\n",
            )


if __name__ == "__main__":
    unittest.main()
