import unittest
from copy import deepcopy
from importlib.resources import files
from unittest.mock import patch

from ccro_cycle.matrix_sandhi_identity import describe_matrix_sandhi_identity,validate_matrix_sandhi_identity
from ccro_cycle.matrix_cycles import load_cycle_foundations
from ccro_cycle.genealogy_graph import load_genealogy_graph

class MatrixSandhiIdentityTests(unittest.TestCase):
    def test_projection_uses_existing_identity_and_all_sources(self):
        a=describe_matrix_sandhi_identity()
        self.assertEqual(a["identity"],"CCRO-27-POSITION-UNIFIED-001")
        self.assertEqual(a["version"],1)
        self.assertEqual(a["poles"],["PURUSHA_CONSTITUTION","PRAKRITI_MANIFESTATION"])
        self.assertEqual([x["positions"] for x in a["cycles"]],[list(range(1,10)),list(range(10,19)),list(range(19,28))])
        refs=[x for c in a["cycles"] for x in c["fplr_refs"]]
        self.assertEqual(len(refs),33)
        self.assertEqual(len({r["id"] for r in refs}),33)
        self.assertEqual(a["preflight"]["verified_chain_count"],2)
        self.assertEqual(len(a["relationships"]),3)
        self.assertEqual(a["state"],"LACUNA")
        self.assertFalse(a["canonical_promotion"])
        self.assertFalse(a["native_manifestation_verified"])
        self.assertTrue(validate_matrix_sandhi_identity(a)["valid"])
        self.assertEqual(a,describe_matrix_sandhi_identity())

    def test_falsified_identity_and_duplicate_and_promotion(self):
        a=describe_matrix_sandhi_identity()
        for change in ("duplicate","promote","wrongid","causal","wrongtype","changed_digest"):
            with self.subTest(change=change):
                b=deepcopy(a)
                if change=="duplicate":b["cycles"][0]["fplr_refs"][1]=b["cycles"][0]["fplr_refs"][0]
                if change=="promote":b["canonical_promotion"]=True
                if change=="wrongid":b["identity"]="NEW-MATRIX"
                if change=="causal":b["relationships"][0]["causal_generation_verified"]=True
                if change=="wrongtype":b["version"]=True
                if change=="changed_digest":b["cycles"][0]["fplr_refs"][0]["record_sha256"]="0"*64
                self.assertFalse(validate_matrix_sandhi_identity(b)["valid"])

    def test_actual_source_drift_and_graph_chain_rejected(self):
        model=load_cycle_foundations();model["cycles"][0]["foundations"][0]["id"]="forged"
        with patch("ccro_cycle.matrix_sandhi_identity.load_cycle_foundations",return_value=model):
            with self.assertRaises(ValueError):describe_matrix_sandhi_identity()
        graph=load_genealogy_graph()
        graph["nodes"]=[x for x in graph["nodes"] if x["id"]!="MECH-MATRIX-FPLR-PREFLIGHT-20261229"]
        with patch("ccro_cycle.matrix_sandhi_identity.load_genealogy_graph",return_value=graph):
            with self.assertRaises(ValueError):describe_matrix_sandhi_identity()

    def test_original_bytes_unchanged_and_definitions_not_duplicated(self):
        names=["ccro-27-position-matrix.v1.json","ccro-matrix-cycles.v1.json","ccro-matrix-fusion.v1.json"]
        before=[files("ccro_cycle.data").joinpath(n).read_bytes() for n in names]
        result=describe_matrix_sandhi_identity()
        self.assertEqual(before,[files("ccro_cycle.data").joinpath(n).read_bytes() for n in names])
        self.assertTrue(all("definition" not in r for c in result["cycles"] for r in c["fplr_refs"]))
        self.assertEqual(result["return_edge"],[27,"1_PRIME"])
        self.assertEqual([r["later_ref"] for r in result["conflict_reviews"]],["SANDHI-NETWORK:L3","SANDHI-NETWORK:R6"])
        self.assertFalse(result["record_mutated"])
