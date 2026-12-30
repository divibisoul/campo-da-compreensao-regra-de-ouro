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

    def test_wrong_matrix_assignment_fails_closed(self):
        model = load_27_position_matrix()
        model["positions"][0]["matrix_id"] = "MATRIX_II"
        result = validate_27_position_matrix(model)
        self.assertIn("POSITION_MATRIX_ASSIGNMENT_INVALID", {item["code"] for item in result["findings"]})

    def test_duplicate_coordinate_fails_closed(self):
        model = load_27_position_matrix()
        model["positions"][1]["column"] = model["positions"][0]["column"]
        result = validate_27_position_matrix(model)
        self.assertIn("POSITION_COORDINATE_INVALID", {item["code"] for item in result["findings"]})

    def test_dual_identity_cannot_be_collapsed(self):
        model = load_27_position_matrix()
        model["dual_nuclei"][0]["members"] = ["BRAHMA"]
        result = validate_27_position_matrix(model)
        self.assertIn("DUAL_IDENTITY_PAIR_INVALID", {item["code"] for item in result["findings"]})

    def test_duplicate_dual_nucleus_is_rejected(self):
        model = load_27_position_matrix()
        model["dual_nuclei"][1]["id"] = model["dual_nuclei"][0]["id"]
        result = validate_27_position_matrix(model)
        self.assertIn("DUAL_NUCLEUS_ID_DUPLICATE", {item["code"] for item in result["findings"]})

    def test_cross_fruit_cannot_change_its_cyclic_pair(self):
        model = load_27_position_matrix()
        model["cross_fruits"][0]["pair"] = ["SHIVA_SHAKTI", "BRAHMA_SARASWATI"]
        result = validate_27_position_matrix(model)
        self.assertIn("CROSS_FRUIT_PAIR_INVALID", {item["code"] for item in result["findings"]})

    def test_missing_audit_law_fails_closed(self):
        model = load_27_position_matrix()
        model["audit_laws"].pop()
        result = validate_27_position_matrix(model)
        self.assertIn("AUDIT_LAW_COVERAGE_INVALID", {item["code"] for item in result["findings"]})

    def test_missing_return_edge_fails_closed(self):
        model = load_27_position_matrix()
        model["edges"] = [edge for edge in model["edges"] if edge["from"] != 27]
        result = validate_27_position_matrix(model)
        self.assertIn("MATRIX_EDGE_COVERAGE_INVALID", {item["code"] for item in result["findings"]})

    def test_malformed_edges_return_findings_instead_of_raising(self):
        model = load_27_position_matrix()
        model["edges"] = None
        result = validate_27_position_matrix(model)
        self.assertFalse(result["valid"])
        self.assertIn("MATRIX_EDGES_INVALID", {item["code"] for item in result["findings"]})

    def test_runtime_observation_requires_evidence(self):
        model = load_27_position_matrix()
        model["positions"][0]["status"] = "RUNTIME_OBSERVED"
        result = validate_27_position_matrix(model)
        self.assertIn("POSITION_RUNTIME_EVIDENCE_REQUIRED", {item["code"] for item in result["findings"]})

    def test_unhashable_malformed_values_return_findings(self):
        model = load_27_position_matrix()
        model["positions"][0]["position"] = {"bad": "id"}
        model["dual_nuclei"][0]["members"] = [{"bad": "pole"}]
        model["cross_fruits"][0]["pair"] = None
        model["governance"]["recursive_relations"] = [{"bad": "relation"}]
        model["edges"][0]["from"] = {"bad": "endpoint"}
        result = validate_27_position_matrix(model)
        self.assertFalse(result["valid"])
        codes = {item["code"] for item in result["findings"]}
        self.assertIn("POSITION_COVERAGE_INVALID", codes)
        self.assertIn("DUAL_IDENTITY_PAIR_INVALID", codes)
        self.assertIn("CROSS_FRUIT_PAIR_INVALID", codes)
        self.assertIn("MATRIX_RECURSIVE_RELATIONS_INCOMPLETE", codes)
        self.assertIn("MATRIX_EDGE_ENDPOINT_INVALID", codes)

    def test_structural_validation_does_not_claim_runtime_execution(self):
        result = validate_27_position_matrix(load_27_position_matrix())
        self.assertIn("NO_RUNTIME_FRUIT", result["execution_claim"])


    def test_repeated_dual_poles_are_rejected(self):
        for collection, field, code in (
            ("positions", None, "POSITION_DUAL_POLES_INVALID"),
            ("dual_nuclei", "fruit", "DUAL_NUCLEUS_FRUIT_POLES_INVALID"),
            ("cross_fruits", None, "CROSS_FRUIT_POLES_INVALID"),
        ):
            with self.subTest(collection=collection):
                model = load_27_position_matrix()
                record = model[collection][0]
                if field:
                    record = record[field]
                record["poles"] = ["Same", " same "]
                result = validate_27_position_matrix(model)
                self.assertIn(code, {item["code"] for item in result["findings"]})

    def test_repeated_member_cannot_hide_behind_set_equality(self):
        model = load_27_position_matrix()
        model["dual_nuclei"][0]["members"].append("BRAHMA")
        result = validate_27_position_matrix(model)
        self.assertIn("DUAL_IDENTITY_PAIR_INVALID", {item["code"] for item in result["findings"]})

    def test_repeated_recursive_relation_is_rejected(self):
        model = load_27_position_matrix()
        model["governance"]["recursive_relations"].append("CCxCC")
        result = validate_27_position_matrix(model)
        self.assertIn("MATRIX_RECURSIVE_RELATIONS_INCOMPLETE", {item["code"] for item in result["findings"]})


    def test_runtime_evidence_rejects_malformed_or_duplicate_refs(self):
        for refs in ("not-a-list", [""], [True], [{"fake": "ref"}], ["ref", "ref"]):
            with self.subTest(refs=refs):
                model = load_27_position_matrix()
                model["positions"][0]["status"] = "RUNTIME_OBSERVED"
                model["positions"][0]["evidence_refs"] = refs
                result = validate_27_position_matrix(model)
                self.assertIn("POSITION_RUNTIME_EVIDENCE_REQUIRED",
                              {item["code"] for item in result["findings"]})

    def test_position_connections_fail_closed(self):
        for links in (None, [], [2, 2], [1], [28], [True], [{"bad": 2}]):
            with self.subTest(links=links):
                model = load_27_position_matrix()
                model["positions"][0]["connections"] = links
                result = validate_27_position_matrix(model)
                self.assertIn("POSITION_CONNECTIONS_INVALID",
                              {item["code"] for item in result["findings"]})

    def test_cycle_mode_must_match_column(self):
        model = load_27_position_matrix()
        model["positions"][0]["cycle_mode"] = "Manifestar"
        result = validate_27_position_matrix(model)
        self.assertIn("POSITION_CYCLE_MODE_INVALID",
                      {item["code"] for item in result["findings"]})

    def test_primary_fruit_identity_cannot_be_reassigned(self):
        model = load_27_position_matrix()
        model["dual_nuclei"][0]["fruit"]["id"] = model["dual_nuclei"][1]["fruit"]["id"]
        result = validate_27_position_matrix(model)
        self.assertIn("DUAL_NUCLEUS_FRUIT_ID_INVALID",
                      {item["code"] for item in result["findings"]})

    def test_cross_fruit_provenance_must_match_its_ordered_pair(self):
        for refs in (None, [], ["FRUIT-PRIMARY-VL", "FRUIT-PRIMARY-BS"],
                     ["FRUIT-PRIMARY-BS", "FRUIT-PRIMARY-BS"], [{"bad": "ref"}]):
            with self.subTest(refs=refs):
                model = load_27_position_matrix()
                model["cross_fruits"][0]["source_fruits"] = refs
                result = validate_27_position_matrix(model)
                self.assertIn("CROSS_FRUIT_PROVENANCE_INVALID",
                              {item["code"] for item in result["findings"]})


if __name__ == "__main__":
    unittest.main()
