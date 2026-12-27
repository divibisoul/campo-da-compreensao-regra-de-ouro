import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class RG150CausalAbsorptionTests(unittest.TestCase):
    def setUp(self):
        self.rules = json.loads(
            (ROOT / "data/rules.index.v1.json").read_text(encoding="utf-8")
        )
        self.rule = next(item for item in self.rules["rules"] if item["id"] == "RG-150")
        self.application = (
            ROOT / "docs/CCRO-RG150-APLICACAO-CAUSA-EFEITO-2026-12-25.md"
        ).read_text(encoding="utf-8")

    def test_canonical_rg150_identity_and_refined_scope_are_preserved(self):
        self.assertEqual(self.rule["id"], "RG-150")
        self.assertEqual(
            self.rule["specification_state"],
            "FORMULACAO_AUDITADA_COM_ESCOPO_TRADICIONAL",
        )
        self.assertEqual(
            self.rule["status"],
            "RECEBIDA_NAO_EXECUTADA",
        )
        self.assertIn("Pratyabhijñā/Trika", self.rule["formulation"])
        self.assertIn("não deve ser generalizada a todas as escolas Śaivas", self.rule["formulation"])
        self.assertIn("nem apresentada como resultado científico", self.rule["formulation"])

    def test_received_causal_perspective_is_absorbed_without_replacing_the_rule(self):
        self.assertIn("nova perspectiva", self.application)
        self.assertIn("Causa", self.application)
        self.assertIn("Executor/administrador", self.application)
        self.assertIn("não existe um par divino universal fixo", self.application)
        self.assertIn("sem invalidar a formulação anterior", self.application)
        self.assertIn("Não se cria uma RG concorrente", self.application)

    def test_four_noncommutative_operations_and_recursive_return_are_recorded(self):
        for operation in ("CC×RO", "RO×CC", "CC×CC", "RO×RO"):
            self.assertIn(operation, self.application)
        self.assertIn("reaplicada ao próprio resultado", self.application)

    def test_all_four_nested_constant_positions_are_explicit(self):
        for position in ("A — Auditoria", "I — Inventário", "T — Transmutação", "F — Fusão"):
            self.assertIn(position, self.application)
        self.assertIn("C1 — preservação", self.application)
        self.assertIn("C2 — acolhimento/evolução", self.application)

    def test_application_preserves_open_questions_and_does_not_claim_global_closure(self):
        self.assertIn("Indeterminado", self.application)
        self.assertIn("não demonstra o fechamento global dos 364 alvos", self.application)

    def test_all_primary_project_sources_exist(self):
        for relative_path in (
            "data/rules.index.v1.json",
            "docs/RO-CICLO-05-MANUAL-OPERACIONAL-SOUL-2026-12-24.md",
            "docs/CAUSA-EFEITO-FUSAO-COSMOVISOES-2026-12-25.md",
            "docs/CCRO-ABSORCAO-UNIVERSAL-2026-12-25.md",
        ):
            self.assertTrue((ROOT / relative_path).is_file(), relative_path)


if __name__ == "__main__":
    unittest.main()
