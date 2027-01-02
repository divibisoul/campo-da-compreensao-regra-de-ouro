from pathlib import Path
import json
import unittest
from unittest.mock import patch
from copy import deepcopy
from ccro_cycle import cc2_ro2_gate as gate, sandhi_fruit as fruit
from ccro_cycle import matrix_audited_synthesis as crossing
from ccro_cycle.matrix_cycles import snapshot_digest, make_fact, _digest
import test_sandhi_fruit as fixtures


class GateTests(unittest.TestCase):
    def setUp(self):
        self.case = fixtures.SandhiFruitTests()
        self.case.setUp()
        self.state = self.case.state
        self.h0 = snapshot_digest(self.state)

    def test_tree(self):
        tree = json.loads((Path(__file__).parents[1]/"genesis/tree-of-sandhi.json").read_text())
        gate.validate_tree(tree)
        tree["engineering"]["preflight"].reverse()
        with self.assertRaisesRegex(ValueError,"TREE_PRECEDENCE"):
            gate.validate_tree(tree)

    def test_actual_order_and_preservation(self):
        events = []
        def trace(name, fn):
            def run(*args, **kwargs):
                events.append(name)
                return fn(*args, **kwargs)
            return run
        with patch.object(gate,"_cc2",trace("CC2",gate._cc2)), \
             patch.object(gate,"_ro2",trace("RO2",gate._ro2)), \
             patch.object(fruit,"assess_sandhi_fruit",trace("JOIN",fruit.assess_sandhi_fruit)):
            result = self.case.record()
        self.assertEqual(events,["CC2","RO2","JOIN"])
        self.assertEqual(result["state"]["facts"][:-1], self.state["facts"])
        self.assertEqual(snapshot_digest(self.state),self.h0)

    def test_both_failures_prevent_join_and_position_19(self):
        for name in ("_cc2","_ro2"):
            with patch.object(gate,name,side_effect=ValueError("hold")), \
                 patch.object(fruit,"assess_sandhi_fruit") as join, \
                 patch.object(crossing,"reopen_protected_cycle") as reopen:
                with self.assertRaisesRegex(ValueError,"hold"):
                    self.case.record()
                with self.assertRaisesRegex(ValueError,"hold"):
                    crossing.run_audited_synthesis(self.state,source_ids=[],n07_root=None)
                join.assert_not_called()
                reopen.assert_not_called()
        self.assertEqual(snapshot_digest(self.state),self.h0)

    def test_mutated_policy_rejected(self):
        with patch.object(gate,"_admit",return_value=True):
            with self.assertRaisesRegex(ValueError,"RO2_POLICY_OVERREACH"):
                self.case.record()

    def test_prior_layer_loss_even_with_recomputed_hash(self):
        result = self.case.record()
        record = deepcopy(result["receipt"])
        record["fplr_refs"].pop()
        del record["record_sha256"]
        record["record_sha256"] = _digest(record)
        saved = result["state"]
        saved["facts"][-1] = make_fact(record["fruit_id"],json.dumps(record).encode(),
                                       "SANDHI-FRUIT:LOCAL-RECORD")
        with self.assertRaisesRegex(ValueError,"CC2_PARENT_LAYER_DRIFT"):
            gate.preflight(saved,anchor=snapshot_digest(saved))

    def test_external_anchor_and_twin_poles(self):
        with self.assertRaisesRegex(ValueError,"CC2_SNAPSHOT_DRIFT"):
            gate.preflight(self.state,anchor="0"*64)
        self.case.kw["fruit_poles"]={"structuring":"x","manifesting":" x "}
        with self.assertRaisesRegex(ValueError,"RO2_DUAL_REQUIRED"):
            self.case.record()
