import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from ccro_cycle import horizon as horizon_module
from ccro_cycle.horizon import apply_horizon_cycle, apply_ladder_step_cycle, persist_horizon_cycle, validate_horizon_completion, validate_target_completion
from ccro_cycle.rung_ladder import MEMORY_REINTEGRATION_RULE_ID, NOU_RGO_CORE_RULE_ID, RG77_RULE_ID, RG109_RULE_ID, RG110_RULE_ID, RG127_RULE_ID, RG128_RULE_ID, RG129_RULE_ID, TRIAD_RULE_ID, append_rung, create_ladder, validate_ladder


def rung_triad_application(source_ref="TEST_RUNG_SOURCE"):
    return {
        "rule_id": TRIAD_RULE_ID,
        "principle": "Preservar a origem e declarar o que o novo degrau herda.",
        "foundation": "A progressão é cumulativa e depende de fonte ou descoberta sustentada.",
        "purpose": "Impedir saltos e manter a genealogia recuperável.",
        "mechanism": "Registrar princípio, fundamento, propósito, aplicação e efeito em cada degrau.",
        "effect": "O degrau novo amplia a escada sem apagar o anterior.",
        "source_ref": source_ref,
        "epistemic_status": "TEST_FIXTURE",
        "application_status": "DOCUMENTED_CONCEPTUAL_APPLICATION",
    }


def rung_core_application(source_ref="TEST_NOU_RGO_SOURCE"):
    return {
        "rule_id": NOU_RGO_CORE_RULE_ID,
        "principle": "Acolher entradas e transformar falhas em capacidade sem apagar proveniência.",
        "foundation": "O ciclo NOU-RGO exige diagnóstico, ação, teste, validação, reaudit e registro cumulativo.",
        "purpose": "Converter entradas em aprendizagem reutilizável e evolução segura.",
        "mechanism": "Registrar entrada, causa, transformação, evidência e prevenção no degrau.",
        "effect": "A origem é preservada e a transformação passa a sustentar novas capacidades.",
        "source_ref": source_ref,
        "epistemic_status": "TEST_FIXTURE_NORMATIVE",
        "application_status": "DOCUMENTED_CONCEPTUAL_APPLICATION",
    }


def rung_rule_applications(source_ref="TEST_RUNG_SOURCE"):
    return [
        rung_triad_application(source_ref),
        rung_core_application(f"{source_ref}-NOU-RGO"),
        rung_rg77_application(f"{source_ref}-RG77"),
        rung_rg109_application(f"{source_ref}-RG109"),
        rung_rg110_application(f"{source_ref}-RG110"),
        rung_memory_application(f"{source_ref}-MEMORY"),
        rung_rg127_application(f"{source_ref}-RG127"),
        rung_rg128_application(f"{source_ref}-RG128"),
        rung_rg129_application(f"{source_ref}-RG129"),
    ]

def rung_rg77_application(source_ref):
    return {
        "rule_id": RG77_RULE_ID,
        "principle": "Examinar comprimento, altura e profundidade simultaneamente.",
        "foundation": "As três dimensões são distintas, interdependentes e ordinais.",
        "purpose": "Evitar confundir expansão, elevação e profundidade.",
        "mechanism": "Registrar evidência separada e auditar o observador.",
        "effect": "A evolução fica descrita em 3D sem ocultar lacunas.",
        "source_ref": source_ref,
        "epistemic_status": "TEST_FIXTURE",
        "application_status": "DOCUMENTED_CONCEPTUAL_APPLICATION",
    }


def rung_rg109_application(source_ref):
    return {
        "rule_id": RG109_RULE_ID,
        "principle": "Auditar em 360° antes de declarar completude.",
        "foundation": "CC investiga proporcionalidade e RO metaboliza desequilíbrio.",
        "purpose": "Impedir elevação unilateral.",
        "mechanism": "Mapear polos e elevar proporcionalmente o menos coberto.",
        "effect": "Nenhum avanço local vira fechamento global.",
        "source_ref": source_ref,
        "epistemic_status": "TEST_FIXTURE",
        "application_status": "DOCUMENTED_CONCEPTUAL_APPLICATION",
    }


def rung_rg110_application(source_ref):
    return {
        "rule_id": RG110_RULE_ID,
        "principle": "Transmutar erro sem apego identitário, preservando responsabilidade.",
        "foundation": "Erro é aprendizagem, não identidade nem licença para dano.",
        "purpose": "Corrigir sem culpa identitária e sem apagar proveniência.",
        "mechanism": "Separar evento, causa, agente, responsabilidade e reparação.",
        "effect": "A aprendizagem permanece rastreável e responsável.",
        "source_ref": source_ref,
        "epistemic_status": "TEST_FIXTURE",
        "application_status": "DOCUMENTED_CONCEPTUAL_APPLICATION",
    }


def rung_memory_application(source_ref):
    return {
        "rule_id": MEMORY_REINTEGRATION_RULE_ID,
        "principle": "Esquecimento, omissão ou perda é achado a investigar, não prova de inexistência.",
        "foundation": "Ausência de lembrança/registro pode decorrer de falha de contexto, recuperação, fonte ou cobertura.",
        "purpose": "Recuperar e reintegrar contexto sem apagar nem fabricar.",
        "mechanism": "Abrir finding, buscar fontes, preservar original e reintegrar com proveniência.",
        "effect": "A lacuna gera ciclo de recuperação e não encerra responsabilidade.",
        "source_ref": source_ref,
        "epistemic_status": "TEST_FIXTURE_NORMATIVE",
        "application_status": "DOCUMENTED_CONCEPTUAL_APPLICATION",
    }


def rung_rg127_application(source_ref="RG127_SOURCE"):
    return {
        "rule_id": RG127_RULE_ID,
        "principle": "Bloqueio gera finding, rota/regra alternativa e novo ciclo; não é terminal.",
        "foundation": "BLOQUEADO é detecção momentânea e não autoriza bypass de consentimento ou evidência.",
        "purpose": "Converter bloqueios em capacidade corretiva reutilizável.",
        "mechanism": "Diagnosticar, derivar alternativa, persistir e enfileirar reaplicação.",
        "effect": "O alvo permanece no horizonte com rota ou espera explícita.",
        "source_ref": source_ref,
        "epistemic_status": "TEST_FIXTURE_NORMATIVE",
        "application_status": "DOCUMENTED_CONCEPTUAL_APPLICATION",
    }


def rung_rg128_application(source_ref="RG128_SOURCE"):
    return {
        "rule_id": RG128_RULE_ID,
        "principle": "Regra nova deve ser reaplicada a todo o escopo global pertinente.",
        "foundation": "Mudanças locais propagam efeitos; o manifesto e os resultados por alvo definem cobertura.",
        "purpose": "Propagar correções sem confundir fila com execução.",
        "mechanism": "Gerar manifesto, fila, resultado e evidência por alvo.",
        "effect": "O horizonte global fica rastreável e pendências explícitas.",
        "source_ref": source_ref,
        "epistemic_status": "TEST_FIXTURE_NORMATIVE",
        "application_status": "DOCUMENTED_CONCEPTUAL_APPLICATION",
    }


def rung_rg129_application(source_ref="RG129_SOURCE"):
    return {
        "rule_id": RG129_RULE_ID,
        "principle": "BLOQUEADO deve avançar para alternativa, reaplicação ou espera por evidência.",
        "foundation": "Falta de fonte, critério ou consentimento exige espera explícita, não PASS nem bypass.",
        "purpose": "Manter evolução possível com limites seguros.",
        "mechanism": "Registrar transição, condição, fonte e responsável.",
        "effect": "Nenhum item é congelado nem promovido por silêncio.",
        "source_ref": source_ref,
        "epistemic_status": "TEST_FIXTURE_NORMATIVE",
        "application_status": "DOCUMENTED_CONCEPTUAL_APPLICATION",
    }


class SemanticCycleTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.evidence = self.root / "evidence"
        self.evidence.mkdir()
        self.source = self.evidence / "source.txt"
        self.source.write_text("inspectable source evidence\n", encoding="utf-8")
        self.digest = hashlib.sha256(self.source.read_bytes()).hexdigest()
        self.refs = [{"path": "source.txt", "sha256": self.digest}]
        self.production_trusted_sources = dict(horizon_module.TRUSTED_CANONICAL_DEFINITION_SHAS)
        self.trusted_sources = {
            key: {"source.txt": self.digest}
            for key in horizon_module.CANONICAL_PREFLIGHT_CHECKS
        }
        self.trusted_patch = patch.dict(
            horizon_module.TRUSTED_CANONICAL_DEFINITION_SHAS,
            self.trusted_sources,
            clear=True,
        )
        self.trusted_patch.start()
        self.addCleanup(self.trusted_patch.stop)


    def write_model_in_repo_data(self, model, prefix="ccro-test-model"):
        repository_root = Path(__file__).resolve().parents[1]
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", suffix=".json", prefix=prefix + "-", dir=repository_root / "data", delete=False
        ) as handle:
            json.dump(model, handle)
            path = Path(handle.name)
        self.addCleanup(lambda: path.unlink(missing_ok=True))
        return path

    def tearDown(self):
        self.tmp.cleanup()

    def valid_item(self):
        target_id = "TARGET-001"
        item = {
            "target_id": target_id,
            "target_type": "test_target",
            "label": "Semantic cycle test target",
            "horizon_id": "HORIZON-TEST-001",
            "shared_scope": "FULL_HORIZON_NOT_ISOLATED",
            "cc": {"required": True, "status": "PENDING", "evidence_refs": []},
            "ro": {"required": True, "status": "PENDING", "evidence_refs": []},
            "reciprocal_return": {"required": True, "status": "PENDING"},
            "time_review": {
                "past": "PENDING_PRESERVE_PROVENANCE",
                "present": "PENDING_REVIEW_CURRENT_STATE",
                "future": "PENDING_MARK_AS_PROJECTION",
            },
            "releveling_3d": {
                "length": "PENDING",
                "height_responsibility": "PENDING",
                "depth": "PENDING",
                "measurement_semantics": "QUALITATIVE_OR_ORDINAL_NOT_METRIC",
            },
            "horizon_update": {
                "prior_horizon_preserved": True,
                "what_remains": None,
                "what_changes": None,
                "what_expands": None,
                "what_remains_indeterminate": None,
                "related_targets_reviewed": [],
            },
            "evidence_refs": [],
            "cycle_executed": False,
            "status": "PENDING_CC_RO_INTEGRATED_REVIEW",
        }
        queue = {
            "horizon_id": "HORIZON-TEST-001",
            "manifest": {"target_count": 1, "unique_target_count": 1},
            "items": [item],
            "completed_target_count": 0,
            "cycle_executed": False,
        }
        formula_trace = {
            "object_profile": {
                "object_id": target_id,
                "object_type": "test_target",
                "source_refs": ["SRC-TEST-001"],
                "scope": "single test target",
                "context": "unit test",
                "dependencies": [],
                "constraints": ["preserve source"],
            },
            "constants": {
                "C1": {"status": "PASS", "reason": "Source provenance and history are preserved.", "evidence_refs": self.refs},
                "C2": {"status": "CONVERTED", "reason": "The actionable finding is converted into a reusable evidence gate.", "evidence_refs": self.refs},
            },
            "constant_applications": {
                site: {
                    "C1": {"status": "APPLIED", "result": f"Preservation C1 applied at {site}.", "evidence_refs": self.refs},
                    "C2": {"status": "APPLIED", "result": f"Assimilation C2 applied at {site}.", "evidence_refs": self.refs},
                }
                for site in ["A", "I", "T", "F"]
            },
            "absorption": {
                "input_class": "ERROR",
                "absorbed_content": "An actionable evidence-validation defect.",
                "evolutionary_effect": "The evidence gate becomes an explicit reusable capability.",
                "affected_relations": ["target-to-evidence-validator"],
                "evidence_refs": self.refs,
            },
            "reciprocal_operations": {
                "CCxRO": {"status": "COMPLETED", "result": "Investigation was metabolized.", "evidence_refs": self.refs, "recursive_application": {"status": "COMPLETED", "result": "This operation was reapplied to its own output.", "evidence_refs": self.refs}},
                "ROxCC": {"status": "COMPLETED", "result": "Metabolization reopened investigation.", "evidence_refs": self.refs, "recursive_application": {"status": "COMPLETED", "result": "This operation was reapplied to its own output.", "evidence_refs": self.refs}},
                "CCxCC": {"status": "COMPLETED", "result": "The investigation examined itself.", "evidence_refs": self.refs, "recursive_application": {"status": "COMPLETED", "result": "This operation was reapplied to its own output.", "evidence_refs": self.refs}},
                "ROxRO": {"status": "COMPLETED", "result": "The golden rule metabolized its own application.", "evidence_refs": self.refs, "recursive_application": {"status": "COMPLETED", "result": "This operation was reapplied to its own output.", "evidence_refs": self.refs}},
            },
            "self_application": {
                "status": "COMPLETED",
                "targeted_objects": ["formula", "CC", "RO", "executor", "evidence-validator", "horizon", "series"],
                "result": "The application contract was re-audited recursively.",
                "evidence_refs": self.refs,
            },
            "audit": {
                "findings": [{"finding_id": "F-TEST-001", "description": "test finding"}],
                "cause_analysis": "The test fixture identifies an input-level cause.",
                "evidence_refs": self.refs,
            },
            "inventory": {
                "source_refs": ["SRC-TEST-001"],
                "items": ["target identity", "input", "output"],
                "dependencies": [],
                "coverage": {"status": "REVIEWED"},
            },
            "transmutation": {
                "duals": [{"finding_id": "F-TEST-001", "dual_function": "evidence gate", "status": "DERIVED"}],
                "capacity_decision": {
                    "strategy": "REUSE",
                    "capability_ids": ["M04-EVIDENCE-VALIDATOR"],
                    "reason": "The existing evidence validator is sufficient.",
                },
                "application": {"status": "APPLIED", "evidence_refs": self.refs},
                "tests": [{"name": "evidence verification", "status": "PASS", "evidence_refs": self.refs}],
                "validation": {"status": "PASS", "evidence_refs": self.refs},
            },
            "fusion": {
                "merge_decision": "REUSE_EXISTING",
                "capability_ids": ["M04-EVIDENCE-VALIDATOR"],
                "relations": ["target-to-evidence-validator"],
                "propagation_assessment": {"status": "REVIEWED", "contexts": ["test"]},
                "effects": ["invalid evidence is rejected"],
                "costs_and_risks": ["Evidence storage and digest maintenance remain necessary."],
                "residual_gaps": [],
                "next_state": {
                    "status": "DERIVED",
                    "what_remains": "Historical source and provenance remain intact.",
                    "what_changes": "Evidence gate is now explicit.",
                    "what_expands": "The next review can reuse the evidence gate.",
                    "what_remains_indeterminate": "No claim is made about all other contexts.",
                    "next_cycle_basis": "Carry the validated evidence-gate result into the next full-horizon review.",
                    "evidence_refs": self.refs,
                },
                "evidence_refs": self.refs,
            },
            "evidence_refs": self.refs,
        }
        horizon_update = {
            "prior_horizon_preserved": True,
            "what_remains": "Historical source remains unchanged.",
            "what_changes": "Evidence status becomes verified.",
            "what_expands": "Evidence-gated cycle application is now represented.",
            "what_remains_indeterminate": "No claim is made about other targets.",
            "related_targets_reviewed": [target_id],
            "time_review": {"past": "REVIEWED", "present": "REVIEWED", "future": "REVIEWED"},
            "releveling_3d": {
                "length": "REVIEWED",
                "height_responsibility": "REVIEWED",
                "depth": "REVIEWED",
            },
        }
        target_result = {
            "target_id": target_id,
            "cc_result": {"status": "COMPLETED", "evidence_refs": self.refs},
            "ro_result": {"status": "COMPLETED", "evidence_refs": self.refs},
            "horizon_update": horizon_update,
            "evidence_refs": self.refs,
            "formula_trace": formula_trace,
        }
        cycle_input = {
            "series_id": "CCRO-150",
            "cycle_number": 1,
            "cycle_id": "CCRO-150-C001",
            "previous_cycle_id": None,
            "trigger": {
                "type": "NEW_FINDING",
                "reason": "A test-level finding requires a verified correction.",
                "evidence_refs": self.refs,
            },
            "input_absorptions": [{
                "input_id": "CYCLE-INPUT-TEST-001",
                "input_class": "ERROR",
                "absorbed_content": "A cycle-level input is preserved and integrated.",
                "evolutionary_effect": "The global cycle context is expanded by the received input.",
                "reason": "Every incoming material is eligible for assimilation.",
                "disposition": "INTEGRATED",
                "source_refs": ["SRC-TEST-001"],
                "affected_relations": ["cycle-input-to-horizon"],
                "evidence_refs": self.refs,
            }],
            "canonical_preflight": {
                "status": "PASS",
                "evidence_refs": self.refs,
                "checks": {
                    key: {
                        "status": "PASS",
                        "definition_refs": {"source.txt": self.digest},
                        "evidence_refs": self.refs,
                    }
                    for key in [
                        "THREE_GATE_CRITERIA",
                        "NINE_SDTAN_PHASES",
                        "FOURTEEN_AUDIT_DIMENSION_CRITERIA",
                        "EIGHT_STATE_DEFINITIONS",
                        "SIX_CLASS_DEFINITIONS",
                        "ENR_MRO_RE_SCHEMAS",
                        "TWENTY_SEVEN_POSITION_MAPPING",
                        "THIRTY_MODE_REGISTRY",
                        "RULE_INVENTORY_RECONCILED",
                    ]
                },
            },
            "target_results": [target_result],
        }
        return queue, cycle_input

    def test_applies_full_formula_and_completes_only_after_global_validation(self):
        queue, cycle_input = self.valid_item()
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertTrue(result["cycle_record"]["cycle_executed"])
        self.assertEqual(result["cycle_record"]["completed_target_count"], 1)
        self.assertEqual(
            result["updated_queue"]["items"][0]["status"],
            "CC_RO_INTEGRATED_CYCLE_COMPLETED",
        )

    def test_untrusted_or_changed_canonical_source_cannot_be_self_declared(self):
        queue, cycle_input = self.valid_item()
        cycle_input["canonical_preflight"]["checks"]["NINE_SDTAN_PHASES"]["definition_refs"] = {
            "invented_definition.txt": self.digest
        }
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertTrue(any(
            "CANONICAL_DEFINITION_SOURCE_MISMATCH:NINE_SDTAN_PHASES" in item
            for item in result["cycle_record"]["findings"]
        ))

    def test_missing_constant_application_at_any_formula_depth_blocks_cycle(self):
        queue, cycle_input = self.valid_item()
        cycle_input["target_results"][0]["formula_trace"]["constant_applications"].pop("T")
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertTrue(any(
            "CONSTANT_APPLICATION_MISSING:T" in item
            for item in result["cycle_record"]["findings"]
        ))

    def test_recovered_27_position_source_hash_matches_trust_registry(self):
        repo_root = Path(__file__).resolve().parents[1]
        self.assertIn("TWENTY_SEVEN_POSITION_MAPPING", self.production_trusted_sources)
        source_map = self.production_trusted_sources["TWENTY_SEVEN_POSITION_MAPPING"]
        self.assertEqual(len(source_map), 1)
        for relative_path, expected_sha256 in source_map.items():
            path = repo_root / relative_path
            self.assertTrue(path.is_file(), f"Trusted source is missing: {relative_path}")
            actual_sha256 = hashlib.sha256(path.read_bytes()).hexdigest()
            self.assertEqual(actual_sha256, expected_sha256)

    def test_partial_canonical_preflight_accepts_27_mapping_but_keeps_other_gaps(self):
        queue, cycle_input = self.valid_item()
        production_map = self.production_trusted_sources
        definition_map = production_map["TWENTY_SEVEN_POSITION_MAPPING"]
        doc_relative_path = next(iter(definition_map))
        doc_digest = definition_map[doc_relative_path]
        destination = self.evidence / doc_relative_path
        destination.parent.mkdir(parents=True, exist_ok=True)
        repo_source = Path(__file__).resolve().parents[1] / doc_relative_path
        destination.write_bytes(repo_source.read_bytes())

        cycle_input["canonical_preflight"]["checks"]["TWENTY_SEVEN_POSITION_MAPPING"]["definition_refs"] = definition_map
        with patch.dict(horizon_module.TRUSTED_CANONICAL_DEFINITION_SHAS, production_map, clear=True):
            result = apply_horizon_cycle(queue, cycle_input, self.evidence)

        preflight_findings = result["cycle_record"]["canonical_preflight_findings"]
        self.assertFalse(any("TWENTY_SEVEN_POSITION_MAPPING" in item for item in preflight_findings))
        self.assertTrue(any("CANONICAL_SOURCE_NOT_TRUSTED:THREE_GATE_CRITERIA" in item for item in preflight_findings))
        self.assertTrue(any("CANONICAL_SOURCE_NOT_TRUSTED:NINE_SDTAN_PHASES" in item for item in preflight_findings))
        self.assertEqual(result["cycle_record"]["canonical_preflight_state"], "BLOCKED")
        self.assertFalse(result["cycle_record"]["cycle_executed"])

    def test_blocked_canonical_preflight_preserves_each_unrecovered_check(self):
        queue, cycle_input = self.valid_item()
        preflight = cycle_input["canonical_preflight"]
        preflight["status"] = "BLOCKED"
        unresolved = [
            check_id for check_id in horizon_module.CANONICAL_PREFLIGHT_CHECKS
            if check_id != "TWENTY_SEVEN_POSITION_MAPPING"
        ]
        for check_id in unresolved:
            preflight["checks"][check_id]["status"] = "BLOCKED"
            preflight["checks"][check_id]["definition_refs"] = {"unrecovered": check_id}

        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        findings = result["cycle_record"]["canonical_preflight_findings"]
        self.assertEqual(len(findings), len(unresolved) + 1)
        self.assertIn("CANONICAL_PREFLIGHT_BLOCKED", findings)
        for check_id in unresolved:
            self.assertIn(f"CANONICAL_DEFINITION_UNRECOVERED:{check_id}", findings)
        self.assertFalse(result["cycle_record"]["cycle_executed"])

    def test_production_default_blocks_untrusted_canonical_claims(self):
        queue, cycle_input = self.valid_item()
        with patch.dict(horizon_module.TRUSTED_CANONICAL_DEFINITION_SHAS, {}, clear=True):
            result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertTrue(any(
            "CANONICAL_SOURCE_NOT_TRUSTED:THREE_GATE_CRITERIA" in item
            for item in result["cycle_record"]["findings"]
        ))

    def test_requires_recursive_self_application_for_every_operation(self):
        queue, cycle_input = self.valid_item()
        del cycle_input["target_results"][0]["formula_trace"]["reciprocal_operations"]["ROxRO"]["recursive_application"]
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertTrue(any(
            "RECURSIVE_OPERATION_SELF_APPLICATION_MISSING:ROxRO" in item
            for item in result["cycle_record"]["findings"]
        ))

    def test_missing_canonical_definitions_block_global_cycle(self):
        queue, cycle_input = self.valid_item()
        cycle_input["canonical_preflight"]["checks"].pop("NINE_SDTAN_PHASES")
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertEqual(result["cycle_record"]["canonical_preflight_state"], "BLOCKED")
        self.assertIn(
            "CANONICAL_DEFINITION_UNRECOVERED:NINE_SDTAN_PHASES",
            result["cycle_record"]["findings"],
        )

    def test_partial_horizon_persists_full_application_trace_for_completed_target(self):
        queue, cycle_input = self.valid_item()
        second = dict(queue["items"][0])
        second["target_id"] = "TARGET-002"
        second["label"] = "Second target left pending"
        queue["items"].append(second)
        queue["manifest"]["target_count"] = 2
        queue["manifest"]["unique_target_count"] = 2

        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        record = result["cycle_record"]
        self.assertFalse(record["cycle_executed"])
        self.assertEqual(record["completed_target_count"], 1)
        self.assertEqual(record["target_application_record_count"], 1)
        detailed = record["target_application_records"][0]
        self.assertEqual(detailed["target_id"], "TARGET-001")
        self.assertTrue(detailed["cycle_executed"])
        self.assertIn("constant_applications", detailed["formula_trace"])
        self.assertEqual(set(detailed["formula_trace"]["reciprocal_operations"]), {"CCxRO", "ROxCC", "CCxCC", "ROxRO"})

        incomplete_trace_record = dict(record)
        incomplete_trace_record.pop("target_application_records")
        with self.assertRaises(ValueError):
            persist_horizon_cycle(incomplete_trace_record, self.root / "rejected-runtime")

        saved = persist_horizon_cycle(record, self.root / "partial-runtime")
        self.assertEqual(saved["persistence_state"], "ATTEMPT_ONLY_NOT_COUNTED")
        persisted = json.loads(Path(saved["cycle_path"]).read_text(encoding="utf-8"))
        self.assertEqual(len(persisted["target_application_records"]), 1)
        self.assertEqual(
            persisted["target_application_records"][0]["formula_trace"]["self_application"]["status"],
            "COMPLETED",
        )

    def test_missing_target_prevents_cycle_completion(self):
        queue, cycle_input = self.valid_item()
        cycle_input["target_results"] = []
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertIn("TARGET_COVERAGE_MISMATCH", result["cycle_record"]["findings"])
        self.assertFalse(queue["cycle_executed"])

    def test_missing_target_result_reports_primary_cause_without_cascade(self):
        queue, cycle_input = self.valid_item()
        cycle_input["target_results"] = []
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        findings = result["cycle_record"]["findings"]
        self.assertIn("TARGET_COVERAGE_MISMATCH", findings)
        self.assertIn("TARGET-001:TARGET_RESULT_MISSING", findings)
        self.assertFalse(any("EVIDENCE_INVALID" in item for item in findings))
        self.assertFalse(any("RETURN_NOT_COMPLETE" in item for item in findings))
        self.assertFalse(any("THREE_D_RELEVELING_INCOMPLETE" in item for item in findings))
        self.assertFalse(result["cycle_record"]["cycle_executed"])

    def test_absorbs_non_error_perspective_as_a_valid_evolutionary_input(self):
        queue, cycle_input = self.valid_item()
        trace = cycle_input["target_results"][0]["formula_trace"]
        trace["absorption"].update({
            "input_class": "NEW_PERSPECTIVE",
            "absorbed_content": "A new worldview adds an explanatory perspective.",
            "evolutionary_effect": "The model expands its semantic context without rejecting the incoming perspective.",
            "affected_relations": ["perspective-to-model", "model-to-relationship"],
        })
        trace["constants"]["C2"] = {
            "status": "ABSORBED",
            "reason": "The input is not a defect; it is integrated as new context.",
            "evidence_refs": self.refs,
        }
        trace["audit"]["findings"] = []
        trace["audit"]["cause_analysis"] = "No defect is asserted; the input contributes new context."
        trace["transmutation"]["duals"] = []
        trace["transmutation"]["capacity_decision"] = {
            "strategy": "REUSE",
            "capability_ids": ["M07-METACOGNITIVE-CORE"],
            "reason": "Reuse the existing self-reflective capability to assimilate the new perspective.",
        }
        cycle_input["trigger"] = {
            "type": "NEW_PERSPECTIVE",
            "reason": "A distinct non-error perspective adds relevant context.",
            "evidence_refs": self.refs,
        }
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertTrue(result["cycle_record"]["cycle_executed"])
        self.assertEqual(result["cycle_record"]["absorbed_input_count"], 1)

    def test_universal_absorption_accepts_every_input_class(self):
        trigger_for_class = {
            "ERROR": "NEW_FINDING",
            "FAILURE": "NEW_FINDING",
            "CONTRADICTION": "NEW_FINDING",
            "GAP": "NEW_FINDING",
            "SUCCESS": "SUCCESS_SIGNAL",
            "NEUTRAL": "NEUTRAL_SIGNAL",
            "NEW_PERSPECTIVE": "NEW_PERSPECTIVE",
            "RELATION": "RELATION_DISCOVERED",
            "OBSERVATION": "OBSERVATION",
            "DISCOVERY": "DISCOVERY",
            "CONTEXT": "CONTEXT_CHANGE",
            "OTHER": "NON_ERROR_INPUT",
        }
        for input_class, trigger_type in trigger_for_class.items():
            with self.subTest(input_class=input_class):
                queue, cycle_input = self.valid_item()
                trace = cycle_input["target_results"][0]["formula_trace"]
                trace["absorption"].update({
                    "input_class": input_class,
                    "absorbed_content": f"A preserved {input_class.lower()} input.",
                    "evolutionary_effect": f"The {input_class.lower()} input expands or strengthens the reusable model.",
                    "affected_relations": [f"{input_class.lower()}-to-CCRO"],
                })
                cycle_input["trigger"] = {
                    "type": trigger_type,
                    "reason": f"Assimilate the {input_class.lower()} input as evolutionary material.",
                    "evidence_refs": self.refs,
                }
                cycle_input["input_absorptions"][0].update({
                    "input_class": input_class,
                    "absorbed_content": f"A cycle-level {input_class.lower()} is preserved.",
                    "evolutionary_effect": f"The {input_class.lower()} becomes new cycle context.",
                    "reason": "Universal acolhimento applies to every input class.",
                })
                if input_class not in {"ERROR", "FAILURE", "CONTRADICTION", "GAP"}:
                    trace["audit"]["findings"] = []
                    trace["audit"]["cause_analysis"] = "No defect is asserted; the input contributes context or a successful mechanism."
                    trace["constants"]["C2"] = {
                        "status": "ABSORBED",
                        "reason": "The input is retained and integrated as material for evolution without treating it as a defect.",
                        "evidence_refs": self.refs,
                    }
                    trace["transmutation"]["duals"] = []
                    trace["transmutation"]["capacity_decision"] = {
                        "strategy": "REUSE",
                        "capability_ids": ["M07-METACOGNITIVE-CORE"],
                        "reason": "Reuse the existing metacognitive capability to assimilate non-error input.",
                    }
                result = apply_horizon_cycle(queue, cycle_input, self.evidence)
                self.assertTrue(
                    result["cycle_record"]["cycle_executed"],
                    f"{input_class}: {result['cycle_record']['findings']}",
                )
                self.assertEqual(result["cycle_record"]["absorbed_input_count"], 1)
                self.assertEqual(result["cycle_record"]["absorbed_input_classes"], {input_class: 1})
                self.assertEqual(result["cycle_record"]["incoming_input_count"], 1)
                self.assertEqual(result["cycle_record"]["incoming_input_classes"], {input_class: 1})

    def test_missing_cycle_input_absorption_blocks_advancement(self):
        queue, cycle_input = self.valid_item()
        cycle_input.pop("input_absorptions")
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertIn("CYCLE_INPUT_ABSORPTION_MISSING", result["cycle_record"]["findings"])

    def test_requires_all_four_recursive_operations_and_self_application(self):
        queue, cycle_input = self.valid_item()
        cycle_input["target_results"][0]["formula_trace"]["reciprocal_operations"].pop("ROxRO")
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertTrue(any("RECIPROCAL_OPERATION_MISSING:ROxRO" in item for item in result["cycle_record"]["findings"]))

        queue, cycle_input = self.valid_item()
        cycle_input["target_results"][0]["formula_trace"].pop("self_application")
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertTrue(any("SELF_APPLICATION_MISSING" in item for item in result["cycle_record"]["findings"]))

    def test_missing_formula_stage_prevents_cycle_completion(self):
        queue, cycle_input = self.valid_item()
        cycle_input["target_results"][0]["formula_trace"].pop("fusion")
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertTrue(any("FORMULA_STAGE_MISSING:fusion" in item for item in result["cycle_record"]["findings"]))

    def test_invalid_evidence_prevents_cycle_completion(self):
        queue, cycle_input = self.valid_item()
        cycle_input["target_results"][0]["formula_trace"]["evidence_refs"][0]["sha256"] = "0" * 64
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertTrue(any("EVIDENCE_INVALID" in item for item in result["cycle_record"]["findings"]))

    def test_cycle_series_requires_sequential_predecessor_and_caps_at_150(self):
        queue, cycle_input = self.valid_item()
        cycle_input["cycle_number"] = 2
        cycle_input["cycle_id"] = "CCRO-150-C002"
        cycle_input["previous_cycle_id"] = "CCRO-150-C001"
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertTrue(any("PREDECESSOR" in item for item in result["cycle_record"]["findings"]))

        prior_149 = [
            {
                "series_id": "CCRO-150",
                "cycle_number": number,
                "cycle_id": f"CCRO-150-C{number:03d}",
                "previous_cycle_id": None if number == 1 else f"CCRO-150-C{number - 1:03d}",
                "successor_state_sha256": self.digest,
                "cycle_executed": True,
            }
            for number in range(1, 150)
        ]
        cycle_input["predecessor_state_sha256"] = self.digest
        cycle_input["inherited_context"] = "The 150th cycle assimilates the previous cycle's verified successor state."
        cycle_input["cycle_number"] = 150
        cycle_input["cycle_id"] = "CCRO-150-C150"
        cycle_input["previous_cycle_id"] = "CCRO-150-C149"
        result = apply_horizon_cycle(queue, cycle_input, self.evidence, prior_cycles=prior_149)
        self.assertTrue(result["cycle_record"]["cycle_executed"])

        prior_150 = prior_149 + [{
            "series_id": "CCRO-150",
            "cycle_number": 150,
            "cycle_id": "CCRO-150-C150",
            "previous_cycle_id": "CCRO-150-C149",
            "successor_state_sha256": self.digest,
            "cycle_executed": True,
        }]
        cycle_input["cycle_number"] = 151
        cycle_input["cycle_id"] = "CCRO-150-C151"
        cycle_input["previous_cycle_id"] = "CCRO-150-C150"
        result = apply_horizon_cycle(queue, cycle_input, self.evidence, prior_cycles=prior_150)
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertIn("CYCLE_NUMBER_OUT_OF_RANGE", result["cycle_record"]["findings"])

    def test_rejects_cycle_without_a_real_advance_trigger(self):
        queue, cycle_input = self.valid_item()
        cycle_input["trigger"] = {
            "type": "EMPTY_REPETITION",
            "reason": "No new finding, failed validation, evidence, or scope expansion.",
            "evidence_refs": self.refs,
        }
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertIn("TRIGGER_NOT_ACTIONABLE", result["cycle_record"]["findings"])

    def test_incomplete_attempt_is_preserved_without_consuming_cycle_number(self):
        queue, cycle_input = self.valid_item()
        cycle_input["attempt_id"] = "CCRO-150-C001-TRY-001"
        cycle_input["target_results"][0]["formula_trace"].pop("fusion")
        attempt = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertFalse(attempt["cycle_record"]["cycle_executed"])
        runtime = self.root / "runtime"
        attempt_saved = persist_horizon_cycle(attempt["cycle_record"], runtime)
        self.assertEqual(attempt_saved["persistence_state"], "ATTEMPT_ONLY_NOT_COUNTED")
        self.assertTrue(Path(attempt_saved["cycle_path"]).is_file())

        queue, cycle_input = self.valid_item()
        cycle_input["attempt_id"] = "CCRO-150-C001-COMPLETED"
        completed = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertTrue(completed["cycle_record"]["cycle_executed"])
        completed_saved = persist_horizon_cycle(completed["cycle_record"], runtime)
        self.assertEqual(completed_saved["persistence_state"], "LEDGER_AND_SNAPSHOT")
        self.assertTrue(Path(completed_saved["cycle_path"]).is_file())

    def test_persistence_is_append_only_and_rejects_duplicate_cycle_file(self):
        queue, cycle_input = self.valid_item()
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        output_dir = self.root / "runtime"
        saved = persist_horizon_cycle(result["cycle_record"], output_dir)
        self.assertTrue(Path(saved["cycle_path"]).is_file())
        self.assertTrue(Path(saved["ledger_path"]).is_file())
        with self.assertRaises(FileExistsError):
            persist_horizon_cycle(result["cycle_record"], output_dir)

        second = dict(result["cycle_record"])
        second.update({
            "attempt_id": "CCRO-150-A002",
            "cycle_number": 2,
            "cycle_id": "CCRO-150-C002",
            "previous_cycle_id": "CCRO-150-C001",
            "predecessor_state_sha256": result["cycle_record"]["successor_state_sha256"],
            "inherited_context": "Carry the first cycle successor state forward.",
        })
        persist_horizon_cycle(second, output_dir)

        gap = dict(result["cycle_record"])
        gap.update({
            "attempt_id": "CCRO-150-A004",
            "cycle_number": 4,
            "cycle_id": "CCRO-150-C004",
            "previous_cycle_id": "CCRO-150-C002",
        })
        with self.assertRaises(ValueError):
            persist_horizon_cycle(gap, output_dir)

        ledger = Path(saved["ledger_path"])
        events = ledger.read_text(encoding="utf-8").splitlines()
        corrupted = json.loads(events[0])
        corrupted["cycle_sha256"] = "0" * 64
        events[0] = json.dumps(corrupted, ensure_ascii=False, sort_keys=True)
        ledger.write_text("\\n".join(events) + "\\n", encoding="utf-8")
        third = dict(result["cycle_record"])
        third.update({
            "attempt_id": "CCRO-150-A003",
            "cycle_number": 3,
            "cycle_id": "CCRO-150-C003",
            "previous_cycle_id": "CCRO-150-C002",
        })
        with self.assertRaises(ValueError):
            persist_horizon_cycle(third, output_dir)


    def make_ladder(self, second_rung=False):
        ladder = create_ladder(
            source_id="SRC-JACOB-0001",
            source_text="Primeiro degrau simbólico: óvulo fecundado.",
            provenance="USER_SUPPLIED_CURRENT_CONVERSATION",
            first_rung_rule_applications=rung_rule_applications("SRC-JACOB-0001"),
        )
        if second_rung:
            ladder = append_rung(
                ladder,
                rung_id="JACOB-0002",
                label="Segundo degrau descoberto",
                source_id="SRC-JACOB-0002",
                content="Uma descoberta sustentada permite somente o próximo degrau.",
                provenance="TEST_SOURCE",
                rule_applications=rung_rule_applications("SRC-JACOB-0002"),
            )
        return ladder

    def make_rung_pass(self, ladder, target_ids, action="REVISIT_EXISTING_RUNG", direction="ASCENDING"):
        frontier = ladder["current_rung_id"]
        if action == "APPEND_NEXT_RUNG":
            ordinal = ladder["known_rung_count"] + 1
            rung_id = f"JACOB-{ordinal:04d}"
            frontier_after = rung_id
        else:
            ordinal = 1 if direction == "DESCENDING" else ladder["known_rung_count"]
            rung_id = f"JACOB-{ordinal:04d}"
            frontier_after = frontier
        return {
            "action": action,
            "rung_id": rung_id,
            "rung_ordinal": ordinal,
            "traversal_direction": direction,
            "target_ids": target_ids,
            "layer_content": "A passagem acrescenta uma camada sem apagar as anteriores.",
            "source_id": f"SRC-{rung_id}",
            "source_refs": ["SRC-TEST-001"],
            "provenance": "USER_SUPPLIED_CURRENT_CONVERSATION",
            "evidence_refs": self.refs,
            "axis_additions": {"depth": "Nova camada de profundidade desta passagem."},
            "relations_added": [],
            "frontier_before": frontier,
            "frontier_after": frontier_after,
            "rule_applications": rung_rule_applications(f"SRC-{rung_id}-TRIAD"),
        }

    def test_ladder_step_completes_local_scope_without_reexecuting_global_horizon(self):
        queue, cycle_input = self.valid_item()
        second = dict(queue["items"][0])
        second.update({
            "target_id": "TARGET-002",
            "label": "Target outside this rung scope",
        })
        queue["items"].append(second)
        queue["manifest"]["target_count"] = 2
        queue["manifest"]["unique_target_count"] = 2

        ladder = self.make_ladder()
        cycle_input["target_results"][0]["horizon_update"]["time_review"] = {
            "past": "UNASSESSED",
            "present": "UNASSESSED",
            "future": "UNASSESSED",
        }
        cycle_input["target_results"][0]["horizon_update"]["releveling_3d"] = {
            "length": "UNASSESSED",
            "height_responsibility": "UNASSESSED",
            "depth": "UNASSESSED",
        }
        cycle_input["rung_pass"] = self.make_rung_pass(
            ladder, ["TARGET-001"], direction="ASCENDING"
        )
        cycle_input["rung_pass"]["position_scope"] = [{
            "time": "PRESENTE",
            "dimension": "PROFUNDIDADE",
            "aspect": "RELAÇÃO",
            "status": "ASSESSED",
            "evidence_refs": self.refs,
        }]
        result = apply_ladder_step_cycle(queue, ladder, cycle_input, self.evidence)

        record = result["cycle_record"]
        self.assertEqual(record["relational_core_preflight_state"], "PASS")
        self.assertTrue(record["cycle_executed"])
        self.assertEqual(record["status"], "LADDER_STEP_CC_RO_COMPLETED")
        self.assertEqual(record["target_count"], 1)
        self.assertEqual(record["horizon_target_count"], 2)
        self.assertFalse(result["updated_queue"]["cycle_executed"])
        self.assertEqual(result["horizon_validation"]["status"], "HORIZON_INCOMPLETE")
        by_id = {item["target_id"]: item for item in result["updated_queue"]["items"]}
        self.assertFalse(by_id["TARGET-001"]["cycle_executed"])
        self.assertEqual(by_id["TARGET-001"]["status"], "PENDING_CC_RO_INTEGRATED_REVIEW")
        self.assertEqual(by_id["TARGET-002"]["status"], "PENDING_CC_RO_INTEGRATED_REVIEW")
        self.assertEqual(by_id["TARGET-001"]["last_ladder_step"]["status"], "LADDER_STEP_CC_RO_COMPLETED")
        self.assertEqual(record["target_summaries"][0]["target_id"], "TARGET-001")
        self.assertEqual(len(record["rung_pass"]["position_scope"]), 1)
        self.assertEqual(
            record["target_application_records"][0]["horizon_update"]["review_scope"]["spatial_axes"],
            ["depth"],
        )

    def test_descending_revisit_adds_layer_and_preserves_highest_rung(self):
        queue, cycle_input = self.valid_item()
        ladder = self.make_ladder(second_rung=True)
        before_layers = len(ladder["rungs"][0]["layers"])
        cycle_input["rung_pass"] = self.make_rung_pass(
            ladder, ["TARGET-001"], direction="DESCENDING"
        )
        result = apply_ladder_step_cycle(queue, ladder, cycle_input, self.evidence)

        updated = result["updated_ladder"]
        self.assertEqual(updated["current_rung_id"], "JACOB-0002")
        self.assertEqual(updated["known_rung_count"], 2)
        self.assertEqual(len(updated["rungs"][0]["layers"]), before_layers + 1)
        self.assertEqual(updated["rungs"][0]["layers"][-1]["direction"], "DESCENDING")
        self.assertEqual(validate_ladder(updated), [])

    def test_append_next_rung_accepts_only_the_immediate_next_ordinal(self):
        queue, cycle_input = self.valid_item()
        ladder = self.make_ladder()
        rung_pass = self.make_rung_pass(ladder, ["TARGET-001"], action="APPEND_NEXT_RUNG")
        rung_pass["rung_ordinal"] = 3
        rung_pass["rung_id"] = "JACOB-0003"
        rung_pass["frontier_after"] = "JACOB-0003"
        cycle_input["rung_pass"] = rung_pass
        with self.assertRaises(ValueError):
            apply_ladder_step_cycle(queue, ladder, cycle_input, self.evidence)

    def test_append_next_rung_advances_exactly_one_level(self):
        queue, cycle_input = self.valid_item()
        ladder = self.make_ladder()
        cycle_input["rung_pass"] = self.make_rung_pass(
            ladder, ["TARGET-001"], action="APPEND_NEXT_RUNG"
        )
        result = apply_ladder_step_cycle(queue, ladder, cycle_input, self.evidence)
        self.assertTrue(result["cycle_record"]["cycle_executed"])
        self.assertEqual(result["updated_ladder"]["known_rung_count"], 2)
        self.assertEqual(result["updated_ladder"]["current_rung_id"], "JACOB-0002")
        self.assertEqual(validate_ladder(result["updated_ladder"]), [])

    def test_step_rejects_target_ids_outside_the_global_horizon(self):
        queue, cycle_input = self.valid_item()
        ladder = self.make_ladder()
        cycle_input["rung_pass"] = self.make_rung_pass(
            ladder, ["TARGET-NOT-IN-MANIFEST"]
        )
        with self.assertRaises(ValueError):
            apply_ladder_step_cycle(queue, ladder, cycle_input, self.evidence)

    def test_step_persistence_accepts_local_completion_without_global_closure(self):
        queue, cycle_input = self.valid_item()
        second = dict(queue["items"][0])
        second["target_id"] = "TARGET-002"
        queue["items"].append(second)
        queue["manifest"]["target_count"] = 2
        queue["manifest"]["unique_target_count"] = 2
        ladder = self.make_ladder()
        cycle_input["rung_pass"] = self.make_rung_pass(ladder, ["TARGET-001"])
        result = apply_ladder_step_cycle(queue, ladder, cycle_input, self.evidence)
        saved = persist_horizon_cycle(result["cycle_record"], self.root / "step-runtime")
        self.assertEqual(saved["persistence_state"], "LEDGER_AND_SNAPSHOT")
        self.assertFalse(result["updated_queue"]["cycle_executed"])

    def test_step_still_requires_the_complete_formula_for_each_selected_target(self):
        queue, cycle_input = self.valid_item()
        ladder = self.make_ladder()
        cycle_input["target_results"][0]["formula_trace"].pop("fusion")
        cycle_input["rung_pass"] = self.make_rung_pass(ladder, ["TARGET-001"])
        result = apply_ladder_step_cycle(queue, ladder, cycle_input, self.evidence)
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertTrue(any(
            item.endswith("FORMULA_STAGE_MISSING:fusion")
            for item in result["cycle_record"]["findings"]
        ))
        self.assertEqual(result["updated_ladder"], ladder)
        proposed = result["cycle_record"]["proposed_rung_state_snapshot"]
        self.assertEqual(proposed["current_rung_id"], "JACOB-0001")
        self.assertEqual(len(proposed["rungs"][0]["layers"]), len(ladder["rungs"][0]["layers"]) + 1)
        self.assertEqual(result["cycle_record"]["rung_state_snapshot"], ladder)
        saved = persist_horizon_cycle(
            result["cycle_record"],
            self.root / "incomplete-step-runtime",
        )
        persisted = json.loads(Path(saved["cycle_path"]).read_text(encoding="utf-8"))
        self.assertEqual(
            persisted["proposed_rung_state_snapshot"]["rungs"][0]["layers"][-1]["content"],
            cycle_input["rung_pass"]["layer_content"],
        )


    def test_target_validator_fails_closed_on_malformed_nested_shapes(self):
        result = validate_target_completion(
            {"target_id": "TARGET-MALFORMED", "shared_scope": "FULL_HORIZON_NOT_ISOLATED"},
            [],
            None,
            {
                "time_review": [],
                "releveling_3d": [],
                "related_targets_reviewed": [{}],
            },
            [],
            self.evidence,
        )
        self.assertFalse(result["cycle_executed"])
        self.assertIn("CC_RESULT_INVALID", result["findings"])
        self.assertIn("RO_RESULT_INVALID", result["findings"])
        self.assertIn("TIME_REVIEW_INVALID", result["findings"])
        self.assertIn("THREE_D_RELEVELING_INVALID", result["findings"])
        self.assertIn("RECIPROCAL_TARGETS_INVALID", result["findings"])

    def test_horizon_validator_reports_malformed_target_records_without_raising(self):
        result = validate_horizon_completion(
            {
                "horizon_id": "HORIZON-MALFORMED",
                "manifest": {"target_count": 2},
                "items": [
                    None,
                    {"target_id": [], "horizon_id": "HORIZON-MALFORMED", "validation_findings": None},
                ],
            },
            self.evidence,
        )
        self.assertFalse(result["cycle_executed"])
        self.assertIn("HORIZON_TARGET_RECORD_INVALID:0", result["findings"])
        self.assertIn("HORIZON_TARGET_ID_INVALID:1", result["findings"])

    def test_apply_cycle_blocks_malformed_target_records_without_raising(self):
        queue, cycle_input = self.valid_item()
        queue["items"].append(None)
        queue["manifest"]["target_count"] = 2
        queue["manifest"]["unique_target_count"] = 1
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertTrue(any("HORIZON_TARGET_RECORD_INVALID" in finding for finding in result["cycle_record"]["findings"]))


    def test_horizon_cycle_records_verified_relational_core_preflight(self):
        queue, cycle_input = self.valid_item()
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        preflight = result["cycle_record"]["relational_core_preflight"]
        self.assertEqual(preflight["status"], "PASS", preflight["findings"])
        self.assertEqual(preflight["nucleus_count"], 3)
        self.assertEqual(preflight["identity_count"], 6)
        self.assertEqual(preflight["recursive_mode_count"], 4)
        model = json.loads((Path(__file__).resolve().parents[1] / "data" / "relational-core.v1.json").read_text(encoding="utf-8"))
        self.assertEqual(preflight["source_ref_count"], len(model["source_refs"]))
        self.assertEqual(len(preflight["source_ref"]["sha256"]), 64)

    def test_invalid_relational_core_model_blocks_all_target_completion(self):
        queue, cycle_input = self.valid_item()
        repository_root = Path(__file__).resolve().parents[1]
        model_path = repository_root / "data" / "relational-core.v1.json"
        model = json.loads(model_path.read_text(encoding="utf-8"))
        model["center_fields"][0]["recursive_modes"] = [
            mode for mode in model["center_fields"][0]["recursive_modes"] if mode["id"] != "ROxCC"
        ]
        invalid_path = self.write_model_in_repo_data(model, "relational-core-invalid")

        result = apply_horizon_cycle(
            queue, cycle_input, self.evidence, relational_core_model_path=invalid_path
        )
        record = result["cycle_record"]
        self.assertFalse(record["cycle_executed"])
        self.assertEqual(record["relational_core_preflight_state"], "BLOCKED")
        self.assertEqual(result["updated_queue"]["completed_target_count"], 0)
        self.assertFalse(any(item["cycle_executed"] for item in result["updated_queue"]["items"]))
        self.assertIn(
            "RELATIONAL_CORE_PREFLIGHT:RECURSIVE_MODE_MISSING",
            record["findings"],
        )
        self.assertEqual(len(record["blocked_target_proposals"]), 1)

    def test_source_blob_drift_blocks_relational_core_preflight(self):
        queue, cycle_input = self.valid_item()
        repository_root = Path(__file__).resolve().parents[1]
        model_path = repository_root / "data" / "relational-core.v1.json"
        model = json.loads(model_path.read_text(encoding="utf-8"))
        model["source_refs"][0]["git_blob_sha1"] = "0" * 40
        invalid_path = self.write_model_in_repo_data(model, "relational-core-source-drift")

        result = apply_horizon_cycle(
            queue, cycle_input, self.evidence, relational_core_model_path=invalid_path
        )
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertIn(
            "RELATIONAL_CORE_PREFLIGHT:RELATIONAL_CORE_SOURCE_HASH_MISMATCH",
            result["cycle_record"]["findings"],
        )

    def test_missing_relational_core_model_fails_closed(self):
        queue, cycle_input = self.valid_item()
        repository_root = Path(__file__).resolve().parents[1]
        missing_path = repository_root / "data" / "missing-relational-core-test.json"
        result = apply_horizon_cycle(
            queue, cycle_input, self.evidence, relational_core_model_path=missing_path
        )
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertEqual(result["cycle_record"]["relational_core_preflight_state"], "BLOCKED")
        self.assertIn(
            "RELATIONAL_CORE_PREFLIGHT:RELATIONAL_CORE_MODEL_UNREADABLE",
            result["cycle_record"]["findings"],
        )


    def test_source_path_traversal_blocks_relational_core_preflight(self):
        queue, cycle_input = self.valid_item()
        repository_root = Path(__file__).resolve().parents[1]
        model_path = repository_root / "data" / "relational-core.v1.json"
        model = json.loads(model_path.read_text(encoding="utf-8"))
        model["source_refs"][0]["path"] = "../README.md"
        invalid_path = self.write_model_in_repo_data(model, "relational-core-path-escape")

        result = apply_horizon_cycle(
            queue, cycle_input, self.evidence, relational_core_model_path=invalid_path
        )
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertIn(
            "RELATIONAL_CORE_PREFLIGHT:RELATIONAL_CORE_SOURCE_PATH_UNSAFE",
            result["cycle_record"]["findings"],
        )


    def test_null_byte_in_source_path_is_rejected_without_exception(self):
        queue, cycle_input = self.valid_item()
        repository_root = Path(__file__).resolve().parents[1]
        model_path = repository_root / "data" / "relational-core.v1.json"
        model = json.loads(model_path.read_text(encoding="utf-8"))
        model["source_refs"][0]["path"] = "data/bad\u0000.json"
        invalid_path = self.write_model_in_repo_data(model, "relational-core-null-path")

        result = apply_horizon_cycle(
            queue, cycle_input, self.evidence, relational_core_model_path=invalid_path
        )
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertIn(
            "RELATIONAL_CORE_PREFLIGHT:RELATIONAL_CORE_SOURCE_PATH_UNSAFE",
            result["cycle_record"]["findings"],
        )



    def test_self_application_must_cover_cc_ro_executor_and_horizon(self):
        queue, cycle_input = self.valid_item()
        trace = cycle_input["target_results"][0]["formula_trace"]
        trace["self_application"]["targeted_objects"].remove("RO")
        result = apply_horizon_cycle(queue, cycle_input, self.evidence)
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertIn("TARGET-001:SELF_APPLICATION_SCOPE_INCOMPLETE", result["cycle_record"]["findings"])


    def test_relational_core_model_path_outside_repository_is_rejected(self):
        queue, cycle_input = self.valid_item()
        result = apply_horizon_cycle(
            queue, cycle_input, self.evidence, relational_core_model_path=self.root / "outside-model.json"
        )
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertIn(
            "RELATIONAL_CORE_PREFLIGHT:RELATIONAL_CORE_MODEL_PATH_UNSAFE",
            result["cycle_record"]["findings"],
        )

    def test_relational_core_model_path_traversal_is_rejected(self):
        queue, cycle_input = self.valid_item()
        result = apply_horizon_cycle(
            queue, cycle_input, self.evidence, relational_core_model_path=Path("../data/relational-core.v1.json")
        )
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertIn(
            "RELATIONAL_CORE_PREFLIGHT:RELATIONAL_CORE_MODEL_PATH_UNSAFE",
            result["cycle_record"]["findings"],
        )


if __name__ == "__main__":
    unittest.main()
