import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from ccro_cycle.coverage import (
    persist_coverage_assessment,
    validate_coverage_assessment,
)


class CoverageAnalysisTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.evidence = self.root / "evidence"
        self.evidence.mkdir()
        self.runtime = self.root / "runtime"
        self.capabilities = {"RG-10", "RG-44", "RG-76", "RO-ORG-01"}

    def tearDown(self):
        self.tmp.cleanup()

    def evidence_ref(self):
        file = self.evidence / "coverage.txt"
        file.write_text("inventory and comparison evidence\n", encoding="utf-8")
        digest = hashlib.sha256(file.read_bytes()).hexdigest()
        return [{"path": "coverage.txt", "sha256": digest}]

    def record(self, classification, recommendation):
        return {
            "need_id": "AC-TEST-01",
            "need_statement": "Avoid creating a duplicate coverage capability.",
            "classification": classification,
            "existing_capabilities_reviewed": sorted(self.capabilities),
            "inventory_complete": True,
            "recommendation": recommendation,
            "evidence_refs": self.evidence_ref(),
            "write_target": "ENR_AUDIT_RECORD_ONLY",
            "creation_performed": False,
            "merit_decision": None,
        }

    def test_ac_1_creation_without_assessment_is_not_allowed(self):
        result = validate_coverage_assessment(None, self.capabilities, self.evidence)
        self.assertFalse(result["valid"])
        self.assertFalse(result["create_proposal_allowed"])
        self.assertIn("AC_REQUIRED", result["findings"])

    def test_ac_2_complete_coverage_reuses_without_creation(self):
        record = self.record("COMPLETA", "REUSE")
        result = validate_coverage_assessment(record, self.capabilities, self.evidence)
        self.assertTrue(result["valid"])
        self.assertFalse(result["create_proposal_allowed"])
        self.assertFalse(result["creation_performed"])

    def test_ac_3_real_gap_allows_only_a_proposal(self):
        record = self.record("LACUNA REAL", "PROPOSE_CREATE")
        result = validate_coverage_assessment(record, self.capabilities, self.evidence)
        self.assertTrue(result["valid"])
        self.assertTrue(result["create_proposal_allowed"])
        self.assertFalse(result["creation_performed"])

    def test_ac_4_conflict_preserves_parallel_branches(self):
        record = self.record("CONFLITO", "PRESERVE_PARALLEL")
        result = validate_coverage_assessment(record, self.capabilities, self.evidence)
        self.assertTrue(result["valid"])
        self.assertTrue(result["preserve_parallel"])
        self.assertFalse(result["create_proposal_allowed"])

    def test_ac_persists_only_audit_record_to_enr(self):
        record = self.record("PARCIAL", "STRENGTHEN_OR_INTEGRATE")
        result = persist_coverage_assessment(record, self.capabilities, self.evidence, self.runtime)
        path = Path(result["path"])
        self.assertTrue(path.is_file())
        event = json.loads(path.read_text(encoding="utf-8").splitlines()[0])
        self.assertEqual(event["write_scope"], "ENR_AUDIT_RECORD_ONLY")
        self.assertFalse(event["creation_performed"])
        self.assertFalse(event["result"]["create_proposal_allowed"])


if __name__ == "__main__":
    unittest.main()
