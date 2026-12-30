"""Controlled execution of the existing horizon/ledger and genealogy return."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from ccro_cycle import genealogy_graph as gg
from ccro_cycle.horizon import build_category_manifest

ROOT = Path(__file__).resolve().parents[1]
SOURCE = "records/PR02-FORENSIC-REAPPLICATION-RECONCILIATION-20261229.json"


class GenealogicalReviewReturnTests(unittest.TestCase):
    def setUp(self):
        from test_horizon_semantic_cycles import SemanticCycleTests
        self.fixture = SemanticCycleTests()
        self.fixture.setUp()
        self.addCleanup(self.fixture.doCleanups)
        self.addCleanup(self.fixture.tearDown)
        q, c = self.fixture.valid_item()
        # Test input, not a claim of semantic execution on the production RG-128.
        self.queue = json.loads(json.dumps(q).replace("TARGET-001", "RG-128"))
        self.input = json.loads(json.dumps(c).replace("TARGET-001", "RG-128"))
        self.queue["manifest"] = build_category_manifest(self.queue["items"])
        self.graph = gg.load_genealogy_graph()
        self.ladder = self.fixture.make_ladder(second_rung=True)
        self.input["rung_pass"] = self.fixture.make_rung_pass(
            self.ladder, ["RG-128"], direction="DESCENDING")
        self.input["rung_pass"]["position_scope"] = [{
            "time":"PRESENTE", "dimension":"PROFUNDIDADE", "aspect":"RELAÇÃO",
            "status":"ASSESSED", "evidence_refs":self.fixture.refs,
        }]
        self.routed = gg.route_genealogical_review(
            self.queue, self.graph, change_id="RETURN-TEST", changed_node_ids=["F_ro-5"],
            evidence_refs=[{"path":SOURCE,"sha256":hashlib.sha256((ROOT/SOURCE).read_bytes()).hexdigest()}],
            evidence_dir=ROOT, repository_root=ROOT)
        self.output = Path(self.enterContext(tempfile.TemporaryDirectory()))

    def execute(self, queue=None, cycle_input=None):
        return gg.execute_genealogical_review_step(
            self.routed if queue is None else queue, self.graph, self.ladder,
            self.input if cycle_input is None else cycle_input,
            change_id="RETURN-TEST", plan_evidence_dir=ROOT, repository_root=ROOT,
            evidence_dir=self.fixture.evidence, output_dir=self.output)

    def test_completed_return_is_bound_to_ledger_and_original_graph(self):
        before = deepcopy(self.routed)
        result = self.execute()
        self.assertTrue(result["cycle_record"]["cycle_executed"])
        self.assertEqual(result["return_state"],"RETURN_ASSIMILATED")
        binding = result["cycle_record"]["genealogical_review_binding"]
        self.assertEqual(binding["plan_sha256"],gg._impact_digest(before["genealogical_review_history"][-1]))
        self.assertEqual(binding["selected_target_ids"],["RG-128"])
        graph = result["updated_graph"]
        self.assertEqual(graph["nodes"][:len(self.graph["nodes"])],self.graph["nodes"])
        self.assertEqual(graph["edges"][:len(self.graph["edges"])],self.graph["edges"])
        self.assertEqual(self.routed,before)
        self.assertTrue(gg.validate_genealogy_graph(graph)["valid"])
        node = graph["nodes"][-1]
        self.assertEqual(node["kind"],"EVENT")
        self.assertEqual(node["status"],"REGISTERED")
        self.assertEqual(node["ledger_event_sha256"],result["receipt"]["event_sha256"])
        links = graph["edges"][len(self.graph["edges"]):]
        self.assertTrue(any(e["relation"]=="AUDITS_BACK_TO" and e["target_id"]=="PR02-EVIDENCE-RG-128" for e in links))
        self.assertTrue(any(e["relation"]=="FEEDS_NEXT_CYCLE" and e["source_id"]=="PR02-EVIDENCE-RG-128" for e in links))
        recovered = gg.assimilate_genealogical_review_return(
            None, None, change_id="RETURN-TEST",
            plan_evidence_dir=ROOT, repository_root=ROOT,
            ledger_path=Path(result["receipt"]["ledger_path"]), event_sha256=result["receipt"]["event_sha256"])
        self.assertEqual(recovered, graph)
        self.assertEqual(gg._impact_digest(recovered),gg._impact_digest(graph))
        self.assertFalse(result["updated_queue"]["cycle_executed"])

    def test_forged_mapping_is_stopped_before_ledger(self):
        tampered = deepcopy(self.routed)
        tampered["genealogical_review_history"][-1]["mapped_reviews"][0]["node_id"]="F_ro-5"
        with self.assertRaisesRegex(ValueError,"reproduce"):
            self.execute(tampered)
        self.assertFalse(list(self.output.rglob("events.jsonl")))

    def test_unrouted_target_cannot_be_executed(self):
        bad = deepcopy(self.input)
        bad["rung_pass"]["target_ids"]=["NEVER-ROUTED"]
        with self.assertRaisesRegex(ValueError,"routed"):
            self.execute(cycle_input=bad)
        self.assertFalse(list(self.output.rglob("events.jsonl")))

    def test_ledger_tamper_cannot_create_return(self):
        result=self.execute()
        path=Path(result["receipt"]["ledger_path"])
        event=json.loads(path.read_text())
        event["cycle_record"]["genealogical_review_binding"]["change_id"]="FORGED"
        path.write_text(json.dumps(event)+"\n")
        with self.assertRaisesRegex(ValueError,"digest"):
            gg.assimilate_genealogical_review_return(
                self.routed,self.graph,change_id="RETURN-TEST",plan_evidence_dir=ROOT,
                repository_root=ROOT,ledger_path=path,event_sha256=result["receipt"]["event_sha256"])

    def test_failed_projection_recovers_without_reexecuting(self):
        from unittest.mock import patch
        with patch.object(gg,"append_genealogy_layer",side_effect=ValueError("controlled projection failure")):
            result=self.execute()
        self.assertEqual(result["return_state"],"LEDGER_PERSISTED_RETURN_PENDING")
        path=Path(result["receipt"]["ledger_path"])
        self.assertEqual(len(path.read_text().splitlines()),1)
        recovered=gg.assimilate_genealogical_review_return(
            None,None,change_id="RETURN-TEST",plan_evidence_dir=ROOT,
            repository_root=ROOT,ledger_path=path,event_sha256=result["receipt"]["event_sha256"])
        self.assertEqual(recovered["nodes"][-1]["ledger_event_sha256"],result["receipt"]["event_sha256"])
        self.assertEqual(len(path.read_text().splitlines()),1)

    def test_stale_graph_prevents_execution(self):
        stale=deepcopy(self.graph)
        stale["nodes"][0]["label"] += " revised"
        with self.assertRaisesRegex(ValueError,"Stale genealogy"):
            gg.execute_genealogical_review_step(
                self.routed,stale,self.ladder,self.input,change_id="RETURN-TEST",
                plan_evidence_dir=ROOT,repository_root=ROOT,evidence_dir=self.fixture.evidence,
                output_dir=self.output)
        self.assertFalse(list(self.output.rglob("events.jsonl")))

    def test_incomplete_review_is_recorded_but_does_not_feed_graph(self):
        bad=deepcopy(self.input)
        bad["target_results"][0]["formula_trace"]["object_profile"]["object_id"]="WRONG-OBJECT"
        result=self.execute(cycle_input=bad)
        self.assertFalse(result["cycle_record"]["cycle_executed"])
        self.assertEqual(result["return_state"],"INCOMPLETE_REVIEW_RECORDED")
        self.assertEqual(result["updated_graph"],self.graph)
        with self.assertRaisesRegex(ValueError,"Incomplete"):
            gg.assimilate_genealogical_review_return(
                None,None,change_id="RETURN-TEST",plan_evidence_dir=ROOT,
                repository_root=ROOT,ledger_path=result["receipt"]["ledger_path"],
                event_sha256=result["receipt"]["event_sha256"])

    def test_return_without_ancestral_chain_is_blocked(self):
        bad=deepcopy(self.graph)
        bad["edges"]=[e for e in bad["edges"] if not (
            e["source_id"]==gg.RETURN_BINDING and e["target_id"]=="CCRO-UE-R6")]
        with self.assertRaisesRegex(ValueError,"Return genealogy invalid"):
            gg.execute_genealogical_review_step(
                self.routed,bad,self.ladder,self.input,change_id="RETURN-TEST",
                plan_evidence_dir=ROOT,repository_root=ROOT,evidence_dir=self.fixture.evidence,
                output_dir=self.output)
        self.assertFalse(list(self.output.rglob("events.jsonl")))

    def test_prefix_of_previous_graph_preserved(self):
        for field,count,expected in PREFIX_DIGESTS:
            self.assertEqual(gg._impact_digest(self.graph[field][:count]),expected)


PREFIX_DIGESTS = [('nodes', 407, 'e84b4554c4e3edbf5c70472b3a3caaf07c80dad4645eab8692191c2c077795c8'), ('edges', 1101, 'bbeb251d35f562ea0137ac325e4d42fb318e22de426a4707405ebe0ec9df49cb'), ('layers', 22, '5886eb5ec248a41f2142de1f6ab73baa84552ef4e7dc8dd53a487595740584f2'), ('source_refs', 28, '234bd365e5114481fcc76cb0ed3e967dcbc3aae6578846f7333df274eb104c7f')]
