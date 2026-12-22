import hashlib
import tempfile
import unittest
from pathlib import Path

from ccro_cycle.contracts import validate_ccro_review_record


class CCROReviewRecordTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.evidence = Path(self.tmp.name)
        self.file = self.evidence / "review-evidence.txt"
        self.file.write_text("source-backed CCRO review evidence\n", encoding="utf-8")
        self.digest = hashlib.sha256(self.file.read_bytes()).hexdigest()
        self.refs = [{"path": self.file.name, "sha256": self.digest}]
        self.registry = [{"source_id": "SRC-CCRO", "repository": "divibisoul/example"}]

    def tearDown(self):
        self.tmp.cleanup()

    def complete_record(self):
        return {
            "schema_version": "1.0.0",
            "record_type": "CCRO_REVIEW_RECORD",
            "review_id": "REVIEW-001",
            "horizon_id": "HORIZON-001",
            "target": {
                "target_id": "SOUL-N01",
                "target_type": "participant",
                "label": "N01",
            },
            "source_manifest_id": "SOUL-MANIFEST-001",
            "source_refs": ["SRC-CCRO"],
            "authority": {
                "originator_id": "N07",
                "authenticated_actor_id": "N07-CCRO-ADAPTER",
                "authorization_ref": "AUTHZ-001",
                "scope_id": "SOUL-FEDERATION",
                "capability": "ccro.review.target@1.0.0",
                "delegation_chain": [],
            },
            "provenance": {
                "origin": "soul-mesh",
                "source_revision": "a" * 40,
                "input_hash": hashlib.sha256(b"review-input").hexdigest(),
                "parent_record_ids": [],
            },
            "cc": {
                "status": "COMPLETED",
                "summary": "Identidade, contexto e relações investigados.",
                "evidence_refs": self.refs,
            },
            "ro": {
                "status": "COMPLETED",
                "disposition": "PRESERVE",
                "summary": "Nenhuma correção destrutiva necessária.",
                "evidence_refs": self.refs,
            },
            "actionability": {
                "status": "NON_ACTIONABLE",
                "rationale": "O registro descreve uma relação válida, sem falha demonstrada.",
            },
            "reciprocal_return": {
                "status": "COMPLETED",
                "summary": "Resultado devolvido ao horizonte compartilhado.",
                "evidence_refs": self.refs,
            },
            "time_review": {
                "past": "REVIEWED",
                "present": "REVIEWED",
                "future": "REVIEWED",
            },
            "releveling_3d": {
                "breadth": "REVIEWED",
                "height_and_responsibility": "REVIEWED",
                "depth_of_understanding": "REVIEWED",
            },
            "horizon_update": {
                "prior_horizon_preserved": True,
                "what_remains": "Identidade e proveniência preservadas.",
                "what_changes": "A relação foi compreendida no contexto federado.",
                "what_expands": "O horizonte inclui as relações de N01.",
                "what_remains_indeterminate": "A execução em produção não foi inferida.",
                "related_targets_reviewed": ["SOUL-N01"],
            },
            "evidence_refs": self.refs,
        }

    def test_non_actionable_review_completes_without_failure_or_rgo_finding(self):
        record = self.complete_record()
        self.assertNotIn("failure", record)
        result = validate_ccro_review_record(record, self.registry, self.evidence, authority_verifier=lambda _: True)
        self.assertTrue(result["cycle_executed"])
        self.assertEqual(result["status"], "CC_RO_INTEGRATED_CYCLE_COMPLETED")
        self.assertIsNone(result["rgo_finding_ref"])

    def test_rgo_escalation_requires_actionable_disposition_and_finding_reference(self):
        record = self.complete_record()
        record["actionability"] = {
            "status": "ACTIONABLE",
            "rationale": "Uma falha foi demonstrada por evidência.",
        }
        record["ro"]["disposition"] = "ESCALATE_TO_RGO"
        missing = validate_ccro_review_record(record, self.registry, self.evidence, authority_verifier=lambda _: True)
        self.assertFalse(missing["cycle_executed"])
        self.assertIn("RGO_FINDING_REFERENCE_REQUIRED", missing["findings"])

        record["rgo_finding_ref"] = {
            "finding_id": "RGO-001",
            "contract_version": "rgo.finding@1.0.0",
        }
        complete = validate_ccro_review_record(record, self.registry, self.evidence, authority_verifier=lambda _: True)
        self.assertTrue(complete["cycle_executed"])
        self.assertEqual(complete["rgo_finding_ref"]["finding_id"], "RGO-001")

    def test_review_rejects_unknown_source_reference(self):
        record = self.complete_record()
        record["source_refs"] = ["SRC-MISSING"]
        result = validate_ccro_review_record(record, self.registry, self.evidence, authority_verifier=lambda _: True)
        self.assertFalse(result["cycle_executed"])
        self.assertTrue(any(x.startswith("REVIEW_SOURCE_REF_UNKNOWN") for x in result["findings"]))

    def test_review_requires_authority_and_provenance(self):
        record = self.complete_record()
        del record["authority"]["authorization_ref"]
        record["provenance"]["input_hash"] = "not-a-sha256"
        result = validate_ccro_review_record(record, self.registry, self.evidence, authority_verifier=lambda _: True)
        self.assertFalse(result["cycle_executed"])
        self.assertIn("REVIEW_AUTHORITY_FIELD_MISSING:authorization_ref", result["findings"])
        self.assertIn("REVIEW_INPUT_HASH_INVALID", result["findings"])

    def test_review_cannot_self_assert_completion(self):
        record = self.complete_record()
        record["cycle_executed"] = True
        result = validate_ccro_review_record(record, self.registry, self.evidence, authority_verifier=lambda _: True)
        self.assertFalse(result["cycle_executed"])
        self.assertIn("REVIEW_COMPLETION_FIELDS_MUST_BE_DERIVED", result["findings"])

    def test_rgo_reference_is_rejected_without_escalation(self):
        record = self.complete_record()
        record["rgo_finding_ref"] = {
            "finding_id": "RGO-001",
            "contract_version": "rgo.finding@1.0.0",
        }
        result = validate_ccro_review_record(record, self.registry, self.evidence, authority_verifier=lambda _: True)
        self.assertFalse(result["cycle_executed"])
        self.assertIn("RGO_REFERENCE_WITHOUT_ESCALATION_DISPOSITION", result["findings"])



    def test_review_cannot_complete_without_trusted_authority_verifier(self):
        record = self.complete_record()
        result = validate_ccro_review_record(record, self.registry, self.evidence)
        self.assertFalse(result["cycle_executed"])
        self.assertIn("AUTHORITY_VERIFIER_NOT_CONNECTED", result["findings"])

if __name__ == "__main__":
    unittest.main()
