import json
import unittest
from pathlib import Path
from ccro_cycle.matrix_3x1 import topology, audit, AXES, LABELS


class ThreeTests(unittest.TestCase):
    def setUp(self):
        self.graph=topology()
        self.all=set(self.graph)

    def test_ordered_axes_and_pairs(self):
        self.assertEqual(AXES,(("B","V","S"),("Sr","L","Sk")))
        self.assertEqual(LABELS,("B/Sr","V/L","S/Sk"))
        self.assertEqual(len(self.graph),27)
        for axis in AXES:
            for pole in axis:
                prev=()
                for face in axis:
                    key=face+"-em-"+pole
                    self.assertEqual(self.graph[key],prev)
                    prev=(key,)
        for label in LABELS:
            for a,b in zip(LABELS,LABELS[1:]):
                self.assertIn(label+"@"+a,self.graph[label+"@"+b])

    def test_each_omission_pauses_then_restarts(self):
        for scope in ["pole","pair","federation"]:
            complete=audit(self.all,scope=scope)
            self.assertEqual(complete["gamma"],[18,18])
            for node in self.graph:
                with self.subTest(scope=scope,node=node):
                    partial=audit(self.all-{node},scope=scope)
                    self.assertEqual(partial["state"],"PAUSED_CONFLICT")
                    self.assertEqual(partial["resume_at"],"B/Sr")
                    self.assertLess(partial["gamma"][0],18)
                    self.assertEqual(partial["missing"],[node])
                    self.assertEqual(audit(self.all,scope=scope),complete)
                    self.assertEqual(partial["cost"],sorted(set(partial["cost"]),reverse=True))
                    self.assertLessEqual(len(partial["cost"]),28)

    def test_unknown_or_duplicate_input(self):
        for value in [self.all|{"S-em-Sr"}, list(self.all)+["B-em-B"]]:
            with self.assertRaisesRegex(ValueError,"M3_UNKNOWN"):
                audit(value,scope="pair")
        self.assertEqual(audit(set(),scope="pair")["cost"],[27])

    def test_schema(self):
        import jsonschema
        s=json.loads((Path(__file__).parents[1]/"schemas/ro-ciclo-30.v2.schema.json").read_text())
        jsonschema.Draft202012Validator.check_schema(s)
        m=s["properties"]["matriz_3x1"]["properties"]
        self.assertEqual(len(m["registro_sandhi"]["required"]),9)
        self.assertEqual(set(m["matriz_1"]["required"]+m["matriz_2"]["required"]),self.all)
