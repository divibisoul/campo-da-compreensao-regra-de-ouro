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



    def test_whole_horizon_stays_pending_until_every_target_completes(self):
        from ccro_cycle.horizon import validate_horizon_completion
        with tempfile.TemporaryDirectory() as tmp:
            evidence = Path(tmp)
            f = evidence / "one.txt"
            f.write_text("evidence\
", encoding="utf-8")
            digest = hashlib.sha256(f.read_bytes()).hexdigest()
            ref = [{"path": "one.txt", "sha256": digest}]
            def complete(target_id):
                return {
                    "target_id": target_id, "horizon_id": "H1",
                    "cycle_executed": True, "status": "CC_RO_INTEGRATED_CYCLE_COMPLETED",
                    "cc": {"status": "COMPLETED"}, "ro": {"status": "COMPLETED"},
                    "reciprocal_return": {"status": "COMPLETED"},
                    "evidence_refs": ref,
                    "horizon_update": {
                        "related_targets_reviewed": [target_id],
                        "what_remains": "A", "what_changes": "B",
                        "what_expands": "C", "what_remains_indeterminate": "D",
                    },
                }
            queue = {
                "horizon_id": "H1", "manifest": {"target_count": 2},
                "items": [complete("A"), {
                    "target_id": "B", "horizon_id": "H1",
                    "cycle_executed": False, "status": "PENDING_CC_RO_INTEGRATED_REVIEW",
                    "cc": {"status": "PENDING"}, "ro": {"status": "PENDING"},
                    "reciprocal_return": {"status": "PENDING"},
                    "evidence_refs": [],
                    "horizon_update": {"related_targets_reviewed": []},
                }],
            }
            result = validate_horizon_completion(queue, evidence)
            self.assertFalse(result["cycle_executed"])
            self.assertIn("TARGET_NOT_EXECUTED:B", result["findings"])


    def test_whole_horizon_completes_only_when_every_item_passes_full_ccro_gate(self):
        from ccro_cycle.horizon import validate_horizon_completion
        with tempfile.TemporaryDirectory() as tmp:
            evidence = Path(tmp)
            f = evidence / "full.txt"
            f.write_text("whole horizon evidence\
", encoding="utf-8")
            digest = hashlib.sha256(f.read_bytes()).hexdigest()
            ref = [{"path": "full.txt", "sha256": digest}]
            def complete(target_id):
                item = {
                    "target_id": target_id, "horizon_id": "H1",
                    "cycle_executed": False, "status": "PENDING_CC_RO_INTEGRATED_REVIEW",
                    "cc": {"status": "COMPLETED", "evidence_refs": ref},
                    "ro": {"status": "COMPLETED", "evidence_refs": ref},
                    "reciprocal_return": {"required": True, "status": "PENDING"},
                    "time_review": {"past": "PENDING", "present": "PENDING", "future": "PENDING"},
                    "releveling_3d": {
                        "breadth": "PENDING",
                        "height_and_responsibility": "PENDING",
                        "depth_of_understanding": "PENDING",
                    },
                    "evidence_refs": ref,
                }
                update = {
                    "prior_horizon_preserved": True,
                    "what_remains": "Mantido.",
                    "what_changes": "Reinterpretado.",
                    "what_expands": "Ampliado.",
                    "what_remains_indeterminate": "Ainda não mensurado.",
                    "related_targets_reviewed": [target_id],
                    "time_review": {"past": "REVIEWED", "present": "REVIEWED", "future": "REVIEWED"},
                    "releveling_3d": {
                        "breadth": "REVIEWED",
                        "height_and_responsibility": "REVIEWED",
                        "depth_of_understanding": "REVIEWED",
                    },
                }
                result = validate_target_completion(item, item["cc"], item["ro"], update, ref, evidence)
                item.update({
                    "horizon_update": update,
                    "cycle_executed": result["cycle_executed"],
                    "status": result["status"],
                    "reciprocal_return": {
                        "required": True,
                        "status": "COMPLETED" if result["cycle_executed"] else "PENDING",
                    },
                })
                return item
            queue = {
                "horizon_id": "H1",
                "manifest": {"target_count": 2},
                "items": [complete("A"), complete("B")],
            }
            result = validate_horizon_completion(queue, evidence)
            self.assertTrue(result["cycle_executed"])
            self.assertEqual(result["status"], "WHOLE_HORIZON_CC_RO_COMPLETED")
            self.assertEqual(result["completed_target_count"], 2)


    def test_external_source_registry_and_target_provenance_survive_horizon_composition(self):
        cycle = {"cycle_id": "CYC-EXT", "global_reapplication_id": "REAPPLY-EXT"}
        registry = [{"source_id": "SRC-A", "repository": "divibisoul/example", "path": "README.md"}]
        reapp = {
            "reapplication_id": "REAPPLY-EXT",
            "external_manifests": [{"manifest_id": "MANIFEST-A", "source_registry": registry}],
            "targets": [{
                "target_id": "SOUL-EXAMPLE", "target_type": "participant", "label": "Nucleus",
                "source_manifest_id": "MANIFEST-A", "source_refs": ["SRC-A"],
                "initial_observation": "SOURCE_INSPECTED",
            }],
        }
        queue = build_horizon_queue(cycle, reapp, "HORIZON-EXT")
        item = queue["items"][0]
        self.assertEqual(item["source_manifest_id"], "MANIFEST-A")
        self.assertEqual(item["source_refs"], ["SRC-A"])
        self.assertEqual(item["initial_observation"], "SOURCE_INSPECTED")
        self.assertEqual(queue["external_manifests"][0]["source_registry"], registry)
        self.assertEqual(queue["operating_contract"]["divine_abilities"]["CC"], "DIVINE_ABILITY_IN_THE_PROJECT_MODEL")
        self.assertEqual(queue["operating_contract"]["divine_abilities"]["RO"], "DIVINE_ABILITY_IN_THE_PROJECT_MODEL")
        self.assertEqual(queue["operating_contract"]["divine_abilities"]["temporal_presence"], "PAST_PRESENT_FUTURE_SIMULTANEOUS")
        self.assertEqual(queue["operating_contract"]["divine_abilities"]["operational_cycle"], "ONE_MANIFESTATION_NOT_TOTALITY")
        self.assertFalse(item["cycle_executed"])

    def test_horizon_rejects_external_target_with_unresolved_source_reference(self):
        cycle = {"cycle_id": "CYC-EXT", "global_reapplication_id": "REAPPLY-EXT"}
        reapp = {
            "reapplication_id": "REAPPLY-EXT",
            "external_manifests": [{"manifest_id": "MANIFEST-A", "source_registry": [{"source_id": "SRC-A"}]}],
            "targets": [{
                "target_id": "SOUL-EXAMPLE", "target_type": "participant", "label": "Nucleus",
                "source_manifest_id": "MANIFEST-A", "source_refs": ["SRC-MISSING"],
            }],
        }
        with self.assertRaisesRegex(ValueError, "external target source refs unknown"):
            build_horizon_queue(cycle, reapp, "HORIZON-EXT")


    def test_completion_reads_and_persists_top_level_time_and_3d_axes(self):
        from ccro_cycle.horizon import apply_target_completion
        with tempfile.TemporaryDirectory() as tmp:
            evidence = Path(tmp)
            file = evidence / "axes.txt"
            file.write_text("top-level axes evidence\\n", encoding="utf-8")
            digest = hashlib.sha256(file.read_bytes()).hexdigest()
            ref = [{"path": "axes.txt", "sha256": digest}]
            item = {
                "target_id": "SOUL-AXES", "horizon_id": "H-AXES",
                "time_review": {"past": "REVIEWED", "present": "REVIEWED", "future": "REVIEWED"},
                "releveling_3d": {
                    "breadth": "REVIEWED",
                    "height_and_responsibility": "REVIEWED",
                    "depth_of_understanding": "REVIEWED",
                },
            }
            cc = {"status": "COMPLETED", "evidence_refs": ref}
            ro = {"status": "COMPLETED", "evidence_refs": ref}
            update = {
                "prior_horizon_preserved": True,
                "what_remains": "Identidade preservada.",
                "what_changes": "A revisão é integrada.",
                "what_expands": "O escopo passa a incluir relações.",
                "what_remains_indeterminate": "A execução sem evidência permanece indeterminada.",
                "related_targets_reviewed": ["SOUL-AXES"],
            }
            checked = validate_target_completion(item, cc, ro, update, ref, evidence)
            self.assertTrue(checked["cycle_executed"])
            applied = apply_target_completion(item, cc, ro, update, ref, evidence)
            self.assertEqual(applied["time_review"], item["time_review"])
            self.assertEqual(applied["releveling_3d"], item["releveling_3d"])
            self.assertEqual(applied["horizon_update"]["time_review"], item["time_review"])
            self.assertEqual(applied["horizon_update"]["releveling_3d"], item["releveling_3d"])

if __name__ == "__main__":
    unittest.main()
