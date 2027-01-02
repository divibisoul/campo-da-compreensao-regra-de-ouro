from unittest import TestCase
from copy import deepcopy
import json
from ccro_cycle.matrix_27 import matrix_sandhi, sandhi_s4

def sample(cycle):
    result=[]
    for module,ok in [("A",True),("B",False)]:
        data=dict(cycle_id=cycle,module=module,phase="check",ok=ok)
        result.append(dict(id=cycle+module,event_id=cycle+module,event_type="cycle.step",
                           source="unit",target_module=module,time="2026-12-30T10:00:00Z",
                           correlation_id=cycle,payload=data,data=data))
    return result

class TestSandhi(TestCase):
    def test_prior_only(self):
        first=matrix_sandhi(sample("1"))
        next_cycle=matrix_sandhi(sample("2"),[json.loads(json.dumps(first))])
        self.assertEqual(first["fruto_dual"]["generativo"]["review_order"],["1A","1B"])
        self.assertEqual(next_cycle["fruto_dual"]["generativo"]["review_order"],["2B","2A"])
        self.assertEqual(next_cycle["fruto_dual"]["preventivo"]["decision"],"STOP")
        self.assertFalse(next_cycle["canonical_promotion"])
    def test_tampering(self):
        first=matrix_sandhi(sample("1"))
        first["cross"]["15"].clear()
        with self.assertRaises(ValueError):matrix_sandhi(sample("2"),[first])
    def test_duplicate(self):
        with self.assertRaises(ValueError):matrix_sandhi(sample("1")*2)
    def test_foreign_cycle(self):
        with self.assertRaises(ValueError):matrix_sandhi(sample("1")+sample("2"))
    def test_tie(self):
        self.assertTrue(sandhi_s4([("Lei",True),("Lei",False)])["conflict"])
    def test_norm_over_metric(self):
        self.assertEqual(sandhi_s4([("Otimização",True),("Fundamento",False)])["action"],"STOP")
    def test_no_automatic_promotion(self):
        observation=matrix_sandhi(sample("c")[:1])
        self.assertEqual(observation["candidate_gate"][0],"PROJECTED")
        self.assertFalse(observation["canonical_promotion"])
