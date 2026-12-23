import hashlib
import tempfile
import unittest
from pathlib import Path

from ccro_cycle.triadic import validate_triadic_operation, validate_state_framing


def operation():
    return {
        "trimurti_modes": ["Brahma", "Vishnu", "Shiva"],
        "simultaneous": True,
        "temporal_simultaneous": True,
        "spatial_simultaneous": True,
        "temporal_review": {
            "past": {"status": "REVIEWED", "finding": "Proveniência verificada.", "review_kind": "PROVENANCE_REVIEW"},
            "present": {"status": "REVIEWED", "finding": "Estado atual verificado.", "review_kind": "CURRENT_STATE_REVIEW"},
            "future": {"status": "REVIEWED", "finding": "Projeções identificadas.", "review_kind": "PROJECTION_REVIEW"},
        },
        "process_arc_review": {
            "beginning": {"status": "REVIEWED", "finding": "Abertura e escopo examinados."},
            "middle": {"status": "REVIEWED", "finding": "Investigação e digestão examinadas."},
            "end": {"status": "REVIEWED", "finding": "Auditoria, registro e retorno examinados."},
        },
        "spatial_review": {
            "height_and_maturity": {"status": "REVIEWED", "finding": "Maturidade examinada.", "measurement_mode": "QUALITATIVE"},
            "length_and_reach": {"status": "REVIEWED", "finding": "Alcance examinado.", "measurement_mode": "QUALITATIVE"},
            "depth_and_analysis": {"status": "REVIEWED", "finding": "Profundidade examinada.", "measurement_mode": "QUALITATIVE"},
        },
        "state_framing": {
            "claim_id": "CLAIM-1", "selected_state": "PROJETADO",
            "is_framing_choice": True, "reality_is_separate": True,
        },
        "error_transmutation": {
            "error_present": False, "status": "NOT_APPLICABLE",
            "rationale": "Nenhum erro foi encontrado nesta operação.",
        },
    }


class TriadicContractTests(unittest.TestCase):
    def test_full_simultaneous_1_3_3_operation_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = validate_triadic_operation(operation(), Path(tmp))
        self.assertTrue(result["valid"])
        self.assertTrue(result["cycle_executed"])

    def test_t1_rejects_missing_trimurti_mode(self):
        record = operation()
        record["trimurti_modes"] = ["Brahma", "Vishnu"]
        with tempfile.TemporaryDirectory() as tmp:
            result = validate_triadic_operation(record, Path(tmp))
        self.assertFalse(result["valid"])
        self.assertIn("T1_TRIMURTI_MODES_INCOMPLETE", result["findings"])

    def test_future_axis_must_be_explicitly_marked_as_projection(self):
        record = operation()
        record["temporal_review"]["future"]["review_kind"] = "CURRENT_STATE_REVIEW"
        with tempfile.TemporaryDirectory() as tmp:
            result = validate_triadic_operation(record, Path(tmp))
        self.assertFalse(result["valid"])
        self.assertIn("TEMPORAL_REVIEW_KIND_INVALID:future", result["findings"])

    def test_metric_3d_axis_requires_instrument_unit_and_method(self):
        record = operation()
        record["spatial_review"]["height_and_maturity"]["measurement_mode"] = "METRIC"
        with tempfile.TemporaryDirectory() as tmp:
            result = validate_triadic_operation(record, Path(tmp))
        self.assertFalse(result["valid"])
        self.assertIn("SPATIAL_METRIC_METADATA_MISSING:height_and_maturity:instrument", result["findings"])

    def test_t2_requires_blocking_subject_and_keeps_reality_separate(self):
        result = validate_state_framing({
            "claim_id": "CLAIM-BLOCKED", "selected_state": "BLOQUEADO",
            "is_framing_choice": True, "reality_is_separate": True,
        })
        self.assertEqual(result, ["T2_BLOCKING_SUBJECT_MISSING"])

    def test_t3_requires_error_correction_transfiguration_brightness_and_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            evidence = Path(tmp)
            file = evidence / "proof.txt"
            file.write_text("auditable evidence\n", encoding="utf-8")
            digest = hashlib.sha256(file.read_bytes()).hexdigest()
            record = operation()
            record["error_transmutation"] = {
                "error_present": True, "status": "TRANSMUTED_TO_BRIGHTNESS",
                "error_recorded": True, "correction_recorded": True,
                "transfiguration_recorded": True,
                "new_capacity": "Nova validação impede a reincidência do erro.",
                "evidence_refs": [{"path": "proof.txt", "sha256": digest}],
            }
            result = validate_triadic_operation(record, evidence)
        self.assertTrue(result["valid"], result["findings"])

    def test_t3_rejects_error_that_was_only_corrected(self):
        with tempfile.TemporaryDirectory() as tmp:
            record = operation()
            record["error_transmutation"] = {
                "error_present": True, "status": "CORRECTED_ONLY",
                "error_recorded": True, "correction_recorded": True,
                "transfiguration_recorded": False,
                "new_capacity": "",
                "evidence_refs": [],
            }
            result = validate_triadic_operation(record, Path(tmp))
        self.assertFalse(result["valid"])
        self.assertIn("T3_BRIGHTNESS_NOT_RECORDED", result["findings"])
        self.assertTrue(any(x.startswith("T3_STAGE_MISSING") for x in result["findings"]))


if __name__ == "__main__":
    unittest.main()
