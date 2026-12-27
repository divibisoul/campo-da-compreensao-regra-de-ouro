import unittest

from ccro_cycle.manifestation import (
    INPUT_CLASSES,
    assess_manifestation,
    create_capability_record,
    append_manifestation_event,
    history_head_hash,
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
        self.assertEqual(result["state"], "FORMULADA")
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
        self.assertEqual(result["state"], "FORMULADA")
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
        self.assertEqual(result["state"], "FORMULADA")
        self.assertFalse(result["capability_claim_allowed"])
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
        self.assertEqual(result["state"], "FORMULADA")
        self.assertFalse(result["runtime_operating_claim_allowed"])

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
            expected_previous_hash=history_head_hash(record),
        )
        self.assertEqual(len(record["history"]), 1)
        self.assertEqual(len(updated["history"]), 2)
        self.assertEqual(updated["history"][0], record["history"][0])
        self.assertEqual(assess_manifestation(updated)["state"], "FORMULADA")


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
        self.assertEqual(assessment["state"], "COMPREENDIDA")
        self.assertFalse(assessment["capability_claim_allowed"])
        self.assertFalse(assessment["runtime_operating_claim_allowed"])



import hashlib
import json
import tempfile
from pathlib import Path

from ccro_cycle.manifestation import SCHEMA_VERSION


SOURCE_COMMIT = "a" * 40
CAPABILITY_ID = "CAP-CCRO-RELATION-001"
ARTIFACT_ID = "ARTIFACT-CCRO-RELATION-001"
CAPTURED_AT = "2026-12-27T12:00:00+00:00"


def _test_sha256(value):
    return hashlib.sha256(value).hexdigest()


class ManifestationEvidenceBindingTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def write_bytes(self, relative_path, content):
        path = self.root / relative_path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
        return relative_path, _test_sha256(content)

    def write_json(self, relative_path, payload):
        raw = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
        return self.write_bytes(relative_path, raw)

    def make_evidence_ref(self, relative_path, payload):
        path, digest = self.write_json(relative_path, payload)
        return {
            "path": path,
            "sha256": digest,
            "evidence_kind": payload["evidence_kind"],
            "artifact_id": payload["artifact_id"],
            "capability_id": payload["capability_id"],
            "repository": payload["repository"],
            "source_commit": payload["source_commit"],
            "captured_at": payload["captured_at"],
        }

    def base_record(self, **overrides):
        values = {
            "purpose": "Evaluate and preserve a relational capacity without equating formulation with execution.",
            "capability_id": CAPABILITY_ID,
            "element_refs": [
                {"kind": "FOUNDATION", "id": "F-RELATION-001"},
                {"kind": "PRINCIPLE", "id": "P-COHERENCE-001"},
                {"kind": "LAW", "id": "L-REGULARITY-001"},
                {"kind": "RULE", "id": "RG-SITUATED-001"},
            ],
            "comprehension": {
                "meaning": "A relation preserves distinct identities and produces a fruit.",
                "boundaries": "Fruit is not the rule and evidence does not prove metaphysical claims.",
                "relationships": "The relation links foundation, principle, law and situated rule.",
            },
            "mechanism": {
                "trigger": "A governed relational cycle is requested.",
                "preconditions": ["The relational model has passed preflight."],
                "inputs": ["A typed relation contract and evidence references."],
                "operation": "Validate the relation and record a bounded result.",
                "outputs": ["A typed result with findings and provenance."],
                "observable_output": "A machine-readable assessment record.",
                "owner_module": "CCRO.RELATIONAL_CORE",
                "authorization": "No external side effect without the owning capability gate.",
                "failure_modes": ["Malformed input", "Missing evidence", "Timeout"],
                "timeout_policy": "Fail closed and preserve the block reason.",
                "rollback_policy": "No side effect before authorization; compensate only reversible actions.",
            },
        }
        values.update(overrides)
        return create_capability_record(**values)

    def artifact_ref(self):
        artifact_bytes = b"artifact-source-snapshot-v1"
        path, digest = self.write_bytes("artifacts/ccro-relation.py", artifact_bytes)
        git_blob_payload = f"blob {len(artifact_bytes)}\0".encode("ascii") + artifact_bytes
        return {
            "artifact_id": ARTIFACT_ID,
            "path": path,
            "sha256": digest,
            "git_blob_sha1": hashlib.sha1(git_blob_payload).hexdigest(),
            "source_commit": SOURCE_COMMIT,
            "repository": "divibisoul/campo-da-compreensao-regra-de-ouro",
            "kind": "PYTHON_SOURCE",
            "version": "1.2.0",
        }

    def manifestation_evidence(self, artifact, observed_behavior, overrides=None):
        payload = {
            "evidence_id": "E-MANIFESTATION-001",
            "evidence_kind": "MANIFESTATION",
            "artifact_id": ARTIFACT_ID,
            "capability_id": CAPABILITY_ID,
            "repository": "divibisoul/campo-da-compreensao-regra-de-ouro",
            "source_commit": SOURCE_COMMIT,
            "captured_at": CAPTURED_AT,
            "artifact_path": artifact["path"],
            "artifact_sha256": artifact["sha256"],
            "artifact_git_blob_sha1": artifact["git_blob_sha1"],
            "observed_behavior_sha256": _test_sha256(observed_behavior.encode("utf-8")),
        }
        payload.update(overrides or {})
        return self.make_evidence_ref("evidence/manifestation.json", payload)

    def manifested_record(self, **overrides):
        artifact = self.artifact_ref()
        observed = "The validator returns a typed result and preserves provenance."
        evidence = self.manifestation_evidence(artifact, observed)
        values = {
            "artifact_id": ARTIFACT_ID,
            "artifact_ref": artifact,
            "observed_behavior": observed,
            "evidence_refs": [evidence],
        }
        values.update(overrides)
        return self.base_record(**values)

    def add_valid_test_bundle(self, record):
        artifact = record["artifact_ref"]
        log_ref, log_hash = self.write_bytes("logs/tests.log", b"150 tests passed; 0 failed")
        captured = CAPTURED_AT
        payload = {
            "evidence_id": "E-TEST-VALID",
            "evidence_kind": "TEST_RESULT",
            "artifact_id": ARTIFACT_ID,
            "capability_id": CAPABILITY_ID,
            "repository": artifact["repository"],
            "source_commit": artifact["source_commit"],
            "captured_at": captured,
            "test_run_id": "run-150",
            "commit_sha": artifact["source_commit"],
            "suite": "ccro-complete-suite",
            "status": "PASSED",
            "passed_count": 150,
            "failed_count": 0,
            "runner": "GitHub Actions",
            "log_ref": log_ref,
            "log_sha256": log_hash,
        }
        ref = self.make_evidence_ref("evidence/test-valid.json", payload)
        record["tests"] = {
            "status": "PASSED",
            "test_run_id": "run-150",
            "commit_sha": artifact["source_commit"],
            "suite": "ccro-complete-suite",
            "passed_count": 150,
            "failed_count": 0,
            "runner": "GitHub Actions",
            "log_ref": log_ref,
            "log_sha256": log_hash,
            "captured_at": captured,
            "evidence_refs": [ref],
        }

    def runtime_bundle(self, record, scope):
        artifact = record["artifact_ref"]
        result_ref, result_hash = self.write_bytes("runtime/result.json", b'{"status":"ok"}')
        observed = CAPTURED_AT
        payload = {
            "evidence_id": "E-RUNTIME-" + scope,
            "evidence_kind": "RUNTIME_OBSERVATION",
            "artifact_id": ARTIFACT_ID,
            "capability_id": CAPABILITY_ID,
            "repository": artifact["repository"],
            "source_commit": artifact["source_commit"],
            "captured_at": observed,
            "process_id": "process-001",
            "environment": "isolated-test",
            "trace_id": "trace-001",
            "peer_ref": "N07",
            "result_ref": result_ref,
            "result_sha256": result_hash,
            "scope": scope,
            "observed_at": observed,
            "status": "OBSERVED",
        }
        ref = self.make_evidence_ref("evidence/runtime-" + scope.lower() + ".json", payload)
        record["runtime_observation"] = {
            "status": "OBSERVED",
            "process_id": "process-001",
            "environment": "isolated-test",
            "trace_id": "trace-001",
            "peer_ref": "N07",
            "result_ref": result_ref,
            "result_sha256": result_hash,
            "scope": scope,
            "observed_at": observed,
            "source_commit": artifact["source_commit"],
            "evidence_refs": [ref],
        }

    def test_schema_version_and_sara_persistence_boundary_are_explicit(self):
        result = assess_manifestation(self.base_record(), self.root)
        self.assertEqual(SCHEMA_VERSION, "1.2.0")
        self.assertEqual(result["persistence_owner"], "SARA")
        self.assertEqual(result["durability_state"], "NOT_INTEGRATED")

    def test_complete_comprehension_and_mechanism_produce_projection_only(self):
        result = assess_manifestation(self.base_record(), self.root)
        self.assertEqual(result["state"], "PROJETADA")
        self.assertEqual(result["epistemic_state"], "PROJETADO")
        self.assertEqual(result["engineering_state"], "NOT_RUN")

    def test_artifact_and_observation_require_bound_artifact_and_evidence(self):
        record = self.manifested_record()
        result = assess_manifestation(record, self.root)
        self.assertEqual(result["state"], "MANIFESTADA")
        self.assertFalse(result["capability_claim_allowed"])

    def test_artifact_identity_must_match_capability_record(self):
        artifact = self.artifact_ref()
        artifact["artifact_id"] = "ARTIFACT-OTHER"
        record = self.manifested_record(artifact_ref=artifact)
        result = assess_manifestation(record, self.root)
        self.assertEqual(result["state"], "PROJETADA")
        self.assertIn("ARTIFACT_IDENTITY_MISMATCH", result["findings"])

    def test_artifact_hash_mismatch_prevents_manifestation(self):
        record = self.manifested_record()
        record["artifact_ref"]["sha256"] = "0" * 64
        result = assess_manifestation(record, self.root)
        self.assertEqual(result["state"], "PROJETADA")
        self.assertIn("MANIFESTATION_ARTIFACT_UNVERIFIED", result["findings"])

    def test_missing_artifact_reference_prevents_manifestation(self):
        record = self.manifested_record(artifact_ref=None)
        result = assess_manifestation(record, self.root)
        self.assertEqual(result["state"], "PROJETADA")
        self.assertIn("ARTIFACT_REF_REQUIRED", result["findings"])

    def test_label_only_manifestation_reference_is_not_evidence(self):
        record = self.manifested_record(evidence_refs=["manifested"])
        result = assess_manifestation(record, self.root)
        self.assertEqual(result["state"], "PROJETADA")
        self.assertIn("MANIFESTATION_EVIDENCE_UNVERIFIED", result["findings"])

    def test_wrong_artifact_identity_in_evidence_is_rejected(self):
        record = self.manifested_record()
        record["evidence_refs"][0]["artifact_id"] = "ARTIFACT-OTHER"
        result = assess_manifestation(record, self.root)
        self.assertEqual(result["state"], "PROJETADA")

    def test_wrong_capability_identity_in_evidence_is_rejected(self):
        record = self.manifested_record()
        record["evidence_refs"][0]["capability_id"] = "CAP-OTHER"
        result = assess_manifestation(record, self.root)
        self.assertEqual(result["state"], "PROJETADA")

    def test_wrong_source_commit_in_evidence_is_rejected(self):
        record = self.manifested_record()
        record["evidence_refs"][0]["source_commit"] = "b" * 40
        result = assess_manifestation(record, self.root)
        self.assertEqual(result["state"], "PROJETADA")

    def test_evidence_payload_must_match_reference_metadata(self):
        artifact = self.artifact_ref()
        observed = "A validated observation."
        payload = {
            "evidence_id": "E-MANIFESTATION-002",
            "evidence_kind": "MANIFESTATION",
            "artifact_id": "ARTIFACT-OTHER",
            "capability_id": CAPABILITY_ID,
            "repository": artifact["repository"],
            "source_commit": SOURCE_COMMIT,
            "captured_at": CAPTURED_AT,
            "artifact_path": artifact["path"],
            "artifact_sha256": artifact["sha256"],
            "observed_behavior_sha256": _test_sha256(observed.encode("utf-8")),
        }
        ref = self.make_evidence_ref("evidence/mismatch.json", payload)
        ref["artifact_id"] = ARTIFACT_ID
        record = self.base_record(
            artifact_id=ARTIFACT_ID,
            artifact_ref=artifact,
            observed_behavior=observed,
            evidence_refs=[ref],
        )
        result = assess_manifestation(record, self.root)
        self.assertEqual(result["state"], "PROJETADA")
        self.assertIn("EVIDENCE_PAYLOAD_MISMATCH", " ".join(result["findings"]))

    def test_test_label_without_bound_test_log_does_not_verify(self):
        record = self.manifested_record(tests={"status": "PASSED"})
        result = assess_manifestation(record, self.root)
        self.assertEqual(result["state"], "MANIFESTADA")
        self.assertEqual(result["engineering_state"], "INDETERMINATE")

    def test_test_evidence_must_match_artifact_commit(self):
        record = self.manifested_record()
        artifact = record["artifact_ref"]
        log_ref, log_hash = self.write_bytes("logs/tests.log", b"150 tests passed")
        payload = {
            "evidence_id": "E-TEST-001",
            "evidence_kind": "TEST_RESULT",
            "artifact_id": ARTIFACT_ID,
            "capability_id": CAPABILITY_ID,
            "repository": artifact["repository"],
            "source_commit": SOURCE_COMMIT,
            "captured_at": CAPTURED_AT,
            "test_run_id": "run-001",
            "commit_sha": "b" * 40,
            "suite": "ccro-suite",
            "status": "PASSED",
            "passed_count": 150,
            "failed_count": 0,
            "runner": "CI",
            "log_ref": log_ref,
            "log_sha256": log_hash,
        }
        ref = self.make_evidence_ref("evidence/test.json", payload)
        record["tests"] = {
            "status": "PASSED",
            "test_run_id": "run-001",
            "commit_sha": "b" * 40,
            "suite": "ccro-suite",
            "passed_count": 150,
            "failed_count": 0,
            "runner": "CI",
            "log_ref": log_ref,
            "log_sha256": log_hash,
            "captured_at": CAPTURED_AT,
            "evidence_refs": [ref],
        }
        result = assess_manifestation(record, self.root)
        self.assertEqual(result["state"], "MANIFESTADA")
        self.assertEqual(result["engineering_state"], "INDETERMINATE")
        self.assertIn("TEST_COMMIT_DOES_NOT_MATCH_ARTIFACT", result["findings"])

    def test_failed_test_count_blocks_verification(self):
        record = self.manifested_record()
        record["tests"] = {"status": "FAILED", "passed_count": 10, "failed_count": 1}
        result = assess_manifestation(record, self.root)
        self.assertEqual(result["state"], "MANIFESTADA")
        self.assertEqual(result["engineering_state"], "FAIL")
        self.assertIn("TESTS_FAILED", result["findings"])

    def test_valid_test_bundle_verifies_capability(self):
        record = self.manifested_record()
        self.add_valid_test_bundle(record)
        result = assess_manifestation(record, self.root)
        self.assertEqual(result["state"], "VERIFICADA")
        self.assertEqual(result["engineering_state"], "PASS")
        self.assertTrue(result["capability_claim_allowed"])
        self.assertFalse(result["runtime_operating_claim_allowed"])

    def test_test_environment_runtime_is_not_production_operation(self):
        record = self.manifested_record()
        self.add_valid_test_bundle(record)
        self.runtime_bundle(record, "TEST")
        result = assess_manifestation(record, self.root)
        self.assertEqual(result["state"], "OPERANTE_EM_TESTE")
        self.assertFalse(result["runtime_operating_claim_allowed"])

    def test_production_operating_claim_requires_bound_production_evidence(self):
        record = self.manifested_record()
        self.add_valid_test_bundle(record)
        self.runtime_bundle(record, "PRODUCTION")
        result = assess_manifestation(record, self.root)
        self.assertEqual(result["state"], "OPERANTE_EM_OBSERVACAO_NAO_ATTESTADA")
        self.assertFalse(result["runtime_operating_claim_allowed"])
        self.assertEqual(result["runtime_attestation_state"], "NOT_CONFIGURED")
        self.assertIn("RUNTIME_TRUSTED_ATTESTATION_NOT_CONFIGURED", result["findings"])

    def test_runtime_result_hash_mismatch_does_not_promote_operation(self):
        record = self.manifested_record()
        self.add_valid_test_bundle(record)
        self.runtime_bundle(record, "PRODUCTION")
        record["runtime_observation"]["result_sha256"] = "0" * 64
        result = assess_manifestation(record, self.root)
        self.assertEqual(result["state"], "VERIFICADA")
        self.assertFalse(result["runtime_operating_claim_allowed"])

    def test_hash_chain_is_valid_at_creation(self):
        record = self.base_record()
        self.assertEqual(record["history"][0]["sequence"], 1)
        self.assertEqual(history_head_hash(record), record["history"][0]["event_hash"])

    def test_append_requires_compare_and_swap_token(self):
        record = self.base_record()
        with self.assertRaisesRegex(ValueError, "CAS_TOKEN_REQUIRED"):
            append_manifestation_event(
                record,
                event_type="OBSERVATION",
                content="Observed a relation.",
                provenance="TEST",
                expected_previous_hash="wrong-head",
            )

    def test_append_extends_hash_chain_with_expected_head(self):
        record = self.base_record()
        previous = history_head_hash(record)
        updated = append_manifestation_event(
            record,
            event_type="OBSERVATION",
            content="Observed a relation.",
            provenance="TEST",
            expected_previous_hash=previous,
        )
        self.assertEqual(len(updated["history"]), 2)
        self.assertEqual(updated["history"][1]["sequence"], 2)
        self.assertEqual(updated["history"][1]["previous_hash"], previous)
        self.assertEqual(history_head_hash(updated), updated["history"][1]["event_hash"])
        self.assertEqual(len(record["history"]), 1)

    def test_tampered_history_blocks_all_promotion(self):
        record = self.manifested_record()
        record["history"][0]["content"] = "tampered"
        result = assess_manifestation(record, self.root)
        self.assertEqual(result["state"], "BLOQUEADA")
        self.assertEqual(result["history_integrity"], "FAIL")
        self.assertFalse(result["capability_claim_allowed"])

    def test_invalid_history_is_not_silently_reset_or_repaired(self):
        record = self.base_record()
        record["history"] = [{"event_type": "legacy-without-hash"}]
        result = assess_manifestation(record, self.root)
        self.assertEqual(result["state"], "BLOQUEADA")
        self.assertIn("HISTORY_INVALID", result["findings"])
        with self.assertRaises(ValueError):
            history_head_hash(record)



    def test_artifact_git_blob_sha1_mismatch_prevents_manifestation(self):
        record = self.manifested_record()
        record["artifact_ref"]["git_blob_sha1"] = "0" * 40
        result = assess_manifestation(record, self.root)
        self.assertEqual(result["state"], "PROJETADA")
        self.assertIn("ARTIFACT_GIT_BLOB_SHA1_MISMATCH", result["findings"])

    def test_input_acceptance_invariant_cannot_be_weakened(self):
        record = self.base_record()
        record["accepted_input_classes"].remove("failure")
        result = assess_manifestation(record, self.root)
        self.assertEqual(result["state"], "BLOQUEADA")
        self.assertIn("INPUT_ACCEPTANCE_INVARIANT_BROKEN", result["findings"])

    def test_history_owner_and_cas_contract_cannot_be_replaced(self):
        record = self.base_record()
        record["history_contract"]["persistence_owner"] = "LOCAL"
        result = assess_manifestation(record, self.root)
        self.assertEqual(result["state"], "BLOQUEADA")
        self.assertIn("HISTORY_CONTRACT_INVALID", result["findings"])

    def test_runtime_scope_malformed_type_returns_finding_not_exception(self):
        record = self.manifested_record()
        self.add_valid_test_bundle(record)
        record["runtime_observation"] = {"status": "OBSERVED", "scope": []}
        result = assess_manifestation(record, self.root)
        self.assertEqual(result["state"], "VERIFICADA")
        self.assertIn("RUNTIME_CONTRACT_INCOMPLETE", result["findings"])

    def test_boolean_pass_count_is_not_accepted_as_integer_evidence(self):
        record = self.manifested_record()
        self.add_valid_test_bundle(record)
        record["tests"]["passed_count"] = True
        result = assess_manifestation(record, self.root)
        self.assertEqual(result["state"], "MANIFESTADA")
        self.assertEqual(result["engineering_state"], "INDETERMINATE")
        self.assertIn("TEST_PASS_COUNT_INVALID", result["findings"])



    def test_durability_state_cannot_be_promoted_without_sara_proof(self):
        record = self.base_record()
        record["history_contract"]["durability_state"] = "DURABLE_VERIFIED"
        result = assess_manifestation(record, self.root)
        self.assertEqual(result["state"], "BLOQUEADA")
        self.assertIn("HISTORY_CONTRACT_INVALID", result["findings"])

    def test_append_rejects_untyped_evidence_references(self):
        record = self.base_record()
        with self.assertRaisesRegex(ValueError, "HISTORY_EVIDENCE_REFS_INVALID"):
            append_manifestation_event(
                record,
                event_type="OBSERVATION",
                content="A relation was observed.",
                provenance="TEST",
                expected_previous_hash=history_head_hash(record),
                evidence_refs=["label-only"],
            )

    def test_test_capture_timestamp_must_match_evidence_bundle(self):
        record = self.manifested_record()
        self.add_valid_test_bundle(record)
        record["tests"]["captured_at"] = "2026-12-28T12:00:00+00:00"
        result = assess_manifestation(record, self.root)
        self.assertEqual(result["state"], "MANIFESTADA")
        self.assertIn("EVIDENCE_PAYLOAD_MISMATCH", " ".join(result["findings"]))



    def test_artifact_content_hash_does_not_claim_remote_commit_verification(self):
        record = self.manifested_record()
        result = assess_manifestation(record, self.root)
        self.assertEqual(
            result["artifact_provenance_state"],
            "LOCAL_CONTENT_AND_GIT_BLOB_VERIFIED_REMOTE_COMMIT_NOT_CHECKED",
        )
        self.assertEqual(result["source_commit_verification"], "NOT_CHECKED")



if __name__ == "__main__":
    unittest.main()
