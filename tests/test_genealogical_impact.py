"""Tests of the existing cascade against the canonical candidate graph and queue."""
from copy import deepcopy
from pathlib import Path
import hashlib
import json
import tempfile
import unittest

from ccro_cycle import genealogy_graph as gg
from ccro_cycle.engine_v2 import cycle
from ccro_cycle.horizon import build_horizon_queue

ROOT = Path(__file__).resolve().parents[1]

class GenealogicalImpactTests(unittest.TestCase):
    def setUp(self):
        self.graph = gg.load_genealogy_graph()

    def test_known_foundation_discovers_actual_dependents_and_witness_edges(self):
        plan = gg.trace_genealogical_impact(self.graph, ["F_ro-5"])
        self.assertTrue(plan["traversal_complete"])
        self.assertFalse(plan["semantic_execution"])
        by_id = {x["node_id"]: x for x in plan["visits"]}
        self.assertIn("PR02-EVIDENCE-RG-128", by_id)
        self.assertTrue(by_id["PR02-EVIDENCE-RG-128"]["witness"])
        self.assertEqual(len(by_id), len(plan["visits"]))
        self.assertTrue(any(x["relation"] == "POTENTIAL_CROSSWALK_TO" for x in plan["review_frontier"]))
        self.assertFalse(any(x["relation"] in {"POTENTIAL_CROSSWALK_TO","CONFLICTS_WITH"}
                             for x in plan["traversed_relations"]))

    def test_bounded_cascade_preserves_unvisited_frontier(self):
        plan = gg.trace_genealogical_impact(self.graph, ["F_ro-5"], max_nodes=1)
        self.assertFalse(plan["traversal_complete"])
        self.assertEqual(plan["status"], "BLOCKED_PROPAGATION_SATURATION")
        self.assertTrue(plan["pending_frontier"])
        self.assertEqual(len(plan["visits"]), 1)

    def test_invalid_or_unknown_change_does_not_invent_nodes(self):
        with self.assertRaisesRegex(ValueError, "Unknown change node"):
            gg.trace_genealogical_impact(self.graph, ["NOT-IN-GRAPH"])

    def test_real_horizon_queue_prioritizes_verified_historical_review_target(self):
        data = ROOT/"data"
        evidence_path = "records/PR02-FORENSIC-REAPPLICATION-RECONCILIATION-20261229.json"
        evidence_ref = {"path": evidence_path, "sha256": hashlib.sha256((ROOT/evidence_path).read_bytes()).hexdigest()}
        with tempfile.TemporaryDirectory() as tmp:
            runtime = Path(tmp)/"runtime"
            result = cycle("RG-109",data/"tocha.v1.json",data/"rules.index.v1.json",
                           data/"engine-config.v1.json",data/"manifestations.v1.json",
                           runtime,data/"rg109-demo.received.json",ROOT,require_cumulative_governance=True)
            reapplication = json.loads((runtime/"reapplications"/(result["global_reapplication_id"]+".json")).read_text())
            queue = build_horizon_queue(result,reapplication,"IMPACT-TEST")
            before = deepcopy(queue)
            routed = gg.route_genealogical_review(queue,self.graph,change_id="CHANGE-TEST-01",
                       changed_node_ids=["F_ro-5"], evidence_refs=[evidence_ref],
                       evidence_dir=ROOT,repository_root=ROOT)
            routed_ids = [x["target_id"] for x in routed["items"]]
            plan = routed["genealogical_review_history"][-1]
            self.assertIn("RG-128", plan["prioritized_target_ids"])
            self.assertEqual(routed_ids[:len(plan["prioritized_target_ids"])],plan["prioritized_target_ids"])
            self.assertEqual(set(routed_ids),{x["target_id"] for x in before["items"]})
            self.assertEqual(routed["manifest"], before["manifest"])
            self.assertEqual({x["target_id"]:x for x in routed["items"]},{x["target_id"]:x for x in before["items"]})
            self.assertFalse(routed["cycle_executed"])
            self.assertTrue(plan["unmapped_review_node_ids"])
            self.assertEqual(queue,before)
            saturated = gg.route_genealogical_review(queue,self.graph,change_id="SATURATION-TEST",
                    changed_node_ids=["F_ro-5"],evidence_refs=[evidence_ref],evidence_dir=ROOT,
                    repository_root=ROOT,max_nodes=1)
            self.assertEqual(saturated["items"],before["items"])
            blocked = saturated["genealogical_review_history"][-1]
            self.assertTrue(blocked["pending_frontier"])
            self.assertFalse(blocked["prioritized_target_ids"])
            self.assertEqual(blocked["status"],"BLOCKED_PROPAGATION_SATURATION")
            with self.assertRaisesRegex(ValueError,"already exists"):
                gg.route_genealogical_review(routed,self.graph,change_id="CHANGE-TEST-01",
                    changed_node_ids=["F_ro-5"],evidence_refs=[evidence_ref],evidence_dir=ROOT,repository_root=ROOT)

    def test_invalid_evidence_blocks_before_queue_routing(self):
        with self.assertRaisesRegex(ValueError,"Evidence"):
            gg.route_genealogical_review({},self.graph,change_id="BAD",changed_node_ids=["F_ro-5"],
                    evidence_refs=[{"path":"not-present","sha256":"0"*64}],evidence_dir=ROOT,repository_root=ROOT)

    def test_descent_consumes_real_impact_and_keeps_unmapped_rungs_in_scope(self):
        from ccro_cycle.rung_ladder import create_ladder, append_rung, retroactively_apply_rule, validate_ladder, RG77_RULE_ID
        from test_rung_ladder import all_nine_rule_applications, rg77_application
        ladder=create_ladder(source_id="F_ro-5",source_text="Fixture using explicit real graph identity",
                     provenance="TEST_FIXTURE",first_rung_rule_applications=all_nine_rule_applications("F_ro-5"))
        ladder=append_rung(ladder,rung_id="JACOB-0002",label="Fixture without graph match",
                     source_id="UNMAPPED-FIXTURE",content="Explicitly unmapped",provenance="TEST",
                     rule_applications=all_nine_rule_applications("UNMAPPED-FIXTURE"))
        assessments={}
        for rung in ladder["rungs"]:
            a=rg77_application("TEST:"+rung["rung_id"])
            a["application_status"]="APPLIED"
            assessments[rung["rung_id"]]=a
        before=deepcopy(ladder)
        updated=retroactively_apply_rule(ladder,rule_id=RG77_RULE_ID,cycle_id="IMPACT-DESCENT",
                      applications_by_rung=assessments,changed_genealogy_ids=["F_ro-5"])
        record=updated["retroactive_cycles"][-1]
        self.assertEqual(record["target_rung_ids"],["JACOB-0001","JACOB-0002"])
        self.assertEqual(record["rung_impact_matches"][0]["matched_graph_ids"],["F_ro-5"])
        self.assertEqual(record["rung_impact_matches"][1]["mapping_state"],"NO_EXPLICIT_MATCH_REVIEW_STILL_REQUIRED")
        self.assertFalse(record["impact_review"]["semantic_execution"])
        self.assertEqual(validate_ladder(updated),[])
        record["impact_review"]["visits"].pop()
        self.assertIn("RETROACTIVE_IMPACT_INVALID:IMPACT-DESCENT",validate_ladder(updated))
        with self.assertRaisesRegex(ValueError,"propagation incomplete"):
            retroactively_apply_rule(ladder,rule_id=RG77_RULE_ID,cycle_id="IMPACT-SATURATION",
                     applications_by_rung=assessments,changed_genealogy_ids=["F_ro-5"],max_impact_nodes=1)
        self.assertEqual(ladder,before)

    def test_original_graph_prefix_preserved(self):
        def digest(value):
            return hashlib.sha256(json.dumps(value,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode()).hexdigest()
        for key,count,expected in (
            ('nodes', 406, '1b1a4d1625092c19ed787e2d9deb4db76c38d303478f167624755ab9c27e02df'),
            ('edges', 1098, '36a689df845bfd1f753731581dffb192f589b77217f496ea448791f1052158a2'),
            ('layers', 21, 'ea3ddfe95e0391bfcee17eb5a9d3f1dd6551f8c23a09198ee29bca3c1fe885d7'),
            ('source_refs', 27, '7f308eb810c9780028a3bfd4061c0d2bb490b7a91706fcbebe047f6f73930512'),
        ):
            self.assertEqual(digest(self.graph[key][:count]),expected)

    def test_full_local_execution_artifact_is_lossless_and_preserves_scope(self):
        import gzip
        folder=ROOT/"records/evidence/ccro-local-impact-20261229"
        receipt=json.loads((folder/"local-impact-routing.receipt.json").read_text())
        packed=(folder/"local-impact-routing.full.json.gz").read_bytes()
        self.assertEqual(hashlib.sha256(packed).hexdigest(),receipt["compressed_sha256"])
        raw=gzip.decompress(packed)
        self.assertEqual(hashlib.sha256(raw).hexdigest(),receipt["uncompressed_sha256"])
        observed=json.loads(raw)
        source,routed=observed["source_queue"],observed["routed_queue"]
        plan=routed["genealogical_review_history"][-1]
        self.assertEqual(plan["genealogy_sha256"],receipt["graph_sha256"])
        self.assertEqual(len(plan["visits"]),receipt["visited_nodes"])
        self.assertEqual(len(plan["traversed_relations"]),receipt["traversed_directed_relations"])
        self.assertEqual(len(plan["review_frontier"]),receipt["review_frontier_entries"])
        self.assertEqual(len(plan["prioritized_target_ids"]),receipt["prioritized_targets"])
        self.assertEqual(len(plan["unmapped_review_node_ids"]),receipt["unmapped_review_nodes"])
        self.assertEqual(len(source["items"]),receipt["existing_horizon_targets"])
        self.assertEqual(source["manifest"],routed["manifest"])
        self.assertEqual({x["target_id"]:x for x in source["items"]},
                         {x["target_id"]:x for x in routed["items"]})
        self.assertFalse(routed["cycle_executed"])
