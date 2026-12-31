import json
import unittest
from pathlib import Path

from ccro_cycle.self_application_recovery import (
    REQUIRED_MECHANISM_IDS,
    validate_recovery_register,
)

ROOT = Path(__file__).resolve().parents[1]
REGISTER_PATH = ROOT / "data" / "ccro-self-application-recovery.v1.json"


class SelfApplicationRecoveryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.register = json.loads(REGISTER_PATH.read_text(encoding="utf-8"))
        cls.by_id = {item["id"]: item for item in cls.register["mechanisms"]}

    def test_register_has_exactly_seven_recovery_mechanisms(self):
        self.assertEqual(set(self.by_id), REQUIRED_MECHANISM_IDS)
        self.assertEqual(self.register["mechanism_count"], 7)

    def test_each_mechanism_has_its_own_complete_fplr_chain(self):
        for item in self.register["mechanisms"]:
            with self.subTest(mechanism=item["id"]):
                genealogy = item["genealogy"]
                for level in ("foundations", "principles", "laws", "rules"):
                    self.assertTrue(genealogy[level])
                    self.assertTrue(all(entry.get("id") and entry.get("statement") for entry in genealogy[level]))

    def test_every_mechanism_prevents_original_and_self_failure(self):
        for item in self.register["mechanisms"]:
            with self.subTest(mechanism=item["id"]):
                dual = item["dual_mechanism"]
                self.assertTrue(dual["prevents_target_failure"])
                self.assertTrue(dual["prevents_mechanism_failure"])

    def test_every_mechanism_has_manifestation_fruit_and_reopen_trigger(self):
        for item in self.register["mechanisms"]:
            with self.subTest(mechanism=item["id"]):
                self.assertTrue(item["manifestation"]["observed_in_branch"])
                self.assertTrue(item["manifestation"]["artifact_refs"])
                self.assertTrue(item["fruit"]["observed"])
                self.assertTrue(item["fruit"]["not_claimed"])
                self.assertTrue(item["reopen_trigger"])

    def test_each_mechanism_carries_successful_ci_evidence(self):
        for item in self.register["mechanisms"]:
            with self.subTest(mechanism=item["id"]):
                manifestation = item["manifestation"]
                evidence = manifestation["ci_evidence"]
                self.assertEqual(manifestation["ci_status"], "SUCCESS")
                self.assertEqual(evidence["result"], "SUCCESS")
                self.assertEqual(len(evidence["head_sha"]), 40)
                self.assertGreaterEqual(evidence["recovery_tests_passed"], 10)
                self.assertTrue(evidence["schema_validation"])
                self.assertTrue(evidence["register_validation"])

    def test_validator_rejects_missing_ci_evidence(self):
        mutated = json.loads(json.dumps(self.register))
        item = mutated["mechanisms"][0]
        item["manifestation"]["ci_status"] = "PENDING"
        self.assertIn("CI_NOT_VERIFIED:" + item["id"], validate_recovery_register(mutated))

    def test_global_reopen_triggers_include_perspective_gap_and_retrospective_descent(self):
        triggers = self.register["global_reopen_triggers"]
        self.assertTrue(any("A→B/B→A" in item for item in triggers))
        self.assertTrue(any("UNKNOWN" in item and "NOT_DEFINED" in item for item in triggers))
        self.assertTrue(any("descida retrospectiva" in item for item in triggers))
        self.assertTrue(any("perna federada" in item for item in triggers))

    def test_validator_accepts_current_fail_closed_register(self):
        self.assertEqual(validate_recovery_register(self.register), [])

    def test_malformed_nested_objects_fail_closed_without_crashing(self):
        mutated = json.loads(json.dumps(self.register))
        first = mutated["mechanisms"][0]
        first["genealogy"] = None
        first["dual_mechanism"] = None
        first["manifestation"] = None
        first["fruit"] = None
        findings = validate_recovery_register(mutated)
        self.assertIn("GENEALOGY_NOT_AN_OBJECT:" + first["id"], findings)
        self.assertIn("DUAL_MECHANISM_NOT_AN_OBJECT:" + first["id"], findings)
        self.assertIn("MANIFESTATION_NOT_AN_OBJECT:" + first["id"], findings)
        self.assertIn("FRUIT_NOT_AN_OBJECT:" + first["id"], findings)

    def test_malformed_scalar_and_reserved_ids_fail_closed_without_crashing(self):
        mutated = json.loads(json.dumps(self.register))
        feedback = next(x for x in mutated["mechanisms"] if x["id"] == "REC-02-ASYMMETRIC-FEEDBACK")
        feedback["manifestation"]["ci_evidence"]["recovery_tests_passed"] = "10"
        core = next(x for x in mutated["mechanisms"] if x["id"] == "REC-04-CORE-01-13")
        core["manifestation"]["specific_controls"]["expected_reserved_ids"] = [{"not": "hashable"}]
        findings = validate_recovery_register(mutated)
        self.assertIn("CI_EVIDENCE_INCOMPLETE:" + feedback["id"], findings)
        self.assertIn("CORE_RESERVED_SET_INCOMPLETE", findings)

    def test_genealogy_conflict_cannot_be_auto_resolved(self):
        mutated = json.loads(json.dumps(self.register))
        item = next(x for x in mutated["mechanisms"] if x["id"] == "REC-01-GENEALOGY-CONFLICT")
        item["manifestation"]["specific_controls"]["merge_allowed"] = True
        self.assertIn("GENEALOGY_CONFLICT_NOT_FAIL_CLOSED", validate_recovery_register(mutated))

    def test_feedback_cannot_be_promoted_without_bidirectional_runtime_traces(self):
        mutated = json.loads(json.dumps(self.register))
        item = next(x for x in mutated["mechanisms"] if x["id"] == "REC-02-ASYMMETRIC-FEEDBACK")
        item["manifestation"]["specific_controls"]["feedback_runtime_evidence"] = True
        self.assertIn("FEEDBACK_E2E_CLAIM_UNSUPPORTED", validate_recovery_register(mutated))

    def test_core_slots_cannot_be_filled_without_canonical_sources(self):
        mutated = json.loads(json.dumps(self.register))
        item = next(x for x in mutated["mechanisms"] if x["id"] == "REC-04-CORE-01-13")
        item["manifestation"]["specific_controls"]["canonical_definitions"] = ["guessed"]
        self.assertIn("CORE_CANONICAL_SOURCE_GATE_BYPASSED", validate_recovery_register(mutated))

    def test_main_403_is_not_misreported_as_protected_or_unprotected(self):
        mutated = json.loads(json.dumps(self.register))
        item = next(x for x in mutated["mechanisms"] if x["id"] == "REC-06-MAIN-PROTECTION")
        item["epistemic_status"] = "REAL"
        self.assertIn("MAIN_PROTECTION_STATE_MISCLASSIFIED", validate_recovery_register(mutated))

    def test_branch_readme_is_not_claimed_as_main_readme(self):
        mutated = json.loads(json.dumps(self.register))
        item = next(x for x in mutated["mechanisms"] if x["id"] == "REC-07-README-DOCUMENTATION")
        item["manifestation"]["specific_controls"]["main_readme_updated"] = True
        self.assertIn("MAIN_README_STATE_MISREPRESENTED", validate_recovery_register(mutated))


if __name__ == "__main__":
    unittest.main()
