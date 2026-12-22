import hashlib
import tempfile
import unittest
from pathlib import Path

from ccro_cycle.horizon import (
    build_category_manifest,
    build_horizon_queue,
    validate_target_completion,
)


class IntegratedHorizonTests(unittest.TestCase):
    def test_queue_creates_one_record_per_target_in_one_shared_horizon(self):
        cycle = {"cycle_id": "CYC-CANARY", "global_reapplication_id": "REAPPLY-CANARY"}
        reapp = {"reapplication_id": "REAPPLY-CANARY", "targets": [
            {"target_id": "CC", "target_type": "core", "label": "Campo"},
            {"target_id": "RO", "target_type": "core", "label": "Regra"},
            {"target_id": "AVATAR-MATSYA", "target_type": "avatar", "label": "Matsya"},
        ]}
        queue = build_horizon_queue(cycle, reapp, "HORIZON-001")
        self.assertEqual(len(queue["items"]), 3)
        self.assertEqual(queue["manifest"]["by_category"]["core"]["count"], 2)
        self.assertEqual({x["horizon_id"] for x in queue["items"]}, {"HORIZON-001"})
        self.assertTrue(all(x["cc"]["required"] and x["ro"]["required"] for x in queue["items"]))
        self.assertTrue(all(x["cycle_executed"] is False for x in queue["items"]))

    def test_queue_refuses_cycle_and_reapplication_mismatch(self):
        with self.assertRaises(ValueError):
            build_horizon_queue({"cycle_id": "C1", "global_reapplication_id": "R1"},
                                {"reapplication_id": "R2", "targets": [{"target_id":"X"}]},
                                "H1")

    def test_completion_cannot_pass_without_cc_ro_and_horizon_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            evidence = Path(tmp)
            file = evidence / "cycle.txt"
            file.write_text("verified cycle evidence\n", encoding="utf-8")
            digest = hashlib.sha256(file.read_bytes()).hexdigest()
            ref = [{"path": "cycle.txt", "sha256": digest}]
            item = {"target_id": "RG-147", "horizon_id": "H1"}
            result = validate_target_completion(
                item,
                {"status": "COMPLETED", "evidence_refs": ref},
                {"status": "PENDING", "evidence_refs": ref},
                {},
                ref,
                evidence,
            )
            self.assertFalse(result["cycle_executed"])
            self.assertIn("RO_METABOLIZATION_INCOMPLETE", result["findings"])
            self.assertTrue(any(x.startswith("HORIZON_DELTA_MISSING") for x in result["findings"]))

    def test_completion_requires_both_skills_reciprocal_scope_and_releveling(self):
        with tempfile.TemporaryDirectory() as tmp:
            evidence = Path(tmp)
            file = evidence / "cycle.txt"
            file.write_text("verified integrated cycle\n", encoding="utf-8")
            digest = hashlib.sha256(file.read_bytes()).hexdigest()
            ref = [{"path": "cycle.txt", "sha256": digest}]
            item = {"target_id": "RG-147", "horizon_id": "H1"}
            horizon_update = {
                "prior_horizon_preserved": True,
                "what_remains": "Identidade e proveniência preservadas.",
                "what_changes": "A aplicação deixa de ser local e passa a ser integral.",
                "what_expands": "O horizonte abrange todos os alvos relacionados.",
                "what_remains_indeterminate": "A execução sem evidência permanece indeterminada.",
                "related_targets_reviewed": ["RG-147", "CC", "RO"],
                "time_review": {"past": "REVIEWED", "present": "REVIEWED", "future": "REVIEWED"},
                "releveling_3d": {
                    "breadth": "REVIEWED",
                    "height_and_responsibility": "REVIEWED",
                    "depth_of_understanding": "REVIEWED",
                },
            }
            result = validate_target_completion(
                item,
                {"status": "COMPLETED", "evidence_refs": ref},
                {"status": "COMPLETED", "evidence_refs": ref},
                horizon_update,
                ref,
                evidence,
            )
            self.assertTrue(result["cycle_executed"])
            self.assertEqual(result["status"], "CC_RO_INTEGRATED_CYCLE_COMPLETED")


if __name__ == "__main__":
    unittest.main()
