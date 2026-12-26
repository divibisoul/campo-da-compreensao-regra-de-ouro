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
    validate_ladder,
)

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


class JacobLadderProgressiveRevelationTests(unittest.TestCase):
    def setUp(self):
        self.ladder = create_ladder(
            source_id="USER-MATERIAL-2026-12-25-REVELATION",
            source_text=(
                "A escada invertida começa no óvulo fecundado; "
                "a forma se revela um degrau ascendente de cada vez."
            ),
            provenance="USER_SUPPLIED_CURRENT_CONVERSATION",
            first_rung_rule_applications=rung_rule_applications("USER-MATERIAL-2026-12-26"),
        )

    def ascend_to(self, count):
        ladder = self.ladder
        for ordinal in range(2, count + 1):
            ladder = append_rung(
                ladder,
                rung_id=f"JACOB-{ordinal:04d}",
                label=f"Degrau descoberto {ordinal}",
                source_id=f"SOURCE-{ordinal:04d}",
                content=f"Descoberta sustentada do degrau {ordinal}.",
                provenance="TEST_SOURCE",
                rule_applications=rung_rule_applications(f"SOURCE-{ordinal:04d}"),
            )
        return ladder

    def test_first_mark_does_not_prepopulate_the_future_staircase(self):
        self.assertEqual(self.ladder["known_rung_count"], 1)
        self.assertEqual(
            [rung["label"] for rung in self.ladder["rungs"]],
            ["Óvulo fecundado"],
        )
        self.assertEqual(validate_ladder(self.ladder), [])

    def test_ascent_creates_only_the_next_supported_rung(self):
        second = append_rung(
            self.ladder,
            rung_id="JACOB-0002",
            label="Segundo degrau descoberto",
            source_id="SOURCE-0002",
            content="A descoberta sustenta apenas o próximo degrau.",
            provenance="TEST_SOURCE",
            rule_applications=rung_rule_applications("SOURCE-0002"),
        )
        self.assertEqual(second["known_rung_count"], 2)
        self.assertEqual(second["current_rung_id"], "JACOB-0002")
        with self.assertRaises(ValueError):
            append_rung(
                second,
                rung_id="JACOB-0004",
                label="Salto não autorizado",
                source_id="SOURCE-0004",
                content="Não pode saltar o terceiro degrau.",
                provenance="TEST_SOURCE",
                rule_applications=rung_rule_applications("SOURCE-0004"),
            )

    def test_descending_revisit_appends_a_layer_without_lowering_frontier(self):
        ladder = self.ascend_to(3)
        original_first_rung = deepcopy(ladder["rungs"][0])
        revisited = enrich_rung(
            ladder,
            rung_id="JACOB-0001",
            content="Nova compreensão revelada ao retornar ao primeiro degrau.",
            provenance="CURRENT_REVISIT",
            pass_type="REVISIT",
            direction="DESCENDING",
            axis_additions={"depth": "Nova camada de profundidade descoberta no retorno."},
        )
        first = revisited["rungs"][0]
        self.assertEqual(first["layers"][0], original_first_rung["layers"][0])
        self.assertEqual(len(first["layers"]), len(original_first_rung["layers"]) + 1)
        self.assertEqual(first["layers"][-1]["direction"], "DESCENDING")
        self.assertEqual(revisited["current_rung_id"], "JACOB-0003")
        self.assertEqual(revisited["known_rung_count"], 3)
        self.assertEqual(validate_ladder(revisited), [])

    def test_one_pass_can_expand_one_relevant_axis_without_forcing_a_360_sweep(self):
        before = self.ladder["rungs"][0]["axes"]
        updated = enrich_rung(
            self.ladder,
            rung_id="JACOB-0001",
            content="Esta passagem revelou uma camada específica.",
            provenance="CURRENT_REVISIT",
            direction="ASCENDING",
            axis_additions={"depth": "Profundidade ampliada nesta passagem."},
        )
        after = updated["rungs"][0]["axes"]
        self.assertEqual(len(after["height"]), len(before["height"]))
        self.assertEqual(len(after["length"]), len(before["length"]))
        self.assertEqual(len(after["depth"]), len(before["depth"]) + 1)
        self.assertEqual(validate_ladder(updated), [])

    def test_3d_model_definitions_expand_append_only(self):
        expanded = expand_space_time_model(
            self.ladder,
            definition=(
                "Nova camada: altura, comprimento e profundidade são eixos "
                "cujas próprias definições permanecem expansíveis."
            ),
            provenance="USER_INSIGHT_2026-12-25",
        )
        self.assertEqual(len(expanded["space_time_model_layers"]), 2)
        self.assertEqual(len(self.ladder["space_time_model_layers"]), 1)
        self.assertEqual(
            expanded["space_time_model_layers"][0],
            self.ladder["space_time_model_layers"][0],
        )

    def test_rejects_unknown_traversal_direction(self):
        with self.assertRaises(ValueError):
            enrich_rung(
                self.ladder,
                rung_id="JACOB-0001",
                content="Direção inválida não pode entrar no histórico.",
                provenance="TEST",
                direction="SIDEWAYS",
            )

    def test_catalyst_remains_a_testable_hypothesis_not_a_declared_fact(self):
        catalyst = self.ladder["catalyst_hypotheses"][0]
        self.assertEqual(catalyst["epistemic_status"], "HYPOTHESIS_OPEN")
        self.assertEqual(catalyst["validation_status"], "NOT_TESTED")


if __name__ == "__main__":
    unittest.main()
