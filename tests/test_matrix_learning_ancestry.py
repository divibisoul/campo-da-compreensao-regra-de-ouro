import unittest
from copy import deepcopy
from ccro_cycle.matrix_learning_ancestry import (describe_declared_ancestry,
    record_ancestral_source_pilots,review_prospective_inheritance,DATA,CS)
from ccro_cycle.matrix_cycles import snapshot_digest,make_fact
from ccro_cycle.matrix_initial_pilot import _canonical
from ccro_cycle.genealogy_graph import load_genealogy_graph
from ccro_cycle.sandhi_fruit import _read_prior

class AncestralReviewTests(unittest.TestCase):
    def test_declaration_and_two_actual_local_source_fruits(self):
        anchor=next(r for r in load_genealogy_graph()["nodes"] if r["id"]=="DF-F04")
        original={"facts":[make_fact("ancestral-source-anchor",_canonical(anchor),"HISTORICAL_SOURCE_RECORD")],
                  "interpretations":[],"links":[],
                  "cursor":{"position":1,"step_id":"discipline-source-local","offset":0}}
        before=deepcopy(original)
        desc=describe_declared_ancestry()
        self.assertEqual([p["identity"] for p in desc["parents"]],[DATA,CS])
        self.assertEqual(len(desc["declared_links"]),4)
        self.assertFalse(desc["historical_generation_verified"])
        self.assertEqual(desc["engineering_identity_preserved"],"SANDHI-ENG")
        result=record_ancestral_source_pilots(original)
        self.assertEqual(original,before)
        self.assertEqual(len(result["state"]["facts"]),17)
        self.assertEqual(len(_read_prior(result["state"])),2)
        self.assertEqual(len({p["fruit_id"] for p in result["source_fruits"]}),2)
        self.assertTrue(result["source_fruits"][0]["phase_observations"][2]["removed_source_rejected"])
        self.assertTrue(result["source_fruits"][1]["phase_observations"][2]["reverse_order_rejected"])
        review=review_prospective_inheritance(original,result["state"])
        self.assertEqual(len(review["candidate_attributes"]),4)
        self.assertFalse(review["attributes_added"] or review["herdada"] or review["canonical_promotion"])
        self.assertEqual(len({p["source_fruit_id"] for p in review["candidate_attributes"]}),2)
        bad=deepcopy(result["state"]);bad["facts"].pop()
        with self.assertRaisesRegex(ValueError,"ANCESTRAL_PROOF_MISSING_OR_CHANGED"):
            review_prospective_inheritance(original,bad)
        with self.assertRaisesRegex(ValueError,"ANCESTRAL_PROOF_MISSING_OR_CHANGED"):
            review_prospective_inheritance(original,original)
        with self.assertRaisesRegex(ValueError,"ANCESTRAL_SOURCE_ALREADY_RECORDED"):
            record_ancestral_source_pilots(result["state"])
        print({"scope":"LOCAL_ANCESTRAL_SOURCE_PILOTS","source_fruits":result["source_fruits"],
               "review_sha256":review["review_sha256"],"candidate_attributes":review["candidate_attributes"],
               "recorded_snapshot_sha256":snapshot_digest(result["state"]),"herdada":False})
