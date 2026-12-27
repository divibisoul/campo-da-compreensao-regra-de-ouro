import json
import unittest
from pathlib import Path
from copy import deepcopy

from ccro_cycle.relational_core import validate_core_model, validate_domain_registry

ROOT = Path(__file__).resolve().parents[1]


class GenerativeGenealogyTests(unittest.TestCase):
    def setUp(self):
        self.model = json.loads((ROOT / "data" / "relational-core.v1.json").read_text(encoding="utf-8"))
        self.contract = self.model["domain_registry"]["generation_contract"]

    def test_repository_model_contains_valid_generative_genealogy(self):
        result = validate_core_model(self.model)
        self.assertTrue(result["valid"], result["findings"])
        self.assertEqual(result["domain_registry_counts"]["generation_stages"], 7)

    def test_acceptance_and_welcome_generate_without_implying_validation(self):
        result = validate_domain_registry(self.model["domain_registry"], self.model)
        self.assertTrue(result["valid"], result["findings"])
        operation = self.contract["generative_operation"]
        self.assertFalse(operation["validation_implied"])
        self.assertFalse(operation["premature_discard"])

    def test_all_three_dual_nuclei_participate_in_every_genealogical_stage(self):
        for stage in self.contract["stage_participation"]:
            self.assertEqual(set(stage["nucleus_refs"]), {"BRAHMA_SARASWATI", "VISHNU_LAKSHMI", "SHIVA_SHAKTI"})
            self.assertEqual(set(stage["roles"]), set(stage["nucleus_refs"]))

    def test_golden_rule_pauses_without_bypass_and_resumes_at_same_checkpoint(self):
        broken = deepcopy(self.model["domain_registry"])
        broken["generation_contract"]["golden_rule_gate"]["bypass_allowed"] = True
        result = validate_domain_registry(broken, self.model)
        self.assertFalse(result["valid"])
        self.assertIn("GOLDEN_RULE_GATE_BYPASS", {item["code"] for item in result["findings"]})

    def test_genealogy_order_is_not_silently_reordered(self):
        broken = deepcopy(self.model["domain_registry"])
        broken["generation_contract"]["genealogy"][1], broken["generation_contract"]["genealogy"][2] = (
            broken["generation_contract"]["genealogy"][2], broken["generation_contract"]["genealogy"][1]
        )
        result = validate_domain_registry(broken, self.model)
        self.assertFalse(result["valid"])
        self.assertIn("GENEALOGY_ORDER_INVALID", {item["code"] for item in result["findings"]})

    def test_fruit_is_distinct_and_feedback_remains_unobserved_until_evidence(self):
        fruit = self.contract["fruit_relations"]
        self.assertFalse(fruit["fruit_is_relation"])
        self.assertTrue(all(item["status"] in {"NOT_OBSERVED", "HYPOTHESIS"} for item in fruit["interactions"]))

    def test_drndo_is_transversal_but_not_claimed_as_measured(self):
        drndo = self.contract["drndo"]
        self.assertTrue(drndo["transversal"])
        self.assertEqual(drndo["covers"], [item["id"] for item in self.contract["genealogy"]])
        self.assertEqual(drndo["measurement_state"], "PROPOSED_NOT_MEASURED")

    def test_jacob_ladder_keeps_one_first_rung_and_does_not_prefill_future_rungs(self):
        ladder = self.contract["jacob_ladder"]
        self.assertEqual(ladder["first_rung_label"], "Óvulo fecundado")
        self.assertTrue(ladder["append_only"])
        self.assertFalse(ladder["future_rungs_prefilled"])


if __name__ == "__main__":
    unittest.main()
