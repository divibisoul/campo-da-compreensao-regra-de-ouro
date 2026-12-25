from __future__ import annotations

import unittest

from ccro_cycle.field_expansion import validate_field_expansion_review


def review_record():
    return {
        "review_id": "SPHERE-001",
        "version": "1.0",
        "scope_boundary": "CC-RO rule, field, observer, object and relationships",
        "trigger": "recursive self-application",
        "subjects": {
            key: {"status": "REVIEWED", "finding": f"{key} reviewed"}
            for key in ("object", "observer", "relationship", "rule", "field")
        },
        "triune_review": {
            key: {"status": "REVIEWED", "finding": f"{key} examined"}
            for key in ("creation_knowledge", "continuity_responsibility", "transformation_manifestation")
        },
        "preventive_controls": ["pre-question audit", "provenance gate"],
        "evolution_fruits": ["self-correction protocol"],
        "known_limits": ["runtime federation not yet verified"],
        "evidence_refs": ["commit:example"],
        "protection_review": {
            "threat_model": "loss, corruption, omission and unauthorized alteration",
            "false_positive_risk": "mistaking novelty for threat",
            "diversity_preserved": "new perspectives remain admissible",
            "appeal_or_recovery_path": "reopen, inspect provenance and restore prior version",
        },
        "promotion_requested": True,
    }


class FieldExpansionTests(unittest.TestCase):
    def test_incomplete_review_cannot_be_promoted(self):
        record = review_record()
        record["subjects"]["field"]["status"] = "OPEN"
        result = validate_field_expansion_review(record)
        self.assertFalse(result["eligible_for_promotion"])
        self.assertIn("PROMOTION_REQUIRES_ALL_SUBJECTS_REVIEWED", result["findings"])

    def test_protection_must_preserve_diversity(self):
        record = review_record()
        record["protection_review"]["diversity_preserved"] = ""
        result = validate_field_expansion_review(record)
        self.assertFalse(result["valid"])
        self.assertIn("PROTECTION_REVIEW_MISSING:diversity_preserved", result["findings"])

    def test_promotion_requires_evidence_and_three_lenses(self):
        record = review_record()
        record["evidence_refs"] = []
        record["triune_review"]["transformation_manifestation"]["status"] = "OPEN"
        result = validate_field_expansion_review(record)
        self.assertFalse(result["eligible_for_promotion"])
        self.assertIn("NO_EVIDENCE_REFERENCES", result["findings"])
        self.assertIn("PROMOTION_REQUIRES_TRIUNE_REVIEW", result["findings"])

    def test_complete_review_can_be_promoted(self):
        result = validate_field_expansion_review(review_record())
        self.assertTrue(result["valid"])
        self.assertTrue(result["eligible_for_promotion"])
        self.assertEqual(result["subjects_reviewed"], 5)
        self.assertEqual(result["triune_lenses_reviewed"], 3)


if __name__ == "__main__":
    unittest.main()
