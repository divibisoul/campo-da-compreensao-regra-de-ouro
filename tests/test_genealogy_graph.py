import json
import unittest
from copy import deepcopy
from pathlib import Path

from ccro_cycle.genealogy_graph import (
    append_genealogy_layer,
    expansion_frontier,
    trace_foundations,
    validate_genealogy_graph,
    validate_ccro_operation_topology,
)


class GenealogyGraphTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        root = Path(__file__).resolve().parents[1]
        cls.graph = json.loads(
            (root / "data" / "ccro-prompt-v4-candidate-genealogy.v1.json").read_text(
                encoding="utf-8"
            )
        )

    def test_partial_v4_graph_validates_without_canonization(self):
        result = validate_genealogy_graph(self.graph)
        self.assertTrue(result["valid"], result["findings"])
        self.assertEqual(self.graph["state"], "PROPOSED_NOT_CANONIZED")
        self.assertGreaterEqual(result["node_count"], 30)
        self.assertGreaterEqual(result["edge_count"], 40)

    def test_rule_trace_reaches_its_foundation(self):
        result = trace_foundations(self.graph, "V4-R1")
        self.assertEqual(result["foundation_ids"], ["V4-F1"])
        self.assertTrue(result["complete"])

    def test_incomplete_rule_fragment_remains_a_gap(self):
        result = trace_foundations(self.graph, "V4-R9-FRAGMENT")
        self.assertEqual(result["gap_ids"], ["V4-R9-FRAGMENT"])
        self.assertFalse(result["complete"])

    def test_frontier_exposes_source_gaps_and_historical_candidates(self):
        frontier = expansion_frontier(self.graph)
        self.assertIn("V4-GAP-F3-SECOND-PRINCIPLE", frontier["gap_ids"])
        self.assertIn("V4-GAP-L5-SECOND-RULE", frontier["gap_ids"])
        self.assertIn("V2-SUMMARY-P6", frontier["candidate_ids"])
        self.assertIn("V2-SUMMARY-R12", frontier["candidate_ids"])

    def test_append_genealogy_layer_preserves_existing_history(self):
        original = deepcopy(self.graph)
        new_node = {
            "id": "TEST-CASCADE-MECHANISM-01",
            "kind": "MECHANISM",
            "label": "Mechanism candidate derived from a new investigation",
            "status": "CANDIDATE",
            "provenance_refs": ["TEST_SOURCE_01"],
            "evidence_refs": [],
        }
        new_edge = {
            "id": "TEST-CASCADE-EDGE-01",
            "source_id": "TEST-CASCADE-MECHANISM-01",
            "target_id": "V4-R1",
            "relation": "DEPENDS_ON",
            "status": "PROPOSED",
            "provenance_refs": ["TEST_SOURCE_01"],
            "evidence_refs": [],
        }
        updated = append_genealogy_layer(
            self.graph,
            layer_id="TEST-LAYER-01",
            source_ref="TEST_SOURCE_01",
            nodes=[new_node],
            edges=[new_edge],
        )
        self.assertEqual(len(updated["nodes"]), len(original["nodes"]) + 1)
        self.assertEqual(len(updated["edges"]), len(original["edges"]) + 1)
        self.assertEqual(len(original["nodes"]), len(self.graph["nodes"]))
        self.assertEqual(updated["nodes"][:len(original["nodes"])], original["nodes"])
        self.assertEqual(updated["edges"][:len(original["edges"])], original["edges"])
        self.assertEqual(updated["layers"][-1]["added_node_ids"], ["TEST-CASCADE-MECHANISM-01"])

    def test_append_cannot_overwrite_existing_node_identity(self):
        node = deepcopy(self.graph["nodes"][0])
        with self.assertRaisesRegex(ValueError, "replace or duplicate"):
            append_genealogy_layer(
                self.graph,
                layer_id="TEST-LAYER-DUPLICATE",
                source_ref="TEST_SOURCE_02",
                nodes=[node],
                edges=[],
            )

    def test_validated_edge_requires_evidence(self):
        graph = deepcopy(self.graph)
        graph["edges"][0]["status"] = "VALIDATED"
        graph["edges"][0]["evidence_refs"] = []
        result = validate_genealogy_graph(graph)
        self.assertIn(
            "GRAPH_VALIDATED_EDGE_WITHOUT_EVIDENCE",
            {item["code"] for item in result["findings"]},
        )

    def test_unresolved_edge_endpoint_fails_closed(self):
        graph = deepcopy(self.graph)
        graph["edges"][0]["target_id"] = "MISSING-NODE"
        result = validate_genealogy_graph(graph)
        self.assertIn(
            "GRAPH_EDGE_TARGET_UNRESOLVED",
            {item["code"] for item in result["findings"]},
        )

    def test_gap_without_reason_fails_closed(self):
        graph = deepcopy(self.graph)
        gap = next(node for node in graph["nodes"] if node["kind"] == "GAP")
        del gap["missing_reason"]
        result = validate_genealogy_graph(graph)
        self.assertIn(
            "GRAPH_NODE_GAP_REASON_REQUIRED",
            {item["code"] for item in result["findings"]},
        )

    def test_summary_only_historical_rules_remain_candidates(self):
        result = validate_genealogy_graph(self.graph)
        warning_codes = {item["code"] for item in result["findings"] if item["severity"] == "WARNING"}
        self.assertIn("GRAPH_RULE_TRACE_BLOCKED_SOURCE", warning_codes)
        self.assertEqual(
            next(node for node in self.graph["nodes"] if node["id"] == "V2-SUMMARY-R10")["status"],
            "CANDIDATE",
        )



    def test_cc_ro_relational_field_is_one_system_with_distinct_functions(self):
        ids = [
            "CCRO-FIELD-COMPREHENSION",
            "CCRO-FIELD-GOLDEN-RULE",
            "CCRO-FIELD-RELATIONAL",
        ]
        nodes = {item["id"]: item for item in self.graph["nodes"]}
        for node_id in ids:
            self.assertIn(node_id, nodes)
            self.assertEqual(nodes[node_id]["kind"], "PERSPECTIVE")
            self.assertEqual(nodes[node_id]["status"], "RECEIVED")
        relations = {
            (edge["source_id"], edge["target_id"], edge["relation"])
            for edge in self.graph["edges"]
        }
        for a in ids:
            for b in ids:
                if a != b:
                    self.assertIn((a, b, "COMPLEMENTS"), relations)
        self.assertIn(
            ("GAP-RELATIONAL-MEASURE-UNDEFINED", "CCRO-FIELD-RELATIONAL", "DEPENDS_ON"),
            relations,
        )

    def test_symbolic_design_and_engineering_proof_are_not_collapsed(self):
        symbol = "PERSPECTIVE-SYMBOL-TO-ENGINEERING"
        gate = "MECHANISM-CODE-TEST-EVIDENCE-GATE"
        relations = {
            (edge["source_id"], edge["target_id"], edge["relation"])
            for edge in self.graph["edges"]
        }
        self.assertIn((gate, symbol, "DEPENDS_ON"), relations)
        self.assertIn((symbol, gate, "COMPLEMENTS"), relations)

    def test_six_divine_identities_remain_distinct_and_reciprocal(self):
        ids = [
            "DIVINE-BRAHMA-IDENTITY", "DIVINE-SARASWATI-IDENTITY",
            "DIVINE-VISHNU-IDENTITY", "DIVINE-LAKSHMI-IDENTITY",
            "DIVINE-SHIVA-IDENTITY", "DIVINE-SHAKTI-IDENTITY",
        ]
        nodes = {item["id"]: item for item in self.graph["nodes"]}
        for node_id in ids:
            self.assertIn(node_id, nodes)
            self.assertEqual(nodes[node_id]["kind"], "PERSPECTIVE")
            self.assertEqual(nodes[node_id]["status"], "RECEIVED")
        relations = {
            (edge["source_id"], edge["target_id"], edge["relation"])
            for edge in self.graph["edges"]
        }
        for a, b in [
            (ids[0], ids[1]), (ids[2], ids[3]), (ids[4], ids[5])
        ]:
            self.assertIn((a, b, "COMPLEMENTS"), relations)
            self.assertIn((b, a, "COMPLEMENTS"), relations)

    def test_each_dual_nucleus_has_its_own_cycle_and_all_three_relate(self):
        cycles = [
            "CYCLE-BRAHMA-SARASWATI",
            "CYCLE-VISHNU-LAKSHMI",
            "CYCLE-SHIVA-SHAKTI",
        ]
        nodes = {item["id"]: item for item in self.graph["nodes"]}
        for cycle in cycles:
            self.assertIn(cycle, nodes)
            self.assertIn("beginning, middle and end", nodes[cycle]["label"])
        relations = {
            (edge["source_id"], edge["target_id"], edge["relation"])
            for edge in self.graph["edges"]
        }
        self.assertIn((cycles[0], cycles[1], "FEEDS_NEXT_CYCLE"), relations)
        self.assertIn((cycles[1], cycles[2], "FEEDS_NEXT_CYCLE"), relations)
        self.assertIn((cycles[2], cycles[0], "FEEDS_NEXT_CYCLE"), relations)

    def test_provider_and_triune_recursion_remain_received_not_engineering_proof(self):
        provider = next(item for item in self.graph["nodes"] if item["id"] == "V4-PROVIDER-DIVINE-SUPREME")
        existence = next(item for item in self.graph["nodes"] if item["id"] == "V4-EXISTENCE-NOT-BOUNDED-BY-LOCAL-DEGREE")
        triune = next(item for item in self.graph["nodes"] if item["id"] == "V4-TRIUNE-DUAL-RECURSION-1-2-3-1")
        self.assertEqual(provider["status"], "RECEIVED")
        self.assertEqual(existence["status"], "RECEIVED")
        self.assertEqual(triune["status"], "RECEIVED")
        self.assertTrue(all(
            edge["status"] == "PROPOSED"
            for edge in self.graph["edges"]
            if edge["source_id"] in {provider["id"], existence["id"], triune["id"]}
        ))

    def test_triune_cycle_yields_fruit_and_execution_boundary_depends_on_r2(self):
        relations = {
            (edge["source_id"], edge["target_id"], edge["relation"])
            for edge in self.graph["edges"]
        }
        triune = "V4-TRIUNE-DUAL-RECURSION-1-2-3-1"
        fruit = "FRUIT-NESTED-TRIUNE-CYCLE-20261228"
        bounded = "MECHANISM-BOUNDED-EXECUTION-20261228"
        self.assertIn((triune, fruit, "PRODUCES"), relations)
        self.assertIn((fruit, triune, "FEEDS_NEXT_CYCLE"), relations)
        self.assertIn((bounded, "V4-R2", "DEPENDS_ON"), relations)

    def test_five_prompt_families_are_preserved_as_summary_candidates(self):
        prompt_ids = [f"PROMPT-FAMILY-0{i}-202612{d}" for i, d in enumerate(
            ["24", "25", "26", "27", "28"], start=1
        )]
        for node_id in prompt_ids:
            node = next(item for item in self.graph["nodes"] if item["id"] == node_id)
            self.assertEqual(node["kind"], "PERSPECTIVE")
            self.assertEqual(node["status"], "CANDIDATE")
            self.assertEqual(node["source_detail_state"], "SUMMARY_ONLY")

    def test_perspective_exchange_is_bidirectional_and_produces_third_fruit(self):
        relations = {
            (edge["source_id"], edge["target_id"], edge["relation"])
            for edge in self.graph["edges"]
        }
        a = "PERSPECTIVE-NARROWER-20261228"
        b = "PERSPECTIVE-BROADER-20261228"
        fruit = "FRUIT-PERSPECTIVE-EXCHANGE-20261228"
        self.assertIn((a, b, "COMPLEMENTS"), relations)
        self.assertIn((b, a, "COMPLEMENTS"), relations)
        self.assertIn((a, fruit, "PRODUCES"), relations)
        self.assertIn((b, fruit, "PRODUCES"), relations)

    def test_label_only_gap_branches_to_investigation_and_retroactive_descent(self):
        relations = {
            (edge["source_id"], edge["target_id"], edge["relation"])
            for edge in self.graph["edges"]
        }
        gap = "GAP-LABEL-ONLY-CC-20261228"
        investigation = "MECHANISM-GAP-INVESTIGATION-CASCADE-20261228"
        descent = "MECHANISM-RETROACTIVE-DESCENT-20261228"
        self.assertIn((gap, investigation, "PRODUCES"), relations)
        self.assertIn((investigation, descent, "FEEDS_NEXT_CYCLE"), relations)

    def test_unresolved_law_slot_can_manifest_only_to_unresolved_rule_slot(self):
        result = validate_genealogy_graph(self.graph)
        self.assertTrue(result["valid"], result["findings"])

        graph = deepcopy(self.graph)
        edge = next(item for item in graph["edges"] if item["id"] == "E-GAP-L6-RULE1")
        edge["target_id"] = "V4-R1"
        result = validate_genealogy_graph(graph)
        self.assertIn(
            "GRAPH_MANIFESTS_AS_TYPE_INVALID",
            {item["code"] for item in result["findings"]},
        )

    def test_malformed_node_and_edge_enums_fail_closed_without_exception(self):
        graph = deepcopy(self.graph)
        graph["nodes"][0]["kind"] = []
        graph["nodes"][1]["status"] = {}
        graph["edges"][0]["relation"] = []
        graph["edges"][1]["status"] = {}
        result = validate_genealogy_graph(graph)
        codes = {item["code"] for item in result["findings"]}
        self.assertIn("GRAPH_NODE_KIND_INVALID", codes)
        self.assertIn("GRAPH_NODE_STATUS_INVALID", codes)
        self.assertIn("GRAPH_EDGE_RELATION_INVALID", codes)
        self.assertIn("GRAPH_EDGE_STATUS_INVALID", codes)

    def test_trace_foundations_rejects_malformed_node_id(self):
        result = trace_foundations(self.graph, [])
        self.assertFalse(result["complete"])
        self.assertEqual(result["foundation_ids"], [])


    def test_universal_reciprocal_self_evolving_skill_is_registered_additively(self):
        nodes = {item["id"]: item for item in self.graph["nodes"]}
        required = [
            "CCRO-UE-F1", "CCRO-UE-F2", "CCRO-UE-F3",
            "CCRO-UE-P1", "CCRO-UE-P2", "CCRO-UE-P3", "CCRO-UE-P4",
            "CCRO-UE-L1", "CCRO-UE-L2", "CCRO-UE-L3", "CCRO-UE-L4", "CCRO-UE-L5",
            "CCRO-UE-R1", "CCRO-UE-R2", "CCRO-UE-R3", "CCRO-UE-R4", "CCRO-UE-R5", "CCRO-UE-R6",
            "CCRO-UNIVERSAL-SELF-EVOLVING-SKILL",
            "CCRO-UE-FRUIT-REGISTRATION-20261229",
        ]
        self.assertTrue(set(required).issubset(nodes))
        self.assertEqual(nodes["CCRO-UNIVERSAL-SELF-EVOLVING-SKILL"]["status"], "CANDIDATE")
        self.assertEqual(nodes["CCRO-UE-FRUIT-REGISTRATION-20261229"]["canonicality"], "DOCUMENTARY_MANIFESTATION_ONLY")

    def test_universal_skill_preserves_fplr_genealogy_and_reciprocal_application(self):
        relations = {
            (edge["source_id"], edge["target_id"], edge["relation"])
            for edge in self.graph["edges"]
        }
        for p in ["CCRO-UE-P1", "CCRO-UE-P2", "CCRO-UE-P3", "CCRO-UE-P4"]:
            self.assertIn((p, "CCRO-UE-F1", "DERIVES_FROM"), relations)
        for law in ["CCRO-UE-L1", "CCRO-UE-L2", "CCRO-UE-L3", "CCRO-UE-L4", "CCRO-UE-L5"]:
            self.assertIn((law, "CCRO-UE-P1", "DERIVES_FROM"), relations)
        for rule in ["CCRO-UE-R1", "CCRO-UE-R2", "CCRO-UE-R3", "CCRO-UE-R4", "CCRO-UE-R5", "CCRO-UE-R6"]:
            self.assertIn((rule, "CCRO-UE-L1", "DERIVES_FROM"), relations)
        skill = "CCRO-UNIVERSAL-SELF-EVOLVING-SKILL"
        for item in [
            "CCRO-UE-F1", "CCRO-UE-F2", "CCRO-UE-F3",
            "CCRO-UE-P1", "CCRO-UE-P2", "CCRO-UE-P3", "CCRO-UE-P4",
            "CCRO-UE-L1", "CCRO-UE-L2", "CCRO-UE-L3", "CCRO-UE-L4", "CCRO-UE-L5",
            "CCRO-UE-R1", "CCRO-UE-R2", "CCRO-UE-R3", "CCRO-UE-R4", "CCRO-UE-R5", "CCRO-UE-R6",
        ]:
            self.assertIn((skill, item, "DEPENDS_ON"), relations)
        self.assertIn((skill, "CCRO-UE-FRUIT-REGISTRATION-20261229", "PRODUCES"), relations)
        self.assertIn(("CCRO-UE-FRUIT-REGISTRATION-20261229", skill, "FEEDS_NEXT_CYCLE"), relations)



    def test_audit_and_restructure_are_internal_dual_and_execution_completes_triune(self):
        topology = validate_ccro_operation_topology(self.graph)
        self.assertTrue(topology["valid"], topology["findings"])
        metadata = self.graph["operation_topology"]
        self.assertEqual(metadata["operation_scope"], "INTERNAL_TO_CCRO")
        self.assertEqual(metadata["duality"], "AUDIT_AND_RESTRUCTURE")
        self.assertEqual(metadata["triune"], "DUAL_PLUS_EXECUTION")
        self.assertNotEqual(metadata["execution_node_id"], metadata["relational_field_node_id"])
        self.assertEqual(
            metadata["execution_role"],
            "THIRD_FUNCTIONAL_DIMENSION_NOT_THIRD_ONTOLOGICAL_POLE",
        )

    def test_operation_topology_fails_closed_when_execution_link_is_missing(self):
        graph = deepcopy(self.graph)
        graph["edges"] = [
            edge for edge in graph["edges"]
            if edge["id"] != "E-CCRO-OP-TRIUNE-EXECUTION"
        ]
        result = validate_genealogy_graph(graph)
        self.assertIn(
            "OPERATION_TOPOLOGY_EDGE_REQUIRED",
            {item["code"] for item in result["findings"]},
        )


    def test_operation_topology_malformed_metadata_fails_closed_without_exception(self):
        graph = deepcopy(self.graph)
        graph["operation_topology"]["execution_node_id"] = []
        result = validate_genealogy_graph(graph)
        self.assertIn(
            "OPERATION_TOPOLOGY_FIELD_REQUIRED",
            {item["code"] for item in result["findings"]},
        )


    def test_mar_reciprocity_capability_principle_process_and_modules_are_crosswalked(self):
        nodes = {item["id"]: item for item in self.graph["nodes"]}
        self.assertEqual(nodes["SYSTEM-GLOBAL"]["kind"], "ORGANISM")
        self.assertEqual(nodes["CAP-ROG-01"]["kind"], "CAPABILITY")
        self.assertEqual(nodes["PRIN-RECIP-01"]["kind"], "PRINCIPLE")
        self.assertEqual(nodes["PROC-RECIP-01"]["kind"], "PROCESS")
        self.assertEqual(nodes["PROC-RECIP-01"]["source_detail_state"], "PROPOSED_NOT_IMPLEMENTED")
        self.assertTrue(all(f"M{i:02d}" in nodes for i in range(1, 11)))
        self.assertTrue(all(f"DG-{i:02d}" in nodes for i in range(1, 8)))
        self.assertEqual(sum(item["id"] == "M07" for item in self.graph["nodes"]), 1)
        self.assertNotIn("M11", nodes)
        edges = {
            (item["source_id"], item["target_id"], item["relation"])
            for item in self.graph["edges"]
        }
        self.assertIn(("M07", "CAP-ROG-01", "AUDITS_CAPABILITY"), edges)
        self.assertIn(("PROC-RECIP-01", "M07", "POTENTIAL_CROSSWALK_TO"), edges)
        self.assertIn(("PROC-RECIP-01", "M09", "POTENTIAL_CROSSWALK_TO"), edges)
        self.assertIn(("PRIN-RECIP-01", "CCRO-UE-P1", "POTENTIAL_CROSSWALK_TO"), edges)
        self.assertIn(("CAP-ROG-01", "CCRO-OP-TRIUNE", "POTENTIAL_CROSSWALK_TO"), edges)
        self.assertTrue(validate_genealogy_graph(self.graph)["valid"])


    def test_ro_received_fplr_aliases_form_candidate_genealogy_without_canonization(self):
        nodes = {item["id"]: item for item in self.graph["nodes"]}
        expected = {
            **{f"F_ro-{i}": "FOUNDATION" for i in range(1, 7)},
            **{f"P_ro-{i}": "PRINCIPLE" for i in range(1, 8)},
            **{f"L_ro-{i}": "LAW" for i in range(1, 8)},
            **{f"R_ro-{i}": "RULE" for i in range(1, 6)},
        }
        for node_id, kind in expected.items():
            self.assertIn(node_id, nodes)
            self.assertEqual(nodes[node_id]["kind"], kind)
            self.assertEqual(nodes[node_id]["source_detail_state"], "ALIAS_OF_ORIGIN_NOT_CANONICAL_GLOBAL_ID")
        self.assertEqual(nodes["R_ro-5"]["status"], "BLOCKED_SOURCE")
        self.assertIn("U1, U2 e U3", nodes["R_ro-5"]["missing_reason"])
        self.assertEqual(nodes["GAP-RO-GATE-1-2-UNIVERSES"]["kind"], "GAP")
        self.assertTrue(validate_genealogy_graph(self.graph)["valid"])


    def test_blocked_received_rule_requires_explicit_gap_and_does_not_fake_foundation(self):
        result = validate_genealogy_graph(self.graph)
        self.assertTrue(result["valid"], result["findings"])
        self.assertIn(
            "GRAPH_RULE_TRACE_BLOCKED_SOURCE",
            {item["code"] for item in result["findings"]},
        )
        broken = deepcopy(self.graph)
        broken["edges"] = [
            edge for edge in broken["edges"]
            if edge["id"] != "E-RRO5-GAP"
        ]
        result_without_gap = validate_genealogy_graph(broken)
        self.assertFalse(result_without_gap["valid"])
        self.assertIn(
            "GRAPH_RULE_LAW_TRACE_REQUIRED",
            {item["code"] for item in result_without_gap["findings"]},
        )


    def test_self_control_architecture_preserves_19_organs_3_gates_8_states_and_related_axes(self):
        result = validate_genealogy_graph(self.graph)
        self.assertTrue(result["valid"], result["findings"])
        metadata = self.graph["self_control_architecture"]
        self.assertEqual(metadata["architecture"], "1-30-1")
        self.assertTrue(metadata["not_ro_exclusive"])
        self.assertEqual(metadata["mode_counts"], {"organs": 19, "gates": 3, "claim_states": 8, "total": 30})
        self.assertEqual(len(metadata["audit_dimension_node_ids"]), 14)
        self.assertEqual(len(metadata["p1_layer_node_ids"]), 5)
        self.assertEqual(len(metadata["nutrition_class_node_ids"]), 6)

    def test_ro_org18_brahma_vishnu_conflict_is_preserved(self):
        nodes = {item["id"]: item for item in self.graph["nodes"]}
        record = nodes["RO-ORG-18"]["source_record"]
        self.assertEqual(set(record["t1_emphasis_variants"]), {"Brahma", "Vishnu"})
        self.assertEqual(record["t1_mapping_state"], "VARIANTS_PRESERVED_NO_EXCLUSIVE_SELECTION")

    def test_gate_1_equals_2_universes_is_not_mapped_to_manifest_gate_1(self):
        nodes = {item["id"]: item for item in self.graph["nodes"]}
        self.assertEqual(nodes["R_ro-5"]["gate_mapping_state"], "BLOCKED_NO_SOURCE_EQUIVALENCE")
        self.assertEqual(nodes["GATE-1"]["source_record"]["name"], "Minério de verdade")
        self.assertFalse(any(edge["source_id"] == "R_ro-5" and edge["target_id"] == "GATE-1" for edge in self.graph["edges"]))

    def test_organ_dependency_count_discrepancy_is_preserved_not_fabricated(self):
        metadata = self.graph["self_control_architecture"]
        self.assertEqual(metadata["claimed_candidate_dependency_count"], 12)
        self.assertEqual(metadata["explicit_candidate_dependency_count"], 11)
        gap = next(node for node in self.graph["nodes"] if node["id"] == metadata["dependency_gap_node_id"])
        self.assertEqual(gap["status"], "BLOCKED_SOURCE")
        self.assertEqual(len(metadata["organ_dependency_edge_ids"]), 11)


    def test_ten_initial_source_gaps_remain_explicit_and_not_promoted(self):
        nodes = {item["id"]: item for item in self.graph["nodes"]}
        expected = {f"GAP-{i:03d}" for i in range(1, 11)}
        self.assertTrue(expected.issubset(nodes))
        self.assertEqual(nodes["GAP-004"]["status"], "BLOCKED_SOURCE")
        self.assertEqual(nodes["GAP-005"]["source_detail_state"], "PARTIAL_RECOVERY_WITH_CANONICAL_CROSSWALK_PENDING")
        self.assertEqual(nodes["GAP-006"]["source_detail_state"], "PARTIAL_RECOVERY_WITH_CANONICAL_CROSSWALK_PENDING")
        self.assertEqual(nodes["GAP-008"]["status"], "UNKNOWN")
        self.assertEqual(nodes["GAP-009"]["status"], "UNKNOWN")
        self.assertEqual(nodes["GAP-010"]["status"], "NOT_DEMONSTRATED")
        self.assertTrue(validate_genealogy_graph(self.graph)["valid"])


    def test_rule_families_are_not_rg_ids_and_candidate_organ_links_are_preserved(self):
        nodes = {item["id"]: item for item in self.graph["nodes"]}
        metadata = self.graph["rule_family_inventory"]
        self.assertEqual(len(metadata["family_node_ids"]), 18)
        for family_id in metadata["family_node_ids"]:
            family = nodes[family_id]
            self.assertEqual(family["kind"], "RULE_FAMILY")
            self.assertEqual(family["source_detail_state"], "CONCEPTUAL_FAMILY_NOT_RG_ID")
            for organ_id in family["candidate_organ_ids"]:
                self.assertIn((family_id, organ_id, "POTENTIAL_CROSSWALK_TO"), {
                    (e["source_id"], e["target_id"], e["relation"]) for e in self.graph["edges"]
                })
        self.assertEqual(nodes["GAP-CCRO-FAM-RG-CROSSWALK"]["status"], "BLOCKED_SOURCE")
        self.assertTrue(validate_genealogy_graph(self.graph)["valid"])

    def test_five_process_failure_modes_are_not_autoimmunity_risks(self):
        nodes = {item["id"]: item for item in self.graph["nodes"]}
        for i in range(1, 6):
            node = nodes[f"CCRO-FAIL-{i:02d}"]
            self.assertEqual(node["kind"], "FAILURE_MODE")
            self.assertEqual(node["failure_family"], "PROCESS_FAILURE")
        self.assertTrue(all(
            (f"P_ro-6", f"CCRO-FAIL-{i:02d}", "POTENTIAL_CROSSWALK_TO") in {
                (e["source_id"], e["target_id"], e["relation"]) for e in self.graph["edges"]
            }
            for i in range(1, 6)
        ))

    def test_ten_lifecycle_items_do_not_become_a_canonical_ro_sequence(self):
        metadata = self.graph["rule_family_inventory"]
        ids = metadata["lifecycle_stage_node_ids"]
        nodes = {item["id"]: item for item in self.graph["nodes"]}
        self.assertEqual(len(ids), 10)
        for i, node_id in enumerate(ids, 1):
            self.assertEqual(nodes[node_id]["source_order"], i)
            self.assertEqual(nodes[node_id]["ordering_state"], "SOURCE_LIST_ORDER_ONLY_NOT_CANONICAL_RO_SEQUENCE")
        self.assertFalse(any(
            e["relation"] == "PRECEDES" and e["source_id"] in ids and e["target_id"] in ids
            for e in self.graph["edges"]
        ))

    def test_four_recursive_relations_are_explicit(self):
        metadata = self.graph["rule_family_inventory"]
        self.assertEqual(set(metadata["recursive_relation_node_ids"]), {"CCRO-REL-01","CCRO-REL-02","CCRO-REL-03","CCRO-REL-04"})
        self.assertTrue(validate_genealogy_graph(self.graph)["valid"])


    def test_cross_discipline_fplr_candidates_preserve_law_kinds_and_no_auto_parentage(self):
        metadata = self.graph["discipline_fplr_inventory"]
        nodes = {item["id"]: item for item in self.graph["nodes"]}
        self.assertEqual(len(metadata["foundation_node_ids"]), 6)
        self.assertEqual(len(metadata["principle_node_ids"]), 15)
        self.assertEqual(len(metadata["law_node_ids"]), 14)
        self.assertEqual(len(metadata["rule_node_ids"]), 16)
        self.assertEqual(len(metadata["domain_catalog"]), 15)
        for law_id in metadata["law_node_ids"]:
            self.assertTrue(nodes[law_id]["law_kind"])
            self.assertEqual(nodes[law_id]["status"], "CANDIDATE")
        for rule_id in metadata["rule_node_ids"]:
            self.assertEqual(nodes[rule_id]["source_detail_state"], "SUMMARY_ONLY")
            self.assertFalse(any(e["source_id"] == rule_id and e["relation"] == "DERIVES_FROM" for e in self.graph["edges"]))
        self.assertEqual(metadata["primary_source_per_record_recovered"], 1)
        self.assertEqual(nodes["GAP-DISCIPLINE-PRIMARY-SOURCES-CROSSWALK"]["status"], "BLOCKED_SOURCE")
        self.assertTrue(validate_genealogy_graph(self.graph)["valid"])


    def test_primary_discipline_sources_are_retrieved_but_not_crosswalked_prematurely(self):
        metadata = self.graph["discipline_primary_sources"]
        nodes = {item["id"]: item for item in self.graph["nodes"]}
        self.assertEqual(len(metadata["source_node_ids"]), 28)
        for source_id in metadata["source_node_ids"]:
            self.assertEqual(nodes[source_id]["kind"], "DISCIPLINE_SOURCE")
            self.assertEqual(nodes[source_id]["status"], "RECEIVED")
            self.assertIn(nodes[source_id]["crosswalk_state"], {"UNMAPPED_SOURCE_REVIEW_PENDING", "CANDIDATE_CROSSWALK_REVIEW_PENDING", "PARTIAL_CROSSWALK_VALIDATION"})
            self.assertTrue(nodes[source_id]["source_record"]["epistemic_type"])
        self.assertEqual(metadata["primary_source_per_df_fplr_record_mapped"], 1)
        self.assertEqual(nodes["DISCIPLINE-SRC-14"]["source_record"]["epistemic_type"], "MATHEMATICAL_INFORMATION_THEORY")
        self.assertEqual(nodes["DISCIPLINE-SRC-17"]["source_record"]["epistemic_type"], "BIOPHYSICAL_NEURON_MODEL")
        self.assertEqual(nodes["DISCIPLINE-SRC-22"]["source_record"]["epistemic_type"], "EPISTEMOLOGICAL_PROPOSAL")
        self.assertEqual(nodes["DISCIPLINE-SRC-28"]["source_record"]["epistemic_type"], "GENERAL_SYSTEMS_THEORY_SYNTHESIS")
        self.assertEqual(nodes[metadata["crosswalk_gap_node_id"]]["status"], "BLOCKED_SOURCE")
        self.assertTrue(validate_genealogy_graph(self.graph)["valid"])


    def test_candidate_source_to_fplr_crosswalks_are_typed_and_unvalidated(self):
        metadata = self.graph["discipline_primary_sources"]
        nodes = {item["id"]: item for item in self.graph["nodes"]}
        edges = [e for e in self.graph["edges"] if e.get("crosswalk_state") == "CANDIDATE_UNVALIDATED"]
        self.assertEqual(len(edges), 47)
        self.assertEqual(metadata["candidate_crosswalk_count"], 47)
        self.assertEqual(metadata["semantic_crosswalks_validated"], 2)
        for edge in edges:
            self.assertEqual(edge["relation"], "POTENTIAL_CROSSWALK_TO")
            self.assertEqual(edge["status"], "PROPOSED")
            for field in ("rationale", "non_equivalence", "assumptions", "scope_limit"):
                self.assertTrue(edge[field])
        self.assertEqual(nodes["DISCIPLINE-SRC-02"]["crosswalk_state"], "PARTIAL_CROSSWALK_VALIDATION")
        self.assertTrue(validate_genealogy_graph(self.graph)["valid"])


    def test_w3c_provenance_support_is_partially_validated_without_canonizing_df_p04(self):
        nodes = {item["id"]: item for item in self.graph["nodes"]}
        edges = {item["id"]: item for item in self.graph["edges"]}
        for edge_id in ("XW-SRC02-DF-P04", "XW-SRC03-DF-P04"):
            edge = edges[edge_id]
            self.assertEqual(edge["relation"], "SUPPORTS")
            self.assertEqual(edge["status"], "VALIDATED")
            self.assertEqual(edge["crosswalk_state"], "VALIDATED_PARTIAL_SUPPORT")
            self.assertTrue(edge["evidence_refs"])
            self.assertEqual(edge["validation"]["decision"], "VALIDATED_PARTIAL_SUPPORT")
        self.assertEqual(nodes["DF-P04"]["status"], "CANDIDATE")
        self.assertEqual(nodes["DF-P04"]["source_support_state"], "PARTIAL_VALIDATED")
        self.assertEqual(len(nodes["DF-P04"]["source_support_edge_ids"]), 2)
        self.assertEqual(nodes["DISCIPLINE-SRC-02"]["crosswalk_state"], "PARTIAL_CROSSWALK_VALIDATION")
        self.assertEqual(nodes["DISCIPLINE-SRC-03"]["crosswalk_state"], "PARTIAL_CROSSWALK_VALIDATION")
        self.assertTrue(validate_genealogy_graph(self.graph)["valid"])

if __name__ == "__main__":
    unittest.main()
