import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def load(name):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


class SoulFederationAuditTests(unittest.TestCase):
    def test_ten_repository_roles_are_explicit(self):
        manifest = load("manifestations.v5.json")
        repos = {item["id"]: item for item in manifest["soul_repositories"]}
        expected = {
            "SOUL-REPO-CCRO", "SOUL-REPO-N01", "SOUL-REPO-N02",
            "SOUL-REPO-N03", "SOUL-REPO-N04", "SOUL-REPO-N05",
            "SOUL-REPO-N06", "SOUL-REPO-N07", "SOUL-REPO-SARA", "SOUL-REPO-JEV",
        }
        self.assertEqual(set(repos), expected)
        self.assertEqual(repos["SOUL-REPO-CCRO"]["role"], "GOVERNANCE_AUDITOR")
        self.assertEqual(repos["SOUL-REPO-SARA"]["role"], "TRANSVERSAL_NOT_N08")
        self.assertEqual(repos["SOUL-REPO-JEV"]["role"], "REJECTED_NINTH_NUCLEUS_INVENTORY_ONLY")
        self.assertFalse(repos["SOUL-REPO-JEV"]["mesh_peer"])
        self.assertFalse(repos["SOUL-REPO-JEV"]["active_nucleus"])
        self.assertFalse(repos["SOUL-REPO-CCRO"]["mesh_peer"])
        self.assertFalse(repos["SOUL-REPO-SARA"]["mesh_peer"])

    def test_mesh_health_matrix_distinguishes_advertisement_from_handler(self):
        manifest = load("manifestations.v5.json")
        health = manifest["soul_mesh_contract"]["health_matrix"]
        self.assertEqual(set(health), {"N01", "N02", "N03", "N04", "N05", "N06"})
        self.assertEqual(health["N01"], "PRESENT")
        self.assertEqual(health["N02"], "PRESENT")
        self.assertEqual(health["N04"], "PRESENT")
        self.assertIn("MISSING", health["N03"])
        self.assertIn("MISSING", health["N05"])
        self.assertIn("MISSING", health["N06"])

    def test_n07_candidate_is_not_main(self):
        manifest = load("manifestations.v5.json")
        n07 = next(x for x in manifest["soul_repositories"] if x["id"] == "SOUL-REPO-N07")
        self.assertEqual(n07["candidate_pr"]["state"], "OPEN_NOT_MERGED")
        self.assertNotEqual(n07["main_commit"], n07["candidate_pr"]["head_sha"])

    def test_repository_sources_and_targets_are_all_registered(self):
        rules = load("rules.index.v1.json")
        source_ids = {x["id"] for x in rules["source_registry"]}
        expected_sources = {f"SOURCE-SOUL-{n}" for n in ["CCRO", "N01", "N02", "N03", "N04", "N05", "N06", "N07", "SARA"]}
        self.assertTrue(expected_sources.issubset(source_ids))
        target_ids = {x["id"] for x in rules["additional_horizon_targets"]}
        expected_targets = {f"SOUL-REPO-{n}" for n in ["CCRO", "N01", "N02", "N03", "N04", "N05", "N06", "N07", "SARA"]}
        self.assertTrue(expected_targets.issubset(target_ids))
        self.assertIn("SOUL-MESH-CONTRACT-1.1.0", target_ids)
        self.assertIn("E107", {x["id"] for x in rules["feedback_error_events"]})

    def test_horizon_v7_is_complete_as_a_queue_not_as_semantic_execution(self):
        horizon = load("horizon-cycle.v16.json")
        self.assertEqual(horizon["manifest"]["target_count"], 493)
        self.assertEqual(horizon["manifest"]["unique_target_count"], 493)
        self.assertEqual(horizon["manifest"]["category_count"], 45)
        self.assertEqual(horizon["completed_target_count"], 0)
        self.assertFalse(horizon["cycle_executed"])

    def test_tocha_v8_points_to_horizon_v6_and_does_not_claim_current_head_ci(self):
        tocha = load("tocha.v18.json")
        self.assertEqual(tocha["current_horizon"]["horizon_id"], "HORIZON-CCRO-2026-12-22-016")
        self.assertEqual(tocha["current_horizon"]["target_count"], 493)
        self.assertFalse(tocha["cycle_executed"])
        self.assertTrue(tocha["current_branch_ci_validation"]["current_head_validation_pending"])


    def test_cc_1_30_1_modes_are_persisted_as_cc_self_control(self):
        horizon=load("horizon-cycle.v16.json")
        modes=[x for x in horizon["items"] if x.get("cc_self_control_mode") is True]
        self.assertEqual(len(modes),30)
        architecture=next(x for x in horizon["items"] if x["target_id"]=="CC-SELF-CONTROL-ARCHITECTURE-1-30-1")
        self.assertEqual(architecture["mode_manifest_path"],"data/cc-self-control-1-30-1.v1.7.json")
        self.assertEqual({x["cc_mode_component"] for x in modes},{"organ","gate","claim_state"})
        states=[x for x in modes if x["cc_mode_component"]=="claim_state"]
        self.assertEqual([x["cc_mode_axis"] for x in states],["epistemic"]*6+["operational","decisional"])
        self.assertTrue(all(x["cc_self_control_architecture"]=="1-30-1" for x in modes))
        self.assertIn("CC-SELF-CONTROL-ARCHITECTURE-1-30-1",{x["target_id"] for x in horizon["items"]})
        rules=load("rules.index.v1.json")
        self.assertIn("E114",{x["id"] for x in rules["feedback_error_events"]})
        self.assertIn("E115",{x["id"] for x in rules["feedback_error_events"]})
        self.assertIn("E116",{x["id"] for x in rules["feedback_error_events"]})
        self.assertIn("E117",{x["id"] for x in rules["feedback_error_events"]})
        self.assertIn("E118",{x["id"] for x in rules["feedback_error_events"]})
        self.assertIn("E119",{x["id"] for x in rules["feedback_error_events"]})
        self.assertIn("E120",{x["id"] for x in rules["feedback_error_events"]})
        self.assertIn("E121",{x["id"] for x in rules["feedback_error_events"]})
        self.assertIn("E122",{x["id"] for x in rules["feedback_error_events"]})
        self.assertIn("E123",{x["id"] for x in rules["feedback_error_events"]})
        self.assertIn("ORGAN-MAPPING-CONFLICT-RO-ORG-18-T1",{x["id"] for x in rules["open_conflict_targets"]})

    def test_jev_source_has_durable_horizon_target(self):
        rules = load("rules.index.v1.json")
        horizon = load("horizon-cycle.v16.json")
        source_ids = {item["id"] for item in rules["source_registry"]}
        horizon_ids = {item["target_id"] for item in horizon["items"]}
        self.assertIn("SOURCE-SOUL-JEV", source_ids)
        self.assertIn("SOURCE-SOUL-JEV", horizon_ids)
        self.assertIn("SOUL-REPO-JEV", horizon_ids)
        self.assertEqual(horizon["manifest"]["target_count"], 493)
        self.assertFalse(horizon["cycle_executed"])

    def test_cc_mode_manifest_preserves_all_components_and_pending_axes(self):
        manifest=load("cc-self-control-1-30-1.v1.7.json")
        self.assertEqual(len(manifest["modes"]),30)
        self.assertEqual({x["mode_component"] for x in manifest["modes"]},{"organ","gate","claim_state"})
        self.assertEqual(sum(x["mode_component"]=="organ" for x in manifest["modes"]),19)
        self.assertEqual(sum(x["mode_component"]=="gate" for x in manifest["modes"]),3)
        self.assertEqual(sum(x["mode_component"]=="claim_state" for x in manifest["modes"]),8)
        self.assertFalse(manifest["cycle_executed"])

if __name__ == "__main__":
    unittest.main()