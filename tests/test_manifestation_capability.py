import hashlib
import tempfile
import unittest
from pathlib import Path

from ccro_cycle.manifestation import (
    ELEMENT_KINDS,
    INPUT_CLASSES,
    assess_manifestation,
    create_capability_record,
    append_manifestation_event,
)


def comprehension():
    return {
        "meaning": "A capacidade deve manifestar a função do elemento governante.",
        "boundaries": "Formulação, projeto, manifestação, verificação e operação são estados distintos.",
        "relationships": "A capacidade preserva relações tipadas com fundamento, princípio, lei, regra e demais elementos.",
    }


def mechanism():
    return {
        "trigger": "Receber um elemento governante tipado e uma solicitação autorizada.",
        "preconditions": ["Identidade resolvida", "Escopo autorizado", "Contrato válido"],
        "inputs": {"element_refs": "list[TypedElementRef]", "context": "ObjectProfile"},
        "operation": "Validar o contrato e encaminhar a operação ao módulo proprietário autorizado.",
        "outputs": {"decision": "typed", "evidence_refs": "verified"},
        "observable_output": "Registro de decisão, resultado, finding e proveniência.",
        "owner_module": "M03",
        "authorization": "REQUIRED_AND_SCOPE_BOUND",
        "failure_modes": ["INVALID_CONTRACT", "MISSING_EVIDENCE", "OWNER_UNAVAILABLE"],
        "timeout_policy": "BLOCK_WITH_EXPLICIT_FINDING",
        "rollback_policy": "OWNER_DEFINED_COMPENSATION_OR_NO_SIDE_EFFECT",
    }


class ManifestationCapabilityTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.evidence_dir = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def evidence(self, name, content):
        path = self.evidence_dir / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content.encode("utf-8"))
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        return [{"path": name, "sha256": digest}]

    def base_record(self, **kwargs):
        args = {
            "rule_id": "RG-CANDIDATE-MANIFESTATION-001",
            "rule_statement": "Uma regra só é capacidade quando sua função se manifesta.",
            "purpose": "Converter elemento governante em capacidade observável.",
        }
        args.update(kwargs)
        return create_capability_record(**args)

    def manifested_record(self, **kwargs):
        refs = self.evidence("manifestation/observed.json", "observed manifestation")
        args = {
            "comprehension": comprehension(),
            "mechanism": mechanism(),
            "artifact_id": "src/ccro_cycle/manifestation.py@967bce6",
            "observed_behavior": "O avaliador só promove a manifestação com artefato, comportamento e evidência verificável.",
            "evidence_refs": refs,
        }
        args.update(kwargs)
        return self.base_record(**args)

    def test_text_alone_remains_formulated_not_owned(self):
        result = assess_manifestation(self.base_record(), self.evidence_dir)
        self.assertEqual(result["state"], "FORMULADA")
        self.assertFalse(result["capability_claim_allowed"])
        self.assertIn("COMPREHENSION_INCOMPLETE", result["findings"])
        self.assertIn("MECHANISM_NOT_SPECIFIED", result["findings"])

    def test_comprehension_is_distinct_from_formulation_and_design(self):
        result = assess_manifestation(
            self.base_record(comprehension=comprehension()), self.evidence_dir
        )
        self.assertEqual(result["state"], "COMPREENDIDA")
        self.assertFalse(result["capability_claim_allowed"])

    def test_event_without_structured_mechanism_does_not_promote(self):
        record = append_manifestation_event(
            self.base_record(),
            event_type="MECHANISM_PROPOSED",
            content="Foi sugerido um mecanismo em linguagem natural.",
            provenance="USER_INPUT",
        )
        result = assess_manifestation(record, self.evidence_dir)
        self.assertEqual(result["state"], "FORMULADA")
        self.assertIn("MECHANISM_SPECIFICATION_INCOMPLETE", result["findings"])

    def test_complete_mechanism_requires_comprehension(self):
        result = assess_manifestation(
            self.base_record(mechanism=mechanism()), self.evidence_dir
        )
        self.assertEqual(result["state"], "FORMULADA")
        self.assertIn("COMPREHENSION_REQUIRED_BEFORE_PROJECTION", result["findings"])

    def test_specified_mechanism_is_projected_not_manifested(self):
        result = assess_manifestation(
            self.base_record(comprehension=comprehension(), mechanism=mechanism()),
            self.evidence_dir,
        )
        self.assertEqual(result["state"], "PROJETADA")
        self.assertFalse(result["capability_claim_allowed"])

    def test_artifact_and_observation_manifest_only_with_verified_evidence(self):
        record = self.manifested_record()
        result = assess_manifestation(record, self.evidence_dir)
        self.assertEqual(result["state"], "MANIFESTADA")
        self.assertFalse(result["capability_claim_allowed"])

    def test_label_only_reference_is_not_evidence(self):
        record = self.manifested_record(
            evidence_refs=["test-output:manifestation-unit-tests"]
        )
        result = assess_manifestation(record, self.evidence_dir)
        self.assertEqual(result["state"], "PROJETADA")
        self.assertIn("MANIFESTATION_EVIDENCE_UNVERIFIED", result["findings"])

    def test_bad_hash_and_unsafe_path_are_rejected(self):
        bad_hash = self.manifested_record(
            evidence_refs=[{"path": "manifestation/observed.json", "sha256": "0" * 64}]
        )
        bad_hash_result = assess_manifestation(bad_hash, self.evidence_dir)
        self.assertEqual(bad_hash_result["state"], "PROJETADA")
        self.assertIn("MANIFESTATION_EVIDENCE_UNVERIFIED", bad_hash_result["findings"])

        unsafe = self.manifested_record(
            evidence_refs=[{"path": "../outside.json", "sha256": "0" * 64}]
        )
        unsafe_result = assess_manifestation(unsafe, self.evidence_dir)
        self.assertEqual(unsafe_result["state"], "PROJETADA")
        self.assertIn("MANIFESTATION_EVIDENCE_UNVERIFIED", unsafe_result["findings"])

    def test_verified_mechanism_requires_passed_tests_and_verified_test_evidence(self):
        record = self.manifested_record(
            tests={
                "status": "PASSED",
                "evidence_refs": self.evidence("tests/passed.txt", "117 tests passed"),
            }
        )
        result = assess_manifestation(record, self.evidence_dir)
        self.assertEqual(result["state"], "VERIFICADA")
        self.assertTrue(result["capability_claim_allowed"])
        self.assertFalse(result["runtime_operating_claim_allowed"])

    def test_test_label_without_file_does_not_verify(self):
        record = self.manifested_record(
            tests={"status": "PASSED", "evidence_refs": ["ci-run:pending"]}
        )
        result = assess_manifestation(record, self.evidence_dir)
        self.assertEqual(result["state"], "MANIFESTADA")
        self.assertIn("TEST_EVIDENCE_UNVERIFIED", result["findings"])

    def test_operating_claim_requires_runtime_evidence(self):
        record = self.manifested_record(
            tests={
                "status": "PASSED",
                "evidence_refs": self.evidence("tests/passed.txt", "tests passed"),
            },
            runtime_observation={
                "status": "OBSERVED",
                "evidence_refs": self.evidence("runtime/observed.json", "runtime behavior observed"),
            },
        )
        result = assess_manifestation(record, self.evidence_dir)
        self.assertEqual(result["state"], "OPERANTE")
        self.assertTrue(result["runtime_operating_claim_allowed"])

    def test_runtime_label_without_file_does_not_promote_to_operating(self):
        record = self.manifested_record(
            tests={
                "status": "PASSED",
                "evidence_refs": self.evidence("tests/passed.txt", "tests passed"),
            },
            runtime_observation={
                "status": "OBSERVED",
                "evidence_refs": ["runtime-log:verified"],
            },
        )
        result = assess_manifestation(record, self.evidence_dir)
        self.assertEqual(result["state"], "VERIFICADA")
        self.assertIn("RUNTIME_EVIDENCE_UNVERIFIED", result["findings"])

    def test_all_input_classes_are_accepted_without_equating_acceptance_to_truth(self):
        self.assertEqual(len(INPUT_CLASSES), 11)
        self.assertIn("success", INPUT_CLASSES)
        self.assertIn("neutral_information", INPUT_CLASSES)
        self.assertIn("error", INPUT_CLASSES)
        self.assertIn("discovery", INPUT_CLASSES)
        record = self.base_record()
        self.assertEqual(record["accepted_input_classes"], list(INPUT_CLASSES))
        self.assertTrue(record["acceptance_is_not_truth_or_execution"])

    def test_typed_element_refs_cover_all_governed_element_kinds(self):
        refs = [
            {"kind": kind, "id": f"{kind}-001", "source_ref": f"source:{kind}"}
            for kind in sorted(ELEMENT_KINDS)
        ]
        record = create_capability_record(
            capability_id="CAP-UNIVERSAL-001",
            element_refs=refs,
            purpose="Manifestar conjuntamente elementos governantes tipados.",
            comprehension=comprehension(),
            mechanism=mechanism(),
        )
        result = assess_manifestation(record, self.evidence_dir)
        self.assertEqual(result["state"], "PROJETADA")
        self.assertEqual(
            {item["kind"] for item in result["governed_elements"]},
            set(ELEMENT_KINDS),
        )

    def test_same_rule_can_govern_multiple_distinct_capabilities(self):
        first = self.base_record(capability_id="CAP-RG-001-A")
        second = self.base_record(capability_id="CAP-RG-001-B")
        self.assertNotEqual(first["capability_id"], second["capability_id"])
        self.assertEqual(first["rule_id"], second["rule_id"])

    def test_typed_element_capability_requires_explicit_identity(self):
        with self.assertRaises(ValueError):
            create_capability_record(
                element_refs=[{"kind": "FOUNDATION", "id": "F-001"}],
                purpose="Single typed element still needs a stable capability ID.",
            )

    def test_multi_element_capability_requires_explicit_identity(self):
        with self.assertRaises(ValueError):
            create_capability_record(
                element_refs=[
                    {"kind": "FOUNDATION", "id": "F-001"},
                    {"kind": "PRINCIPLE", "id": "P-001"},
                ],
                purpose="Capability spanning multiple elements.",
            )

    def test_events_are_append_only_and_preserve_previous_state(self):
        record = self.base_record()
        updated = append_manifestation_event(
            record,
            event_type="MECHANISM_PROPOSED",
            content="Definir gatilho, operação e saída observável.",
            provenance="USER_INPUT:2026-12-25",
        )
        self.assertEqual(len(record["history"]), 1)
        self.assertEqual(len(updated["history"]), 2)
        self.assertEqual(updated["history"][0], record["history"][0])
        self.assertEqual(
            assess_manifestation(updated, self.evidence_dir)["state"],
            "FORMULADA",
        )

    def test_manifestation_engine_applies_its_own_evidence_gate(self):
        record = self.manifested_record(
            capability_id="CAP-MANIFESTATION-ENGINE-SELF-AUDIT",
        )
        assessment = assess_manifestation(record, self.evidence_dir)
        self.assertEqual(assessment["state"], "MANIFESTADA")
        self.assertFalse(assessment["capability_claim_allowed"])
        self.assertFalse(assessment["runtime_operating_claim_allowed"])


if __name__ == "__main__":
    unittest.main()
