import base64,json,unittest
from copy import deepcopy
from ccro_cycle.matrix_cycles import _digest,snapshot_digest,make_fact
from ccro_cycle.matrix_initial_pilot import source_fixture_facts,run_matrix_initial_positions
from ccro_cycle.matrix_continuation_pilot import run_matrix_continuation
from ccro_cycle.matrix_local_fruit import record_initial_matrix_local_fruit
from ccro_cycle.matrix_cross_audit_pilot import run_matrix_cross_audit

class MatrixCrossAuditTests(unittest.TestCase):
    def setUp(self):
        self.state={"facts":source_fixture_facts(),"interpretations":[],"links":[],"cursor":{"position":1,"step_id":"matrix-initial-local","offset":0}}
        self.refs={k:"matrix-pilot:"+k for k in ("F1.E","F1.M","P1.1")}
        initial=run_matrix_initial_positions(self.state,fact_refs=self.refs)
        self.prior=run_matrix_continuation(self.state,fact_refs=self.refs,initial_receipt=initial)
        recorded=record_initial_matrix_local_fruit(self.state,fact_refs=self.refs)
        self.recorded=recorded["state"];self.fruit_id=recorded["summary"]["fruit_id"]

    def audit(self,state=None,prior=None,fruit_id=None,expected=None):
        state=self.recorded if state is None else state
        return run_matrix_cross_audit(state,fact_refs=self.refs,continuation_receipt=self.prior if prior is None else prior,prior_fruit_id=self.fruit_id if fruit_id is None else fruit_id,expected_recorded_snapshot_sha256=snapshot_digest(state) if expected is None else expected)

    def test_distinct_three_local_audits_bound_to_registered_fruit(self):
        old=deepcopy(self.recorded);base=deepcopy(self.state)
        r=self.audit()
        self.assertEqual(r["executed_positions"],[10,11,12])
        self.assertEqual(r["unexecuted_positions"],list(range(13,28)))
        bound=r["registered_predecessor"]
        self.assertEqual(bound["prior_fruit_id"],self.fruit_id)
        self.assertTrue(bound["phase_bytes_verified"])
        self.assertEqual(bound["registered_snapshot_sha256"],snapshot_digest(old))
        self.assertEqual(bound["source_snapshot_sha256"],snapshot_digest(base))
        p10,p11,p12=r["position_receipts"]
        self.assertEqual(p10["proof"]["registered_predecessor"],bound)
        self.assertEqual(len(p10["proof"]["source_links"]),5)
        self.assertEqual([s["id"] for s in p10["proof"]["declared_source_fruits"]],["FRUIT-PRIMARY-BS","FRUIT-PRIMARY-VL"])
        self.assertFalse(any(s["native_fruit_verified"] for s in p10["proof"]["declared_source_fruits"]))
        self.assertEqual(p11["proof"]["true_cross_measures_state"],"LACUNA")
        self.assertEqual(len(p11["proof"]["local_counts_recomputed"]),4)
        self.assertEqual(len(p12["proof"]["verified_prior_position_chain"]),9)
        self.assertTrue(p12["proof"]["prior_raw_reconstruction_rechecked"])
        self.assertEqual(p12["proof"]["real_owner_consent_state"],"LACUNA")
        self.assertFalse(r["new_sandhi_registered"])
        self.assertEqual(old,self.recorded)
        self.assertEqual(base,self.state)
        self.assertEqual(r["cross_audit_receipt_sha256"],self.audit()["cross_audit_receipt_sha256"])
        self.assertEqual(r["observed_timing"]["cross_audit_receipt_sha256"],r["cross_audit_receipt_sha256"])

    def test_bare_receipt_wrong_predecessor_and_extra_suffix_fail(self):
        with self.assertRaisesRegex(ValueError,"CROSS_REGISTERED_PREDECESSOR_REQUIRED"):self.audit(state=self.state)
        with self.assertRaisesRegex(ValueError,"CROSS_REGISTERED_PREDECESSOR_REQUIRED"):self.audit(fruit_id="unknown")
        with self.assertRaisesRegex(ValueError,"CROSS_REGISTERED_SNAPSHOT_MISMATCH"):self.audit(expected="0"*64)
        extra=deepcopy(self.recorded);extra["facts"].append(make_fact("extra",b"unrelated suffix","extra"))
        before=deepcopy(extra)
        with self.assertRaisesRegex(ValueError,"CROSS_PREDECESSOR_SUFFIX_REQUIRED"):self.audit(state=extra)
        self.assertEqual(extra,before)

    def test_changed_prior_and_timing_rejected(self):
        bad=deepcopy(self.prior);bad["native_manifestation_verified"]=True
        with self.assertRaises(ValueError):self.audit(prior=bad)
        bad=deepcopy(self.prior);bad["observed_timing"]["value"]+=1
        with self.assertRaises(ValueError):self.audit(prior=bad)

    def test_prior_timing_is_not_external_attestation_even_rehashed(self):
        old=deepcopy(self.prior);old["observed_timing"]["value"]=1
        old["observed_timing"]["measurement_sha256"]=_digest({k:v for k,v in old["observed_timing"].items() if k!="measurement_sha256"})
        result=self.audit(prior=old)
        self.assertFalse(result["position_receipts"][1]["proof"]["timing_equality_claim"])
        self.assertEqual(result["position_receipts"][1]["proof"]["true_cross_measures_state"],"LACUNA")

    def test_rehashed_tampered_phase_and_fruit_receipt_rejected(self):
        state=deepcopy(self.recorded)
        old=state["facts"][-4];phase=json.loads(base64.b64decode(old["raw_b64"]))
        phase["position_receipts"][0]["state"]="LACUNA"
        raw=json.dumps(phase,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()
        changed=make_fact(old["id"],raw,old["tension_signature"]);state["facts"][-4]=changed
        oldfruit=state["facts"][-1];fruit=json.loads(base64.b64decode(oldfruit["raw_b64"]))
        fruit["phases"][0]["evidence_sha256"]=changed["sha256"]
        fruit["record_sha256"]=_digest({k:v for k,v in fruit.items() if k!="record_sha256"})
        raw=json.dumps(fruit,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()
        state["facts"][-1]=make_fact(oldfruit["id"],raw,oldfruit["tension_signature"])
        before=deepcopy(state)
        with self.assertRaisesRegex(ValueError,"CROSS_PREDECESSOR_PHASE_BYTES_MISMATCH"):self.audit(state=state)
        self.assertEqual(state,before)

if __name__=="__main__":unittest.main()
