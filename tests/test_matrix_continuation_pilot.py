import unittest
from copy import deepcopy
from unittest.mock import patch
from ccro_cycle.matrix_cycles import snapshot_digest,make_fact,_digest
from ccro_cycle.matrix_initial_pilot import source_fixture_facts,run_matrix_initial_positions
from ccro_cycle.matrix_continuation_pilot import run_matrix_continuation,FAULT_CODE

class MatrixContinuationPilotTests(unittest.TestCase):
    def setUp(self):
        self.state={"facts":source_fixture_facts(),"interpretations":[],"links":[],"cursor":{"position":1,"step_id":"matrix-initial-local","offset":0}}
        self.refs={k:"matrix-pilot:"+k for k in ("F1.E","F1.M","P1.1")}
        self.prior=run_matrix_initial_positions(self.state,fact_refs=self.refs)

    def run_continuation(self):
        return run_matrix_continuation(self.state,fact_refs=self.refs,initial_receipt=self.prior)

    def test_actual_distinct_operations_and_preservation(self):
        before=deepcopy(self.state);prior=deepcopy(self.prior)
        result=self.run_continuation()
        self.assertEqual(result["executed_positions"],list(range(4,10)))
        self.assertEqual(result["cumulative_local_structural_positions"],list(range(1,10)))
        self.assertEqual(result["unexecuted_positions"],list(range(10,28)))
        self.assertEqual(result["source_snapshot_sha256"],snapshot_digest(before))
        self.assertEqual(result["initial_receipt"],prior)
        p4,p5,p6,p7,p8,p9=result["position_receipts"]
        self.assertEqual(p4["proof"]["accepted_prior_receipt_sha256"],prior["pilot_receipt_sha256"])
        self.assertFalse(p5["proof"]["external_proportionality_verified"])
        self.assertEqual({m["dimension"] for m in p5["proof"]["measurements"]},{"intensity","depth","cost","fruit"})
        self.assertTrue(p6["proof"]["byte_identical"])
        self.assertEqual(p6["proof"]["reconstructed_count"],len(before["facts"]))
        self.assertEqual(p7["proof"]["negative_observation"]["outcome"],{"accepted":False,"reason":FAULT_CODE})
        self.assertEqual(p8["proof"]["candidate_scope"],"DISPOSABLE_COPY_QUARANTINED")
        self.assertFalse(p8["proof"]["live_cursor_advanced"])
        self.assertEqual(p9["proof"]["behavior"]["matched"],4)
        self.assertFalse(p9["proof"]["historical_defect_corrected"])
        self.assertFalse(result["native_manifestation_verified"])
        self.assertFalse(result["new_sandhi_registered"])
        self.assertEqual(self.state,before)
        self.assertEqual(self.prior,prior)
        timing=result["observed_timing"]
        self.assertGreaterEqual(timing["value"],0)
        self.assertEqual(timing["continuation_receipt_sha256"],result["continuation_receipt_sha256"])
        self.assertEqual(_digest({k:v for k,v in timing.items() if k!="measurement_sha256"}),timing["measurement_sha256"])
        again=self.run_continuation()
        self.assertEqual(result["continuation_receipt_sha256"],again["continuation_receipt_sha256"])

    def test_modified_prior_rejected_and_raw_preserved(self):
        bad=deepcopy(self.prior);bad["native_manifestation_verified"]=True
        before=deepcopy(self.state)
        with self.assertRaisesRegex(ValueError,"CONTINUATION_PRIOR_RECEIPT_MISMATCH"):
            run_matrix_continuation(self.state,fact_refs=self.refs,initial_receipt=bad)
        self.assertEqual(self.state,before)

    def test_bounded_scope_and_no_silent_expansion(self):
        state=deepcopy(self.state)
        state["facts"].extend(make_fact("extra-"+str(i),b"unchanged","extra") for i in range(32))
        with self.assertRaisesRegex(ValueError,"CONTINUATION_LOCAL_SCOPE_BOUND"):
            run_matrix_continuation(state,fact_refs=self.refs,initial_receipt=self.prior)

    def test_negative_guard_regression_blocks_before_quarantine(self):
        # Inject an intentionally defective guard to test the anti-false-pass check.
        before=deepcopy(self.state)
        with patch("ccro_cycle.matrix_continuation_pilot.run_matrix_initial_positions",return_value=self.prior):
            with self.assertRaisesRegex(ValueError,"CONTINUATION_DUPLICATE_GUARD_REGRESSION"):
                self.run_continuation()
        self.assertEqual(self.state,before)

    def test_reconstruction_corruption_blocks(self):
        with patch("ccro_cycle.matrix_continuation_pilot.reconstruct_facts",return_value={"bad":b"data"}):
            with self.assertRaisesRegex(ValueError,"CONTINUATION_RAW_RECONSTRUCTION"):
                self.run_continuation()

if __name__=="__main__":unittest.main()
