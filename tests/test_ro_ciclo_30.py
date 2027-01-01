import json
from pathlib import Path
from unittest import TestCase
from ccro_cycle.matrix_cycles import make_fact, snapshot_digest
from ccro_cycle.ro_ciclo_30 import (_absorb, _descent, _policy, preflight, promote,
                                     withdraw, use_foundation, SCHEMA, ROOT, PHASES)


class FoundationTests(TestCase):
    def setUp(self):
        self.facts = [make_fact(k, k.encode(), "test") for k in ("a","b","c")]
        self.state = {"facts":self.facts,"interpretations":[],"links":[],
                      "cursor":{"position":1,"step_id":"test","offset":0}}

    def test_contract(self):
        import jsonschema
        schema = json.loads((Path(__file__).parents[1]/"schemas/ro-ciclo-30.schema.json").read_text())
        jsonschema.Draft202012Validator.check_schema(schema)
        self.assertEqual(schema["properties"]["dual_par"]["const"],list(ROOT))
        self.assertEqual(schema["properties"]["relacao_triuna"]["required"],list(PHASES))
        self.assertFalse(jsonschema.Draft202012Validator(schema).is_valid({"schema":SCHEMA}))

    def test_rebind_only_source(self):
        policy = _policy(self.facts)
        extended = self.facts + [make_fact("new",b"return","test")]
        new, trial = _absorb(extended,policy,self.facts)
        self.assertEqual(trial["single_omissions_recovered"],4)
        self.assertEqual([k for k in new if new[k]!=policy[k]],["facts_sha256"])
        for change in ({"max_omissions":2},{"rules":[]},{"principles":[]},{"laws":[]}):
            with self.assertRaisesRegex(ValueError,"RO30_DONOR_DRIFT"):
                _absorb(extended,{**policy,**change},self.facts)

    def test_cycle_and_dangling_ancestor(self):
        row = dict(fruit_id="x",instance_id="m",record_sha256="a",cycle_id="c")
        for parent in ("x","unknown"):
            with self.assertRaisesRegex(ValueError,"RO30_BROKEN_ANCESTRY"):
                _descent({"x":dict(row,prior_fruit_id=parent)},"x")

    def test_no_implicit_promotion_or_stale_use(self):
        with self.assertRaisesRegex(ValueError,"CC2_SNAPSHOT_DRIFT"):
            promote(self.state,anchor="0"*64)
        with self.assertRaisesRegex(ValueError,"RO30_INACTIVE"):
            use_foundation(self.state,{},anchor=snapshot_digest(self.state))
        with self.assertRaisesRegex(ValueError,"RO30_INACTIVE"):
            withdraw(self.state,anchor=snapshot_digest(self.state),reason="test")
