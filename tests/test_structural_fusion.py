import unittest

from ccro_cycle.structural_fusion import (
    build_affinity_graph,
    propose_fusion,
    build_dual_triad_group,
    score_affinity,
    validate_registry,
)


def profile(node_id, owner="N04", **overrides):
    value = {
        "id": node_id,
        "owner": owner,
        "purpose": "execute authorized document tool workflow",
        "inputs": ["document_id", "user_context"],
        "outputs": ["artifact_ref", "execution_result"],
        "function_tags": ["document", "tool", "execution"],
        "operation_tags": ["validate", "execute", "record"],
        "dependency_tags": ["tool_registry", "authorization"],
        "constraint_tags": ["fail_closed", "owner_bound"],
        "failure_modes": ["timeout", "authorization_denied"],
        "evidence_kinds": ["test", "execution_trace"],
        "fruit_signals": ["artifact_created", "result_observed"],
    }
    value.update(overrides)
    return value


class StructuralFusionTests(unittest.TestCase):
    def test_canonical_registry_binds_matrix_to_every_federated_nucleus(self):
        from pathlib import Path
        import json
        root = Path(__file__).resolve().parents[1]
        registry = json.loads((root / "data" / "ccro-soul-structural-fusion.v1.json").read_text(encoding="utf-8"))
        result = validate_registry(registry)
        self.assertTrue(result["valid"], result["findings"])
        self.assertEqual(result["nucleus_count"], 8)
        self.assertEqual({n["id"] for n in registry["nuclei"]}, {*(f"N0{i}" for i in range(1, 8)), "SARA"})
        for nucleus in registry["nuclei"]:
            self.assertEqual(nucleus["matrix_governance"]["matrix_id"], "CCRO-27-POSITION-UNIFIED-001")
            self.assertEqual(nucleus["matrix_governance"]["runtime_binding_state"], "PENDING_OWNER_ADAPTER")

    def test_matrix_reference_requires_inheritance_on_every_federated_nucleus(self):
        registry = {
            "nodes": [], "edges": [], "proposals": [],
            "nuclei": [{"id": "N01", "structure": ["gateway"], "function": "host", "relation": {"peers": []},
                        "governance_refs": {}, "fruit_refs": []}],
            "genealogy": {"foundations": [], "principles": [], "laws": [], "rules": [], "mechanisms": [], "links": []},
            "fruits": [], "source_refs": [],
            "operational_matrix_ref": {
                "record_id": "CCRO-27-POSITION-UNIFIED-001",
                "schema_path": "schemas/ccro-27-position-matrix.v1.schema.json",
                "data_path": "data/ccro-27-position-matrix.v1.json",
                "status": "CANDIDATE_NOT_CANONIZED"
            }
        }
        result = validate_registry(registry)
        codes = {item["code"] for item in result["findings"]}
        self.assertIn("NUCLEUS_MATRIX_INHERITANCE_MISSING", codes)
        self.assertIn("MATRIX_FEDERATION_OWNER_COVERAGE_INCOMPLETE", codes)

    def test_same_owner_and_same_contract_is_only_a_candidate(self):
        result = score_affinity(profile("A"), profile("B"))
        self.assertEqual(result["classification"], "SAME_FUNCTION_CANDIDATE")
        proposal = propose_fusion(result)
        self.assertEqual(proposal["mode"], "ALIAS_REVIEW")
        self.assertTrue(proposal["approval_required"])
        self.assertFalse(proposal["automatic_merge"])
        self.assertTrue(proposal["preserve_source_nodes"])
        self.assertEqual(proposal["dual_triad"]["pair_count"], 1)
        self.assertEqual({x["mode"] for x in proposal["dual_triad"]["pairs"][0]["triune_modes"]}, {"CREATE", "PRESERVE", "TRANSFORM"})
        self.assertTrue(proposal["dual_triad"]["pairs"][0]["simultaneous"])
        self.assertEqual(proposal["dual_triad"]["pairs"][0]["relation"]["fruit_status"], "NOT_OBSERVED")

    def test_different_owners_share_contract_not_implementation(self):
        result = score_affinity(profile("A", "N02"), profile("B", "N05"))
        self.assertEqual(result["classification"], "SHARED_CONTRACT_CANDIDATE")
        self.assertEqual(propose_fusion(result)["mode"], "SHARED_CONTRACT")

    def test_producer_consumer_is_complementary(self):
        producer = profile("PRODUCER", outputs=["transcript", "language_metadata"])
        consumer = profile("CONSUMER", owner="N02", inputs=["transcript", "language_metadata"])
        result = score_affinity(producer, consumer)
        self.assertEqual(result["classification"], "COMPLEMENTARY_CANDIDATE")
        self.assertGreaterEqual(result["directional_compatibility"]["left_to_right"], 0.60)

    def test_same_name_does_not_override_different_contract(self):
        left = profile("LEFT", purpose="audit and validate evidence", outputs=["finding"])
        right = profile("RIGHT", purpose="audit and validate evidence", outputs=["payment"])
        result = score_affinity(left, right)
        self.assertNotEqual(result["classification"], "SAME_FUNCTION_CANDIDATE")

    def test_missing_profile_is_unresolved_not_zero_truth(self):
        result = score_affinity(
            {"id": "A", "owner": "N01"},
            {"id": "B", "owner": "N02"},
        )
        self.assertEqual(result["classification"], "UNRESOLVED_INSUFFICIENT_PROFILE")
        self.assertIsNone(result["score"])

    def test_missing_owner_blocks_fusion_proposal(self):
        result = score_affinity(
            profile("A", owner=""),
            profile("B", owner="N02"),
        )
        self.assertEqual(result["classification"], "BLOCKED_UNKNOWN_OWNER")
        self.assertEqual(propose_fusion(result)["mode"], "BLOCKED_OWNER")

    def test_graph_preserves_input_nodes_and_identity(self):
        nodes = [profile("A"), profile("B", owner="N05"), profile("C", owner="N06", purpose="unrelated")]
        before = [dict(item) for item in nodes]
        edges = build_affinity_graph(nodes, min_score=0.10)
        self.assertEqual(nodes, before)
        self.assertTrue(all(edge["automatic_merge"] is False for edge in edges))
        self.assertEqual({item["id"] for item in nodes}, {"A", "B", "C"})

    def test_min_score_is_validated(self):
        with self.assertRaises(ValueError):
            build_affinity_graph([], min_score=1.1)

    def test_registry_rejects_unresolved_edge_endpoints(self):
        result = validate_registry({
            "nodes": [{"id": "A", "owner": "N01"}],
            "edges": [{"from": "A", "to": "MISSING", "relation": "CALLS"}],
        })
        self.assertFalse(result["valid"])
        self.assertIn("EDGE_ENDPOINT_UNRESOLVED", {item["code"] for item in result["findings"]})

    def test_registry_requires_non_destructive_approval(self):
        result = validate_registry({
            "nodes": [{"id": "A", "owner": "N01"}, {"id": "B", "owner": "N02"}],
            "proposals": [{
                "members": ["A", "B"],
                "rationale": "candidate",
                "approval_required": False,
                "automatic_merge": True,
                "preserve_source_nodes": False,
                "evidence_refs": [],
            }],
        })
        codes = {item["code"] for item in result["findings"]}
        self.assertIn("APPROVAL_GATE_REQUIRED", codes)
        self.assertIn("AUTOMATIC_MERGE_FORBIDDEN", codes)
        self.assertIn("SOURCE_PRESERVATION_REQUIRED", codes)

    def test_nucleus_without_fruit_is_not_complete(self):
        result = validate_registry({
            "nodes": [],
            "nuclei": [{
                "id": "N01",
                "structure": ["gateway"],
                "function": "host gateway",
                "relation": {"peers": ["N02"]},
                "fruit_refs": [],
            }],
        })
        codes = {item["code"] for item in result["findings"]}
        self.assertIn("NUCLEUS_FRUIT_NOT_PROVEN", codes)

    def test_verified_fruit_requires_observed_behavior_and_evidence(self):
        result = validate_registry({
            "nodes": [],
            "fruits": [{"id": "F1", "status": "VERIFIED", "observed_behavior": None, "evidence_refs": []}],
        })
        self.assertIn("FRUIT_EVIDENCE_REQUIRED", {item["code"] for item in result["findings"]})

    def test_relational_cycles_are_allowed_but_containment_cycles_are_not(self):
        allowed = validate_registry({
            "nodes": [{"id": "A", "owner": "N01"}, {"id": "B", "owner": "N02"}],
            "edges": [
                {"from": "A", "to": "B", "relation": "FEEDS_BACK"},
                {"from": "B", "to": "A", "relation": "FEEDS_BACK"},
            ],
        })
        blocked = validate_registry({
            "nodes": [{"id": "A", "owner": "N01"}, {"id": "B", "owner": "N02"}],
            "edges": [
                {"from": "A", "to": "B", "relation": "CONTAINS"},
                {"from": "B", "to": "A", "relation": "CONTAINS"},
            ],
        })
        self.assertNotIn("CONTAINMENT_CYCLE", {item["code"] for item in allowed["findings"]})
        self.assertIn("CONTAINMENT_CYCLE", {item["code"] for item in blocked["findings"]})

    def test_genealogy_links_must_resolve(self):
        result = validate_registry({
            "nodes": [],
            "genealogy": {
                "foundations": [{"id": "F1"}],
                "principles": [{"id": "P1"}],
                "laws": [],
                "rules": [],
                "mechanisms": [],
                "links": [{"from": "F1", "to": "MISSING", "relation": "FOUNDATION_TO_PRINCIPLE"}],
            },
        })
        self.assertIn("GENEALOGY_LINK_UNRESOLVED", {item["code"] for item in result["findings"]})


    def test_complete_four_level_genealogy_requires_mechanism_link(self):
        registry = {
            "nodes": [],
            "genealogy": {
                "foundations": [{"id": "F1"}],
                "principles": [{"id": "P1"}],
                "laws": [{"id": "L1"}],
                "rules": [{"id": "R1", "foundation_ref": "F1", "principle_ref": "P1", "law_refs": ["L1"], "mechanism_refs": ["M1"]}],
                "mechanisms": [{"id": "M1"}],
                "links": [
                    {"from": "F1", "to": "P1", "relation": "FOUNDATION_TO_PRINCIPLE"},
                    {"from": "P1", "to": "L1", "relation": "PRINCIPLE_TO_LAW"},
                    {"from": "L1", "to": "R1", "relation": "LAW_TO_RULE"},
                    {"from": "R1", "to": "M1", "relation": "RULE_TO_MECHANISM"},
                ],
            },
        }
        result = validate_registry(registry)
        codes = {item["code"] for item in result["findings"]}
        self.assertNotIn("GENEALOGY_CHAIN_INCOMPLETE", codes)
        self.assertNotIn("RULE_GENEALOGY_INCOMPLETE", codes)

    def test_missing_genealogy_edge_is_explicitly_incomplete(self):
        registry = {
            "nodes": [],
            "genealogy": {
                "foundations": [{"id": "F1"}],
                "principles": [{"id": "P1"}],
                "laws": [{"id": "L1"}],
                "rules": [{"id": "R1", "foundation_ref": "F1", "principle_ref": "P1", "law_refs": ["L1"], "mechanism_refs": ["M1"]}],
                "mechanisms": [{"id": "M1"}],
                "links": [
                    {"from": "F1", "to": "P1", "relation": "FOUNDATION_TO_PRINCIPLE"},
                    {"from": "P1", "to": "L1", "relation": "PRINCIPLE_TO_LAW"},
                    {"from": "R1", "to": "M1", "relation": "RULE_TO_MECHANISM"},
                ],
            },
        }
        result = validate_registry(registry)
        self.assertIn("GENEALOGY_CHAIN_INCOMPLETE", {item["code"] for item in result["findings"]})

    def test_rule_genealogy_references_must_resolve(self):
        registry = {
            "nodes": [],
            "genealogy": {
                "foundations": [{"id": "F1"}],
                "principles": [{"id": "P1"}],
                "laws": [{"id": "L1"}],
                "rules": [{"id": "R1", "foundation_ref": "F1", "principle_ref": "P1", "law_refs": ["MISSING"], "mechanism_refs": ["M1"]}],
                "mechanisms": [{"id": "M1"}],
                "links": [],
            },
        }
        result = validate_registry(registry)
        self.assertIn("RULE_GENEALOGY_REFERENCE_UNRESOLVED", {item["code"] for item in result["findings"]})

    def test_source_refs_require_commit_and_path_and_report_missing_blob(self):
        result = validate_registry({
            "nodes": [],
            "source_refs": [{"repository": "divibisoul/example", "commit_sha": "short", "path": "src/file.py"}],
        })
        codes = {item["code"] for item in result["findings"]}
        self.assertIn("SOURCE_COMMIT_INVALID", codes)
        self.assertIn("SOURCE_BLOB_SHA_PENDING", codes)

    def test_nucleus_governance_reference_must_resolve(self):
        result = validate_registry({
            "nodes": [],
            "genealogy": {
                "foundations": [{"id": "F1"}],
                "principles": [{"id": "P1"}],
                "laws": [{"id": "L1"}],
                "rules": [{"id": "R1", "foundation_ref": "F1", "principle_ref": "P1", "law_refs": ["L1"], "mechanism_refs": ["M1"]}],
                "mechanisms": [{"id": "M1"}],
                "links": [
                    {"from": "F1", "to": "P1", "relation": "FOUNDATION_TO_PRINCIPLE"},
                    {"from": "P1", "to": "L1", "relation": "PRINCIPLE_TO_LAW"},
                    {"from": "L1", "to": "R1", "relation": "LAW_TO_RULE"},
                    {"from": "R1", "to": "M1", "relation": "RULE_TO_MECHANISM"},
                ],
            },
            "nuclei": [{
                "id": "N01",
                "structure": ["gateway"],
                "function": "host",
                "relation": {"peers": ["N02"]},
                "governance_refs": {"foundation": "F-MISSING", "principle": "P1", "law": "L1", "rule": "R1"},
                "fruit_refs": [],
            }],
        })
        self.assertIn("NUCLEUS_GOVERNANCE_REFERENCE_UNRESOLVED", {item["code"] for item in result["findings"]})


    def test_three_member_fusion_uses_three_preserved_dual_triad_relations(self):
        proposal=build_dual_triad_group(["A","B","C"],["N01","N02","SARA"],"GROUP-3")
        self.assertEqual(proposal["pair_count"],3)
        pairs={tuple(sorted(p["id"] for p in item["poles"])) for item in proposal["pairs"]}
        self.assertEqual(pairs,{("A","B"),("A","C"),("B","C")})
        self.assertEqual(proposal["composition_relation"]["participant_refs"],["A","B","C"])
        self.assertEqual(proposal["composition_relation"]["fruit_status"],"NOT_OBSERVED")

    def test_registry_rejects_fusion_proposal_without_dual_triad(self):
        left=profile("A")
        right=profile("B")
        proposal=propose_fusion(score_affinity(left,right))
        del proposal["dual_triad"]
        registry={"nodes":[left,right],"edges":[],"proposals":[proposal],"nuclei":[],
                  "genealogy":{"foundations":[],"principles":[],"laws":[],"rules":[],"mechanisms":[],"links":[]},"source_refs":[]}
        result=validate_registry(registry)
        self.assertIn("PROPOSAL_DUAL_TRIAD_REQUIRED",{x["code"] for x in result["findings"]})

    def test_registry_requires_every_member_pair_and_group_relation(self):
        left=profile("A")
        right=profile("B")
        proposal=propose_fusion(score_affinity(left,right))
        proposal["dual_triad"]["pairs"]=[]
        registry={"nodes":[left,right],"edges":[],"proposals":[proposal],"nuclei":[],
                  "genealogy":{"foundations":[],"principles":[],"laws":[],"rules":[],"mechanisms":[],"links":[]},"source_refs":[]}
        result=validate_registry(registry)
        self.assertIn("PROPOSAL_DUAL_TRIAD_COVERAGE_INCOMPLETE",{x["code"] for x in result["findings"]})


if __name__ == "__main__":
    unittest.main()
