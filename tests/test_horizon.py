import hashlib
import tempfile
import unittest
from pathlib import Path

from ccro_cycle.horizon import (
    build_category_manifest,
    build_horizon_queue,
    validate_target_completion,
)


def complete_triadic_operation(claim_id="RG-147"):
    return {
        "trimurti_modes": ["Brahma", "Vishnu", "Shiva"],
        "simultaneous": True,
        "temporal_simultaneous": True,
        "spatial_simultaneous": True,
        "temporal_review": {
            "past": {"status": "REVIEWED", "finding": "Origem e proveniência conferidas.", "review_kind": "PROVENANCE_REVIEW"},
            "present": {"status": "REVIEWED", "finding": "Estado atual e evidências conferidos.", "review_kind": "CURRENT_STATE_REVIEW"},
            "future": {"status": "REVIEWED", "finding": "Projeções e riscos identificados como projeções.", "review_kind": "PROJECTION_REVIEW"},
        },
        "process_arc_review": {
            "beginning": {"status": "REVIEWED", "finding": "Abertura e escopo examinados."},
            "middle": {"status": "REVIEWED", "finding": "Investigação e digestão examinadas."},
            "end": {"status": "REVIEWED", "finding": "Auditoria, registro e retorno examinados."},
        },
        "spatial_review": {
            "height_and_maturity": {"status": "REVIEWED", "finding": "Nível e maturidade examinados sem hierarquia automática.", "measurement_mode": "QUALITATIVE"},
            "length_and_reach": {"status": "REVIEWED", "finding": "Extensão e relações examinadas.", "measurement_mode": "QUALITATIVE"},
            "depth_and_analysis": {"status": "REVIEWED", "finding": "Camadas e dependências examinadas.", "measurement_mode": "QUALITATIVE"},
        },
        "state_framing": {
            "claim_id": claim_id, "selected_state": "PROJETADO",
            "is_framing_choice": True, "reality_is_separate": True,
        },
        "error_transmutation": {
            "error_present": False, "status": "NOT_APPLICABLE",
            "rationale": "Nenhum erro foi identificado nesta operação; zero achados não é fabricado.",
        },
    }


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
        self.assertTrue(all(x["horizon_update"]["triadic_operation"]["status"] == "PENDING_T1_T2_T3_AND_1_3_3_REVIEW" for x in queue["items"]))

    def test_every_target_receives_pending_rg109_and_rg110_bindings(self):
        cycle = {"cycle_id": "CYC-GLOBAL", "global_reapplication_id": "REAPPLY-GLOBAL"}
        reapp = {"reapplication_id": "REAPPLY-GLOBAL", "targets": [
            {"target_id": "CC", "target_type": "core"},
            {"target_id": "RO", "target_type": "core"},
            {"target_id": "TRIDEVI", "target_type": "manifestation"},
        ]}
        queue = build_horizon_queue(cycle, reapp, "HORIZON-GLOBAL")
        for item in queue["items"]:
            bindings = item["rule_bindings"]
            self.assertEqual(set(bindings), {"RG-109", "RG-110"})
            self.assertTrue(bindings["RG-109"]["required"])
            self.assertTrue(bindings["RG-110"]["required"])
            self.assertFalse(bindings["RG-109"]["cycle_executed"])
            self.assertFalse(bindings["RG-110"]["cycle_executed"])
            self.assertEqual(bindings["RG-109"]["source_id"], bindings["RG-110"]["source_id"])
        self.assertFalse(queue["cycle_executed"])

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
                "triadic_operation": complete_triadic_operation("RG-147"),
                "prior_horizon_preserved": True,
                "what_remains": "Identidade e proveniência preservadas.",
                "what_changes": "A aplicação deixa de ser local e passa a ser integral.",
                "what_expands": "O horizonte abrange todos os alvos relacionados.",
                "what_remains_indeterminate": "A execução sem evidência permanece indeterminada.",
                "related_targets_reviewed": ["RG-147", "CC", "RO"],
                "time_review": {"past": "REVIEWED", "present": "REVIEWED", "future": "REVIEWED"},
                "releveling_3d": {
                    "length_and_reach": "REVIEWED",
                    "height_and_maturity": "REVIEWED",
                    "depth_and_analysis": "REVIEWED",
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
                        "length_and_reach": "PENDING",
                        "height_and_maturity": "PENDING",
                        "depth_and_analysis": "PENDING",
                    },
                    "evidence_refs": ref,
                }
                update = {
                    "triadic_operation": complete_triadic_operation(target_id),
                    "prior_horizon_preserved": True,
                    "what_remains": "Mantido.",
                    "what_changes": "Reinterpretado.",
                    "what_expands": "Ampliado.",
                    "what_remains_indeterminate": "Ainda não mensurado.",
                    "related_targets_reviewed": [target_id],
                    "time_review": {"past": "REVIEWED", "present": "REVIEWED", "future": "REVIEWED"},
                    "releveling_3d": {
                        "length_and_reach": "REVIEWED",
                        "height_and_maturity": "REVIEWED",
                        "depth_and_analysis": "REVIEWED",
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

if __name__ == "__main__":
    unittest.main()
