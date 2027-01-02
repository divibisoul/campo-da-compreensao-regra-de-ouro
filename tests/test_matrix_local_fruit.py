import base64,json,unittest
from copy import deepcopy
from unittest.mock import patch
from ccro_cycle.matrix_cycles import snapshot_digest,_digest
from ccro_cycle.matrix_sandhi_identity import IDENTITY
from ccro_cycle.matrix_initial_pilot import source_fixture_facts,run_matrix_initial_positions
from ccro_cycle.matrix_continuation_pilot import run_matrix_continuation
from ccro_cycle.matrix_local_fruit import record_initial_matrix_local_fruit
from ccro_cycle.nested_foundations import create_nested_graph
from ccro_cycle.sandhi_fruit import _read_prior,assess_sandhi_fruit

class MatrixLocalFruitTests(unittest.TestCase):
    def setUp(self):
        self.state={"facts":source_fixture_facts(),"interpretations":[],"links":[],"cursor":{"position":1,"step_id":"matrix-initial-local","offset":0}}
        self.refs={k:"matrix-pilot:"+k for k in ("F1.E","F1.M","P1.1")}

    def test_actual_phase_receipts_recorded_and_read_back(self):
        before=deepcopy(self.state)
        out=record_initial_matrix_local_fruit(self.state,fact_refs=self.refs)
        r=out["summary"];fruit=out["fruit_receipt"];state=out["state"]
        self.assertEqual(r["state"],"COMPLETE_LOCAL_RECORD")
        self.assertEqual(r["matrix_identity"],IDENTITY)
        self.assertEqual(r["appended_fact_count"],4)
        self.assertEqual(state["facts"][:-4],before["facts"])
        self.assertEqual(self.state,before)
        self.assertEqual(_read_prior(state)[r["fruit_id"]],fruit)
        self.assertEqual(snapshot_digest(state),r["recorded_snapshot_sha256"])
        self.assertTrue(r["local_readback_verified"])
        self.assertFalse(r["new_native_fruit_verified"])
        self.assertFalse(r["sara_persisted"])
        self.assertFalse(r["herdada"])
        self.assertFalse(r["learning_machine_effect_verified"])
        self.assertFalse(r["generation_parent_ids_verified"])
        self.assertEqual(r["matrix_declared_poles"],["PURUSHA_CONSTITUTION","PRAKRITI_MANIFESTATION"])
        self.assertIsNone(fruit["prior_fruit_id"])
        self.assertEqual(fruit["fruit_poles"],{"structuring":"PRESERVED_FPLR_RELATION_AND_RECONSTRUCTED_BYTES","manifesting":"OBSERVED_DUPLICATE_GUARD_AND_QUARANTINED_INTERPRETATION"})
        expected=run_matrix_initial_positions(before,fact_refs=self.refs)
        continuation=run_matrix_continuation(before,fact_refs=self.refs,initial_receipt=expected)
        wanted=[expected["position_receipts"],continuation["position_receipts"][:3],continuation["position_receipts"][3:]]
        for f,phase,w in zip(state["facts"][-4:-1],fruit["phases"],wanted):
            observation=json.loads(base64.b64decode(f["raw_b64"]))
            self.assertEqual(f["sha256"],phase["evidence_sha256"])
            self.assertEqual(observation["position_receipts"],w)
            self.assertEqual([p["source_id"] for p in observation["source_record_participants"]],["F1.E","F1.M"])
            self.assertFalse(observation["generation_parent_ids_verified"])
            self.assertFalse(observation["native_effect_verified"])
        self.assertEqual(r["next_cycle_gate"]["state"],"PARTIAL")
        self.assertTrue(r["next_cycle_gate"]["missing_predecessor_rejected"])
        self.assertFalse(r["next_cycle_gate"]["execution_verified"])

    def test_repeat_deterministic_and_recorded_state_cannot_append_again(self):
        a=record_initial_matrix_local_fruit(self.state,fact_refs=self.refs)
        b=record_initial_matrix_local_fruit(self.state,fact_refs=self.refs)
        self.assertEqual(a["summary"],b["summary"])
        self.assertEqual(a["state"],b["state"])
        recorded=deepcopy(a["state"])
        with self.assertRaisesRegex(ValueError,"MATRIX_LOCAL_FRUIT_ALREADY_RECORDED_USE_PREDECESSOR"):
            record_initial_matrix_local_fruit(a["state"],fact_refs=self.refs)
        self.assertEqual(a["state"],recorded)

    def test_actual_next_cycle_requires_exact_predecessor_without_effect(self):
        out=record_initial_matrix_local_fruit(self.state,fact_refs=self.refs)
        r=out["summary"];state=out["state"]
        before=snapshot_digest(state)
        graph=create_nested_graph(IDENTITY,"macro","CCRO")
        args=dict(instance_id=IDENTITY,cycle_id=r["next_cycle_id"],next_cycle_id=_digest([IDENTITY,"future",r["next_cycle_id"]]),fruit_poles=out["fruit_receipt"]["fruit_poles"],phases=[])
        self.assertEqual(assess_sandhi_fruit(graph,state,prior_fruit_id=r["fruit_id"],**args)["state"],"PARTIAL")
        for prior in (None,"wrong"):
            with self.assertRaisesRegex(ValueError,"Prior fruit is mandatory for known successor"):
                assess_sandhi_fruit(graph,state,prior_fruit_id=prior,**args)
        self.assertEqual(snapshot_digest(state),before)

    def test_nonexecuted_phase_cannot_be_recorded(self):
        initial=run_matrix_initial_positions(self.state,fact_refs=self.refs)
        bad=run_matrix_continuation(self.state,fact_refs=self.refs,initial_receipt=initial)
        bad["position_receipts"][0]["state"]="LACUNA"
        with patch("ccro_cycle.matrix_local_fruit.run_matrix_continuation",return_value=bad):
            with self.assertRaisesRegex(ValueError,"MATRIX_FRUIT_PHASE_NOT_EXECUTED"):
                record_initial_matrix_local_fruit(self.state,fact_refs=self.refs)

if __name__=="__main__":unittest.main()
