"""The next cycle must truly inherit the previous ledger's fruit."""
from copy import deepcopy
import hashlib
from pathlib import Path
import unittest

from ccro_cycle import genealogy_graph as gg
from ccro_cycle.horizon import _verify_event_chain

ROOT = Path(__file__).resolve().parents[1]
SOURCE = "records/PR02-FORENSIC-REAPPLICATION-RECONCILIATION-20261229.json"


class GenealogicalSuccessorTests(unittest.TestCase):
    def setUp(self):
        from test_genealogical_review_return import GenealogicalReviewReturnTests
        self.first = GenealogicalReviewReturnTests()
        self.first.setUp()
        self.addCleanup(self.first.doCleanups)
        self.result = self.first.execute()
        self.record = self.result["cycle_record"]
        self.ledger = Path(self.result["receipt"]["ledger_path"])

    def route(self, queue, graph):
        return gg.route_genealogical_review(
            queue, graph, change_id="SUCCESSOR-TEST", changed_node_ids=["F_ro-5"],
            evidence_refs=[{"path":SOURCE,"sha256":hashlib.sha256((ROOT/SOURCE).read_bytes()).hexdigest()}],
            evidence_dir=ROOT, repository_root=ROOT)

    def next_input(self, ladder):
        data=deepcopy(self.first.input)
        data.update({"cycle_number":2,"cycle_id":"CCRO-150-C002",
                     "previous_cycle_id":self.record["cycle_id"],
                     "predecessor_state_sha256":self.record["successor_state_sha256"],
                     "inherited_context":"Reciprocal fruit of the first controlled cycle."})
        data["trigger"]["reason"]="New test-level investigation on the predecessor fruit."
        data["rung_pass"]=self.first.fixture.make_rung_pass(ladder, ["RG-128"], direction="DESCENDING")
        data["rung_pass"]["position_scope"]=deepcopy(self.first.input["rung_pass"]["position_scope"])
        return data

    def execute(self, routed, graph, ladder, prior=None):
        return gg.execute_genealogical_review_step(
            routed,graph,ladder,self.next_input(ladder),change_id="SUCCESSOR-TEST",
            plan_evidence_dir=ROOT,repository_root=ROOT,evidence_dir=self.first.fixture.evidence,
            output_dir=self.first.output,prior_cycles=prior)

    def test_old_graph_and_ladder_cannot_hide_behind_valid_predecessor_digest(self):
        graph=self.first.graph
        queue=self.route(self.first.routed,graph)
        with self.assertRaisesRegex(ValueError,"predecessor|inherit"):
            self.execute(queue,graph,self.first.ladder,prior=[self.record])
        self.assertEqual(len(_verify_event_chain(self.ledger)[0]),1)

    def test_actual_predecessor_replays_and_inherits_complete_state(self):
        graph=self.result["updated_graph"]
        ladder=self.result["updated_ladder"]
        routed=self.route(self.result["updated_queue"],graph)
        # No caller-supplied prior cycles; the verified ledger is authoritative.
        result=self.execute(routed,graph,ladder)
        self.assertEqual(result["return_state"],"RETURN_ASSIMILATED")
        self.assertEqual(len(_verify_event_chain(self.ledger)[0]),2)
        self.assertEqual(result["updated_graph"]["nodes"][:len(graph["nodes"])],graph["nodes"])
        self.assertEqual(result["updated_ladder"]["current_rung_id"],ladder["current_rung_id"])
        self.assertEqual(len(result["updated_queue"]["items"][0]["ladder_step_history"]),2)

    def test_old_queue_with_current_graph_and_ladder_is_rejected(self):
        graph=self.result["updated_graph"]
        routed=self.route(self.first.routed,graph)
        with self.assertRaisesRegex(ValueError,"predecessor|inherit"):
            self.execute(routed,graph,self.result["updated_ladder"],prior=[self.record])
        self.assertEqual(len(_verify_event_chain(self.ledger)[0]),1)

    def test_old_ladder_with_current_graph_and_queue_is_rejected(self):
        graph=self.result["updated_graph"]
        routed=self.route(self.result["updated_queue"],graph)
        with self.assertRaisesRegex(ValueError,"predecessor|inherit"):
            self.execute(routed,graph,self.first.ladder,prior=[self.record])
        self.assertEqual(len(_verify_event_chain(self.ledger)[0]),1)

    def test_caller_cannot_supply_different_prior_record(self):
        graph=self.result["updated_graph"]
        routed=self.route(self.result["updated_queue"],graph)
        fake=deepcopy(self.record)
        fake["inherited_context"]="Forged prior record"
        with self.assertRaisesRegex(ValueError,"prior"):
            self.execute(routed,graph,self.result["updated_ladder"],prior=[fake])
        self.assertEqual(len(_verify_event_chain(self.ledger)[0]),1)

    def test_read_only_recovery_returns_exact_state_and_rejects_stale_head(self):
        receipt=self.result["receipt"]
        before=self.ledger.read_bytes()
        restored=gg.recover_genealogical_review_state(
            self.ledger,expected_head_sha256=receipt["event_sha256"],
            plan_evidence_dir=ROOT,repository_root=ROOT)
        self.assertEqual(restored["queue"],self.result["updated_queue"])
        self.assertEqual(restored["ladder"],self.result["updated_ladder"])
        self.assertEqual(restored["genealogy"],self.result["updated_graph"])
        self.assertEqual(self.ledger.read_bytes(),before)
        with self.assertRaisesRegex(ValueError,"ledger head"):
            gg.recover_genealogical_review_state(
                self.ledger,expected_head_sha256="0"*64,plan_evidence_dir=ROOT,repository_root=ROOT)

    def test_installed_command_contract_recovers_without_writing(self):
        import json
        import subprocess
        import sys
        cmd=[sys.executable,"-m","ccro_cycle","--recover-genealogical-review",
             "--ledger",str(self.ledger),"--expected-head",self.result["receipt"]["event_sha256"],
             "--repository-root",str(ROOT),"--plan-evidence-dir",str(ROOT)]
        before=self.ledger.read_bytes()
        result=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True)
        self.assertEqual(result.returncode,0,result.stderr)
        recovered=json.loads(result.stdout)
        self.assertEqual(recovered["genealogy"],self.result["updated_graph"])
        self.assertEqual(recovered["queue"],self.result["updated_queue"])
        self.assertEqual(recovered["ladder"],self.result["updated_ladder"])
        self.assertEqual(self.ledger.read_bytes(),before)

    def test_previous_genealogy_prefix_is_preserved(self):
        for field,count,expected in PREVIOUS_PREFIX_DIGESTS:
            self.assertEqual(gg._impact_digest(self.first.graph[field][:count]),expected)

    def test_incomplete_attempt_remains_recoverable_without_false_fruit(self):
        graph=self.result["updated_graph"]
        ladder=self.result["updated_ladder"]
        routed=self.route(self.result["updated_queue"],graph)
        bad=self.next_input(ladder)
        bad["target_results"][0]["formula_trace"]["object_profile"]["object_id"]="WRONG-OBJECT"
        result=gg.execute_genealogical_review_step(
            routed,graph,ladder,bad,change_id="SUCCESSOR-TEST",
            plan_evidence_dir=ROOT,repository_root=ROOT,evidence_dir=self.first.fixture.evidence,
            output_dir=self.first.output)
        self.assertEqual(result["return_state"],"INCOMPLETE_REVIEW_RECORDED")
        restored=gg.recover_genealogical_review_state(
            Path(result["receipt"]["ledger_path"]),expected_head_sha256=result["receipt"]["event_sha256"],
            plan_evidence_dir=ROOT,repository_root=ROOT)
        self.assertEqual(restored["scope"],"ATTEMPT_ONLY_NOT_COUNTED")
        self.assertEqual(restored["genealogy"],graph)
        self.assertEqual(restored["ladder"],ladder)
        self.assertEqual(restored["queue"],result["updated_queue"])
        self.assertEqual(restored["return_state"],"INCOMPLETE_REVIEW_RECORDED")
        confirmed=gg.recover_genealogical_review_state(
            self.ledger,expected_head_sha256=self.result["receipt"]["event_sha256"],
            plan_evidence_dir=ROOT,repository_root=ROOT)
        self.assertEqual(confirmed["queue"],self.result["updated_queue"])
        # Retry the same cycle number from the last confirmed state, not the failed attempt.
        retry=self.next_input(ladder)
        retry["attempt_id"]="C002-CORRECTED"
        successful=gg.execute_genealogical_review_step(
            routed,graph,ladder,retry,change_id="SUCCESSOR-TEST",
            plan_evidence_dir=ROOT,repository_root=ROOT,evidence_dir=self.first.fixture.evidence,
            output_dir=self.first.output)
        self.assertEqual(successful["return_state"],"RETURN_ASSIMILATED")
        self.assertEqual(len(_verify_event_chain(self.ledger)[0]),2)
        self.assertEqual(len(_verify_event_chain(Path(result["receipt"]["ledger_path"]))[0]),1)

    def test_legacy_engine_command_still_dispatches(self):
        import subprocess
        import sys
        result=subprocess.run([sys.executable,"-m","ccro_cycle","--help"],
                              cwd=ROOT,capture_output=True,text=True)
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertIn("item_id",result.stdout)
        self.assertIn("--require-cumulative-governance",result.stdout)


PREVIOUS_PREFIX_DIGESTS = [('nodes', 408, '5fcfcdf4f5ed50387d460b5860354827fcd2efadbdbc1c1caa4ab3780be7be35'), ('edges', 1106, '8c78828ac00d6d384d0285a9bcf4c33515d407806355a33183e1538ed66e8770'), ('layers', 23, 'a534dfe829697e7898624688d9e29b5f997f7c2e75c6773b50db3427398bc660'), ('source_refs', 30, 'eb3317d950323bb3cf06bc6cab1696c45f552d509f44627f2cbc8a546d8a8b57')]
