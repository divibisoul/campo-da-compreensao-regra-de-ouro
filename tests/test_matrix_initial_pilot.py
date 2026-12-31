import json
import unittest
from copy import deepcopy
from unittest.mock import patch
from ccro_cycle.matrix_cycles import make_fact,snapshot_digest,load_cycle_foundations
from ccro_cycle.matrix_initial_pilot import source_fixture_facts,run_matrix_initial_positions,validate_initial_pilot_receipt

class MatrixInitialPilotTests(unittest.TestCase):
    def setUp(self):
        self.state={"facts":source_fixture_facts(),"interpretations":[],"links":[],"cursor":{"position":1,"step_id":"matrix-initial-local","offset":0}}
        self.refs={k:"matrix-pilot:"+k for k in ("F1.E","F1.M","P1.1")}

    def test_actual_three_structural_operations_and_unchanged_raw(self):
        initial=deepcopy(self.state);before=snapshot_digest(initial)
        result=run_matrix_initial_positions(self.state,fact_refs=self.refs)
        self.assertEqual(result["executed_positions"],[1,2,3])
        self.assertEqual(result["unexecuted_positions"],list(range(4,28)))
        self.assertEqual(result["source_snapshot_sha256"],before)
        self.assertEqual([r["state"] for r in result["position_receipts"]],["EXECUTED_LOCAL_STRUCTURAL_OPERATION"]*3)
        p1,p2,p3=result["position_receipts"]
        self.assertEqual([r["source_id"] for r in p1["proof"]["opened_sources"]],["F1.E","F1.M"])
        self.assertEqual([(r["source"],r["target"]) for r in p2["proof"]["resolved_links"]],[("F1.E","P1.1"),("F1.M","P1.1")])
        fruit=p3["proof"]["relation_projection"]
        self.assertEqual(fruit["candidate_fruit_ref"],"CYCLE-1-FRUIT-F")
        self.assertEqual(len(fruit["source_facts"]),2)
        self.assertEqual(len(fruit["resolved_links"]),2)
        self.assertFalse(fruit["native_fruit_verified"])
        self.assertFalse(result["new_sandhi_registered"])
        self.assertEqual(self.state,initial)
        self.assertTrue(validate_initial_pilot_receipt(self.state,fact_refs=self.refs,receipt=result))
        changed=deepcopy(result);changed["native_manifestation_verified"]=True
        self.assertFalse(validate_initial_pilot_receipt(self.state,fact_refs=self.refs,receipt=changed))

    def test_malformed_and_altered_bytes_rejected_even_with_new_valid_fact_hash(self):
        for raw in (b'{invalid-json',b'{}',b'{"id":"F1.E","definition":"invented"}'):
            with self.subTest(raw=raw):
                state=deepcopy(self.state);old=state["facts"][0]
                state["facts"][0]=make_fact(old["id"],raw,old["tension_signature"])
                before=deepcopy(state)
                with self.assertRaises(ValueError):run_matrix_initial_positions(state,fact_refs=self.refs)
                self.assertEqual(state,before)
        state=deepcopy(self.state);state["facts"][0]["raw_b64"]="eA=="
        with self.assertRaises(ValueError):run_matrix_initial_positions(state,fact_refs=self.refs)

    def test_duplicate_or_wrong_type_or_missing_fact_rejected(self):
        dup=deepcopy(self.state);dup["facts"].append(deepcopy(dup["facts"][0]))
        with self.assertRaises(ValueError):run_matrix_initial_positions(dup,fact_refs=self.refs)
        bad={**self.refs,"F1.M":self.refs["F1.E"]}
        with self.assertRaises(ValueError):run_matrix_initial_positions(self.state,fact_refs=bad)
        wrong={**self.refs,"F1.M":self.refs["P1.1"],"P1.1":self.refs["F1.M"]}
        with self.assertRaises(ValueError):run_matrix_initial_positions(self.state,fact_refs=wrong)
        with self.assertRaises(ValueError):run_matrix_initial_positions(self.state,fact_refs={**self.refs,"P1.1":"missing"})

    def test_existing_link_removed_or_duplicated_blocks(self):
        model=load_cycle_foundations();edge=next(r for r in model["relations"] if (r["from"],r["to"],r["relation"])==("F1.E","P1.1","ORIENTS"))
        for action in ("remove","duplicate"):
            bad=deepcopy(model)
            if action=="remove":bad["relations"].remove(edge)
            else:bad["relations"].append(deepcopy(edge))
            with patch("ccro_cycle.matrix_initial_pilot.load_cycle_foundations",return_value=bad):
                with self.assertRaises(ValueError):run_matrix_initial_positions(self.state,fact_refs=self.refs)

if __name__=="__main__":unittest.main()
