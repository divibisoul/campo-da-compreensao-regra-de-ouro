import hashlib
import tempfile
import unittest
from pathlib import Path

from ccro_cycle.engine_v2 import audit_organ_inventory, build_global_reapplication_targets


def git_blob_sha1(content):
    return hashlib.sha1(f"blob {len(content)}\0".encode("ascii") + content).hexdigest()


def inventory_fixture(source_ref="data/manifestations.v6.json", source_sha="0675e2190b39096b55ff97fc115ccaaca299bad1"):
    return {
        "schema_version": "1.0.0",
        "record_id": "CCRO-RULE-FAMILY-INVENTORY-001",
        "status": "CONCEPTUAL_FAMILY_INVENTORY_CANDIDATE_MAPPINGS_NOT_CANONICAL_RG",
        "organ_inventory": {
            "source_ref": source_ref,
            "source_sha": source_sha,
            "count": 19,
            "state": "SPECIFICATION_PRESENT_IMPLEMENTATION_NOT_INFERRED",
            "organs": [
                [f"RO-ORG-{i:02d}", f"Órgão {i:02d}", f"Definição recebida {i:02d}."]
                for i in range(1, 20)
            ],
            "audit_state": "ALL_19_RECEIVED_NOT_SEMANTICALLY_REVIEWED_CYCLE_NOT_EXECUTED",
            "five_layers_state": "SCHEMA_RECEIVED_PER_ORGAN_CONTENT_PENDING_FOR_ALL_19",
        },
    }


class GlobalHorizonInventoryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "data").mkdir()

    def tearDown(self):
        self.temp.cleanup()

    def test_1_30_1_contains_19_organs_three_gates_and_eight_state_slots(self):
        targets = build_global_reapplication_targets(
            {"rules": [], "unregistered_references": []},
            {"audit_dimensions": [f"CTC candidate {i}" for i in range(1, 15)]},
            inventory_fixture(),
            self.root,
        )
        scoped = [item for item in targets if item.get("structure_id") == "CC-1-30-1"]
        self.assertEqual(len(scoped), 30)
        self.assertEqual(sum(item["component_role"] == "organ" for item in scoped), 19)
        self.assertEqual(sum(item["component_role"] == "gate" for item in scoped), 3)
        self.assertEqual(sum(item["component_role"] == "claim_state_slot" for item in scoped), 8)
        self.assertTrue(all(item["cycle_executed"] is False for item in scoped))
        organs=[item for item in scoped if item.get("component_role")=="organ"]
        gates=[item for item in scoped if item.get("component_role")=="gate"]
        states=[item for item in scoped if item.get("component_role")=="claim_state_slot"]
        self.assertTrue(all(item["canonicality"] == "BLOCKED_SOURCE" for item in organs))
        self.assertTrue(all(item["canonicality"] == "USER_DEFINED_GATE_SOURCE_RECOVERED" for item in gates))
        self.assertTrue(all(item["canonicality"] == "USER_DEFINED_NAME_AND_MEANING_RECOVERED" for item in states))
        self.assertTrue(all(item["cycle_executed"] is False for item in scoped))
        organs = [item for item in scoped if item["component_role"] == "organ"]
        self.assertTrue(all(item["semantic_review_state"] == "ALL_19_RECEIVED_NOT_SEMANTICALLY_REVIEWED_CYCLE_NOT_EXECUTED" for item in organs))
        self.assertTrue(all(item["five_layers_state"] == "SCHEMA_RECEIVED_PER_ORGAN_CONTENT_PENDING_FOR_ALL_19" for item in organs))
        self.assertTrue(all(item["source_provenance_state"] == "MISSING" for item in organs))

    def test_ctc_14_and_original_t01_t14_are_separate_namespaces(self):
        targets = build_global_reapplication_targets(
            {"rules": [], "unregistered_references": []},
            {"audit_dimensions": [f"CTC candidate {i}" for i in range(1, 15)]},
            inventory_fixture(),
            self.root,
        )
        ctc = [item for item in targets if item["target_type"] == "audit_dimension"]
        original = [item for item in targets if item["target_type"] == "original_dimension_slot"]
        self.assertEqual(len(ctc), 14)
        self.assertTrue(all(item["namespace"] == "CTC-14" for item in ctc))
        self.assertEqual([item["target_id"] for item in original], [f"T{i:02d}" for i in range(1, 15)])
        self.assertTrue(all(item["canonicality"] == "BLOCKED_SOURCE" for item in original))

    def test_six_unnamed_classes_remain_blocked_slots(self):
        targets = build_global_reapplication_targets(
            {"rules": [], "unregistered_references": []},
            {"audit_dimensions": []},
            inventory_fixture(),
            self.root,
        )
        slots = [item for item in targets if item["target_type"] == "classification_class_slot"]
        self.assertEqual(len(slots), 6)
        self.assertTrue(all(item["canonicality"] == "BLOCKED_SOURCE" for item in slots))

    def test_missing_or_incomplete_organ_inventory_fails_closed(self):
        with self.assertRaises(ValueError):
            build_global_reapplication_targets(
                {"rules": [], "unregistered_references": []},
                {"audit_dimensions": []},
                {},
                self.root,
            )
        bad = inventory_fixture()
        bad["organ_inventory"]["organs"] = bad["organ_inventory"]["organs"][:-1]
        with self.assertRaises(ValueError):
            build_global_reapplication_targets(
                {"rules": [], "unregistered_references": []},
                {"audit_dimensions": []},
                bad,
                self.root,
            )

    def test_source_blob_is_verified_when_exact_file_exists(self):
        raw = b"source manifest content"
        source = self.root / "data" / "source.json"
        source.write_bytes(raw)
        audit = audit_organ_inventory(
            inventory_fixture("data/source.json", git_blob_sha1(raw)),
            self.root,
        )
        self.assertEqual(audit["source_provenance_state"], "VERIFIED")

    def test_missing_source_is_preserved_as_blocked_not_reconstructed(self):
        audit = audit_organ_inventory(inventory_fixture(), self.root)
        self.assertEqual(audit["source_provenance_state"], "MISSING")
        self.assertEqual(audit["source_ref"], "data/manifestations.v6.json")
        self.assertEqual(audit["source_sha"], "0675e2190b39096b55ff97fc115ccaaca299bad1")
        self.assertEqual(audit["canonicality"], "BLOCKED_SOURCE")

    def test_source_path_traversal_is_unsafe(self):
        audit = audit_organ_inventory(inventory_fixture("../outside.json", "0" * 40), self.root)
        self.assertEqual(audit["source_provenance_state"], "UNSAFE")


if __name__ == "__main__":
    unittest.main()
