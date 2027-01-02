import json
import unittest
from copy import deepcopy
from ccro_cycle.matrix_cycles import _digest,snapshot_digest
from ccro_cycle.matrix_initial_pilot import source_fixture_facts,run_matrix_initial_positions
from ccro_cycle.matrix_continuation_pilot import run_matrix_continuation
from ccro_cycle.matrix_local_fruit import record_initial_matrix_local_fruit
from ccro_cycle.matrix_cross_audit_pilot import run_matrix_cross_audit
from ccro_cycle.matrix_learning_pair_review import (describe_matrix_learning_pair,review_matrix_learning_repair,_review_reciprocal_plan,SCHEMA,KINDS,PHASES,IDENTITY,MACHINE,N07_CATALOG_HEAD)

class MatrixLearningPairTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        raw={"facts":source_fixture_facts(),"interpretations":[],"links":[],"cursor":{"position":1,"step_id":"matrix-initial-local","offset":0}}
        cls.refs={k:"matrix-pilot:"+k for k in ("F1.E","F1.M","P1.1")}
        initial=run_matrix_initial_positions(raw,fact_refs=cls.refs)
        cls.prior=run_matrix_continuation(raw,fact_refs=cls.refs,initial_receipt=initial)
        recorded=record_initial_matrix_local_fruit(raw,fact_refs=cls.refs)
        cls.state=recorded["state"];cls.fruit_id=recorded["summary"]["fruit_id"]
        cls.snapshot=snapshot_digest(cls.state)
        audit=run_matrix_cross_audit(cls.state,fact_refs=cls.refs,continuation_receipt=cls.prior,prior_fruit_id=cls.fruit_id,expected_recorded_snapshot_sha256=cls.snapshot)
        cls.context=describe_matrix_learning_pair()
        cls.context["participants"][0]["evidence"]={"kind":"REGISTERED_MATRIX_LOCAL_FRUIT",**audit["registered_predecessor"]}
        cls.context["participants"][1]["evidence"]=cls.context["machine_independent_source"]

    def proposal(self):
        context=deepcopy(self.context);participants=context["participants"]
        refs={p["identity"]:[next(r["id"] for r in p["fplr_refs"] if r["kind"]==kind) for kind in KINDS] for p in participants}
        def bind(p):return {"identity":p["identity"],"fplr_refs":list(refs[p["identity"]])}
        sides=[{**bind(p),"owner":p["owner"],"change":"Investigate scoped reciprocal repair "+p["identity"],"expected_consequence":"Propose evidence-bound continuity, not effect","evidence":p["evidence"],"native_effect_state":"LACUNA","attribute_delta":{"prior_record_sha256":p["attribute_predecessor_sha256"],"dimension":"LOCAL_STRUCTURAL","candidate_additions":[],"state":"LACUNA"}} for p in participants]
        directions=[{**d,"fplr_by_side":[bind(p) for p in participants],"intended_impact":"Preserve both identities while testing reciprocal repair"} for d in context["directions"]]
        phases=[{"phase":phase,"actions":[{**bind(p),"action":"Examine "+phase+" scope for "+p["identity"],"intended_impact":"Preserve source and investigate missing evidence"} for p in participants]} for phase in PHASES]
        sides[0]["attribute_delta"]["candidate_additions"]=[{"name":"candidate-contextual-observation","fplr_refs":list(refs[IDENTITY])}]
        return {"schema":SCHEMA,"pair_ref":context["pair_ref"],"proposal_id":"fixture-reciprocal-repair","sides":sides,"directions":directions,"phases":phases,"genealogy":context["genealogy"],"generation_parent_ids":[]}

    def test_exact_pair_audit_independent_machine_scope(self):
        audit=describe_matrix_learning_pair()
        self.assertEqual([p["identity"] for p in audit["participants"]],[IDENTITY,MACHINE])
        self.assertEqual([len(p["fplr_refs"]) for p in audit["participants"]],[33,4])
        self.assertTrue(all(p["individual_pole_fplr_state"]=="LACUNA" for p in audit["participants"]))
        self.assertEqual(audit["machine_independent_source"]["source"]["head"],N07_CATALOG_HEAD)
        self.assertFalse(audit["pair_fruit_generated"])
        self.assertEqual(audit["operator_self_and_cross_review"],["CCxCC","ROxRO","CCxRO","ROxCC"])
        self.assertEqual([(d["investigator"],d["mine"]) for d in audit["directions"]],[(IDENTITY,MACHINE),(MACHINE,IDENTITY)])

    def test_actual_both_side_read_only_plan_not_operational_approval(self):
        before=deepcopy(self.state);proposal=self.proposal();original=deepcopy(proposal)
        out=review_matrix_learning_repair(self.state,fact_refs=self.refs,continuation_receipt=self.prior,prior_fruit_id=self.fruit_id,expected_recorded_snapshot_sha256=self.snapshot,request=proposal)
        self.assertTrue(out["review"]["structural_review_valid"])
        self.assertFalse(out["review"]["operational_approval"])
        self.assertEqual(out["state"],"LACUNA")
        self.assertFalse(out["training_authorized"]);self.assertFalse(out["automatic_mutation"])
        self.assertFalse(out["attribute_review"]["attributes_added"])
        self.assertTrue(out["attribute_review"]["prior_records_preserved"])
        self.assertEqual(out["pair_repair_plan_sha256"],_digest(out["pair_repair_plan"]))
        self.assertEqual(out["learning_context"]["pair_repair_plan_sha256"],out["pair_repair_plan_sha256"])
        self.assertEqual(out["learning_context"]["prior_local_fruit_id"],self.fruit_id)
        self.assertEqual(out["learning_context"]["pair_ref"],proposal["pair_ref"])
        self.assertEqual(out["learning_context_sha256"],_digest(out["learning_context"]))
        self.assertEqual(out["repair_review_sha256"],_digest({k:v for k,v in out.items() if k!="repair_review_sha256"}))
        self.assertEqual(self.state,before);self.assertEqual(proposal,original)
        print(json.dumps({"repair_review_sha256":out["repair_review_sha256"],"pair_repair_plan_sha256":out["pair_repair_plan_sha256"],"learning_context_sha256":out["learning_context_sha256"],"learning_context":out["learning_context"],"native_effect_state":out["review"]["joint_native_effect_state"]},ensure_ascii=True,sort_keys=True,separators=(",",":")))

    def test_asymmetry_false_genesis_reverse_and_false_effect_reject(self):
        for change in ("one_side","direction_missing","reverse_cause","genesis","cohort","fake_effect","wrong_owner","wrong_source","roles_swapped"):
            with self.subTest(change=change):
                p=self.proposal()
                if change=="one_side":p["sides"].pop()
                if change=="direction_missing":p["directions"].pop()
                if change=="reverse_cause":p["directions"][1]["kind"]="CAUSAL_GENERATION"
                if change=="genesis":p["generation_parent_ids"]=[MACHINE,IDENTITY]
                if change=="cohort":p["genealogy"]["CONTEMPORARY"]={"state":"REAL","refs":[self.fruit_id]}
                if change=="fake_effect":p["sides"][1]["native_effect_state"]="REAL"
                if change=="wrong_owner":p["sides"][1]["owner"]="SARA"
                if change=="wrong_source":p["sides"][1]["evidence"]["source"]["head"]="0"*40
                if change=="roles_swapped":p["directions"][0]["investigator"],p["directions"][0]["mine"]=p["directions"][0]["mine"],p["directions"][0]["investigator"]
                with self.assertRaises(ValueError):_review_reciprocal_plan(self.context,p)

    def test_each_phase_direction_and_attribute_retains_typed_genealogy(self):
        for change in ("direction_no_target","direction_wrong_kind","phase_no_machine","phase_no_fplr","phase_no_impact","attribute_wrong_prior","attribute_fake_promotion","attribute_duplicate","attribute_wrong_ref"):
            with self.subTest(change=change):
                p=self.proposal()
                if change=="direction_no_target":p["directions"][0]["fplr_by_side"].pop()
                if change=="direction_wrong_kind":p["directions"][1]["fplr_by_side"][1]["fplr_refs"][0]="F1.E"
                if change=="phase_no_machine":p["phases"][0]["actions"].pop()
                if change=="phase_no_fplr":p["phases"][1]["actions"][1]["fplr_refs"]=[]
                if change=="phase_no_impact":p["phases"][2]["actions"][0]["intended_impact"]=""
                if change=="attribute_wrong_prior":p["sides"][0]["attribute_delta"]["prior_record_sha256"]="0"*64
                if change=="attribute_fake_promotion":p["sides"][0]["attribute_delta"]["state"]="HERDADA"
                if change=="attribute_duplicate":p["sides"][0]["attribute_delta"]["candidate_additions"]*=2
                if change=="attribute_wrong_ref":p["sides"][0]["attribute_delta"]["candidate_additions"][0]["fplr_refs"][0]="SANDHI-NATIVE-CANDIDATE:N07:F"
                with self.assertRaises(ValueError):_review_reciprocal_plan(self.context,p)
        bad_context=deepcopy(self.context)
        bad_context["directions"][0]["mine"]=IDENTITY
        with self.assertRaises(ValueError):_review_reciprocal_plan(bad_context,self.proposal())

if __name__=="__main__":unittest.main()
