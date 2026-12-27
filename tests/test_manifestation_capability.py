import unittest

from ccro_cycle.manifestation import (
    INPUT_CLASSES,
    assess_manifestation,
    create_capability_record,
    append_manifestation_event,
)


class ManifestationCapabilityTests(unittest.TestCase):
    def test_text_alone_remains_formulated_not_owned(self):
        record = create_capability_record(
            rule_id="RG-CANDIDATE-MANIFESTATION-001",
            rule_statement="Uma regra só é nossa quando sua capacidade se manifesta.",
            purpose="Converter formulação em mecanismo observável.",
        )
        result = assess_manifestation(record)
        self.assertEqual(result["state"], "FORMULADA")
        self.assertFalse(result["capability_claim_allowed"])
        self.assertIn("MECHANISM_NOT_SPECIFIED", result["findings"])

    def test_specified_mechanism_is_projected_not_manifested(self):
        record = create_capability_record(
            rule_id="RG-CANDIDATE-MANIFESTATION-001",
            rule_statement="Uma regra só é nossa quando sua capacidade se manifesta.",
            purpose="Converter formulação em mecanismo observável.",
            mechanism={
                "trigger": "Receber qualquer entrada.",
                "operation": "Preservar, classificar, compreender e transformar.",
                "observable_output": "Registro de decisão com proveniência e estado.",
            },
        )
        result = assess_manifestation(record)
        self.assertEqual(result["state"], "PROJETADA")
        self.assertFalse(result["capability_claim_allowed"])

    def test_artifact_and_observation_manifest_but_do_not_verify(self):
        record = create_capability_record(
            rule_id="RG-CANDIDATE-MANIFESTATION-001",
            rule_statement="Uma regra só é nossa quando sua capacidade se manifesta.",
            purpose="Converter formulação em mecanismo observável.",
            mechanism={
                "trigger": "Receber qualquer entrada.",
                "operation": "Preservar, classificar, compreender e transformar.",
                "observable_output": "Registro de decisão com proveniência e estado.",
            },
            artifact_id="src/ccro_cycle/manifestation.py",
            observed_behavior="O avaliador distingue texto, projeto e mecanismo presente.",
            evidence_refs=["test-output:manifestation-unit-tests"],
        )
        result = assess_manifestation(record)
        self.assertEqual(result["state"], "MANIFESTADA")
        self.assertFalse(result["capability_claim_allowed"])

    def test_verified_mechanism_requires_passed_tests_and_evidence(self):
        record = create_capability_record(
            rule_id="RG-CANDIDATE-MANIFESTATION-001",
            rule_statement="Uma regra só é nossa quando sua capacidade se manifesta.",
            purpose="Converter formulação em mecanismo observável.",
            mechanism={
                "trigger": "Receber qualquer entrada.",
                "operation": "Preservar, classificar, compreender e transformar.",
                "observable_output": "Registro de decisão com proveniência e estado.",
            },
            artifact_id="src/ccro_cycle/manifestation.py",
            observed_behavior="O avaliador distingue texto, projeto e mecanismo presente.",
            evidence_refs=["test-output:manifestation-unit-tests"],
            tests={"status": "PASSED", "evidence_ref": "ci-run:pending"},
        )
        result = assess_manifestation(record)
        self.assertEqual(result["state"], "VERIFICADA")
        self.assertTrue(result["capability_claim_allowed"])
        self.assertFalse(result["runtime_operating_claim_allowed"])

    def test_operating_claim_requires_runtime_evidence(self):
        record = create_capability_record(
            rule_id="RG-CANDIDATE-MANIFESTATION-001",
            rule_statement="Uma regra só é nossa quando sua capacidade se manifesta.",
            purpose="Converter formulação em mecanismo observável.",
            mechanism={
                "trigger": "Receber qualquer entrada.",
                "operation": "Preservar, classificar, compreender e transformar.",
                "observable_output": "Registro de decisão com proveniência e estado.",
            },
            artifact_id="src/ccro_cycle/manifestation.py",
            observed_behavior="O avaliador distingue texto, projeto e mecanismo presente.",
            evidence_refs=["test-output:manifestation-unit-tests"],
            tests={"status": "PASSED", "evidence_ref": "ci-run:pending"},
            runtime_observation={"status": "OBSERVED", "evidence_ref": "runtime-log:verified"},
        )
        result = assess_manifestation(record)
        self.assertEqual(result["state"], "OPERANTE")
        self.assertTrue(result["runtime_operating_claim_allowed"])

    def test_all_input_classes_are_accepted_without_equating_acceptance_to_truth(self):
        self.assertIn("success", INPUT_CLASSES)
        self.assertIn("neutral_information", INPUT_CLASSES)
        self.assertIn("error", INPUT_CLASSES)
        self.assertIn("discovery", INPUT_CLASSES)
        record = create_capability_record(
            rule_id="RG-CANDIDATE-MANIFESTATION-001",
            rule_statement="Acolher integralmente toda entrada.",
            purpose="Receber todo o campo sem validar tudo como verdadeiro.",
        )
        self.assertEqual(record["accepted_input_classes"], list(INPUT_CLASSES))
        self.assertTrue(record["acceptance_is_not_truth_or_execution"])

    def test_events_are_append_only_and_preserve_previous_state(self):
        record = create_capability_record(
            rule_id="RG-CANDIDATE-MANIFESTATION-001",
            rule_statement="Uma regra só é nossa quando sua capacidade se manifesta.",
            purpose="Converter formulação em mecanismo observável.",
        )
        updated = append_manifestation_event(
            record,
            event_type="MECHANISM_PROPOSED",
            content="Definir gatilho, operação e saída observável.",
            provenance="USER_INPUT:2026-12-25",
        )
        self.assertEqual(len(record["history"]), 1)
        self.assertEqual(len(updated["history"]), 2)
        self.assertEqual(updated["history"][0], record["history"][0])
        self.assertEqual(assess_manifestation(updated)["state"], "PROJETADA")


    def test_comprehension_is_distinct_from_formulation_and_design(self):
        record = create_capability_record(
            rule_id="RG-CANDIDATE-MANIFESTATION-001",
            rule_statement="Uma regra só é nossa quando sua capacidade se manifesta.",
            purpose="Converter formulação em mecanismo observável.",
            comprehension={
                "meaning": "A regra precisa produzir uma capacidade observável.",
                "boundaries": "Formulação não prova execução nem verdade.",
                "relationships": "A regra deve avaliar também o mecanismo e o validador.",
            },
        )
        self.assertEqual(assess_manifestation(record)["state"], "COMPREENDIDA")


    def test_manifestation_engine_applies_its_own_gate(self):
        engine_record = create_capability_record(
            rule_id="CAP-MANIFESTATION-ENGINE-SELF-AUDIT",
            rule_statement="O avaliador também precisa demonstrar a capacidade que classifica.",
            purpose="Impedir que o mecanismo se declare operante sem evidência.",
            comprehension={
                "meaning": "O classificador deve obedecer ao próprio critério de evidência.",
                "boundaries": "Testes locais não demonstram integração em runtime.",
                "relationships": "Código, testes, evidências e runtime são camadas distintas.",
            },
            mechanism={
                "trigger": "Receber um registro de capacidade.",
                "operation": "Classificar o estado mais forte sustentado pelas evidências.",
                "observable_output": "Estado, achados e permissões explícitas de alegação.",
            },
            artifact_id="src/ccro_cycle/manifestation.py",
            observed_behavior="A função assess_manifestation retorna VERIFICADA sem alegar operação em runtime.",
            evidence_refs=["test-fixture:self-audit"],
            tests={"status": "PASSED", "evidence_ref": "test-fixture:self-audit-passed"},
        )
        assessment = assess_manifestation(engine_record)
        self.assertEqual(assessment["state"], "VERIFICADA")
        self.assertTrue(assessment["capability_claim_allowed"])
        self.assertFalse(assessment["runtime_operating_claim_allowed"])


if __name__ == "__main__":
    unittest.main()
