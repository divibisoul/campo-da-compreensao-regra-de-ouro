import json
import unittest
from pathlib import Path
from importlib.resources import files

from ccro_cycle import load_relational_core_model
from ccro_cycle.relational_core import validate_core_model


ROOT = Path(__file__).resolve().parents[1]


class PackagedRelationalModelTests(unittest.TestCase):
    def test_packaged_model_is_byte_identical_to_canonical_source(self):
        source = (ROOT / "data" / "relational-core.v1.json").read_bytes()
        packaged = files("ccro_cycle.data").joinpath("relational-core.v1.json").read_bytes()
        self.assertEqual(packaged, source)

    def test_public_loader_returns_a_structurally_valid_model(self):
        model = load_relational_core_model()
        result = validate_core_model(model)
        self.assertTrue(result["valid"], result["findings"])

    def test_packaged_foundation_genealogy_preserves_explicit_root_blockers(self):
        model = load_relational_core_model()
        genealogy = model["domain_registry"]["recursive_foundation_registry"]
        self.assertEqual(genealogy["coverage_state"], "PARTIAL_WITH_EXPLICIT_BLOCKERS")
        self.assertEqual(genealogy["unresolved_root_slots"], [f"CORE-{index:02d}" for index in range(1, 14)])
        self.assertEqual(len(genealogy["records"]), len(model["domain_registry"]["foundations"]))


if __name__ == "__main__":
    unittest.main()
