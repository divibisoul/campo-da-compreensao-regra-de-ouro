"""Finite tests; no claim of global behavioral equivalence."""
import copy
import hashlib
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from ccro_cycle.matrix_cycles import (
    load_cycle_foundations, validate_cycle_foundations, make_fact, distill_four_layers,
    reconstruct_facts, capture_sandhi, quarantine_transmutation, resume_sandhi,
    snapshot_digest, verify_triune_candidate, compare_behavior, assess_neighbor_budgets, verify_cross_fruit_measurements,
)
from ccro_cycle.engine_v2 import inspect_cumulative_governance, cycle

class MatrixCyclesTests(unittest.TestCase):
    def fixture(self):
        return {"facts":[make_fact("f1",b"event\x00one", "tension-1"),
                         make_fact("f2",b"event two", "tension-2"),
                         make_fact("f3",b"event three", "tension-1")],
                "interpretations":[],"cursor":{"position":24,"step_id":"receive-result","offset":3},
                "links":[]}

    def test_fplr_inventory_and_preflight(self):
        spec=load_cycle_foundations()
        result=validate_cycle_foundations(spec)
        self.assertTrue(result["valid"],result["findings"])
        self.assertEqual(result["cycle_count"],3)
        self.assertEqual(result["fplr_count"],33)
        self.assertFalse(result["semantic_execution"])
        self.assertFalse(result["canonicalized"])
        p=inspect_cumulative_governance()
        self.assertEqual(p["status"],"PASS")
        self.assertTrue(p["artifacts"]["matrix"]["validation"]["cycle_foundations"]["validation"]["valid"])

    def test_bad_identity_false_canonization_and_edge_failure(self):
        source=load_cycle_foundations()
        for mutate in (lambda x:x["cycles"][0]["foundations"].pop(),
                       lambda x:x["cycles"][1]["principles"][0].__setitem__("id","P1.1"),
                       lambda x:x["relations"].pop(),
                       lambda x:x["cycles"][0]["laws"][0].__setitem__("definition","silently altered"),
                       lambda x:x.__setitem__("canonicalized",True)):
            bad=copy.deepcopy(source);mutate(bad)
            self.assertFalse(validate_cycle_foundations(bad)["valid"])

    def test_distillation_keeps_raw_and_candidate_status(self):
        facts=self.fixture()["facts"];old=copy.deepcopy(facts)
        d=distill_four_layers(facts)
        self.assertEqual(facts,old)
        self.assertEqual(d["layers"][0]["records"],facts)
        self.assertEqual([len(d["layers"][i]["records"]) for i in range(4)],[3,2,2,2])
        self.assertEqual(reconstruct_facts(d),{"f1":b"event\x00one","f2":b"event two","f3":b"event three"})
        self.assertFalse(d["semantic_generalization_demonstrated"])
        self.assertEqual(d["layers"][2]["state"],"HIPÓTESE")
        bad=copy.deepcopy(d);bad["layers"][0]["records"].pop()
        with self.assertRaises(ValueError):reconstruct_facts(bad)
        bad=copy.deepcopy(d);bad["layers"][1]["records"][0]["fact_ids"].pop()
        with self.assertRaises(ValueError):reconstruct_facts(bad)
        with self.assertRaises(ValueError):distill_four_layers(facts+[facts[0]])

    def test_sandhi_matches_lineage_and_exact_cursor(self):
        state=self.fixture();before=copy.deepcopy(state)
        ticket=capture_sandhi(state,signature="tension-1",fault_id="fault-1")
        self.assertEqual(state,before)
        self.assertEqual(ticket["state"],"PAUSED")
        self.assertEqual(ticket["affected_fact_ids"],["f1","f3"])
        self.assertEqual(ticket["cursor"],state["cursor"])
        with self.assertRaises(ValueError):capture_sandhi(state,signature="missing",fault_id="fault-2")

    def test_quarantine_triune_gate_and_exact_resume(self):
        state=self.fixture();before=copy.deepcopy(state)
        ticket=capture_sandhi(state,signature="tension-1",fault_id="fault-1")
        proposal=quarantine_transmutation(state,ticket,[
            {"id":"i1","fact_id":"f1","interpretation":"new lens","polarity":{"light":"observed","shadow":"failure"},"supersedes":None},
            {"id":"i3","fact_id":"f3","interpretation":"same tension","polarity":{"light":"observed","shadow":"failure"},"supersedes":None}],
            mechanism_id="TEST-ANTI-REPEAT")
        self.assertEqual(proposal["state"],"QUARANTINED")
        self.assertEqual(state,before)
        with TemporaryDirectory() as t:
            p=Path(t)/"proof.json"
            # A finite test artifact tied to the exact candidate and stated effect.
            proof={"candidate_sha256":proposal["candidate_sha256"],"mechanism_id":"TEST-ANTI-REPEAT",
                   "scope":"LOCAL_FIXTURE","checks":{"negative_reproduced":True,"corrected_behavior_observed":True,
                   "regression_passed":True}}
            p.write_text(json.dumps(proof))
            ref={"path":p.name,"sha256":hashlib.sha256(p.read_bytes()).hexdigest()}
            triad=verify_triune_candidate(state,ticket,proposal,evidence_dir=Path(t),responsibility_ref=ref)
            self.assertTrue(triad["valid"],triad["findings"])
            self.assertFalse(triad["global_behavioral_equivalence"])
            self.assertFalse(triad["semantic_canonization"])
            result=resume_sandhi(state,ticket,proposal,triad,evidence_dir=Path(t),responsibility_ref=ref)
            self.assertEqual(result["facts"],before["facts"])
            self.assertEqual(result["cursor"],before["cursor"])
            self.assertEqual(len(result["interpretations"]),2)
            self.assertEqual(result["resume"]["state"],"LOCAL_CANDIDATE_RESUMED")
            self.assertEqual(result["resume"]["durable_commit_state"],"NÃO DEMONSTRADO")
            self.assertEqual(state,before)
            stale=copy.deepcopy(state);stale["cursor"]["offset"]+=1
            with self.assertRaises(ValueError):resume_sandhi(stale,ticket,proposal,triad,evidence_dir=Path(t),responsibility_ref=ref)
            p.write_text("tampered")
            with self.assertRaises(ValueError):resume_sandhi(state,ticket,proposal,triad,evidence_dir=Path(t),responsibility_ref=ref)

    def test_no_destructive_pruning_or_approval_from_labels(self):
        state=self.fixture()
        ticket=capture_sandhi(state,signature="tension-1",fault_id="fault-1")
        with self.assertRaises(ValueError):quarantine_transmutation(state,ticket,[],mechanism_id="m")
        with self.assertRaises(ValueError):quarantine_transmutation(state,ticket,[
            {"id":"bad","fact_id":"f1","interpretation":"hide fact","polarity":"light","supersedes":"f1"}],
            mechanism_id="m")
        p=quarantine_transmutation(state,ticket,[{"id":"i1","fact_id":"f1","interpretation":"x","polarity":{"light":"observed","shadow":"failure"},"supersedes":None},
            {"id":"i3","fact_id":"f3","interpretation":"y","polarity":{"light":"observed","shadow":"failure"},"supersedes":None}],mechanism_id="m")
        with TemporaryDirectory() as t:
            x=verify_triune_candidate(state,ticket,p,evidence_dir=Path(t),responsibility_ref={"path":"missing","sha256":"0"*64})
            self.assertFalse(x["valid"])

    def test_behavior_reconstruction_is_scoped_to_observed_scenarios(self):
        cases=[{"id":"a","input":{"n":1}},{"id":"b","input":{"n":2}}]
        legacy=lambda v:v["n"]*2
        same=lambda v:v["n"]+v["n"]
        bad=lambda v:v["n"]+1
        result=compare_behavior(cases,legacy,same)
        self.assertEqual(result["matched"],2)
        self.assertEqual(result["total"],2)
        self.assertTrue(result["finite_equivalence_observed"])
        self.assertFalse(result["global_behavioral_equivalence"])
        result=compare_behavior(cases,legacy,bad)
        self.assertFalse(result["finite_equivalence_observed"])
        self.assertEqual(result["mismatches"],["b"])
        self.assertEqual(result["next_state"],"NOVA_INVESTIGAÇÃO")
        with self.assertRaises(ValueError):compare_behavior(cases+[cases[0]],legacy,same)

    def test_neighbor_budget_missing_or_exceeded_fails_closed(self):
        measures=[{"owner":"N01","metric":"queue","unit":"items","window":"fixture-1s","method":"observed queue size","before":3,"after":4,"limit":5},
                  {"owner":"N02","metric":"queue","unit":"items","window":"fixture-1s","method":"observed queue size","before":1,"after":5,"limit":6}]
        result=assess_neighbor_budgets(["N01","N02"],measures)
        self.assertTrue(result["valid"])
        self.assertFalse(result["global_ecosystem_health_demonstrated"])
        result=assess_neighbor_budgets(["N01","N02"],measures[:-1])
        self.assertFalse(result["valid"])
        measures[1]["after"]=7
        self.assertFalse(assess_neighbor_budgets(["N01","N02"],measures)["valid"])

    def test_new_context_appends_interpretation_and_receipt_history(self):
        state=self.fixture()
        d=distill_four_layers(state["facts"])
        changed=copy.deepcopy(state["facts"])
        changed[0]=make_fact("f1",b"altered raw", "tension-1")
        with self.assertRaises(ValueError):
            reconstruct_facts(distill_four_layers(changed),expected_raw_snapshot_sha256=d["raw_snapshot_sha256"])
        self.assertEqual(reconstruct_facts(d,expected_raw_snapshot_sha256=d["raw_snapshot_sha256"])["f1"],b"event\x00one")
        ticket=capture_sandhi(state,signature="tension-1",fault_id="one")
        entries=[{"id":"i"+fact,"fact_id":fact,"interpretation":"review","polarity":{"light":"known","shadow":"unknown"},"supersedes":None} for fact in ticket["affected_fact_ids"]]
        bad=copy.deepcopy(entries);bad[0]["polarity"]={"light":"known"}
        with self.assertRaises(ValueError):quarantine_transmutation(state,ticket,bad,mechanism_id="m")
        p=quarantine_transmutation(state,ticket,entries,mechanism_id="m")
        with TemporaryDirectory() as t:
            def approve_and_resume(state,ticket,p):
                q=Path(t)/"proof.json"
                q.write_text(json.dumps({"candidate_sha256":p["candidate_sha256"],"mechanism_id":"m","scope":"LOCAL_FIXTURE",
                      "checks":{"negative_reproduced":True,"corrected_behavior_observed":True,"regression_passed":True}}))
                ref={"path":q.name,"sha256":hashlib.sha256(q.read_bytes()).hexdigest()}
                triad=verify_triune_candidate(state,ticket,p,evidence_dir=Path(t),responsibility_ref=ref)
                return resume_sandhi(state,ticket,p,triad,evidence_dir=Path(t),responsibility_ref=ref)
            first=approve_and_resume(state,ticket,p)
            second_ticket=capture_sandhi(first,signature="tension-1",fault_id="two")
            new=[{**x,"id":"new-"+x["id"],"supersedes":x["id"],"interpretation":"revisited"} for x in entries]
            p2=quarantine_transmutation(first,second_ticket,new,mechanism_id="m")
            second=approve_and_resume(first,second_ticket,p2)
            self.assertEqual(second["facts"],state["facts"])
            self.assertEqual(second["interpretations"][:len(first["interpretations"])],first["interpretations"])
            self.assertEqual(second["resume_history"][:-1],first["resume_history"])
            self.assertEqual(len(second["resume_history"]),2)
            self.assertEqual(second["resume"],second["resume_history"][-1])
            self.assertTrue(any(x["relation"]=="SUPERSEDES_INTERPRETATION_ONLY" for x in second["links"]))

    def test_cross_fruit_dimensions_require_verified_measurement_records(self):
        with TemporaryDirectory() as t:
            root=Path(t)
            p=root/"measurement.json";p.write_text('{"fixture":"measurement"}')
            ref={"path":p.name,"sha256":hashlib.sha256(p.read_bytes()).hexdigest()}
            items=[{"dimension":d,"value":1,"unit":"fixture-unit","method":"fixture method",
                    "window":"fixture-window","owner":"fixture-owner","evidence_ref":ref} for d in ("intensity","depth","cost","time","fruit")]
            result=verify_cross_fruit_measurements(items,evidence_dir=root)
            self.assertTrue(result["valid"]);self.assertFalse(result["fruit_validated"])
            self.assertFalse(verify_cross_fruit_measurements(items[:-1],evidence_dir=root)["valid"])
            p.write_text("changed evidence")
            self.assertFalse(verify_cross_fruit_measurements(items,evidence_dir=root)["valid"])

    def test_corrupt_cycle_foundations_block_real_entry_before_write(self):
        x=load_cycle_foundations();x["relations"].pop()
        data=Path(__file__).resolve().parents[1]/"data"
        with TemporaryDirectory() as t, patch("ccro_cycle.matrix_cycles.load_cycle_foundations",return_value=x):
            runtime=Path(t)/"runtime"
            result=cycle("RG-109",data/"tocha.v1.json",data/"rules.index.v1.json",data/"engine-config.v1.json",
                         data/"manifestations.v1.json",runtime,data/"rg109-demo.received.json",data.parent,
                         require_cumulative_governance=True)
            self.assertEqual(result["status"],"BLOCKED_CUMULATIVE_GOVERNANCE_PREFLIGHT")
            self.assertFalse(runtime.exists())
