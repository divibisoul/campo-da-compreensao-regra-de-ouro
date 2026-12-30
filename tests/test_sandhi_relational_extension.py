import json
import unittest
from pathlib import Path
from ccro_cycle.genealogy_graph import load_genealogy_graph, validate_genealogy_graph

class SandhiRelationalExtensionTests(unittest.TestCase):
    def test_unverified_extension_cannot_pass(self):
        graph = load_genealogy_graph()
        graph["sandhi_relational_extension"] = {"source": "unverified", "stops": []}
        self.assertFalse(validate_genealogy_graph(graph)["valid"])

    def test_three_conflicts_stop_without_forced_resolution(self):
        from ccro_cycle.genealogy_graph import s4_review_priority
        g = load_genealogy_graph()
        s = g["sandhi_relational_extension"]["stops"]
        self.assertEqual(set(s), {"LAW-RELATIONAL-001", "MECH-CCRO-RECURSIVE-001", "MECH-FRUIT-001"})
        self.assertEqual(s["LAW-RELATIONAL-001"]["criterio_desempate_S4"]["decision"], "STOP_EQUAL_PRIORITY")
        self.assertFalse(s["LAW-RELATIONAL-001"]["criterio_desempate_S4"]["authorized"])
        for k in ("MECH-CCRO-RECURSIVE-001", "MECH-FRUIT-001"):
            self.assertEqual(s[k]["criterio_desempate_S4"]["decision"], "STOP_UNMAPPED_LEVEL")
        self.assertEqual(s4_review_priority(["OPTIMIZATION","FOUNDATION"])["preferred_index"], 1)
        self.assertFalse(s4_review_priority(["OPTIMIZATION","FOUNDATION"])["authorized"])
        self.assertIsNone(s4_review_priority(["LAW","LAW","OPTIMIZATION"])["preferred_index"])
        self.assertFalse(s4_review_priority(["FOUNDATION","UNKNOWN"])["authorized"])
        for value in ([], ["LAW"], ["LAW", {}], None):
            with self.assertRaises(ValueError):
                s4_review_priority(value)

    def test_reconstruction_and_retroactive_frontier(self):
        from ccro_cycle.genealogy_graph import _impact_digest
        g = load_genealogy_graph()
        actual = g["sandhi_relational_extension"]["stops"]
        rows = g["relational_lineage_reconciliation"]["rows"]
        all_affected = set()
        for k, v in actual.items():
            self.assertEqual(v["hash_factual_imutavel"], _impact_digest(rows[k]))
            self.assertEqual(v["fato_bruto"], rows[k])
            self.assertEqual(v["promocao"], "BLOCKED_REVIEW_REQUIRED")
            self.assertEqual(set(v["fruto_dual"]), {"preventivo","generativo"})
            self.assertEqual(len(v["dual_par"]["variantes"]), 2)
            self.assertTrue(v["reopen_trigger"]["events"])
            all_affected.update(v["conexoes_rede"]["descendentes"] + v["conexoes_rede"]["internos"])
        self.assertEqual(len(all_affected), 56)
        self.assertTrue(validate_genealogy_graph(g)["valid"])

    def test_forged_promotion_and_digests_rejected(self):
        from ccro_cycle.genealogy_graph import validate_sandhi_extension
        for field, value in (("promocao","AUTHORIZED"),("hash_factual_imutavel","f"*64),
                             ("dual_par",{"polo_a":"only"}),("fruto_dual",{"generativo":"claim"}),
                             ("reopen_trigger",{})):
            graph=load_genealogy_graph()
            graph["sandhi_relational_extension"]["stops"]["LAW-RELATIONAL-001"][field]=value
            self.assertTrue(validate_sandhi_extension(graph), field)

    def test_source_and_variant_projection_cannot_disappear(self):
        from ccro_cycle.genealogy_graph import validate_sandhi_extension
        g=load_genealogy_graph()
        g["sandhi_relational_extension"]["source"]["source_text"]+=" "
        self.assertTrue(validate_sandhi_extension(g))
        g=load_genealogy_graph()
        g["edges"].remove(next(e for e in g["edges"] if e["id"].startswith("SANDHI-20261230-")))
        self.assertFalse(validate_genealogy_graph(g)["valid"])
        g=load_genealogy_graph()
        del g["sandhi_relational_extension"]
        self.assertFalse(validate_genealogy_graph(g)["valid"])
        g["nodes"]=[n for n in g["nodes"] if not n["id"].startswith("SANDHI-20261230-")]
        g["edges"]=[e for e in g["edges"] if not e["id"].startswith("SANDHI-20261230-")]
        self.assertTrue(validate_sandhi_extension(g,required=True))
        self.assertEqual(validate_sandhi_extension(g),[])

    def test_received_topics_do_not_promote_analogy_or_collapse_counts(self):
        g=load_genealogy_graph()
        record=g["sandhi_relational_extension"]
        for k in ("PAI","FILHO","ESPIRITO","QUANTICO","ESPELHO","YINYANG"):
            self.assertEqual(record["topics"][k]["state"],"HIP/CA")
        self.assertEqual(record["topics"]["CADEIA7"]["state"],"LACUNA")
        self.assertEqual(record["topics"]["RG03"]["state"],"LACUNA")
        self.assertEqual(record["topics"]["RG146"]["state"],"PROJETADO")
        self.assertEqual(len(record["crosses"]),14)
        self.assertFalse(any(n["status"] in ("TESTED","OBSERVED") for n in g["nodes"]
                             if n["id"].startswith("SANDHI-20261230-")))

    def test_current_cumulative_preflight_consumes_sandhi(self):
        from ccro_cycle.engine_v2 import inspect_cumulative_governance
        r=inspect_cumulative_governance()
        self.assertEqual(r["status"],"PASS",r["findings"])
        self.assertFalse(r["semantic_execution"])
        self.assertTrue(r["artifacts"]["genealogy"]["validation"]["valid"])

    def test_existing_manifestation_gate_stops_disputed_identity_and_dependents(self):
        from ccro_cycle.manifestation import create_capability_record, assess_manifestation
        for identity in ("LAW-RELATIONAL-001","RULE-RELATION-THIRD-TERM-001",
                         "LIN-20261230-REC-LAW-RELATIONAL-001-VAR-452f2075a7d7c9ca"):
            r=create_capability_record(rule_id=identity, rule_statement="candidate", purpose="test")
            outcome=assess_manifestation(r)
            self.assertEqual(outcome["state"],"BLOQUEADA",identity)
            self.assertFalse(outcome["capability_claim_allowed"])
            self.assertIn("SANDHI_PROMOTION_STOP",outcome["findings"])
            self.assertIn("LAW-RELATIONAL-001",outcome["sandhi_review"]["conflicts"])
        r=create_capability_record(rule_id="UNRELATED-TEST",rule_statement="candidate",purpose="test")
        self.assertEqual(assess_manifestation(r)["state"],"FORMULADA")

    def test_sandhi_guard_normalizes_existing_id_contract_and_rejects_missing_record(self):
        from unittest.mock import patch
        from ccro_cycle.manifestation import create_capability_record, assess_manifestation
        r=create_capability_record(rule_id="OTHER",rule_statement="candidate",purpose="test")
        r["governed_elements"]=[{"kind":"LAW","id":" LAW-RELATIONAL-001 "}]
        self.assertEqual(assess_manifestation(r)["state"],"BLOQUEADA")
        g=load_genealogy_graph()
        del g["sandhi_relational_extension"]
        r=create_capability_record(rule_id="UNRELATED",rule_statement="candidate",purpose="test")
        with patch("ccro_cycle.genealogy_graph.load_genealogy_graph",return_value=g):
            self.assertEqual(assess_manifestation(r)["sandhi_review"]["decision"],"STOP_INVALID_GENEALOGY")
