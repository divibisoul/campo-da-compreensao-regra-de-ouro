import unittest
from copy import deepcopy
from src.ccro_cycle.rung_ladder import create_ladder, append_rung, enrich_rung, expand_space_time_model, validate_ladder

class RungLadderTests(unittest.TestCase):
    def setUp(self):
        self.ladder = create_ladder(
            source_id="USER-MATERIAL-2026-12-25",
            source_text="A escada começa no óvulo fecundado; primeiro degrau simbólico.",
            provenance="USER_SUPPLIED_CURRENT_CONVERSATION",
        )

    def test_starts_with_only_the_known_first_rung(self):
        self.assertEqual(self.ladder["known_rung_count"], 1)
        self.assertEqual(self.ladder["rungs"][0]["label"], "Óvulo fecundado")
        self.assertEqual(validate_ladder(self.ladder), [])

    def test_revisit_appends_without_erasing_and_does_not_reverse_frontier(self):
        advanced = append_rung(self.ladder, rung_id="JACOB-0002", label="Próximo degrau descoberto",
                               source_id="SRC-02", content="Conteúdo recebido para o próximo degrau.", provenance="SOURCE")
        before = deepcopy(advanced["rungs"][0])
        revisited = enrich_rung(advanced, rung_id="JACOB-0001", content="Nova camada retrospectiva.",
                                provenance="CURRENT_REVISIT", axis_additions={"depth":"Nova camada de profundidade."})
        self.assertEqual(revisited["rungs"][0]["layers"][0], before["layers"][0])
        self.assertEqual(len(revisited["rungs"][0]["layers"]), 2)
        self.assertEqual(revisited["current_rung_id"], "JACOB-0002")
        self.assertEqual(revisited["known_rung_count"], 2)
        self.assertEqual(validate_ladder(revisited), [])

    def test_only_one_next_rung_can_be_appended(self):
        with self.assertRaises(ValueError):
            append_rung(self.ladder, rung_id="JACOB-0003", label="Pular degrau", source_id="S", content="x", provenance="S")
        with self.assertRaises(ValueError):
            append_rung(self.ladder, rung_id="JACOB-0001", label="Duplicado", source_id="S", content="x", provenance="S")

    def test_3d_definitions_are_append_only_and_expandable(self):
        expanded = expand_space_time_model(self.ladder, definition="Nova definição relacional de 3D.", provenance="CURRENT_INSIGHT")
        self.assertEqual(len(expanded["space_time_model_layers"]), 2)
        self.assertEqual(len(self.ladder["space_time_model_layers"]), 1)

    def test_axis_additions_reject_unknown_dimensions(self):
        with self.assertRaises(ValueError):
            enrich_rung(self.ladder, rung_id="JACOB-0001", content="x", provenance="S", axis_additions={"width":"not part of current 3D axes"})

if __name__ == "__main__":
    unittest.main()
