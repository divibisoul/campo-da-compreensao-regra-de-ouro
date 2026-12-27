import unittest

from ccro_cycle.engine_v2 import build_global_reapplication_targets


class GlobalHorizonInventoryTests(unittest.TestCase):
    def setUp(self):
        self.rules = {"rules": [], "unregistered_references": []}
        self.manifestations = {
            "audit_dimensions": [f"CTC candidate {i}" for i in range(1, 15)]
        }
        self.inventory = {
            "organ_inventory": {
                "organs": [
                    [f"RO-ORG-{i:02d}", f"Órgão {i:02d}", f"Definição-fonte {i:02d}"]
                    for i in range(1, 20)
                ]
            }
        }

    def test_1_30_1_contains_19_organs_three_gates_and_eight_state_slots(self):
        targets = build_global_reapplication_targets(
            self.rules, self.manifestations, self.inventory
        )
        scoped = [item for item in targets if item.get("structure_id") == "CC-1-30-1"]
        self.assertEqual(len(scoped), 30)
        self.assertEqual(sum(item["component_role"] == "organ" for item in scoped), 19)
        self.assertEqual(sum(item["component_role"] == "gate" for item in scoped), 3)
        self.assertEqual(sum(item["component_role"] == "claim_state_slot" for item in scoped), 8)
        self.assertTrue(all(item["cycle_executed"] is False for item in scoped))

    def test_ctc_14_and_original_t01_t14_are_separate_namespaces(self):
        targets = build_global_reapplication_targets(
            self.rules, self.manifestations, self.inventory
        )
        ctc = [item for item in targets if item["target_type"] == "audit_dimension"]
        original = [item for item in targets if item["target_type"] == "original_dimension_slot"]
        self.assertEqual(len(ctc), 14)
        self.assertTrue(all(item["namespace"] == "CTC-14" for item in ctc))
        self.assertEqual(
            [item["target_id"] for item in original],
            [f"T{i:02d}" for i in range(1, 15)],
        )
        self.assertTrue(all(item["canonicality"] == "BLOCKED_SOURCE" for item in original))

    def test_six_unnamed_classes_remain_blocked_slots(self):
        targets = build_global_reapplication_targets(
            self.rules, self.manifestations, self.inventory
        )
        slots = [item for item in targets if item["target_type"] == "classification_class_slot"]
        self.assertEqual(len(slots), 6)
        self.assertTrue(all(item["canonicality"] == "BLOCKED_SOURCE" for item in slots))

    def test_missing_or_incomplete_organ_inventory_fails_closed(self):
        with self.assertRaises(ValueError):
            build_global_reapplication_targets(self.rules, self.manifestations, {})
        bad = {
            "organ_inventory": {
                "organs": self.inventory["organ_inventory"]["organs"][:-1]
            }
        }
        with self.assertRaises(ValueError):
            build_global_reapplication_targets(self.rules, self.manifestations, bad)


if __name__ == "__main__":
    unittest.main()
