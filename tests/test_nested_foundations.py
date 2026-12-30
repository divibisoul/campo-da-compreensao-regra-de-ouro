"""Finite reusable triune scale template and review propagation."""
import copy
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from ccro_cycle.nested_foundations import (
    load_nested_template,validate_nested_template,create_nested_graph,add_nested_scale,
    validate_nested_graph,project_nested_cycles,trace_foundation_review,apply_foundation_review,
)
from ccro_cycle.matrix_cycles import make_fact
from ccro_cycle.rung_ladder import create_ladder,validate_ladder,TRIAD_RULE_ID
from ccro_cycle.engine_v2 import inspect_cumulative_governance,cycle

class NestedFoundationsTests(unittest.TestCase):
    def graph(self):
        root=create_nested_graph("root","macro","CCRO")
        child=add_nested_scale(root,parent_id="root",host_identity="BRAHMA",instance_id="child",scale="meso",owner="CCRO")
        leaf=add_nested_scale(child,parent_id="child",host_identity="LAKSHMI",instance_id="leaf",scale="micro",owner="CCRO")
        return root,child,leaf
    def facts(self):
        return {"facts":[make_fact("f1",b"immutable\x00fact","scope")],"interpretations":[],
                "cursor":{"position":27,"step_id":"return","offset":0},"links":[]}
    def ladder(self):
        ids=[TRIAD_RULE_ID,"NOU-RGO-CORE","RG-77","RG-109","RG-110","CCRO-MEMORY-REINTEGRATION-01","RG-127","RG-128","RG-129"]
        app={"principle":"p","foundation":"f","purpose":"p","mechanism":"m","effect":"e","source_ref":"fixture","epistemic_status":"PROJETADO","application_status":"APPLIED"}
        return create_ladder(source_id="fixture",source_text="fixture",provenance="fixture",
                             first_rung_rule_applications=[{**app,"rule_id":rid} for rid in ids])
    def test_template_and_cumulative_preflight(self):
        t=load_nested_template();r=validate_nested_template(t)
        self.assertTrue(r["valid"],r["findings"])
        self.assertEqual(r["identity_count"],6)
        self.assertFalse(r["infinite_execution"])
        p=inspect_cumulative_governance()
        self.assertEqual(p["status"],"PASS")
        self.assertTrue(p["artifacts"]["matrix"]["validation"]["nested_foundations"]["validation"]["valid"])
    def test_finite_three_depths_same_template_and_exact_dual_pairs(self):
        root,child,leaf=self.graph()
        self.assertEqual(len(root["instances"]),1);self.assertEqual(len(child["instances"]),2)
        self.assertEqual(leaf["instances"][:2],child["instances"])
        self.assertEqual(child["instances"][:1],root["instances"])
        result=validate_nested_graph(leaf)
        self.assertTrue(result["valid"],result["findings"])
        self.assertEqual(result["instance_count"],3)
        self.assertEqual(result["identity_count"],18)
        self.assertEqual(result["pair_count"],9)
        self.assertEqual(result["directed_edge_count"],98)
        self.assertEqual(result["max_depth_observed"],2)
        self.assertFalse(result["runtime_network_observed"])
        for node in leaf["instances"]:
            self.assertEqual(len(node["pairs"]),3)
            self.assertEqual(len(node["identities"]),6)
            self.assertEqual(len(node["self_reviews"]),6)
            self.assertEqual(node["template_sha256"],leaf["template_sha256"])
    def test_reverse_send_receive_and_foundation_reference(self):
        g=self.graph()[2];by_id={x["id"]:x for x in g["edges"]}
        for e in g["edges"]:
            rev=by_id[e["reciprocal_id"]]
            self.assertEqual((e["send"],e["receive"]),(rev["receive"],rev["send"]))
            self.assertEqual(rev["reciprocal_id"],e["id"])
            self.assertEqual(set(e["foundation_refs"]),set(rev["foundation_refs"]))
            self.assertTrue(e["foundation_refs"])
        for mutate in (lambda x:x["edges"].pop(),lambda x:x["edges"][0].__setitem__("foundation_refs",["UNKNOWN"]),
                       lambda x:x["instances"][1].__setitem__("parent_id","leaf"),
                       lambda x:x["instances"][0]["identities"][1].__setitem__("identity_ref","BRAHMA")):
            bad=copy.deepcopy(g);mutate(bad)
            self.assertFalse(validate_nested_graph(bad)["valid"])
    def test_expansion_explicit_bound_duplicate_and_no_silent_parent_replacement(self):
        g=create_nested_graph("root","macro","CCRO",max_depth=1,max_instances=2)
        c=add_nested_scale(g,parent_id="root",host_identity="SARASWATI",instance_id="child",scale="meso",owner="N01")
        before=copy.deepcopy(c)
        for kwargs in (
            dict(parent_id="child",host_identity="BRAHMA",instance_id="leaf",scale="micro",owner="N01"),
            dict(parent_id="root",host_identity="BRAHMA",instance_id="root",scale="micro",owner="N01"),
            dict(parent_id="root",host_identity="UNKNOWN",instance_id="leaf",scale="micro",owner="N01"),
        ):
            with self.assertRaises(ValueError):add_nested_scale(c,**kwargs)
        self.assertEqual(c,before)
    def test_foundation_change_reaches_nested_scales_and_retroactive_parent_without_repetition(self):
        g=self.graph()[2];facts=self.facts();before=copy.deepcopy((g,facts))
        plan=trace_foundation_review(g,facts,foundation_ids=["F1.E"],seed_instance_id="leaf",max_visits=100,max_edges=500)
        self.assertTrue(plan["traversal_complete"])
        self.assertEqual(set(x["instance_id"] for x in plan["visits"]),{"root","child","leaf"})
        self.assertEqual(len(plan["visits"]),len({x["identity_id"] for x in plan["visits"]}))
        self.assertFalse(plan["semantic_execution"]);self.assertFalse(plan["canonical_promotion"])
        self.assertEqual((g,facts),before)
        for edge_limit in (2,500):
            limited=trace_foundation_review(g,facts,foundation_ids=["F1.E"],seed_instance_id="leaf",max_visits=2,max_edges=edge_limit)
            self.assertFalse(limited["traversal_complete"]);self.assertTrue(limited["pending_frontier"])
            if edge_limit==500:self.assertEqual(len(limited["visits"]),2)
            with self.assertRaises(ValueError):apply_foundation_review(g,facts,self.ladder(),limited,cycle_id="partial",reasons={"JACOB-0001":"fixture"})
    def test_return_reuses_ladder_owner_raw_facts_and_previous_layers_intact(self):
        g=self.graph()[2];facts=self.facts();ladder=self.ladder();before=copy.deepcopy((g,facts,ladder))
        plan=trace_foundation_review(g,facts,foundation_ids=["F1.E","F3.M"],seed_instance_id="leaf",max_visits=100,max_edges=500)
        receipt=apply_foundation_review(g,facts,ladder,plan,cycle_id="nested-1",reasons={"JACOB-0001":"observed scope fixture"})
        self.assertEqual((g,facts,ladder),before)
        new=receipt["ladder"]
        self.assertEqual(validate_ladder(new),[])
        self.assertEqual(new["current_rung_id"],ladder["current_rung_id"])
        self.assertEqual(new["rungs"][0]["layers"][:len(ladder["rungs"][0]["layers"])],ladder["rungs"][0]["layers"])
        self.assertEqual(receipt["raw_snapshot_sha256"],plan["raw_snapshot_sha256"])
        self.assertFalse(receipt["semantic_execution"])
        bad=copy.deepcopy(facts);bad["facts"][0]=make_fact("f1",b"changed","scope")
        with self.assertRaises(ValueError):apply_foundation_review(g,bad,ladder,plan,cycle_id="stale",reasons={"JACOB-0001":"fake"})
        altered=copy.deepcopy(plan);altered["visits"].pop()
        with self.assertRaises(ValueError):apply_foundation_review(g,facts,ladder,altered,cycle_id="altered",reasons={"JACOB-0001":"fake"})
    def test_corrupt_template_blocks_actual_entrypoint(self):
        bad=load_nested_template();bad["source"]["sha256"]="0"*64
        data=Path(__file__).resolve().parents[1]/"data"
        with TemporaryDirectory() as tmp,patch("ccro_cycle.nested_foundations.load_nested_template",return_value=bad):
            runtime=Path(tmp)/"runtime"
            r=cycle("RG-109",data/"tocha.v1.json",data/"rules.index.v1.json",data/"engine-config.v1.json",
                    data/"manifestations.v1.json",runtime,data/"rg109-demo.received.json",data.parent,require_cumulative_governance=True)
            self.assertEqual(r["status"],"BLOCKED_CUMULATIVE_GOVERNANCE_PREFLIGHT")
            self.assertFalse(runtime.exists())
    def test_branching_recursion_and_existing_cycle_parent_child_projection(self):
        g=create_nested_graph("root","macro","CCRO")
        g=add_nested_scale(g,parent_id="root",host_identity="BRAHMA",instance_id="left",scale="meso",owner="N01")
        g=add_nested_scale(g,parent_id="root",host_identity="SARASWATI",instance_id="right",scale="meso",owner="N02")
        before=copy.deepcopy(g);cycles=project_nested_cycles(g)
        host=next(pair for pair in cycles if pair["id"]=="root/PAIR/BRAHMA_SARASWATI")
        self.assertEqual(set(host["nested_cycle_refs"]),{f"{iid}/PAIR/{pair}" for iid in ("left","right")
                         for pair in ("BRAHMA_SARASWATI","VISHNU_LAKSHMI","SHIVA_SHAKTI")})
        for pair in cycles:
            if pair["parent_cycle_ref"]:
                parent=next(x for x in cycles if x["id"]==pair["parent_cycle_ref"])
                self.assertIn(pair["id"],parent["nested_cycle_refs"])
        self.assertEqual(g,before)
        plan=trace_foundation_review(g,self.facts(),foundation_ids=["F2.E"],seed_instance_id="left")
        self.assertTrue(plan["traversal_complete"])
        self.assertEqual({x["instance_id"] for x in plan["visits"]},{"root","left","right"})
