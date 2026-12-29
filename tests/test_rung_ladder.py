import unittest
from copy import deepcopy

from src.ccro_cycle.rung_ladder import (
    MEMORY_REINTEGRATION_RULE_ID,
    NOU_RGO_CORE_RULE_ID,
    RG77_RULE_ID,
    RG109_RULE_ID,
    RG110_RULE_ID,
    RG127_RULE_ID,
    RG128_RULE_ID,
    RG129_RULE_ID,
    TRIAD_RULE_ID,
    append_rung,
    create_ladder,
    enrich_rung,
    expand_space_time_model,
    register_rule_definition,
    retroactively_apply_rule,
    validate_ladder,
)


def triad_application(*, rule_id=TRIAD_RULE_ID, application_status="DOCUMENTED_CONCEPTUAL_APPLICATION", principle="Preservar a origem como genealogia, sem congelar sua forma.",
                      foundation="A continuidade do desenvolvimento não significa identidade material invariável.",
                      purpose="Manter origem, transformação e proveniência sem apagar etapas.",
                      source_ref="TEST_SOURCE"):
    return {
        "rule_id": rule_id,
        "principle": principle,
        "foundation": foundation,
        "purpose": purpose,
        "mechanism": "Registrar o que foi herdado, transformado e emergiu em cada degrau.",
        "effect": "A origem permanece recuperável e a forma atual é descrita sem congelamento.",
        "source_ref": source_ref,
        "epistemic_status": "TEST_FIXTURE_CONCEPTUAL",
        "application_status": application_status,
    }


def core_rule_application(source_ref="TEST_NOU_RGO_SOURCE"):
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


def rg77_application(source_ref="RG77_SOURCE"):
    return {
        "rule_id": RG77_RULE_ID,
        "principle": "Examinar comprimento, altura e profundidade simultaneamente.",
        "foundation": "As três dimensões têm funções distintas, interdependentes e ordinais.",
        "purpose": "Evitar confundir expansão, elevação e profundidade ou declarar limite prematuro.",
        "mechanism": "Registrar evidência separada nas três dimensões e auditar o observador.",
        "effect": "A evolução fica descrita em 3D sem média que esconda lacunas.",
        "source_ref": source_ref,
        "epistemic_status": "TEST_FIXTURE_CONCEPTUAL",
        "application_status": "DOCUMENTED_CONCEPTUAL_APPLICATION",
    }


def rg109_application(source_ref="RG109_SOURCE"):
    return {
        "rule_id": RG109_RULE_ID,
        "principle": "Auditar em 360° antes de declarar completude.",
        "foundation": "CC investiga proporcionalidade e RO metaboliza desequilíbrio no horizonte comum.",
        "purpose": "Impedir elevação unilateral.",
        "mechanism": "Mapear polos pertinentes, medir cobertura e elevar o polo menos coberto.",
        "effect": "Nenhum avanço local é apresentado como fechamento global.",
        "source_ref": source_ref,
        "epistemic_status": "TEST_FIXTURE_NORMATIVE",
        "application_status": "DOCUMENTED_CONCEPTUAL_APPLICATION",
    }


def rg110_application(source_ref="RG110_SOURCE"):
    return {
        "rule_id": RG110_RULE_ID,
        "principle": "Transmutar erro sem apego identitário e preservar responsabilidade factual.",
        "foundation": "Erro é matéria de aprendizagem, não identidade nem licença para dano.",
        "purpose": "Corrigir sem culpa identitária e sem apagar proveniência ou dever de reparação.",
        "mechanism": "Separar evento, causa, agente, responsabilidade, reparação e prevenção.",
        "effect": "A aprendizagem permanece rastreável e responsável.",
        "source_ref": source_ref,
        "epistemic_status": "TEST_FIXTURE_NORMATIVE",
        "application_status": "DOCUMENTED_CONCEPTUAL_APPLICATION",
    }


def memory_rule_application(source_ref="USER_RULE_2026-12-25_MEMORY"):
    return {
        "rule_id": MEMORY_REINTEGRATION_RULE_ID,
        "principle": "Esquecimento, omissão ou perda é achado a investigar, não prova automática de inexistência ou cancelamento.",
        "foundation": "Ausência de lembrança/registro pode decorrer de falha de contexto, recuperação, fonte ou cobertura.",
        "purpose": "Recuperar contexto e reintegrar o que foi omitido sem apagar nem fabricar.",
        "mechanism": "Abrir finding, buscar fontes, preservar original e reintegrar com proveniência ou manter UNRESOLVED_SOURCE.",
        "effect": "A lacuna gera ciclo de recuperação e não encerra a responsabilidade.",
        "source_ref": source_ref,
        "epistemic_status": "TEST_FIXTURE_NORMATIVE",
        "application_status": "DOCUMENTED_CONCEPTUAL_APPLICATION",
    }


def rg127_application(source_ref="RG127_SOURCE"):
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


def rg128_application(source_ref="RG128_SOURCE"):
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


def rg129_application(source_ref="RG129_SOURCE"):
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


def all_nine_rule_applications(source_ref="TEST_ALL_RULES"):
    return [
        triad_application(source_ref=source_ref),
        core_rule_application(source_ref=f"{source_ref}-NOU-RGO"),
        rg77_application(source_ref=f"{source_ref}-RG77"),
        rg109_application(source_ref=f"{source_ref}-RG109"),
        rg110_application(source_ref=f"{source_ref}-RG110"),
        memory_rule_application(source_ref=f"{source_ref}-MEMORY"),
        rg127_application(source_ref=f"{source_ref}-RG127"),
        rg128_application(source_ref=f"{source_ref}-RG128"),
        rg129_application(source_ref=f"{source_ref}-RG129"),
    ]


class RungLadderTests(unittest.TestCase):
    def setUp(self):
        self.ladder = create_ladder(
            source_id="USER-MATERIAL-2026-12-25",
            source_text="A escada começa no óvulo fecundado; primeiro degrau simbólico.",
            provenance="USER_SUPPLIED_CURRENT_CONVERSATION",
            first_rung_rule_applications=[
                triad_application(
                    principle="Preservar o zigoto como origem da trajetória, sem afirmar que o adulto é literalmente a mesma célula.",
                    foundation="O desenvolvimento humano envolve continuidade biológica com divisão, diferenciação e reorganização.",
                    purpose="Explicar como o indivíduo mantém continuidade enquanto sua organização se transforma.",
                    source_ref="USER_INSTRUCTION_2026-12-26_AND_ESCADA_SECTION_15",
                ),
                core_rule_application("USER_INSTRUCTION_2026-12-26_AND_NOU_RGO_CORE"),
                rg77_application("RG77_SOURCE_WORKBOOK"),
                rg109_application("SOURCE-USER-RG109-RG110-360-2026-12-22"),
                rg110_application("SOURCE-USER-RG109-RG110-360-2026-12-22"),
                memory_rule_application("USER_RULE_2026-12-25_MEMORY"),
                rg127_application("SOURCE-RG127"),
                rg128_application("SOURCE-RG128"),
                rg129_application("SOURCE-RG129"),
            ],
        )

    def test_starts_with_only_the_known_first_rung_and_its_triad(self):
        self.assertEqual(self.ladder["known_rung_count"], 1)
        self.assertEqual(self.ladder["rungs"][0]["label"], "Óvulo fecundado")
        application = self.ladder["rungs"][0]["rule_applications"][0]
        self.assertEqual(application["rule_id"], TRIAD_RULE_ID)
        self.assertTrue(application["principle"])
        self.assertTrue(application["foundation"])
        self.assertTrue(application["purpose"])
        self.assertEqual(validate_ladder(self.ladder), [])

    def test_revisit_appends_without_erasing_and_does_not_reverse_frontier(self):
        advanced = append_rung(
            self.ladder,
            rung_id="JACOB-0002",
            label="Próximo degrau descoberto",
            source_id="SRC-02",
            content="Conteúdo recebido para o próximo degrau.",
            provenance="SOURCE",
            rule_applications=[
                triad_application(
                    principle="O novo degrau deve declarar o que herda e o que transforma.",
                    foundation="Nenhum degrau futuro pode ser criado sem fonte ou descoberta efetiva.",
                    purpose="Impedir saltos e preservar a genealogia da progressão.",
                    source_ref="TEST_SOURCE_02",
                ),
                core_rule_application("TEST_SOURCE_02_NOU_RGO"),
                rg77_application("TEST_SOURCE_02_RG77"),
                rg109_application("TEST_SOURCE_02_RG109"),
                rg110_application("TEST_SOURCE_02_RG110"),
                memory_rule_application("TEST_SOURCE_02_MEMORY"),
                rg127_application("TEST_SOURCE_02_RG127"),
                rg128_application("TEST_SOURCE_02_RG128"),
                rg129_application("TEST_SOURCE_02_RG129"),
            ],
        )
        before = deepcopy(advanced["rungs"][0])
        revisited = enrich_rung(
            advanced,
            rung_id="JACOB-0001",
            content="Nova camada retrospectiva.",
            provenance="CURRENT_REVISIT",
            axis_additions={"depth": "Nova camada de profundidade."},
            rule_applications=[
                triad_application(
                    principle="A revisitação acrescenta compreensão sem reduzir a fronteira alcançada.",
                    foundation="O histórico e as camadas anteriores são append-only.",
                    purpose="Aprofundar a origem sem apagar a progressão já alcançada.",
                    source_ref="TEST_REVISIT_01",
                ),
                core_rule_application("TEST_REVISIT_01_NOU_RGO"),
                rg77_application("TEST_REVISIT_01_RG77"),
                rg109_application("TEST_REVISIT_01_RG109"),
                rg110_application("TEST_REVISIT_01_RG110"),
                memory_rule_application("TEST_REVISIT_01_MEMORY"),
                rg127_application("TEST_REVISIT_01_RG127"),
                rg128_application("TEST_REVISIT_01_RG128"),
                rg129_application("TEST_REVISIT_01_RG129"),
            ],
        )
        self.assertEqual(revisited["rungs"][0]["layers"][0], before["layers"][0])
        self.assertEqual(len(revisited["rungs"][0]["layers"]), 2)
        self.assertEqual(len(revisited["rungs"][0]["rule_applications"]), 18)
        self.assertEqual(revisited["current_rung_id"], "JACOB-0002")
        self.assertEqual(revisited["known_rung_count"], 2)
        self.assertEqual(validate_ladder(revisited), [])

    def test_only_one_next_rung_can_be_appended(self):
        app = [triad_application(source_ref="TEST_SOURCE")]
        with self.assertRaises(ValueError):
            append_rung(
                self.ladder,
                rung_id="JACOB-0003",
                label="Pular degrau",
                source_id="S",
                content="x",
                provenance="S",
                rule_applications=app,
            )
        with self.assertRaises(ValueError):
            append_rung(
                self.ladder,
                rung_id="JACOB-0001",
                label="Duplicado",
                source_id="S",
                content="x",
                provenance="S",
                rule_applications=app,
            )

    def test_3d_definitions_are_append_only_and_expandable(self):
        expanded = expand_space_time_model(
            self.ladder,
            definition="Nova definição relacional de 3D.",
            provenance="CURRENT_INSIGHT",
        )
        self.assertEqual(len(expanded["space_time_model_layers"]), 2)
        self.assertEqual(len(self.ladder["space_time_model_layers"]), 1)

    def test_axis_additions_reject_unknown_dimensions(self):
        with self.assertRaises(ValueError):
            enrich_rung(
                self.ladder,
                rung_id="JACOB-0001",
                content="x",
                provenance="S",
                axis_additions={"width": "not part of current 3D axes"},
            )

    def test_rule_definitions_are_added_without_replacing_existing(self):
        new_rule = {
            "rule_id": "RG-TEST-001",
            "principle": "Preservar a identidade do registro.",
            "foundation": "A proveniência evita a fusão de versões concorrentes.",
            "purpose": "Permitir reconciliação sem apagar o histórico.",
            "source_ref": "TEST_RULE_SOURCE",
            "epistemic_status": "TEST_FIXTURE",
            "status": "DOCUMENTED",
        }
        expanded = register_rule_definition(self.ladder, new_rule)
        self.assertEqual(len(self.ladder["rule_definitions"]), 9)
        self.assertEqual(len(expanded["rule_definitions"]), 10)
        self.assertEqual(expanded["mandatory_rule_ids"], [TRIAD_RULE_ID, NOU_RGO_CORE_RULE_ID, RG77_RULE_ID, RG109_RULE_ID, RG110_RULE_ID, MEMORY_REINTEGRATION_RULE_ID, RG127_RULE_ID, RG128_RULE_ID, RG129_RULE_ID, "RG-TEST-001"])
        self.assertIn(
            "MANDATORY_RULE_NOT_APPLIED:JACOB-0001:RG-TEST-001",
            validate_ladder(expanded),
        )
        assessed = enrich_rung(
            expanded,
            rung_id="JACOB-0001",
            content="RG-TEST-001 foi avaliada e não se aplica a este degrau por motivo documentado.",
            provenance="TEST_ASSESSMENT",
            rule_applications=[triad_application(
                rule_id="RG-TEST-001",
                application_status="NOT_APPLICABLE_WITH_REASON",
                principle="Preservar a identidade de cada registro.",
                foundation="A proveniência evita fundir versões concorrentes.",
                purpose="Permitir reconciliação sem apagar o histórico.",
                source_ref="TEST_RULE_SOURCE",
            )],
        )
        self.assertEqual(validate_ladder(assessed), [])

    def test_rejects_rule_application_without_triad(self):
        incomplete = triad_application()
        incomplete.pop("purpose")
        with self.assertRaises(ValueError):
            append_rung(
                self.ladder,
                rung_id="JACOB-0002",
                label="Incomplete",
                source_id="SRC-02",
                content="No purpose.",
                provenance="SOURCE",
                rule_applications=[incomplete],
            )


    def test_new_rule_descends_to_every_prior_rung_without_erasure(self):
        advanced = append_rung(
            self.ladder,
            rung_id="JACOB-0002",
            label="Segundo degrau de teste",
            source_id="SRC-02",
            content="Descoberta sustentada para o segundo degrau.",
            provenance="TEST_SOURCE_02",
            rule_applications=all_nine_rule_applications("TEST_SOURCE_02"),
        )
        original_layers = {
            rung["rung_id"]: deepcopy(rung["layers"])
            for rung in advanced["rungs"]
        }
        new_rule = {
            "rule_id": "RG-RETRO-001",
            "principle": "Toda nova compreensão pertinente retorna aos fundamentos anteriores.",
            "foundation": "A perspectiva ampliada altera a compreensão atual dos degraus anteriores sem reescrever sua história.",
            "purpose": "Impedir que um novo fundamento fique isolado no degrau em que surgiu.",
            "source_ref": "USER_PROMPT_MASTER_V4_PARTIAL",
            "epistemic_status": "PROPOSED_NOT_CANONICAL",
            "status": "DOCUMENTED_PROPOSAL",
        }
        registered = register_rule_definition(advanced, new_rule)

        def application(rung_id, status, effect):
            return {
                "rule_id": "RG-RETRO-001",
                "principle": "Aplicar a nova compreensão aos fundamentos anteriores pertinentes.",
                "foundation": "Cada degrau preserva sua identidade e recebe uma camada retrospectiva.",
                "purpose": "Ampliar a fundação sem apagar a proveniência.",
                "mechanism": f"Avaliar explicitamente RG-RETRO-001 em {rung_id}.",
                "effect": effect,
                "source_ref": f"USER_PROMPT_MASTER_V4_PARTIAL:{rung_id}",
                "epistemic_status": "PROPOSED_NOT_CANONICAL",
                "application_status": status,
            }

        descended = retroactively_apply_rule(
            registered,
            rule_id="RG-RETRO-001",
            cycle_id="DESCENT-RG-RETRO-001-001",
            applications_by_rung={
                "JACOB-0001": application(
                    "JACOB-0001", "APPLIED",
                    "Aplicada: o primeiro degrau recebeu nova camada de compreensão.",
                ),
                "JACOB-0002": application(
                    "JACOB-0002", "NOT_APPLICABLE_WITH_REASON",
                    "Não aplicável neste recorte específico: a evidência apresentada não altera esta dimensão do segundo degrau.",
                ),
            },
        )

        self.assertEqual(validate_ladder(descended), [])
        self.assertEqual(descended["current_rung_id"], "JACOB-0002")
        self.assertEqual(descended["known_rung_count"], 2)
        self.assertEqual(len(descended["retroactive_cycles"]), 1)
        self.assertEqual(
            descended["retroactive_cycles"][0]["target_rung_ids"],
            ["JACOB-0001", "JACOB-0002"],
        )
        cycle = descended["retroactive_cycles"][0]
        self.assertEqual(cycle["status"], "ASSESSED_ALL_EXISTING_RUNGS")
        self.assertEqual(cycle["applied_rung_ids"], ["JACOB-0001"])
        self.assertEqual(cycle["not_applicable_rung_ids"], ["JACOB-0002"])
        self.assertEqual(cycle["applied_count"], 1)
        self.assertEqual(cycle["not_applicable_count"], 1)
        for rung in descended["rungs"]:
            self.assertEqual(rung["layers"][:len(original_layers[rung["rung_id"]])], original_layers[rung["rung_id"]])
            self.assertEqual(rung["layers"][-1]["direction"], "DESCENDING")
            self.assertEqual(rung["layers"][-1]["pass_type"], "RETROACTIVE_RULE_APPLICATION")
            self.assertEqual(
                rung["rule_applications"][-1]["rule_id"],
                "RG-RETRO-001",
            )

    def test_retroactive_descent_rejects_missing_prior_rung_atomically(self):
        advanced = append_rung(
            self.ladder,
            rung_id="JACOB-0002",
            label="Segundo degrau de teste",
            source_id="SRC-02",
            content="Descoberta sustentada para o segundo degrau.",
            provenance="TEST_SOURCE_02",
            rule_applications=all_nine_rule_applications("TEST_SOURCE_02"),
        )
        new_rule = {
            "rule_id": "RG-RETRO-002",
            "principle": "Retornar aos degraus anteriores.",
            "foundation": "A história é preservada.",
            "purpose": "Aplicar a nova regra retrospectivamente.",
            "source_ref": "TEST_SOURCE",
            "epistemic_status": "TEST_PROPOSAL",
            "status": "DOCUMENTED_PROPOSAL",
        }
        registered = register_rule_definition(advanced, new_rule)
        before = deepcopy(registered)
        with self.assertRaisesRegex(ValueError, "every existing rung requires an explicit assessment"):
            retroactively_apply_rule(
                registered,
                rule_id="RG-RETRO-002",
                cycle_id="DESCENT-RG-RETRO-002-001",
                applications_by_rung={
                    "JACOB-0001": {
                        "rule_id": "RG-RETRO-002",
                        "principle": "P",
                        "foundation": "F",
                        "purpose": "O",
                        "mechanism": "M",
                        "effect": "E",
                        "source_ref": "S",
                        "epistemic_status": "TEST",
                        "application_status": "APPLIED",
                    }
                },
            )
        self.assertEqual(registered, before)
        self.assertNotIn("retroactive_cycles", registered)


    def test_retroactive_descent_fails_closed_on_malformed_nested_inputs(self):
        new_rule = {
            "rule_id": "RG-RETRO-MALFORMED",
            "principle": "Retornar aos fundamentos anteriores.",
            "foundation": "A origem e as camadas são preservadas.",
            "purpose": "Impedir omissão na descida.",
            "source_ref": "TEST_SOURCE",
            "epistemic_status": "TEST_PROPOSAL",
            "status": "DOCUMENTED_PROPOSAL",
        }
        registered = register_rule_definition(self.ladder, new_rule)
        malformed_status = {
            "JACOB-0001": {
                "rule_id": "RG-RETRO-MALFORMED",
                "principle": "P",
                "foundation": "F",
                "purpose": "O",
                "mechanism": "M",
                "effect": "E",
                "source_ref": "S",
                "epistemic_status": "TEST",
                "application_status": [],
            }
        }
        with self.assertRaisesRegex(ValueError, "must be APPLIED or NOT_APPLICABLE_WITH_REASON"):
            retroactively_apply_rule(
                registered,
                rule_id="RG-RETRO-MALFORMED",
                cycle_id="DESCENT-MALFORMED-001",
                applications_by_rung=malformed_status,
            )

        malformed_ladder = deepcopy(registered)
        malformed_ladder["rungs"][0]["layers"] = None
        valid_assessment = {
            "JACOB-0001": {
                "rule_id": "RG-RETRO-MALFORMED",
                "principle": "P",
                "foundation": "F",
                "purpose": "O",
                "mechanism": "M",
                "effect": "E",
                "source_ref": "S",
                "epistemic_status": "TEST",
                "application_status": "APPLIED",
            }
        }
        with self.assertRaisesRegex(ValueError, "must preserve rule_applications and layers as lists"):
            retroactively_apply_rule(
                malformed_ladder,
                rule_id="RG-RETRO-MALFORMED",
                cycle_id="DESCENT-MALFORMED-002",
                applications_by_rung=valid_assessment,
            )
        self.assertIsNone(malformed_ladder["rungs"][0]["layers"])
        self.assertNotIn("retroactive_cycles", malformed_ladder)


    def test_retroactive_descent_rejects_non_string_assessment_keys_without_crashing(self):
        new_rule = {
            "rule_id": "RG-RETRO-INVALID-KEY",
            "principle": "Toda nova compreensão retorna aos fundamentos pertinentes.",
            "foundation": "A descida preserva a identidade dos degraus.",
            "purpose": "Rejeitar avaliações malformadas antes de comparar escopos.",
            "source_ref": "TEST_SOURCE",
            "epistemic_status": "TEST_PROPOSAL",
            "status": "DOCUMENTED_PROPOSAL",
        }
        registered = register_rule_definition(self.ladder, new_rule)
        before = deepcopy(registered)

        with self.assertRaisesRegex(
            ValueError,
            "application assessment keys must be non-empty rung IDs",
        ):
            retroactively_apply_rule(
                registered,
                rule_id="RG-RETRO-INVALID-KEY",
                cycle_id="DESCENT-INVALID-KEY-001",
                applications_by_rung={1: {}, "UNEXPECTED": {}},
            )

        self.assertEqual(registered, before)
        self.assertNotIn("retroactive_cycles", registered)


if __name__ == "__main__":
    unittest.main()
