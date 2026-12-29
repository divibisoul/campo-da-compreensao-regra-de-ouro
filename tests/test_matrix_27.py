import json
import unittest
from pathlib import Path

from ccro_cycle.matrix_27 import load_27_position_matrix, validate_27_position_matrix


class Unified27PositionMatrixTests(unittest.TestCase):
    def test_packaged_matrix_has_27_positions_and_three_matrices(self):
        model = load_27_position_matrix()
        result = validate_27_position_matrix(model)
        self.assertTrue(result["valid"], result["findings"])
        self.assertEqual(result["position_count"], 27)
        self.assertEqual(result["matrix_count"], 3)
        self.assertEqual(result["audit_law_count"], 8)

    def test_packaged_matrix_matches_canonical_repository_artifact(self):
        root = Path(__file__).resolve().parents[1]
        canonical = json.loads((root / "data" / "ccro-27-position-matrix.v1.json").read_text(encoding="utf-8"))
        self.assertEqual(load_27_position_matrix(), canonical)

    def test_missing_position_fails_closed(self):
        model = load_27_position_matrix()
        model["positions"].pop()
        result = validate_27_position_matrix(model)
        self.assertFalse(result["valid"])
        self.assertIn("POSITION_COVERAGE_INVALID", {item["code"] for item in result["findings"]})

    def test_duplicate_coordinate_fails_closed(self):
        model = load_27_position_matrix()
        model["positions"][1]["column"] = model["positions"][0]["column"]
        result = validate_27_position_matrix(model)
        self.assertFalse(result["valid"])
        self.assertIn("MATRIX_COORDINATES_INVALID", {item["code"] for item in result["findings"]})

    def test_dual_identity_cannot_be_collapsed(self):
        model = load_27_position_matrix()
        model["dual_nuclei"][0]["members"] = ["BRAHMA"]
        result = validate_27_position_matrix(model)
        self.assertFalse(result["valid"])
        self.assertIn("DUAL_IDENTITY_PAIR_INVALID", {item["code"] for item in result["findings"]})

    def test_missing_return_edge_fails_closed(self):
        model = load_27_position_matrix()
        model["edges"] = [edge for edge in model["edges"] if edge["from"] != 27]
        result = validate_27_position_matrix(model)
        self.assertFalse(result["valid"])
        self.assertIn("CYCLE_REOPENING_EDGE_MISSING", {item["code"] for item in result["findings"]})

    def test_structural_validation_does_not_claim_runtime_execution(self):
        result = validate_27_position_matrix(load_27_position_matrix())
        self.assertIn("NO_RUNTIME_FRUIT", result["execution_claim"])


if __name__ == "__main__":
    unittest.main()
