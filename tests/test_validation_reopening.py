import unittest
from copy import deepcopy
from ccro_cycle.genealogy_graph import load_genealogy_graph, validate_genealogy_graph

class ValidationReopeningTests(unittest.TestCase):
    def test_evidence_alone_does_not_validate_a_new_edge(self):
        graph = load_genealogy_graph()
        edge = deepcopy(graph["edges"][0])
        edge.update(id="TEST-VALIDATED-WITHOUT-REOPEN", status="VALIDATED", evidence_refs=["test:evidence"])
        graph["edges"].append(edge)
        result = validate_genealogy_graph(graph)
        self.assertFalse(result["valid"])
        self.assertIn("GRAPH_VALIDATED_EDGE_REOPEN_REQUIRED", {f["code"] for f in result["findings"]})

    def test_existing_two_w3c_validations_remain_immutable_and_have_bound_reopens(self):
        graph = load_genealogy_graph()
        records = [node for node in graph["nodes"] if "validation_reopen" in node]
        validated = [e for e in graph["edges"] if e.get("status") == "VALIDATED"]
        self.assertEqual({r["validation_reopen"]["edge_id"] for r in records},
                         {e["id"] for e in validated})
        self.assertTrue(validate_genealogy_graph(graph)["valid"])
        self.assertTrue(all("reopen_trigger" not in e for e in validated))

    def test_missing_legacy_supplement_rejects_validation(self):
        graph = load_genealogy_graph()
        graph["nodes"] = [n for n in graph["nodes"] if "validation_reopen" not in n]
        result = validate_genealogy_graph(graph)
        self.assertIn("GRAPH_VALIDATED_EDGE_REOPEN_REQUIRED", {f["code"] for f in result["findings"]})

    def test_stale_digest_rejects_revised_evidence(self):
        graph = load_genealogy_graph()
        edge = next(e for e in graph["edges"] if e["status"] == "VALIDATED")
        edge["evidence_refs"].append("test:changed-evidence")
        result = validate_genealogy_graph(graph)
        self.assertFalse(result["valid"])
        self.assertIn("GRAPH_REOPEN_RECORD_INVALID", {f["code"] for f in result["findings"]})

    def test_missing_reciprocal_link_rejects_record(self):
        graph = load_genealogy_graph()
        node = next(n for n in graph["nodes"] if "validation_reopen" in n)
        graph["edges"] = [e for e in graph["edges"] if not (
            e["source_id"] == node["id"] and e["target_id"] == "DF-P04")]
        self.assertIn("GRAPH_REOPEN_RECORD_INVALID",
                      {f["code"] for f in validate_genealogy_graph(graph)["findings"]})

    def test_valid_direct_trigger_without_supplement(self):
        graph = load_genealogy_graph()
        edge = deepcopy(graph["edges"][0])
        edge.update(id="TEST-VALIDATED-WITH-REOPEN", status="VALIDATED", evidence_refs=["test:evidence"],
                    reopen_trigger={"events":["source changes"],"review_period_days":30})
        graph["edges"].append(edge)
        self.assertTrue(validate_genealogy_graph(graph)["valid"])

    def test_invalid_trigger_types_and_periods(self):
        for trigger in ({"events":["change"],"review_period_days":True},
                        {"events":["change"],"review_period_days":0},
                        {"events":[],"review_period_days":30},
                        {"events":[" "],"review_period_days":30},
                        "review someday"):
            with self.subTest(trigger=trigger):
                graph = load_genealogy_graph()
                edge = deepcopy(graph["edges"][0])
                edge.update(id="TEST-INVALID-REOPEN", status="VALIDATED", evidence_refs=["test:evidence"],
                            reopen_trigger=trigger)
                graph["edges"].append(edge)
                self.assertIn("GRAPH_VALIDATED_EDGE_REOPEN_REQUIRED",
                              {f["code"] for f in validate_genealogy_graph(graph)["findings"]})

    def test_duplicate_additive_reopen_detected(self):
        graph = load_genealogy_graph()
        node = deepcopy(next(n for n in graph["nodes"] if "validation_reopen" in n))
        oldid=node["id"]
        node["id"] += "-DUPLICATE"
        graph["nodes"].append(node)
        for e in tuple(graph["edges"]):
            if e["source_id"]==oldid:
                graph["edges"].append({**e,"id":e["id"]+"-DUPLICATE","source_id":node["id"]})
        self.assertIn("GRAPH_REOPEN_RECORD_DUPLICATE",
                      {f["code"] for f in validate_genealogy_graph(graph)["findings"]})

    def test_all_received_fplr_namespaced_and_traceable(self):
        from ccro_cycle.genealogy_graph import trace_foundations
        graph=load_genealogy_graph()
        records=[n for n in graph["nodes"] if n.get("identity_scope")=="FORMULACAO_RECEBIDA_20261230_NOT_CANONICAL_CORE"]
        self.assertEqual(len(records),50)
        self.assertEqual({n["source_id"] for n in records}, {f"{a}{b}" for a,count in [("F",13),("P",8),("L",12),("R",17)] for b in range(1,count+1)})
        self.assertTrue(all(n["status"]=="RECEIVED" for n in records))
        self.assertTrue(all(not n["id"].startswith("CORE-") for n in records))
        for n in records:
            if n["kind"]=="RULE":
                self.assertTrue(trace_foundations(graph,n["id"])["foundation_ids"],n["id"])

    def test_received_external_crosswalks_remain_candidates(self):
        graph=load_genealogy_graph()
        rows=[r for n in graph["nodes"] if n.get("identity_scope")=="FORMULACAO_RECEBIDA_20261230_NOT_CANONICAL_CORE" for r in n["external_relations"]]
        self.assertEqual(len(rows),28)
        self.assertEqual({r["source_id"] for r in rows},{f"DISCIPLINE-SRC-{i:02}" for i in range(1,29)})
        for r in rows:
            self.assertEqual(r["status"],"PROPOSED_NOT_SEMANTICALLY_VALIDATED")
            self.assertTrue(all(r[k] for k in ("dual_triune","limitations","test","source_review")))
