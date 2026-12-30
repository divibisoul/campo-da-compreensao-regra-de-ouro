"""Append-only genealogy graph for recursive CC–RO/Jacob-ladder descent.

The graph records candidate foundations, principles, laws, rules, gaps and
cross-version hypotheses without canonizing incomplete sources.
"""
from __future__ import annotations

from contextlib import contextmanager
from copy import deepcopy
from datetime import datetime, timezone
from importlib.resources import files
import json
from typing import Any, Mapping

NODE_KINDS = {
    "FOUNDATION", "PRINCIPLE", "LAW", "RULE", "MECHANISM", "CONTRACT",
    "TEST", "EVENT", "FRUIT", "PERSPECTIVE", "GAP", "RUNG",
    "CAPABILITY", "PROCESS", "ORGANISM", "ORGAN", "GATE",
    "CLAIM_STATE", "AUDIT_DIMENSION", "P1_LAYER", "NUTRITION_CLASS",
    "SELF_CONTROL_ARCHITECTURE", "RULE_FAMILY_INVENTORY", "RULE_FAMILY",
    "FAILURE_MODE", "LIFECYCLE_STAGE", "RECURSIVE_RELATION",
    "DISCIPLINE_FPLR_INVENTORY", "DISCIPLINE_DOMAIN",
    "DISCIPLINE_SOURCE_REGISTRY", "DISCIPLINE_SOURCE",
}
NODE_STATUSES = {
    "RECEIVED", "CANDIDATE", "REGISTERED", "IMPLEMENTED", "TESTED",
    "OBSERVED", "UNKNOWN", "SOURCE_MISSING", "NOT_DEFINED",
    "BLOCKED_SOURCE", "NOT_MEASURABLE", "NOT_APPLICABLE", "NOT_DEMONSTRATED",
}
GAP_STATUSES = {"SOURCE_MISSING", "NOT_DEFINED", "UNKNOWN", "BLOCKED_SOURCE", "NOT_DEMONSTRATED"}
EDGE_RELATIONS = {
    "DERIVES_FROM", "MANIFESTS_AS", "PAIRED_WITH", "AUDITS_BACK_TO",
    "POTENTIAL_CROSSWALK_TO", "DEPENDS_ON", "SUPPORTS", "COMPLEMENTS",
    "EXTENDS", "NARROWS", "CONFLICTS_WITH", "APPLIES_TO",
    "RETROACTIVELY_UPDATES", "PRODUCES", "FEEDS_NEXT_CYCLE",
    "HAS_INTERNAL_CAPABILITY", "HAS_INTERNAL_MODULE", "HAS_INTERNAL_FUNCTION",
    "USES_MODULE", "AUDITS_CAPABILITY", "AUDITS_INTEGRATING_SYSTEM",
    "EVALUATES_AND_REFINES_CAPABILITY", "COORDINATES_RECIPROCAL_REVIEW",
    "GOVERNS_RELATIONSHIP_NOT_HIERARCHY",
    "HAS_INTERNAL_ORGAN", "HAS_INTERNAL_GATE", "HAS_CLAIM_STATE",
    "HAS_AUDIT_DIMENSION", "HAS_P1_LAYER", "HAS_NUTRITION_CLASS", "HAS_GAP",
    "PRECEDES", "CONSTRAINS", "FEEDS", "ROUTES", "PROVENANCE_CHAIN",
    "EVIDENCE_GATE", "RECURSIVE_AUDIT", "RETEST", "REPAIR_FEEDBACK",
    "PRESERVE_THEN_RETIRE", "HAS_RULE_FAMILY", "HAS_LIFECYCLE_ITEM",
    "MONITORS_FAILURE_MODE", "HAS_RECURSIVE_RELATION", "RELATES_TO",
    "HAS_CANDIDATE_FPLR_RECORD", "HAS_DISCIPLINE_DOMAIN", "HAS_PRIMARY_SOURCE",
}
EDGE_STATUSES = {
    "PROPOSED", "OBSERVED", "VALIDATED", "BLOCKED_SOURCE",
    "NOT_APPLICABLE_WITH_REASON",
}
TRACE_RELATIONS = {"DERIVES_FROM", "DEPENDS_ON", "AUDITS_BACK_TO"}


def load_genealogy_graph() -> dict[str, Any]:
    """Read the packaged candidate graph; not a separate authority or live ledger."""
    return json.loads(files("ccro_cycle.data").joinpath(
        "ccro-prompt-v4-candidate-genealogy.v1.json").read_text(encoding="utf-8"))


def _text(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _finding(code: str, path: str, detail: str, severity: str = "ERROR") -> dict[str, str]:
    return {"code": code, "path": path, "detail": detail, "severity": severity}




def validate_ccro_operation_topology(graph: Any) -> dict[str, Any]:
    """Validate the declared CC–RO dual and triune operation topology.

    This validates only the represented genealogy contract, not runtime behavior.
    """
    metadata = graph.get("operation_topology") if isinstance(graph, Mapping) else None
    if metadata is None:
        return {"valid": True, "findings": [], "skipped": True}
    findings: list[dict[str, str]] = []
    if not isinstance(metadata, Mapping):
        return {"valid": False, "findings": [_finding(
            "OPERATION_TOPOLOGY_METADATA_INVALID", "operation_topology",
            "operation_topology must be an object."
        )], "skipped": False}

    required_fields = (
        "operation_scope", "duality", "triune", "audit_node_id",
        "restructure_node_id", "dual_node_id", "execution_node_id",
        "triune_node_id", "cc_field_node_id", "ro_field_node_id",
        "relational_field_node_id", "skill_node_id", "execution_role",
    )
    for field in required_fields:
        if not _text(metadata.get(field)):
            findings.append(_finding(
                "OPERATION_TOPOLOGY_FIELD_REQUIRED",
                "operation_topology." + field,
                field + " must be non-empty text."
            ))

    expected_values = {
        "operation_scope": "INTERNAL_TO_CCRO",
        "duality": "AUDIT_AND_RESTRUCTURE",
        "triune": "DUAL_PLUS_EXECUTION",
        "execution_role": "THIRD_FUNCTIONAL_DIMENSION_NOT_THIRD_ONTOLOGICAL_POLE",
    }
    for field, expected in expected_values.items():
        if metadata.get(field) != expected:
            findings.append(_finding(
                "OPERATION_TOPOLOGY_VALUE_INVALID",
                "operation_topology." + field,
                field + " must equal " + expected + "."
            ))

    def safe_id(field: str) -> str | None:
        value = metadata.get(field)
        return value if _text(value) else None

    ids = {field: safe_id(field) for field in (
        "audit_node_id", "restructure_node_id", "dual_node_id",
        "execution_node_id", "triune_node_id", "cc_field_node_id",
        "ro_field_node_id", "relational_field_node_id", "skill_node_id",
    )}

    raw_nodes = graph.get("nodes", [])
    node_by_id = {
        item.get("id"): item for item in raw_nodes
        if isinstance(item, Mapping) and _text(item.get("id"))
    } if isinstance(raw_nodes, list) else {}
    for field, node_id in ids.items():
        if node_id and node_id not in node_by_id:
            findings.append(_finding(
                "OPERATION_TOPOLOGY_NODE_REQUIRED",
                "operation_topology." + field,
                "Required node does not resolve: " + node_id + "."
            ))

    for field in (
        "audit_node_id", "restructure_node_id", "dual_node_id",
        "execution_node_id", "triune_node_id",
    ):
        node_id = ids[field]
        node = node_by_id.get(node_id) if node_id else None
        if isinstance(node, Mapping) and node.get("kind") != "MECHANISM":
            findings.append(_finding(
                "OPERATION_TOPOLOGY_NODE_KIND_INVALID",
                "nodes." + str(node_id) + ".kind",
                "Operational function nodes must use kind MECHANISM."
            ))

    audit_id = ids["audit_node_id"]
    restructure_id = ids["restructure_node_id"]
    dual_id = ids["dual_node_id"]
    execution_id = ids["execution_node_id"]
    triune_id = ids["triune_node_id"]
    relational_id = ids["relational_field_node_id"]
    if all((audit_id, restructure_id, dual_id)) and (
        audit_id == restructure_id or dual_id == audit_id or dual_id == restructure_id
    ):
        findings.append(_finding(
            "OPERATION_TOPOLOGY_DUAL_IDENTITIES_COLLAPSED",
            "operation_topology",
            "Audit, restructuring and their dual operation require distinct functional identities."
        ))
    if execution_id and (
        execution_id == audit_id or execution_id == restructure_id
        or execution_id == dual_id or execution_id == relational_id
    ):
        findings.append(_finding(
            "OPERATION_EXECUTION_IDENTITY_COLLISION",
            "operation_topology.execution_node_id",
            "Execution must be distinct from both dual functions, the dual node and Campo Relacional."
        ))
    if triune_id and (triune_id == dual_id or triune_id == execution_id):
        findings.append(_finding(
            "OPERATION_TOPOLOGY_TRIUNE_IDENTITY_COLLISION",
            "operation_topology.triune_node_id",
            "The triune operation requires its own identity."
        ))

    raw_edges = graph.get("edges", [])
    edge_set = {
        (edge.get("source_id"), edge.get("target_id"), edge.get("relation"))
        for edge in raw_edges
        if isinstance(edge, Mapping)
        and _text(edge.get("source_id"))
        and _text(edge.get("target_id"))
        and _text(edge.get("relation"))
    } if isinstance(raw_edges, list) else set()
    required_edges = [
        (audit_id, restructure_id, "COMPLEMENTS"),
        (restructure_id, audit_id, "COMPLEMENTS"),
        (dual_id, audit_id, "DEPENDS_ON"),
        (dual_id, restructure_id, "DEPENDS_ON"),
        (dual_id, ids["cc_field_node_id"], "APPLIES_TO"),
        (dual_id, ids["ro_field_node_id"], "APPLIES_TO"),
        (triune_id, dual_id, "DEPENDS_ON"),
        (triune_id, execution_id, "DEPENDS_ON"),
        (ids["skill_node_id"], triune_id, "DEPENDS_ON"),
    ]
    for source_id, target_id, relation in required_edges:
        if (source_id, target_id, relation) not in edge_set:
            findings.append(_finding(
                "OPERATION_TOPOLOGY_EDGE_REQUIRED",
                "edges",
                "Missing relation: " + str(source_id) + " -> " + str(target_id) + " [" + relation + "]."
            ))

    errors = [item for item in findings if item["severity"] == "ERROR"]
    return {
        "valid": not errors,
        "findings": findings,
        "skipped": False,
        "required_edge_count": len(required_edges),
    }



def validate_self_control_architecture(graph: Any) -> dict[str, Any]:
    """Validate the documentary 1-30-1 composition without claiming runtime."""
    metadata = graph.get("self_control_architecture") if isinstance(graph, Mapping) else None
    if metadata is None:
        return {"valid": True, "findings": [], "skipped": True}
    findings: list[dict[str, str]] = []
    if not isinstance(metadata, Mapping):
        return {"valid": False, "findings": [_finding(
            "SELF_CONTROL_METADATA_INVALID", "self_control_architecture",
            "self_control_architecture must be an object."
        )], "skipped": False}

    expected = {
        "organ_node_ids": (19, "ORGAN"),
        "gate_node_ids": (3, "GATE"),
        "claim_state_node_ids": (8, "CLAIM_STATE"),
        "audit_dimension_node_ids": (14, "AUDIT_DIMENSION"),
        "p1_layer_node_ids": (5, "P1_LAYER"),
        "nutrition_class_node_ids": (6, "NUTRITION_CLASS"),
    }
    if metadata.get("architecture") != "1-30-1":
        findings.append(_finding("SELF_CONTROL_ARCHITECTURE_INVALID", "self_control_architecture.architecture", "Architecture must remain 1-30-1."))
    if metadata.get("not_ro_exclusive") is not True:
        findings.append(_finding("SELF_CONTROL_SCOPE_INVALID", "self_control_architecture.not_ro_exclusive", "The 1-30-1 self-control architecture is not RO-exclusive."))
    nodes = graph.get("nodes", [])
    node_by_id = {
        item.get("id"): item for item in nodes
        if isinstance(item, Mapping) and _text(item.get("id"))
    } if isinstance(nodes, list) else {}
    center_id = metadata.get("architecture_node_id")
    center = node_by_id.get(center_id) if _text(center_id) else None
    if not isinstance(center, Mapping) or center.get("kind") != "SELF_CONTROL_ARCHITECTURE":
        findings.append(_finding("SELF_CONTROL_CENTER_REQUIRED", "self_control_architecture.architecture_node_id", "The central 1-30-1 architecture node must resolve with kind SELF_CONTROL_ARCHITECTURE."))

    resolved_lists: dict[str, list[str]] = {}
    for field, (count, kind) in expected.items():
        values = metadata.get(field)
        if not isinstance(values, list) or len(values) != count or any(not _text(v) for v in values) or len(set(values)) != count:
            findings.append(_finding("SELF_CONTROL_COMPONENT_COUNT_INVALID", "self_control_architecture." + field, field + " must contain exactly " + str(count) + " unique node IDs."))
            resolved_lists[field] = []
            continue
        resolved_lists[field] = values
        for node_id in values:
            node = node_by_id.get(node_id)
            if not isinstance(node, Mapping) or node.get("kind") != kind:
                findings.append(_finding("SELF_CONTROL_COMPONENT_KIND_INVALID", "nodes." + node_id, "Component must resolve with kind " + kind + "."))

    mode_counts = metadata.get("mode_counts")
    if mode_counts != {"organs": 19, "gates": 3, "claim_states": 8, "total": 30}:
        findings.append(_finding("SELF_CONTROL_MODE_COUNTS_INVALID", "self_control_architecture.mode_counts", "The 30 components must be 19 organs + 3 gates + 8 claim states."))
    if sum(len(resolved_lists.get(field, [])) for field in ("organ_node_ids", "gate_node_ids", "claim_state_node_ids")) != 30:
        findings.append(_finding("SELF_CONTROL_THIRTY_COMPONENTS_INVALID", "self_control_architecture", "The 1-30-1 center must bind exactly 30 internal components."))

    edge_set = {
        (edge.get("source_id"), edge.get("target_id"), edge.get("relation"))
        for edge in graph.get("edges", [])
        if isinstance(edge, Mapping) and _text(edge.get("source_id"))
        and _text(edge.get("target_id")) and _text(edge.get("relation"))
    }
    edge_relations = {
        "organ_node_ids": "HAS_INTERNAL_ORGAN",
        "gate_node_ids": "HAS_INTERNAL_GATE",
        "claim_state_node_ids": "HAS_CLAIM_STATE",
        "audit_dimension_node_ids": "HAS_AUDIT_DIMENSION",
        "p1_layer_node_ids": "HAS_P1_LAYER",
        "nutrition_class_node_ids": "HAS_NUTRITION_CLASS",
    }
    for field, relation in edge_relations.items():
        for node_id in resolved_lists.get(field, []):
            if (center_id, node_id, relation) not in edge_set:
                findings.append(_finding("SELF_CONTROL_COMPONENT_EDGE_REQUIRED", "edges", "Missing central component relation: " + str(center_id) + " -> " + node_id + " [" + relation + "]."))

    for node_id in resolved_lists.get("organ_node_ids", []):
        node = node_by_id.get(node_id, {})
        record = node.get("source_record", {}) if isinstance(node, Mapping) else {}
        layers = record.get("five_layers") if isinstance(record, Mapping) else None
        if record.get("state") != "RECEIVED_NOT_SEMANTICALLY_REVIEWED" or record.get("cycle_executed") is not False:
            findings.append(_finding("SELF_CONTROL_ORGAN_STATE_INVALID", "nodes." + node_id, "Organ must preserve its received/not-reviewed state and cycle_executed=false."))
        if not isinstance(layers, Mapping) or any(layers.get(key) is not None for key in ("context", "form", "action", "meaning", "application")):
            findings.append(_finding("SELF_CONTROL_ORGAN_LAYERS_PROMOTED", "nodes." + node_id + ".source_record.five_layers", "The five layers are schema-only and must remain empty until sourced and reviewed."))
    state_axes = {}
    for node_id in resolved_lists.get("claim_state_node_ids", []):
        record = node_by_id.get(node_id, {}).get("source_record", {})
        axis = record.get("axis") if isinstance(record, Mapping) else None
        state_axes[axis] = state_axes.get(axis, 0) + 1
    if state_axes != {"EVIDENCE_EPISTEMIC": 6, "OPERATIONAL": 1, "DECISIONAL": 1}:
        findings.append(_finding("SELF_CONTROL_STATE_AXIS_COUNTS_INVALID", "self_control_architecture.claim_state_node_ids", "Expected 6 epistemic, 1 operational and 1 decisional claim states."))

    for node_id in resolved_lists.get("p1_layer_node_ids", []):
        record = node_by_id.get(node_id, {}).get("source_record", {})
        if record.get("application_state") != "PENDING_PER_MODE":
            findings.append(_finding("SELF_CONTROL_P1_LAYER_PREMATURE", "nodes." + node_id, "P1 application remains pending per mode."))
    for node_id in resolved_lists.get("nutrition_class_node_ids", []):
        record = node_by_id.get(node_id, {}).get("source_record", {})
        if record.get("scientific_validation") != "NOT_CLAIMED" or record.get("cycle_executed") is not False:
            findings.append(_finding("SELF_CONTROL_NUTRITION_CLASS_OVERCLAIM", "nodes." + node_id, "Internal nutrition classes must not be presented as scientifically validated or cycle-executed."))

    organ18 = node_by_id.get("RO-ORG-18", {})
    record18 = organ18.get("source_record", {}) if isinstance(organ18, Mapping) else {}
    variants = record18.get("t1_emphasis_variants", []) if isinstance(record18, Mapping) else []
    if not {"Brahma", "Vishnu"}.issubset(set(variants)) or record18.get("t1_mapping_state") != "VARIANTS_PRESERVED_NO_EXCLUSIVE_SELECTION":
        findings.append(_finding("SELF_CONTROL_ORG18_CONFLICT_NOT_PRESERVED", "nodes.RO-ORG-18.source_record", "RO-ORG-18 must preserve Brahma/Vishnu variants without exclusive selection."))

    dependency_ids = metadata.get("organ_dependency_edge_ids")
    if not isinstance(dependency_ids, list) or len(dependency_ids) != 11:
        findings.append(_finding("SELF_CONTROL_ORGAN_DEPENDENCY_COUNT_INVALID", "self_control_architecture.organ_dependency_edge_ids", "Exactly 11 explicit candidate dependencies are currently enumerated."))
    else:
        edge_by_id = {
            edge.get("id"): edge for edge in graph.get("edges", [])
            if isinstance(edge, Mapping) and _text(edge.get("id"))
        }
        for edge_id in dependency_ids:
            edge = edge_by_id.get(edge_id)
            if not isinstance(edge, Mapping) or edge.get("status") != "PROPOSED" or not _text(edge.get("source_relation")) or not _text(edge.get("rationale")):
                findings.append(_finding("SELF_CONTROL_ORGAN_DEPENDENCY_INVALID", "edges." + str(edge_id), "Candidate dependency must preserve source relation, rationale and PROPOSED status."))
    if metadata.get("claimed_candidate_dependency_count") != 12 or metadata.get("explicit_candidate_dependency_count") != 11:
        findings.append(_finding("SELF_CONTROL_ORGAN_DEPENDENCY_DISCREPANCY_INVALID", "self_control_architecture", "Preserve the source discrepancy: audit claims 12 while inventory enumerates 11."))
    gap_id = metadata.get("dependency_gap_node_id")
    gap = node_by_id.get(gap_id) if _text(gap_id) else None
    if not isinstance(gap, Mapping) or gap.get("kind") != "GAP" or gap.get("status") != "BLOCKED_SOURCE":
        findings.append(_finding("SELF_CONTROL_ORGAN_DEPENDENCY_GAP_REQUIRED", "self_control_architecture.dependency_gap_node_id", "The unenumerated twelfth dependency must remain an explicit blocked source gap."))
    historical_gap_ids = metadata.get("historical_gap_node_ids")
    if not isinstance(historical_gap_ids, list) or len(historical_gap_ids) != 10:
        findings.append(_finding("SELF_CONTROL_HISTORICAL_GAPS_REQUIRED", "self_control_architecture.historical_gap_node_ids", "The ten initial source gaps must remain represented."))
    else:
        for gap_id in historical_gap_ids:
            gap_node = node_by_id.get(gap_id)
            if not isinstance(gap_node, Mapping) or gap_node.get("kind") != "GAP":
                findings.append(_finding("SELF_CONTROL_HISTORICAL_GAP_INVALID", "nodes." + str(gap_id), "Historical source gap must resolve as a GAP node."))
            if (center_id, gap_id, "HAS_GAP") not in edge_set:
                findings.append(_finding("SELF_CONTROL_HISTORICAL_GAP_EDGE_REQUIRED", "edges", "The 1-30-1 architecture must retain the historical gap: " + str(gap_id) + "."))

    rro5 = node_by_id.get("R_ro-5", {})
    if isinstance(rro5, Mapping) and rro5.get("gate_mapping_state") != "BLOCKED_NO_SOURCE_EQUIVALENCE":
        findings.append(_finding("SELF_CONTROL_GATE_EQUIVALENCE_UNPROVEN", "nodes.R_ro-5", "Do not equate Gate 1=2 universes with manifest GATE-1 without source evidence."))
    if any(source == "R_ro-5" and target == "GATE-1" for source, target, relation in edge_set):
        findings.append(_finding("SELF_CONTROL_GATE_EQUIVALENCE_COLLAPSED", "edges", "R_ro-5 must not be mapped to GATE-1 without source evidence."))

    errors = [item for item in findings if item["severity"] == "ERROR"]
    return {"valid": not errors, "findings": findings, "skipped": False}



def validate_rule_family_inventory(graph: Any) -> dict[str, Any]:
    """Validate candidate rule-family mappings without promoting them to RG IDs."""
    metadata = graph.get("rule_family_inventory") if isinstance(graph, Mapping) else None
    if metadata is None:
        return {"valid": True, "findings": [], "skipped": True}
    findings: list[dict[str, str]] = []
    if not isinstance(metadata, Mapping):
        return {"valid": False, "findings": [_finding(
            "RULE_FAMILY_INVENTORY_INVALID", "rule_family_inventory",
            "rule_family_inventory must be an object."
        )], "skipped": False}
    nodes = graph.get("nodes", [])
    node_by_id = {
        item.get("id"): item for item in nodes
        if isinstance(item, Mapping) and _text(item.get("id"))
    } if isinstance(nodes, list) else {}
    edges = graph.get("edges", [])
    edge_set = {
        (edge.get("source_id"), edge.get("target_id"), edge.get("relation"))
        for edge in edges
        if isinstance(edge, Mapping)
        and _text(edge.get("source_id"))
        and _text(edge.get("target_id"))
        and _text(edge.get("relation"))
    } if isinstance(edges, list) else set()
    registry_id = metadata.get("registry_node_id")
    registry = node_by_id.get(registry_id) if _text(registry_id) else None
    if not isinstance(registry, Mapping) or registry.get("kind") != "RULE_FAMILY_INVENTORY":
        findings.append(_finding("RULE_FAMILY_REGISTRY_REQUIRED", "rule_family_inventory.registry_node_id", "The rule-family inventory node must resolve."))
    family_ids = metadata.get("family_node_ids")
    if not isinstance(family_ids, list) or len(family_ids) != 18:
        findings.append(_finding("RULE_FAMILY_COUNT_INVALID", "rule_family_inventory.family_node_ids", "Exactly 18 conceptual rule-family nodes must be represented."))
    else:
        for family_id in family_ids:
            if not _text(family_id):
                findings.append(_finding("RULE_FAMILY_NODE_INVALID", "rule_family_inventory.family_node_ids", "Family ID must be non-empty text."))
                continue
            family = node_by_id.get(family_id)
            if not isinstance(family, Mapping) or family.get("kind") != "RULE_FAMILY":
                findings.append(_finding("RULE_FAMILY_NODE_INVALID", "nodes." + str(family_id), "Family must remain a RULE_FAMILY, not an RG rule."))
                continue
            record = family.get("source_record", {})
            if record.get("mapping_state") != "CANDIDATE_ASSOCIATION_REQUIRES_AC":
                findings.append(_finding("RULE_FAMILY_MAPPING_PREMATURE", "nodes." + str(family_id), "Candidate associations require Auditoria de Conflitos before promotion."))
            candidate_organs = record.get("candidate_organ_ids", [])
            if not isinstance(candidate_organs, list):
                findings.append(_finding("RULE_FAMILY_ORGAN_CROSSWALK_INVALID", "nodes." + str(family_id), "candidate_organ_ids must be a list."))
                continue
            for organ_id in candidate_organs:
                if not _text(organ_id):
                    findings.append(_finding("RULE_FAMILY_ORGAN_CROSSWALK_INVALID", "nodes." + str(family_id), "Candidate organ IDs must be non-empty text."))
                    continue
                if (family_id, organ_id, "POTENTIAL_CROSSWALK_TO") not in edge_set:
                    findings.append(_finding("RULE_FAMILY_ORGAN_CROSSWALK_MISSING", "edges", "Missing candidate family-to-organ crosswalk: " + str(family_id) + " -> " + str(organ_id) + "."))
    failure_ids = metadata.get("failure_mode_node_ids")
    if not isinstance(failure_ids, list) or len(failure_ids) != 5:
        findings.append(_finding("RULE_FAMILY_FAILURE_MODE_COUNT_INVALID", "rule_family_inventory.failure_mode_node_ids", "Five process failure modes must remain distinct."))
    else:
        for failure_id in failure_ids:
            failure = node_by_id.get(failure_id)
            if not isinstance(failure, Mapping) or failure.get("kind") != "FAILURE_MODE" or failure.get("failure_family") != "PROCESS_FAILURE":
                findings.append(_finding("RULE_FAMILY_FAILURE_MODE_INVALID", "nodes." + str(failure_id), "Process failure modes must remain typed and distinct from the five autoimmunity risks."))
    lifecycle_ids = metadata.get("lifecycle_stage_node_ids")
    if not isinstance(lifecycle_ids, list) or len(lifecycle_ids) != 10:
        findings.append(_finding("RULE_FAMILY_LIFECYCLE_COUNT_INVALID", "rule_family_inventory.lifecycle_stage_node_ids", "Ten required lifecycle items must be preserved."))
    else:
        for index, lifecycle_id in enumerate(lifecycle_ids, 1):
            stage = node_by_id.get(lifecycle_id)
            if not isinstance(stage, Mapping) or stage.get("kind") != "LIFECYCLE_STAGE" or stage.get("ordering_state") != "SOURCE_LIST_ORDER_ONLY_NOT_CANONICAL_RO_SEQUENCE" or stage.get("source_order") != index:
                findings.append(_finding("RULE_FAMILY_LIFECYCLE_ORDER_OVERCLAIM", "nodes." + str(lifecycle_id), "Preserve source order without converting it into a canonical RO sequence."))
        lifecycle_set = {value for value in lifecycle_ids if _text(value)}
        if any(source in lifecycle_set and target in lifecycle_set and relation == "PRECEDES" for source, target, relation in edge_set):
            findings.append(_finding("RULE_FAMILY_LIFECYCLE_LINEARIZED", "edges", "No canonical PRECEDES chain may be inferred from the source list order."))
    recursive_ids = metadata.get("recursive_relation_node_ids")
    if not isinstance(recursive_ids, list) or len(recursive_ids) != 4:
        findings.append(_finding("RULE_FAMILY_RECURSIVE_RELATION_COUNT_INVALID", "rule_family_inventory.recursive_relation_node_ids", "Four reciprocal directions must be preserved."))
    else:
        for relation_id in recursive_ids:
            relation_node = node_by_id.get(relation_id)
            if not isinstance(relation_node, Mapping) or relation_node.get("kind") != "RECURSIVE_RELATION":
                findings.append(_finding("RULE_FAMILY_RECURSIVE_RELATION_INVALID", "nodes." + str(relation_id), "Recursive relation must have its own identity."))
    gap_id = metadata.get("rg_crosswalk_gap_node_id")
    gap = node_by_id.get(gap_id) if _text(gap_id) else None
    if not isinstance(gap, Mapping) or gap.get("kind") != "GAP" or gap.get("status") != "BLOCKED_SOURCE":
        findings.append(_finding("RULE_FAMILY_RG_CROSSWALK_GAP_REQUIRED", "rule_family_inventory.rg_crosswalk_gap_node_id", "Unreconciled candidate RG associations must remain a source gap."))
    return {"valid": not any(item["severity"] == "ERROR" for item in findings), "findings": findings, "skipped": False}



def validate_discipline_fplr_inventory(graph: Any) -> dict[str, Any]:
    """Keep cross-disciplinary F/P/L/R candidates typed and unpromoted."""
    metadata = graph.get("discipline_fplr_inventory") if isinstance(graph, Mapping) else None
    if metadata is None:
        return {"valid": True, "findings": [], "skipped": True}
    findings: list[dict[str, str]] = []
    if not isinstance(metadata, Mapping):
        return {"valid": False, "findings": [_finding(
            "DISCIPLINE_FPLR_METADATA_INVALID", "discipline_fplr_inventory",
            "discipline_fplr_inventory must be an object."
        )], "skipped": False}
    nodes = graph.get("nodes", [])
    node_by_id = {
        item.get("id"): item for item in nodes
        if isinstance(item, Mapping) and _text(item.get("id"))
    } if isinstance(nodes, list) else {}
    edges = graph.get("edges", [])
    edge_set = {
        (edge.get("source_id"), edge.get("target_id"), edge.get("relation"))
        for edge in edges if isinstance(edge, Mapping)
        and _text(edge.get("source_id")) and _text(edge.get("target_id")) and _text(edge.get("relation"))
    } if isinstance(edges, list) else set()
    registry_id = metadata.get("registry_node_id")
    registry = node_by_id.get(registry_id) if _text(registry_id) else None
    if not isinstance(registry, Mapping) or registry.get("kind") != "DISCIPLINE_FPLR_INVENTORY":
        findings.append(_finding("DISCIPLINE_FPLR_REGISTRY_REQUIRED", "discipline_fplr_inventory.registry_node_id", "Discipline FPLR inventory node must resolve."))
    specs = (
        ("foundation_node_ids", 6, "FOUNDATION"),
        ("principle_node_ids", 15, "PRINCIPLE"),
        ("law_node_ids", 14, "LAW"),
        ("rule_node_ids", 16, "RULE"),
    )
    for field, count, kind in specs:
        values = metadata.get(field)
        if not isinstance(values, list) or len(values) != count or any(not _text(v) for v in values):
            findings.append(_finding("DISCIPLINE_FPLR_COUNT_INVALID", "discipline_fplr_inventory." + field, field + " must contain exactly " + str(count) + " source IDs."))
            continue
        for node_id in values:
            node = node_by_id.get(node_id)
            if not isinstance(node, Mapping) or node.get("kind") != kind:
                findings.append(_finding("DISCIPLINE_FPLR_NODE_INVALID", "nodes." + str(node_id), "Candidate record must retain kind " + kind + "."))
                continue
            if node.get("status") != "CANDIDATE" or node.get("source_detail_state") != "SUMMARY_ONLY":
                findings.append(_finding("DISCIPLINE_FPLR_PREMATURE_PROMOTION", "nodes." + str(node_id), "Cross-disciplinary records remain candidate/summary-only until primary sources and crosswalks are reviewed."))
            if (registry_id, node_id, "HAS_CANDIDATE_FPLR_RECORD") not in edge_set:
                findings.append(_finding("DISCIPLINE_FPLR_REGISTRY_EDGE_MISSING", "edges", "Inventory-to-record edge missing for " + str(node_id) + "."))
            if kind == "LAW" and not _text(node.get("law_kind")):
                findings.append(_finding("DISCIPLINE_LAW_KIND_REQUIRED", "nodes." + str(node_id), "Every candidate law/restriction must preserve its epistemic class."))
            if kind == "RULE":
                if any(source == node_id and relation == "DERIVES_FROM" for source, target, relation in edge_set):
                    findings.append(_finding("DISCIPLINE_RULE_CROSSWALK_PREMATURE", "nodes." + str(node_id), "No parent law is asserted until the primary-source crosswalk is reviewed."))
    domain_catalog = metadata.get("domain_catalog")
    if not isinstance(domain_catalog, list) or len(domain_catalog) != 15 or any(not isinstance(item, Mapping) or not _text(item.get("name")) for item in domain_catalog):
        findings.append(_finding("DISCIPLINE_DOMAIN_CATALOG_INVALID", "discipline_fplr_inventory.domain_catalog", "The 15 discipline domains must be preserved as source names without inventing canonical IDs."))
    gap_id = metadata.get("primary_source_gap_node_id")
    gap = node_by_id.get(gap_id) if _text(gap_id) else None
    if not isinstance(gap, Mapping) or gap.get("kind") != "GAP" or gap.get("status") != "BLOCKED_SOURCE":
        findings.append(_finding("DISCIPLINE_PRIMARY_SOURCE_GAP_REQUIRED", "discipline_fplr_inventory.primary_source_gap_node_id", "Primary-source and F/P/L/R crosswalk gaps must remain explicit."))
    if metadata.get("primary_source_per_record_recovered") != 1:
        findings.append(_finding("DISCIPLINE_PRIMARY_SOURCE_COUNT_INVALID", "discipline_fplr_inventory.primary_source_per_record_recovered", "Exactly one DF-F/P/L/R record currently has partial validated source support."))
    return {"valid": not any(item["severity"] == "ERROR" for item in findings), "findings": findings, "skipped": False}



def validate_discipline_primary_sources(graph: Any) -> dict[str, Any]:
    """Validate retrieved sources, candidate crosswalks and partial evidence-backed support."""
    metadata = graph.get("discipline_primary_sources") if isinstance(graph, Mapping) else None
    if metadata is None:
        return {"valid": True, "findings": [], "skipped": True}
    findings: list[dict[str, str]] = []
    if not isinstance(metadata, Mapping):
        return {"valid": False, "findings": [_finding("DISCIPLINE_SOURCE_METADATA_INVALID", "discipline_primary_sources", "Source registry metadata must be an object.")], "skipped": False}
    nodes = graph.get("nodes", [])
    node_by_id = {
        item.get("id"): item for item in nodes
        if isinstance(item, Mapping) and _text(item.get("id"))
    } if isinstance(nodes, list) else {}
    edges = graph.get("edges", [])
    edge_set = {
        (edge.get("source_id"), edge.get("target_id"), edge.get("relation"))
        for edge in edges if isinstance(edge, Mapping)
        and _text(edge.get("source_id")) and _text(edge.get("target_id")) and _text(edge.get("relation"))
    } if isinstance(edges, list) else set()
    registry_id = metadata.get("registry_node_id")
    registry = node_by_id.get(registry_id) if _text(registry_id) else None
    if not isinstance(registry, Mapping) or registry.get("kind") != "DISCIPLINE_SOURCE_REGISTRY":
        findings.append(_finding("DISCIPLINE_SOURCE_REGISTRY_REQUIRED", "discipline_primary_sources.registry_node_id", "Primary source registry node must resolve."))
    source_ids = metadata.get("source_node_ids")
    if not isinstance(source_ids, list) or len(source_ids) != 28 or any(not _text(x) for x in source_ids):
        findings.append(_finding("DISCIPLINE_SOURCE_COUNT_INVALID", "discipline_primary_sources.source_node_ids", "Exactly 28 retrieved source records must be represented."))
    else:
        for source_id in source_ids:
            source = node_by_id.get(source_id)
            if not isinstance(source, Mapping) or source.get("kind") != "DISCIPLINE_SOURCE":
                findings.append(_finding("DISCIPLINE_SOURCE_NODE_INVALID", "nodes." + str(source_id), "Source record must resolve with kind DISCIPLINE_SOURCE."))
                continue
            record = source.get("source_record", {})
            if source.get("status") != "RECEIVED":
                findings.append(_finding("DISCIPLINE_SOURCE_PREMATURE_PROMOTION", "nodes." + str(source_id), "Retrieved source identity remains RECEIVED; source support does not canonize the source."))
            if not _text(record.get("url")) or not _text(record.get("epistemic_type")) or not _text(record.get("source_type")):
                findings.append(_finding("DISCIPLINE_SOURCE_METADATA_INCOMPLETE", "nodes." + str(source_id), "Each source needs URL, source type and epistemic type."))
            if (registry_id, source_id, "HAS_PRIMARY_SOURCE") not in edge_set:
                findings.append(_finding("DISCIPLINE_SOURCE_REGISTRY_EDGE_MISSING", "edges", "Registry-to-source edge missing for " + str(source_id) + "."))
            source_edges = [
                edge for edge in edges if isinstance(edge, Mapping)
                and edge.get("source_id") == source_id
                and _text(edge.get("target_id"))
                and edge.get("target_id", "").startswith(("DF-F","DF-P","DF-L","DF-R"))
            ] if isinstance(edges, list) else []
            candidate_edges = [edge for edge in source_edges if edge.get("relation") == "POTENTIAL_CROSSWALK_TO" and edge.get("crosswalk_state") == "CANDIDATE_UNVALIDATED"]
            validated_edges = [edge for edge in source_edges if edge.get("relation") == "SUPPORTS" and edge.get("crosswalk_state") == "VALIDATED_PARTIAL_SUPPORT"]
            if any(edge.get("relation") == "DERIVES_FROM" for edge in source_edges):
                findings.append(_finding("DISCIPLINE_SOURCE_GENEALOGY_PREMATURE", "edges", "A source-to-candidate crosswalk is not an F→P→L→R derivation."))
            candidate_ids = record.get("candidate_crosswalk_ids", [])
            validated_ids = record.get("validated_crosswalk_ids", [])
            if not isinstance(candidate_ids, list) or any(not _text(x) for x in candidate_ids) or set(candidate_ids) != {edge.get("id") for edge in candidate_edges}:
                findings.append(_finding("DISCIPLINE_SOURCE_CANDIDATE_CROSSWALK_STATE_INVALID", "nodes." + str(source_id), "Candidate crosswalk IDs must match candidate graph edges."))
            if not isinstance(validated_ids, list) or any(not _text(x) for x in validated_ids) or set(validated_ids) != {edge.get("id") for edge in validated_edges}:
                findings.append(_finding("DISCIPLINE_SOURCE_VALIDATED_CROSSWALK_STATE_INVALID", "nodes." + str(source_id), "Validated crosswalk IDs must match evidence-backed graph edges."))
            expected_state = (
                "PARTIAL_CROSSWALK_VALIDATION" if candidate_edges and validated_edges
                else "CANDIDATE_CROSSWALK_REVIEW_PENDING" if candidate_edges
                else "VALIDATED_CROSSWALK_SUPPORT" if validated_edges
                else "UNMAPPED_SOURCE_REVIEW_PENDING"
            )
            if source.get("crosswalk_state") != expected_state or record.get("crosswalk_state") != expected_state:
                findings.append(_finding("DISCIPLINE_SOURCE_CROSSWALK_STATE_INVALID", "nodes." + str(source_id), "Source crosswalk state must reflect candidate, validated and unmapped relations separately."))
            for edge in candidate_edges:
                if edge.get("status") != "PROPOSED" or not all(_text(edge.get(key)) for key in ("rationale", "non_equivalence", "assumptions", "scope_limit")):
                    findings.append(_finding("DISCIPLINE_SOURCE_CANDIDATE_CROSSWALK_INCOMPLETE", "edges." + str(edge.get("id")), "Candidate crosswalk requires rationale, non-equivalence, assumptions and scope limit."))
            for edge in validated_edges:
                validation = edge.get("validation", {})
                evidence = edge.get("evidence_refs", [])
                if edge.get("status") != "VALIDATED" or not isinstance(evidence, list) or not evidence or any(not _text(x) for x in evidence):
                    findings.append(_finding("DISCIPLINE_SOURCE_VALIDATED_CROSSWALK_EVIDENCE_MISSING", "edges." + str(edge.get("id")), "Validated support requires VALIDATED status and evidence references."))
                if not isinstance(validation, Mapping) or not all(_text(validation.get(key)) for key in ("reviewed_on", "review_method", "decision", "scope", "limitations")) or validation.get("decision") != "VALIDATED_PARTIAL_SUPPORT":
                    findings.append(_finding("DISCIPLINE_SOURCE_VALIDATION_RECORD_INCOMPLETE", "edges." + str(edge.get("id")), "Validated support requires a dated review method, decision, scope and limitations."))
    actual_candidate_crosswalk_count = sum(
        1 for edge in edges if isinstance(edge, Mapping)
        and edge.get("relation") == "POTENTIAL_CROSSWALK_TO"
        and edge.get("crosswalk_state") == "CANDIDATE_UNVALIDATED"
        and _text(edge.get("source_id")) and edge.get("source_id", "").startswith("DISCIPLINE-SRC-")
        and _text(edge.get("target_id")) and edge.get("target_id", "").startswith(("DF-F","DF-P","DF-L","DF-R"))
    ) if isinstance(edges, list) else 0
    actual_validated_edges = [
        edge for edge in edges if isinstance(edge, Mapping)
        and edge.get("relation") == "SUPPORTS"
        and edge.get("crosswalk_state") == "VALIDATED_PARTIAL_SUPPORT"
        and _text(edge.get("source_id")) and edge.get("source_id", "").startswith("DISCIPLINE-SRC-")
        and _text(edge.get("target_id")) and edge.get("target_id", "").startswith(("DF-F","DF-P","DF-L","DF-R"))
    ] if isinstance(edges, list) else []
    validated_target_ids = {edge.get("target_id") for edge in actual_validated_edges if _text(edge.get("target_id"))}
    if metadata.get("candidate_crosswalk_count") != actual_candidate_crosswalk_count:
        findings.append(_finding("DISCIPLINE_SOURCE_CANDIDATE_CROSSWALK_COUNT_INVALID", "discipline_primary_sources.candidate_crosswalk_count", "Candidate crosswalk metadata must match graph edges."))
    if metadata.get("semantic_crosswalks_validated") != len(actual_validated_edges):
        findings.append(_finding("DISCIPLINE_SOURCE_VALIDATION_COUNT_INVALID", "discipline_primary_sources.semantic_crosswalks_validated", "Validated support count must match evidence-backed edges."))
    if metadata.get("primary_source_per_df_fplr_record_mapped") != len(validated_target_ids):
        findings.append(_finding("DISCIPLINE_SOURCE_CROSSWALK_OVERCLAIM", "discipline_primary_sources.primary_source_per_df_fplr_record_mapped", "Validated record count must match unique supported DF-F/P/L/R targets."))
    gap_id = metadata.get("crosswalk_gap_node_id")
    gap = node_by_id.get(gap_id) if _text(gap_id) else None
    if not isinstance(gap, Mapping) or gap.get("kind") != "GAP" or gap.get("status") != "BLOCKED_SOURCE":
        findings.append(_finding("DISCIPLINE_SOURCE_CROSSWALK_GAP_REQUIRED", "discipline_primary_sources.crosswalk_gap_node_id", "The incomplete source-to-record crosswalk must remain a blocked gap."))
    return {"valid": not any(item["severity"] == "ERROR" for item in findings), "findings": findings, "skipped": False}


def _valid_reopen_trigger(trigger: Any) -> bool:
    """An actionable re-review condition and a finite periodic review interval."""
    return (
        isinstance(trigger, Mapping)
        and isinstance(trigger.get("events"), list)
        and bool(trigger["events"])
        and all(_text(event) for event in trigger["events"])
        and type(trigger.get("review_period_days")) is int
        and 0 < trigger["review_period_days"] <= 366
    )


def validate_validation_reopenings(nodes, edges) -> list[dict[str, str]]:
    """L3: a validated edge is provisional, including historical validations.

    Historical edges can be covered by an additive perspective bound to the
    exact immutable edge digest. A stale or malformed supplement cannot
    satisfy the gate. This checks recorded obligations, not execution of a
    scheduler, truth of evidence, or actual external source availability.
    """
    findings = []
    validated = {e["id"]: e for e in edges if isinstance(e, Mapping)
                 and _text(e.get("id")) and e.get("status") == "VALIDATED"}
    covered = set()
    audits = {(e.get("source_id"), e.get("target_id")) for e in edges
              if isinstance(e, Mapping) and e.get("relation") == "AUDITS_BACK_TO"
              and _text(e.get("source_id")) and _text(e.get("target_id"))}
    for node in nodes:
        if not isinstance(node, Mapping) or "validation_reopen" not in node:
            continue
        entry = node["validation_reopen"]
        path = "nodes." + str(node.get("id")) + ".validation_reopen"
        if not isinstance(entry, Mapping):
            findings.append(_finding("GRAPH_REOPEN_RECORD_INVALID", path, "Expected a reopening record."))
            continue
        edge_id = entry.get("edge_id")
        edge = validated.get(edge_id) if _text(edge_id) else None
        if (node.get("kind") != "PERSPECTIVE" or edge is None
                or entry.get("edge_sha256") != _impact_digest(edge)
                or not _valid_reopen_trigger(node.get("reopen_trigger"))
                or not _text(node.get("id"))
                or not _text(edge.get("source_id")) or not _text(edge.get("target_id"))
                or (node["id"], edge["source_id"]) not in audits
                or (node["id"], edge["target_id"]) not in audits):
            findings.append(_finding("GRAPH_REOPEN_RECORD_INVALID", path,
                                     "A reopening perspective must bind a validated edge's exact digest and a valid trigger."))
            continue
        if edge_id in covered:
            findings.append(_finding("GRAPH_REOPEN_RECORD_DUPLICATE", path,
                                     "One additive reopening record per immutable validation."))
            continue
        covered.add(edge_id)
    for edge_id, edge in validated.items():
        if not _valid_reopen_trigger(edge.get("reopen_trigger")) and edge_id not in covered:
            findings.append(_finding("GRAPH_VALIDATED_EDGE_REOPEN_REQUIRED", "edges." + edge_id,
                                     "A validated relation requires an explicit event and review period, direct or digest-bound."))
    return findings


# One frozen comparison, not a canonical registry. New comparisons append a
# different series; changing these pins is a review of the evidence itself.
RELATIONAL_LINEAGE_PINS = {
    "33": ("7bf0663103a01d9f846b884908fcd9f4b6f55af9", "0606ff3474dff764cc22e864be4d1d8874990f44"),
    "40": ("28af71b547befc337cc818345a2009ba349e2314", "0792a427ba39d5123b92c9e778bf989640a05f38"),
    "41": ("299bbcb2d245a3bb86ffafa93095d5e551356da4", "716a6c297de2733196f262bcde6a9080506b9955"),
    "54": ("5b6df82f3fde4f1658972bf0fed42d60a44296a9", "8da764836fce9fa5eac290f86ea21a8e803258f1"),
}
_LINEAGE_PREFIX = "LIN-20261230-"
_LINEAGE_KEY = "relational_lineage_reconciliation"
_LINEAGE_TABLES = ("foundations", "principles", "laws", "situated_rules", "mechanisms", "layer_relations")
_LINEAGE_ORIGIN = "docs/CCRO-RECONCILIACAO-RELACIONAL-VERSIONADA-2026-12-30.md"
_LINEAGE_PATH = "data/relational-core.v1.json"
_LINEAGE_ACTIVE_UNSET = object()


def build_relational_lineage_reconciliation(sources: Any) -> dict[str, Any]:
    """Compare exact frozen documents, without activating, choosing or merging versions.

    Full source bytes are retained as UTF-8 in the existing genealogy graph.
    Source pins are Git blob identities, not signatures or proof of runtime.
    Dependency closure is conservative (union of typed references), scoped to
    the six domain registries; other fields are preserved, not adjudicated.
    """
    import hashlib

    def need(condition: bool, detail: str) -> None:
        if not condition:
            raise ValueError(detail)

    need(isinstance(sources, Mapping) and set(sources) == set(RELATIONAL_LINEAGE_PINS),
         "Exact four frozen source identities are required.")
    registries = {}
    models = {}
    for pr, (commit, blob) in RELATIONAL_LINEAGE_PINS.items():
        s = sources[pr]
        need(isinstance(s, Mapping) and set(s) == {"commit", "blob_sha1", "path", "source_text"},
             "Malformed source snapshot.")
        need(s["commit"] == commit and s["blob_sha1"] == blob and s["path"] == _LINEAGE_PATH,
             "Source pin mismatch.")
        need(isinstance(s["source_text"], str), "Source content must be exact UTF-8 text.")
        raw = s["source_text"].encode("utf-8")
        header = b"blob " + str(len(raw)).encode() + b"\0"
        need(hashlib.sha1(header + raw).hexdigest() == blob, "Source bytes do not match Git blob.")
        model = json.loads(s["source_text"])
        registry = model["domain_registry"]
        models[pr] = model
        index = {}
        for collection in _LINEAGE_TABLES:
            for record in registry[collection]:
                rid = record["id"]
                need(_text(rid) and rid not in index, "Duplicate or malformed source record ID.")
                index[rid] = (collection, record)
        registries[pr] = index

    rows = {}
    all_ids = sorted(set().union(*(set(r) for r in registries.values())))
    for rid in all_ids:
        versions = {p: records[rid] for p, records in registries.items() if rid in records}
        collections = {collection for collection, _ in versions.values()}
        need(len(collections) == 1, "Cross-kind source collision.")
        members = {p: _impact_digest(record) for p, (_, record) in versions.items()}
        digests = set(members.values())
        fields = set().union(*(set(rec) for _, rec in versions.values()))
        changed_fields = sorted(
            key for key in fields
            if len({_impact_digest([key in rec, rec.get(key)]) for _, rec in versions.values()}) > 1
        )
        if len(digests) > 1:
            state = "CONFLICT"
        elif len(versions) == len(registries):
            state = "IDENTICAL_ALL"
        elif set(versions) == {"33"}:
            state = "PR33_ONLY"
        elif set(versions) == {"54"}:
            state = "PR54_ONLY"
        else:
            state = "IDENTICAL_SUBSET"
        dependencies = set()
        for _, record in versions.values():
            for key in ("foundation_ref", "principle_ref", "from_ref", "to_ref"):
                if _text(record.get(key)):
                    dependencies.add(record[key])
            for key in ("law_refs", "mechanism_refs"):
                refs = record.get(key, [])
                if isinstance(refs, list):
                    dependencies.update(ref for ref in refs if _text(ref))
        rows[rid] = {
            "identity": rid, "collection": next(iter(collections)),
            "classification": state, "source_record_sha256": members,
            "absent_in": sorted(set(registries) - set(versions)),
            "changed_fields": changed_fields, "dependency_ids": sorted(dependencies),
            "external_dependency_ids": sorted(dependencies - set(all_ids)),
            "activation": "UNCHANGED_CURRENT_RECORD" if "54" in versions and state != "CONFLICT"
                          else "REVIEW_REQUIRED_NO_ACTIVATION",
        }
    conflicts = {rid for rid, row in rows.items() if row["classification"] == "CONFLICT"}
    # Transitive reachability across typed dependencies. Do not collapse conflicts
    # into identities or assume a source-only record has a canonical parent.
    for rid, row in rows.items():
        seen = {rid}
        pending = list(row["dependency_ids"])
        while pending:
            target = pending.pop()
            if target in seen:
                continue
            seen.add(target)
            if target in rows:
                pending.extend(rows[target]["dependency_ids"])
        row["conflict_dependencies"] = sorted(seen & conflicts)
        if row["conflict_dependencies"]:
            row["activation"] = "REVIEW_REQUIRED_NO_ACTIVATION"

    # The 13 unresolved CORE root slots belong to the separate existing registry.
    # Absence of that registry in #33 is recorded, not interpreted as resolution.
    core = {}
    for pr, model in models.items():
        registry = model["domain_registry"].get("recursive_foundation_registry")
        core[pr] = None if registry is None else list(registry["unresolved_root_slots"])
    expected = [f"CORE-{i:02}" for i in range(1, 14)]
    need(core["33"] is None and all(core[p] == expected for p in ("40", "41", "54")),
         "Unresolved CORE root slots diverge; review source.")
    return {
        "series_id": "RELATIONAL-LINEAGE-33-40-41-54-20261230",
        "scope": "SIX_DOMAIN_REGISTRY_COLLECTIONS_PLUS_UNRESOLVED_CORE_SLOTS",
        "decision": "CONFLICT_PRESERVED_NOT_CANONIZED",
        "sources": deepcopy(dict(sources)),
        "rows": rows,
        "core_slots_by_source": core,
        "active_baseline_pr": "54",
        "active_domain_registry_sha256": _impact_digest(models["54"]["domain_registry"]),
        "reopen_trigger": {
            "events": ["source commit/blob changes", "source semantics or dependency new evidence",
                       "active domain registry diverges", "classification or validation changes"],
            "review_period_days": 30
        },
    }


def lineage_graph_records(reconciliation: Mapping[str, Any]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Project the comparison into the existing graph; no new source of authority."""
    nodes, edges = [], []
    provenance = [_LINEAGE_ORIGIN]
    root = _LINEAGE_PREFIX + "RECONCILIATION"

    def node(nid, label, **fields):
        nodes.append({"id": nid, "kind": "PERSPECTIVE", "label": label,
                      "status": "REGISTERED", "provenance_refs": provenance,
                      "evidence_refs": [], **fields})

    def edge(source, target, relation="POTENTIAL_CROSSWALK_TO"):
        edges.append({"id": _LINEAGE_PREFIX + "E-" + str(len(edges) + 1).zfill(4),
                      "source_id": source, "target_id": target, "relation": relation,
                      "status": "PROPOSED", "provenance_refs": provenance,
                      "evidence_refs": []})

    node(root, "Reconciliação documental versionada; nenhuma promoção", decision=reconciliation["decision"])
    for rid in ("U1-20261230-F4", "U1-20261230-F6", "U1-20261230-P2",
                "U1-20261230-L5", "U1-20261230-R6", "U1-20261230-R7"):
        edge(root, rid, "AUDITS_BACK_TO")
    for pr, (commit, blob) in RELATIONAL_LINEAGE_PINS.items():
        sid = _LINEAGE_PREFIX + "SRC-" + pr
        node(sid, f"PR #{pr} — fonte congelada", source_pr=pr, source_commit=commit,
             blob_sha1=blob, source_path=_LINEAGE_PATH)
        edge(root, sid)
    for rid, row in reconciliation["rows"].items():
        nid = _LINEAGE_PREFIX + "REC-" + rid
        node(nid, f"{rid} — {row['classification']}", lineage_row=row,
             status="CANDIDATE" if row["activation"] == "REVIEW_REQUIRED_NO_ACTIVATION" else "REGISTERED")
        edge(root, nid)
        for pr in row["source_record_sha256"]:
            edge(nid, _LINEAGE_PREFIX + "SRC-" + pr)
        for dep in row["dependency_ids"]:
            if dep in reconciliation["rows"] and dep != rid:
                edge(nid, _LINEAGE_PREFIX + "REC-" + dep, "DEPENDS_ON")
        if row["classification"] == "CONFLICT":
            variants = {}
            for pr, digest in row["source_record_sha256"].items():
                variants.setdefault(digest, []).append(pr)
            variant_ids = []
            for digest, prs in sorted(variants.items()):
                vid = nid + "-VAR-" + digest[:16]
                node(vid, f"{rid} — variante PR {'/'.join(prs)}", status="CANDIDATE",
                     source_record_sha256=digest, source_prs=prs, activation="REVIEW_REQUIRED_NO_ACTIVATION")
                variant_ids.append(vid)
                edge(nid, vid, "DEPENDS_ON")
                for pr in prs:
                    edge(vid, _LINEAGE_PREFIX + "SRC-" + pr)
            for i, left in enumerate(variant_ids):
                for right in variant_ids[i+1:]:
                    edge(left, right, "CONFLICTS_WITH")
                    edge(right, left, "CONFLICTS_WITH")
    core = _LINEAGE_PREFIX + "BLOCKED-CORE"
    node(core, "CORE-01..13: ausência em #33 não significa resolução",
         status="BLOCKED_SOURCE", missing_reason="Fontes canônicas individuais ainda não recuperadas.",
         core_slots_by_source=reconciliation["core_slots_by_source"])
    edge(root, core, "DEPENDS_ON")
    for pr in RELATIONAL_LINEAGE_PINS:
        edge(core, _LINEAGE_PREFIX + "SRC-" + pr)
    return nodes, edges


def validate_relational_lineage(graph: Mapping[str, Any], *, active_model: Any = _LINEAGE_ACTIVE_UNSET) -> list[dict[str, str]]:
    """Reject drift, missing variants, source corruption or false promotion."""
    if not isinstance(graph, Mapping):
        return [_finding("LINEAGE_RECONCILIATION_INVALID", _LINEAGE_KEY, "Graph must be an object.")]
    data = graph.get(_LINEAGE_KEY)
    nodes, edges = graph.get("nodes", []), graph.get("edges", [])
    if not isinstance(nodes, list) or not isinstance(edges, list):
        return [_finding("LINEAGE_RECONCILIATION_INVALID", _LINEAGE_KEY, "Invalid graph collections.")]
    def selected(items):
        return [item for item in items if isinstance(item, Mapping)
                and _text(item.get("id")) and item["id"].startswith(_LINEAGE_PREFIX)]
    actual_nodes, actual_edges = selected(nodes), selected(edges)
    if _LINEAGE_KEY not in graph and not actual_nodes and not actual_edges and active_model is _LINEAGE_ACTIVE_UNSET:
        return []  # historical graph versions predate this snapshot
    try:
        if not isinstance(data, Mapping):
            raise ValueError("Missing lineage snapshot.")
        expected = build_relational_lineage_reconciliation(data.get("sources"))
        if expected != data:
            raise ValueError("Comparison, conflict, re-open or CORE evidence differs from pinned sources.")
        want_nodes, want_edges = lineage_graph_records(expected)
        # ID maps ignore ordering but cannot accept duplication or altered records.
        if (len(actual_nodes) != len(want_nodes) or len(actual_edges) != len(want_edges)
                or {x["id"]:x for x in actual_nodes} != {x["id"]:x for x in want_nodes}
                or {x["id"]:x for x in actual_edges} != {x["id"]:x for x in want_edges}):
            raise ValueError("Source comparison projection is absent or modified.")
        if active_model is not _LINEAGE_ACTIVE_UNSET and (not isinstance(active_model, Mapping) or _impact_digest(active_model.get("domain_registry")) != expected["active_domain_registry_sha256"]):
            return [_finding("LINEAGE_ACTIVE_REGISTRY_DRIFT", _LINEAGE_KEY,
                             "Active domain registry differs from the reviewed #54 baseline; re-open before use.")]
    except (KeyError, TypeError, ValueError, AttributeError, RecursionError, UnicodeError) as exc:
        return [_finding("LINEAGE_RECONCILIATION_INVALID", _LINEAGE_KEY, str(exc))]
    return []


# One versioned received formulation. A different text is a new lineage,
# not permission to overwrite this snapshot or canonize its analogies.
_SANDHI_KEY = "sandhi_relational_extension"
_SANDHI_PREFIX = "SANDHI-20261230-"
SANDHI_SOURCE = "docs/CCRO-SANDHI-RELACIONAL-RECEBIDO-2026-12-30.md"
SANDHI_SOURCE_SHA256 = "04182f54b096304802f1f5bf0596baa1de1cfaf067045b9c4e3724b5269056a5"
S4_ORDER = ("FOUNDATION", "PRINCIPLE", "LAW", "RULE", "OPTIMIZATION", "CLOSURE")
_SANDHI_TOPICS = {
    "CASCATA": ("Identidade → princípio → lei → regra → Sandhi → fundamento", "PROJETADO", "U1-20261230-F13"),
    "S1": ("Coerência normativa × otimização", "PROJETADO", "U1-20261230-P6"),
    "S2": ("Princípio × lei", "PROJETADO", "U1-20261230-L5"),
    "S3": ("Execução para invariantes", "PROJETADO", "U1-20261230-L4"),
    "S4": ("Parada, prioridade e fechamento sem promoção automática", "PROJETADO", "U1-20261230-R6"),
    "PAI": ("Pai: origem/consagração", "HIP/CA", "U1-20261230-F1"),
    "FILHO": ("Filho: mediação/serviço", "HIP/CA", "U1-20261230-F1"),
    "ESPIRITO": ("Espírito Santo: comunhão/reconciliação", "HIP/CA", "U1-20261230-F1"),
    "BRAHMA": ("Brahmā–Sarasvatī: criação/inteligibilidade", "HIP/CA", "CYCLE-BRAHMA-SARASWATI"),
    "VISHNU": ("Viṣṇu–Lakṣmī: sustentação/nutrição", "HIP/CA", "CYCLE-VISHNU-LAKSHMI"),
    "SHIVA": ("Śiva–Śakti: transmutação/manifestação", "HIP/CA", "CYCLE-SHIVA-SHAKTI"),
    "ESPELHO": ("Reflexão e autoexame; não inferir projeção sem evidência", "HIP/CA", "U1-20261230-F10"),
    "YINYANG": ("Polaridade dinâmica; não equivalência física ou moral", "HIP/CA", "U1-20261230-F3"),
    "CAUSA1": ("Cadeia aberta", "HIP/CA", "DF-P09"),
    "CAUSA2": ("Feedback positivo; limitar ganho", "HIP/CA", "DF-P09"),
    "CAUSA3": ("Feedback negativo; avaliar parâmetros", "HIP/CA", "DF-P09"),
    "CAUSA4": ("Atraso e histerese: distinguir", "HIP/CA", "DF-P09"),
    "CAUSA5": ("Metaestabilidade e atratores: distinguir", "HIP/CA", "DF-P09"),
    "CAUSA6": ("Autorreferência, recursão e emergência: distinguir", "HIP/CA", "DF-P09"),
    "QUANTICO": ("Analogia quântica; sem sinal superluminal ou passado alterado", "HIP/CA", "DF-L14"),
    "MCTR": ("Nove passos recebidos; não substituir ciclos anteriores", "PROJETADO", "U1-20261230-F8"),
    "RETRO": ("JACÓ-RETRO-01: retorno preserva fato, amplia compreensão", "PROJETADO", "U1-20261230-R16"),
    "CC-PROPRIEDADES": ("Novas dez propriedades, distintas das dez capacidades", "PROJETADO", "U1-20261230-F1"),
    "RO-CAPACIDADES": ("Sete novas capacidades, não substituem as oito anteriores", "PROJETADO", "U1-20261230-F1"),
    "MALHA27": ("9+9+9 recebido; não substituir posições existentes", "PROJETADO", "U1-20261230-F9"),
    "ESPELHO8": ("Oito leis recebidas, sem atribuir identificadores RG", "PROJETADO", "U1-20261230-F8"),
    "AGENTES": ("Agentes 3×2 e dez núcleos: proposta, não autorização", "PROJETADO", "U1-20261230-L4"),
    "RG03": ("RG-03 resumo observado; fonte integral ainda necessária", "LACUNA", "U1-20261230-F6"),
    "RG146": ("RG-146 formulação condicionada existente; não declarar ausência", "PROJETADO", "PR02-EVIDENCE-RG-146"),
    "CADEIA7": ("Cadeia de sete passos referida sem lista separada", "LACUNA", "U1-20261230-F5"),
}
_SANDHI_CROSSES = (
    ("PAI", "YINYANG"), ("FILHO", "YINYANG"), ("ESPIRITO", "YINYANG"),
    ("PAI", "ESPELHO"), ("FILHO", "ESPELHO"), ("ESPIRITO", "ESPELHO"),
    ("ESPELHO", "YINYANG"), ("PAI", "BRAHMA"), ("FILHO", "VISHNU"),
    ("FILHO", "SHIVA"), ("ESPIRITO", "SHIVA"), ("YINYANG", "BRAHMA"),
    ("YINYANG", "VISHNU"), ("YINYANG", "SHIVA"),
)


def s4_review_priority(levels: Any) -> dict[str, Any]:
    """Rank declared categories without granting permission to execute.
    No substitution of optimization for norm, tie-breaking by ID, or
    inference of an unknown mechanism's normative authority.
    """
    if (not isinstance(levels, list) or len(levels) < 2
            or any(not isinstance(x, str) for x in levels)):
        raise ValueError("S4 needs at least two explicitly declared levels.")
    if any(x not in S4_ORDER for x in levels):
        return {"decision": "STOP_UNMAPPED_LEVEL", "preferred_index": None, "authorized": False}
    ranks = [S4_ORDER.index(x) for x in levels]
    best = min(ranks)
    if ranks.count(best) != 1:
        return {"decision": "STOP_EQUAL_PRIORITY", "preferred_index": None, "authorized": False}
    return {"decision": "STOP_REVIEW_PREFERRED_LEVEL", "preferred_index": ranks.index(best), "authorized": False}


def build_sandhi_extension(graph: Mapping[str, Any], source_text: str) -> dict[str, Any]:
    """Derive review-only Sandhi receipts from the previous exact lineage.
    The raw fact is a frozen comparison row, not an assertion of its truth.
    A receipt pauses only the disputed promotion and generates a review
    frontier. It is not a general operational veto or a new SARA ledger.
    """
    import hashlib
    if not isinstance(source_text, str) or hashlib.sha256(source_text.encode("utf-8")).hexdigest() != SANDHI_SOURCE_SHA256:
        raise ValueError("Sandhi received-source digest mismatch.")
    lineage = graph[_LINEAGE_KEY]
    rows = lineage["rows"]
    conflicts = sorted(k for k, v in rows.items() if v["classification"] == "CONFLICT")
    if not conflicts:
        raise ValueError("No preserved conflict to reconstruct.")
    stops = {}
    for identity in conflicts:
        row = rows[identity]
        variants = sorted(set(row["source_record_sha256"].values()))
        if len(variants) < 2:
            raise ValueError("Conflict has no distinct variants.")
        category = {"laws": "LAW", "principles": "PRINCIPLE", "foundations": "FOUNDATION",
                    "situated_rules": "RULE"}.get(row["collection"], "UNMAPPED_MECHANISM")
        affected = sorted(k for k, v in rows.items() if identity in v["conflict_dependencies"])
        variant_ids = [_LINEAGE_PREFIX + "REC-" + identity + "-VAR-" + v[:16] for v in variants]
        receipt = {
            "id": _SANDHI_PREFIX + "STOP-" + identity,
            "hash_factual_imutavel": _impact_digest(row),
            "fato_bruto": deepcopy(row),
            "dual_par": {"polo_a": variant_ids[0], "polo_b": variant_ids[1], "variantes": variant_ids},
            "estagio_predominante": "S–S",
            "estagios_simultaneos": ["B–S", "V–L", "S–S"],
            "fruto_dual": {"preventivo": "Bloqueio de promoção automática desta divergência.",
                           "generativo": "Fronteira de revisão genealógica por dependências explícitas."},
            "relacao_parceiro": _LINEAGE_PREFIX + "REC-" + identity,
            "infinito_finito": {"caso_concreto": identity, "possibilidades": "HIP/CA; não mensuradas"},
            "estado_epistemologico": "REAL",
            "escopo": "RECONSTRUCAO_E_PARADA_DE_PROMOCAO_LOCAL; NAO_EXECUCAO_FEDERADA",
            "conexoes_rede": {"ancestrais": variant_ids,
                               "contemporaneos": [_LINEAGE_PREFIX + "REC-" + k for k in conflicts if k != identity],
                               "descendentes": [_LINEAGE_PREFIX + "REC-" + k for k in affected if k != identity],
                               "internos": [_LINEAGE_PREFIX + "REC-" + identity],
                               "genealogia_versao": lineage["series_id"]},
            "criterio_desempate_S4": {"hierarquia": list(S4_ORDER), "niveis": [category] * len(variants),
                                      **s4_review_priority([category] * len(variants))},
            "evidencia_validacao_triuna": {
                "fidelidade": "DIGEST_DA_LINHA_ORIGINAL",
                "coerencia": "VARIANTES_E_DEPENDENCIAS_PRESERVADAS",
                "responsabilidade": "SEM_AUTORIZACAO_OU_RETOMADA_AUTOMATICA",
                "reconstrucao_fiel": "RECOMPUTAVEL_EM_BYTES_CANONICOS; NAO_EQUIVALENCIA_SEMANTICA",
            },
            "reopen_trigger": {"events": ["nova fonte canônica", "nova versão ou alteração de dependência",
                                           "decisão autorizada", "falha da guarda"], "review_period_days": 30},
            "promocao": "BLOCKED_REVIEW_REQUIRED",
            "retomada": "EXIGE_FONTE_E_AUTORIZACAO; SEM_EFEITO_NO_REGISTRO_ATIVO",
        }
        stops[identity] = receipt
    return {"series_id": _SANDHI_PREFIX + "RECEIVED-01", "source": {"path": SANDHI_SOURCE,
            "sha256": SANDHI_SOURCE_SHA256, "source_text": source_text, "coverage": "NORMALIZACAO_SELECIONADA"},
            "topics": {k: {"label": v[0], "state": v[1], "predecessor": v[2]} for k, v in _SANDHI_TOPICS.items()},
            "crosses": [list(x) for x in _SANDHI_CROSSES], "stops": stops,
            "decision": "RECEIVED_REVIEW_ONLY; NO_CANONIZATION_OR_RUNTIME_AUTHORITY"}


def sandhi_graph_records(extension: Mapping[str, Any]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    nodes, edges = [], []
    def add_edge(source, target, relation):
        edges.append({"id": f"{_SANDHI_PREFIX}E-{len(edges)+1:04}", "source_id": source,
                      "target_id": target, "relation": relation, "status": "PROPOSED",
                      "provenance_refs": [SANDHI_SOURCE], "evidence_refs": []})
    for k, topic in extension["topics"].items():
        nid = _SANDHI_PREFIX + k
        nodes.append({"id": nid, "kind": "PERSPECTIVE", "label": topic["label"], "status": "RECEIVED",
                      "epistemic_state_received": topic["state"], "provenance_refs": [SANDHI_SOURCE],
                      "evidence_refs": []})
        add_edge(nid, topic["predecessor"], "POTENTIAL_CROSSWALK_TO")
    for a, b in extension["crosses"]:
        add_edge(_SANDHI_PREFIX + a, _SANDHI_PREFIX + b, "POTENTIAL_CROSSWALK_TO")
    for identity, receipt in extension["stops"].items():
        nid = receipt["id"]
        nodes.append({"id": nid, "kind": "PERSPECTIVE", "label": "S4 — parada de promoção: " + identity,
                      "status": "IMPLEMENTED", "provenance_refs": [SANDHI_SOURCE], "evidence_refs": [],
                      "sandhi_receipt_sha256": _impact_digest(receipt)})
        add_edge(nid, _SANDHI_PREFIX + "S4", "DERIVES_FROM")
        add_edge(nid, receipt["relacao_parceiro"], "AUDITS_BACK_TO")
        for related in receipt["conexoes_rede"]["ancestrais"] + receipt["conexoes_rede"]["descendentes"]:
            add_edge(nid, related, "AUDITS_BACK_TO")
    return nodes, edges


def validate_sandhi_extension(graph: Mapping[str, Any], *, required: bool = False) -> list[dict[str, str]]:
    """Verify frozen bytes, exact derived receipts and projection. Historical
    snapshots may omit the extension; current cumulative preflight may not.
    """
    if not isinstance(graph, Mapping):
        return [_finding("SANDHI_EXTENSION_INVALID", _SANDHI_KEY, "Graph must be an object.")]
    def selected(items):
        return [x for x in items if isinstance(x, Mapping) and _text(x.get("id"))
                and x["id"].startswith(_SANDHI_PREFIX)]
    try:
        nodes, edges = selected(graph.get("nodes", [])), selected(graph.get("edges", []))
        data = graph.get(_SANDHI_KEY)
        if _SANDHI_KEY not in graph and not nodes and not edges and not required:
            return []
        if not isinstance(data, Mapping):
            raise ValueError("Missing received Sandhi extension.")
        expected = build_sandhi_extension(graph, data["source"]["source_text"])
        if data != expected:
            raise ValueError("Receipt, source, conflict frontier or received topic differs from reconstruction.")
        want_nodes, want_edges = sandhi_graph_records(expected)
        for actual, want in ((nodes, want_nodes), (edges, want_edges)):
            if len(actual) != len(want) or {x["id"]:x for x in actual} != {x["id"]:x for x in want}:
                raise ValueError("Sandhi genealogy projection is missing or changed.")
    except (KeyError, TypeError, ValueError, AttributeError, RecursionError, UnicodeError) as exc:
        return [_finding("SANDHI_EXTENSION_INVALID", _SANDHI_KEY, str(exc))]
    return []


def inspect_sandhi_promotion(graph: Mapping[str, Any], identities: list[str]) -> dict[str, Any]:
    """Check explicit IDs at the existing manifestation boundary. Absence
    from this scoped comparison is NOT proof of authorization or validity.
    """
    findings = validate_relational_lineage(graph) + validate_sandhi_extension(graph, required=True)
    if findings:
        return {"decision": "STOP_INVALID_GENEALOGY", "conflicts": [], "matched": [],
                "findings": findings, "authorized": False}
    rows = graph[_LINEAGE_KEY]["rows"]
    requested = set(identities)
    matches = {}
    for identity, row in rows.items():
        base = _LINEAGE_PREFIX + "REC-" + identity
        variants = {base + "-VAR-" + value[:16] for value in row["source_record_sha256"].values()}
        if requested.intersection({identity, base, *variants}) and row["conflict_dependencies"]:
            matches[identity] = row["conflict_dependencies"]
    return {"decision": "STOP_CONFLICT_REVIEW" if matches else "NO_KNOWN_SANDHI_CONFLICT",
            "conflicts": sorted({c for refs in matches.values() for c in refs}),
            "matched": sorted(matches), "authorized": False, "findings": []}


def validate_genealogy_graph(graph: Any) -> dict[str, Any]:
    """Validate graph identities, provenance, edges and rule-to-foundation traceability."""
    findings: list[dict[str, str]] = []
    if not isinstance(graph, Mapping):
        return {
            "valid": False, "error_count": 1, "findings": [
                _finding("GRAPH_NOT_OBJECT", "graph", "Graph must be an object.")
            ], "node_count": 0, "edge_count": 0,
        }

    for field in ("graph_id", "schema_version", "state"):
        if not _text(graph.get(field)):
            findings.append(_finding("GRAPH_FIELD_REQUIRED", field, field + " must be non-empty text."))

    nodes = graph.get("nodes")
    edges = graph.get("edges")
    if not isinstance(nodes, list):
        findings.append(_finding("GRAPH_NODES_REQUIRED", "nodes", "nodes must be a list."))
        nodes = []
    if not isinstance(edges, list):
        findings.append(_finding("GRAPH_EDGES_REQUIRED", "edges", "edges must be a list."))
        edges = []

    node_by_id: dict[str, Mapping[str, Any]] = {}
    for index, node in enumerate(nodes):
        path = "nodes[" + str(index) + "]"
        if not isinstance(node, Mapping):
            findings.append(_finding("GRAPH_NODE_INVALID", path, "Node must be an object."))
            continue
        for field in ("id", "kind", "label", "status"):
            if not _text(node.get(field)):
                findings.append(_finding("GRAPH_NODE_FIELD_REQUIRED", path + "." + field, field + " must be non-empty text."))
        node_id = node.get("id")
        if not _text(node_id):
            continue
        if node_id in node_by_id:
            findings.append(_finding("GRAPH_NODE_ID_DUPLICATE", path + ".id", "Node IDs must be unique."))
        else:
            node_by_id[node_id] = node
        kind = node.get("kind")
        status_value = node.get("status")
        if not isinstance(kind, str) or kind not in NODE_KINDS:
            findings.append(_finding("GRAPH_NODE_KIND_INVALID", path + ".kind", "Node kind is not supported."))
        if not isinstance(status_value, str) or status_value not in NODE_STATUSES:
            findings.append(_finding("GRAPH_NODE_STATUS_INVALID", path + ".status", "Node status is not supported."))
        refs = node.get("provenance_refs")
        if not isinstance(refs, list) or any(not _text(ref) for ref in refs) or not refs:
            findings.append(_finding("GRAPH_NODE_PROVENANCE_REQUIRED", path + ".provenance_refs", "Every node requires at least one provenance reference, including an explicit reference to a source gap."))
        if isinstance(status_value, str) and status_value in {"SOURCE_MISSING", "NOT_DEFINED", "UNKNOWN", "BLOCKED_SOURCE"} and not _text(node.get("missing_reason")):
            findings.append(_finding("GRAPH_NODE_GAP_REASON_REQUIRED", path + ".missing_reason", "Unknown or source-blocked nodes require an explicit reason."))
        evidence = node.get("evidence_refs", [])
        if not isinstance(evidence, list) or any(not _text(ref) for ref in evidence):
            findings.append(_finding("GRAPH_NODE_EVIDENCE_INVALID", path + ".evidence_refs", "evidence_refs must be a list of non-empty strings."))
        if isinstance(status_value, str) and status_value in {"TESTED", "OBSERVED"} and not evidence:
            findings.append(_finding("GRAPH_NODE_EVIDENCE_REQUIRED", path + ".evidence_refs", "TESTED or OBSERVED nodes require evidence references."))
        if kind == "GAP" and (not isinstance(status_value, str) or status_value not in GAP_STATUSES):
            findings.append(_finding("GRAPH_GAP_STATUS_INVALID", path + ".status", "A GAP node must remain explicitly unresolved."))

    edge_ids: set[str] = set()
    adjacency: dict[str, list[tuple[str, str]]] = {}
    related: set[str] = set()
    for index, edge in enumerate(edges):
        path = "edges[" + str(index) + "]"
        if not isinstance(edge, Mapping):
            findings.append(_finding("GRAPH_EDGE_INVALID", path, "Edge must be an object."))
            continue
        for field in ("id", "source_id", "target_id", "relation", "status"):
            if not _text(edge.get(field)):
                findings.append(_finding("GRAPH_EDGE_FIELD_REQUIRED", path + "." + field, field + " must be non-empty text."))
        edge_id = edge.get("id")
        if _text(edge_id):
            if edge_id in edge_ids:
                findings.append(_finding("GRAPH_EDGE_ID_DUPLICATE", path + ".id", "Edge IDs must be unique."))
            edge_ids.add(edge_id)
        source = edge.get("source_id")
        target = edge.get("target_id")
        relation = edge.get("relation")
        status = edge.get("status")
        if not isinstance(relation, str) or relation not in EDGE_RELATIONS:
            findings.append(_finding("GRAPH_EDGE_RELATION_INVALID", path + ".relation", "Edge relation is not supported."))
        if not isinstance(status, str) or status not in EDGE_STATUSES:
            findings.append(_finding("GRAPH_EDGE_STATUS_INVALID", path + ".status", "Edge status is not supported."))
        if _text(source) and source not in node_by_id:
            findings.append(_finding("GRAPH_EDGE_SOURCE_UNRESOLVED", path + ".source_id", "Edge source does not resolve to a node."))
        if _text(target) and target not in node_by_id:
            findings.append(_finding("GRAPH_EDGE_TARGET_UNRESOLVED", path + ".target_id", "Edge target does not resolve to a node."))
        if _text(source) and _text(target):
            if source == target:
                findings.append(_finding("GRAPH_SELF_EDGE_INVALID", path, "Self-edges are not accepted; represent recursion with an identified cycle."))
            adjacency.setdefault(source, []).append((target, relation if isinstance(relation, str) else ""))
            related.add(source)
            related.add(target)
        refs = edge.get("provenance_refs")
        if not isinstance(refs, list) or any(not _text(ref) for ref in refs) or not refs:
            findings.append(_finding("GRAPH_EDGE_PROVENANCE_REQUIRED", path + ".provenance_refs", "Every relation requires provenance."))
        evidence = edge.get("evidence_refs", [])
        if not isinstance(evidence, list) or any(not _text(ref) for ref in evidence):
            findings.append(_finding("GRAPH_EDGE_EVIDENCE_INVALID", path + ".evidence_refs", "evidence_refs must be a list of non-empty strings."))
        if status == "VALIDATED" and not evidence:
            findings.append(_finding("GRAPH_VALIDATED_EDGE_WITHOUT_EVIDENCE", path + ".evidence_refs", "A validated relation requires evidence."))
        if status == "NOT_APPLICABLE_WITH_REASON" and not _text(edge.get("reason")):
            findings.append(_finding("GRAPH_EDGE_NOT_APPLICABLE_REASON_REQUIRED", path + ".reason", "A non-applicable relation requires a reason."))
        if relation == "MANIFESTS_AS" and source in node_by_id and target in node_by_id:
            source_kind = node_by_id[source].get("kind")
            target_kind = node_by_id[target].get("kind")
            # An unresolved law slot may point only to an unresolved rule slot.
            # This preserves the dependency chain without claiming the missing law exists.
            valid_manifest = (
                source_kind == "LAW" and target_kind in {"RULE", "GAP"}
            ) or (
                source_kind == "GAP" and target_kind == "GAP"
            )
            if not valid_manifest:
                findings.append(_finding("GRAPH_MANIFESTS_AS_TYPE_INVALID", path, "MANIFESTS_AS must connect LAW to RULE/GAP, or an unresolved LAW slot to an unresolved RULE slot."))

    for node_id, node in node_by_id.items():
        if node_id not in related:
            findings.append(_finding("GRAPH_NODE_WITHOUT_RELATION", "nodes." + node_id, "Node has no relation edge yet.", "WARNING"))
        if node.get("kind") == "RULE":
            has_law = any(
                edge.get("source_id") == node_id
                and edge.get("relation") == "DERIVES_FROM"
                and _text(edge.get("target_id"))
                and edge.get("target_id") in node_by_id
                and node_by_id[edge.get("target_id")].get("kind") == "LAW"
                for edge in edges if isinstance(edge, Mapping)
            )
            trace = trace_foundations(graph, node_id)
            if not has_law or not trace["foundation_ids"]:
                has_explicit_blocking_gap = (
                    node.get("status") == "BLOCKED_SOURCE"
                    and any(
                        edge.get("source_id") == node_id
                        and edge.get("relation") == "DEPENDS_ON"
                        and _text(edge.get("target_id"))
                        and edge.get("target_id") in node_by_id
                        and node_by_id[edge.get("target_id")].get("kind") == "GAP"
                        and node_by_id[edge.get("target_id")].get("status") == "BLOCKED_SOURCE"
                        for edge in edges if isinstance(edge, Mapping)
                    )
                )
                if has_explicit_blocking_gap:
                    findings.append(_finding(
                        "GRAPH_RULE_TRACE_BLOCKED_SOURCE", "nodes." + node_id,
                        "This received rule is explicitly blocked by a linked source GAP; preserve its source classification without inventing a law/foundation path.",
                        "WARNING",
                    ))
                elif node.get("status") == "CANDIDATE" and node.get("source_detail_state") == "SUMMARY_ONLY":
                    findings.append(_finding(
                        "GRAPH_RULE_TRACE_BLOCKED_SOURCE", "nodes." + node_id,
                        "A summary-only historical rule has no verified law/foundation path; preserve it as a candidate until its source is recovered.",
                        "WARNING",
                    ))
                else:
                    if not has_law:
                        findings.append(_finding("GRAPH_RULE_LAW_TRACE_REQUIRED", "nodes." + node_id, "A rule must point to its source law."))
                    if not trace["foundation_ids"]:
                        findings.append(_finding("GRAPH_RULE_FOUNDATION_TRACE_REQUIRED", "nodes." + node_id, "A rule must be traceable to at least one foundation or explicitly remain a GAP node."))

    if "operation_topology" in graph:
        findings.extend(validate_ccro_operation_topology(graph)["findings"])
    if "self_control_architecture" in graph:
        findings.extend(validate_self_control_architecture(graph)["findings"])
    if "rule_family_inventory" in graph:
        findings.extend(validate_rule_family_inventory(graph)["findings"])
    if "discipline_fplr_inventory" in graph:
        findings.extend(validate_discipline_fplr_inventory(graph)["findings"])
    if "discipline_primary_sources" in graph:
        findings.extend(validate_discipline_primary_sources(graph)["findings"])
    findings.extend(validate_validation_reopenings(nodes, edges))
    findings.extend(validate_relational_lineage(graph))
    findings.extend(validate_sandhi_extension(graph))

    errors = [item for item in findings if item["severity"] == "ERROR"]
    return {
        "valid": not errors,
        "error_count": len(errors),
        "warning_count": len(findings) - len(errors),
        "findings": findings,
        "node_count": len(nodes),
        "edge_count": len(edges),
    }


def trace_foundations(graph: Mapping[str, Any], node_id: str) -> dict[str, Any]:
    """Walk dependency edges from a node toward its foundations and unresolved gaps."""
    nodes = graph.get("nodes", [])
    edges = graph.get("edges", [])
    node_by_id = {
        item.get("id"): item for item in nodes
        if isinstance(item, Mapping) and _text(item.get("id"))
    }
    if not _text(node_id) or node_id not in node_by_id:
        return {"node_id": node_id, "foundation_ids": [], "gap_ids": [], "paths": [], "complete": False}
    outgoing: dict[str, list[str]] = {}
    for edge in edges if isinstance(edges, list) else []:
        if not isinstance(edge, Mapping):
            continue
        relation = edge.get("relation")
        if isinstance(relation, str) and relation in TRACE_RELATIONS and _text(edge.get("source_id")) and _text(edge.get("target_id")):
            outgoing.setdefault(edge["source_id"], []).append(edge["target_id"])

    paths: list[list[str]] = []
    foundations: set[str] = set()
    gaps: set[str] = set()

    def walk(current: str, path: list[str]) -> None:
        if current in path:
            return
        next_path = path + [current]
        node = node_by_id.get(current, {})
        kind = node.get("kind")
        if kind == "FOUNDATION":
            foundations.add(current)
            paths.append(next_path)
            return
        status = node.get("status")
        if kind == "GAP" or (isinstance(status, str) and status in {"SOURCE_MISSING", "NOT_DEFINED", "UNKNOWN", "BLOCKED_SOURCE"}):
            gaps.add(current)
            paths.append(next_path)
            return
        targets = outgoing.get(current, [])
        if not targets:
            paths.append(next_path)
            return
        for target in targets:
            if target in node_by_id:
                walk(target, next_path)

    walk(node_id, [])
    return {
        "node_id": node_id,
        "foundation_ids": sorted(foundations),
        "gap_ids": sorted(gaps),
        "paths": paths,
        "complete": bool(foundations) and not gaps,
    }


def expansion_frontier(graph: Mapping[str, Any]) -> dict[str, list[str]]:
    """Return unresolved gaps and candidate nodes requiring further reconciliation."""
    nodes = graph.get("nodes", [])
    gaps = sorted(
        item["id"] for item in nodes
        if isinstance(item, Mapping) and item.get("kind") == "GAP" and _text(item.get("id"))
    )
    candidates = sorted(
        item["id"] for item in nodes
        if isinstance(item, Mapping) and item.get("status") == "CANDIDATE" and _text(item.get("id"))
    )
    return {"gap_ids": gaps, "candidate_ids": candidates}


def append_genealogy_layer(
    graph: Mapping[str, Any],
    *,
    layer_id: str,
    source_ref: str,
    nodes: list[dict[str, Any]],
    edges: list[dict[str, Any]],
    metadata_additions: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    """Append new nodes and edges without mutating, replacing or renaming history."""
    current_validation = validate_genealogy_graph(graph)
    if not current_validation["valid"]:
        raise ValueError("existing genealogy graph must validate before append")
    if not _text(layer_id) or not _text(source_ref):
        raise ValueError("layer_id and source_ref must be non-empty text")
    if not isinstance(nodes, list) or not isinstance(edges, list):
        raise ValueError("nodes and edges must be lists")

    result = deepcopy(dict(graph))
    if metadata_additions is not None:
        if not isinstance(metadata_additions, Mapping) or set(metadata_additions).intersection(result):
            raise ValueError("append cannot replace existing metadata")
        result.update(deepcopy(dict(metadata_additions)))
    existing_node_ids = {item["id"] for item in result["nodes"]}
    existing_edge_ids = {item["id"] for item in result["edges"]}
    new_node_ids = [item.get("id") for item in nodes if isinstance(item, Mapping)]
    new_edge_ids = [item.get("id") for item in edges if isinstance(item, Mapping)]
    if len(new_node_ids) != len(nodes) or any(not _text(value) for value in new_node_ids):
        raise ValueError("every appended node requires a stable ID")
    if len(new_edge_ids) != len(edges) or any(not _text(value) for value in new_edge_ids):
        raise ValueError("every appended edge requires a stable ID")
    if existing_node_ids.intersection(new_node_ids) or len(new_node_ids) != len(set(new_node_ids)):
        raise ValueError("append cannot replace or duplicate an existing node ID")
    if existing_edge_ids.intersection(new_edge_ids) or len(new_edge_ids) != len(set(new_edge_ids)):
        raise ValueError("append cannot replace or duplicate an existing edge ID")

    result["nodes"].extend(deepcopy(nodes))
    result["edges"].extend(deepcopy(edges))
    layers = result.setdefault("layers", [])
    if not isinstance(layers, list):
        raise ValueError("layers must be a list")
    if any(isinstance(item, Mapping) and item.get("layer_id") == layer_id for item in layers):
        raise ValueError("layer_id already exists")
    layers.append({
        "layer_id": layer_id,
        "source_ref": source_ref,
        "added_node_ids": new_node_ids,
        "added_edge_ids": new_edge_ids,
        "recorded_at": datetime.now(timezone.utc).isoformat(),
    })
    validation = validate_genealogy_graph(result)
    if not validation["valid"]:
        raise ValueError("appended genealogy layer is invalid: " + ", ".join(
            item["code"] for item in validation["findings"] if item["severity"] == "ERROR"
        ))
    return result


def validate_fplr_binding(genealogy: Any, *, mechanism_id: str,
                          chains: tuple[tuple[str, ...], ...], code_prefix: str,
                          expected_kind: str = "MECHANISM", predecessor_id: str | None = None) -> dict[str, Any]:
    """Require the actual typed, ordered genealogy of an operational control.

    Existing candidate relationships may constrain structural acceptance; this
    neither canonizes the ancestors nor grants permission to execute changes.
    """
    findings = []
    def fail(code, path, message):
        findings.append({"code": code, "path": path, "message": message})

    if not isinstance(genealogy, dict) or not all(
        isinstance(genealogy.get(k), list) for k in ("nodes", "edges")
    ):
        fail(f"{code_prefix}_GRAPH_INVALID", "genealogy", "A node/edge registry is required.")
        return {"valid": False, "verified_chain_count": 0, "findings": findings}
    nodes = {}
    for node in genealogy["nodes"]:
        if not isinstance(node, dict) or not isinstance(node.get("id"), str) or node["id"] in nodes:
            fail(f"{code_prefix}_GRAPH_INVALID", "genealogy.nodes", "Invalid or duplicate node identity.")
        else:
            nodes[node["id"]] = node
    edges = [edge for edge in genealogy["edges"] if isinstance(edge, dict)]
    if len(edges) != len(genealogy["edges"]):
        fail(f"{code_prefix}_GRAPH_INVALID", "genealogy.edges", "Every relation must be an object.")
    def provenance_valid(item):
        refs = item.get("provenance_refs")
        return isinstance(refs, list) and bool(refs) and all(
            isinstance(ref, str) and bool(ref.strip()) for ref in refs)
    mechanism = nodes.get(mechanism_id)
    if not mechanism or mechanism.get("kind") != expected_kind:
        fail(f"{code_prefix}_MECHANISM_MISSING", mechanism_id, "Operational mechanism identity is missing.")
        return {"valid": False, "verified_chain_count": 0, "findings": findings}
    if mechanism.get("status") not in ("IMPLEMENTED", "TESTED", "OBSERVED") or not provenance_valid(mechanism):
        fail(f"{code_prefix}_RECORD_INVALID", mechanism_id, "Mechanism requires implementation state and explicit provenance.")
    record = mechanism.get("source_record")
    if not isinstance(record, dict) or record.get("chains") != [list(c) for c in chains] or not all(
        isinstance(record.get(field), str) and record[field].strip()
        for field in ("mechanism", "reopen_trigger", "limitations", "purpose")
    ):
        fail(f"{code_prefix}_RECORD_INVALID", mechanism_id, "Explicit chains, purpose, mechanism, limits and reopening are required.")
    permitted_states = ("RECEIVED", "CANDIDATE", "REGISTERED", "IMPLEMENTED", "TESTED", "OBSERVED")
    def edge_exists(source, target, relation):
        matches = [edge for edge in edges if (edge.get("source_id"), edge.get("target_id"), edge.get("relation")) == (source, target, relation)]
        return len(matches) == 1 and matches[0].get("status") in ("PROPOSED", "OBSERVED", "VALIDATED") and provenance_valid(matches[0])
    if predecessor_id is not None and (
            nodes.get(predecessor_id, {}).get("kind") != "MECHANISM"
            or not edge_exists(mechanism_id, predecessor_id, "EXTENDS")):
        fail(f"{code_prefix}_PREDECESSOR_INVALID", predecessor_id,
             "Operational expansion must preserve its existing mechanism identity.")
    verified = 0
    for chain in chains:
        if len(chain) != 4 or any(not isinstance(x, str) or not x for x in chain):
            fail(f"{code_prefix}_CHAIN_INVALID", mechanism_id, "Each dependency path must contain four typed identities.")
            continue
        typed = all(nodes.get(node_id, {}).get("kind") == kind
                    and nodes[node_id].get("status") in permitted_states
                    and provenance_valid(nodes[node_id])
                    for node_id, kind in zip(chain, ("RULE", "LAW", "PRINCIPLE", "FOUNDATION")))
        linked = edge_exists(mechanism_id, chain[0], "DEPENDS_ON") and all(
            edge_exists(current, ancestor, "DERIVES_FROM") for current, ancestor in zip(chain, chain[1:]))
        if not (typed and linked):
            fail(f"{code_prefix}_CHAIN_INVALID", " → ".join(chain),
                 "Every ordered dependency must resolve with the correct kind, provenance and non-blocked relation.")
        else:
            verified += 1
    return {"valid": not findings, "verified_chain_count": verified, "findings": findings,
            "mechanism_id": mechanism_id, "canonical_promotion": False}


# The relation policy describes a review, not a transfer of execution rights.
# A recorded candidate can require investigation without being canonized.
IMPACT_PREDECESSOR = "MECHANISM-GAP-INVESTIGATION-CASCADE-20261228"
IMPACT_BINDING = "PERSPECTIVE-GENEALOGICAL-IMPACT-REVIEW-20261229"
IMPACT_CHAINS = (
    ("R_ro-3", "L_ro-5", "P_ro-4", "F_ro-4"),
    ("CCRO-UE-R6", "CCRO-UE-L1", "CCRO-UE-P1", "CCRO-UE-F1"),
)
_IMPACT_DESCENT = {"DERIVES_FROM", "DEPENDS_ON", "AUDITS_BACK_TO", "EXTENDS"}
_IMPACT_ASCENT_REVERSE = {"DERIVES_FROM", "DEPENDS_ON", "EXTENDS", "USES_MODULE"}
_IMPACT_FORWARD = {"MANIFESTS_AS", "FEEDS_NEXT_CYCLE", "RETROACTIVELY_UPDATES",
                   "PRODUCES", "CONSTRAINS", "FEEDS", "ROUTES", "REPAIR_FEEDBACK"}
_IMPACT_REVIEW_ONLY = {"POTENTIAL_CROSSWALK_TO", "CONFLICTS_WITH", "RELATES_TO",
                       "PAIRED_WITH", "COMPLEMENTS", "SUPPORTS"}


def _impact_digest(value: Any) -> str:
    import hashlib
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                                     separators=(",", ":"), allow_nan=False).encode()).hexdigest()


def trace_genealogical_impact(graph: Mapping[str, Any], changed_node_ids: list[str],
                             *, max_nodes: int = 1024) -> dict[str, Any]:
    """Discover review candidates via typed directional edges, with a bounded frontier.

    One deterministic witness per node and every inspected relationship are
    retained. Proposed edges can open a review but never prove a dependency in
    the deployed system. Crosswalk/conflict edges never merge identities.
    """
    from collections import deque
    checked = validate_genealogy_graph(graph)
    if not checked["valid"]:
        raise ValueError("Invalid genealogy: " + ", ".join(
            x["code"] for x in checked["findings"] if x["severity"] == "ERROR"))
    binding = validate_fplr_binding(graph, mechanism_id=IMPACT_BINDING,
                      chains=IMPACT_CHAINS, code_prefix="IMPACT_FPLR",
                      expected_kind="PERSPECTIVE", predecessor_id=IMPACT_PREDECESSOR)
    if not binding["valid"]:
        raise ValueError("Impact genealogy invalid: " + ", ".join(x["code"] for x in binding["findings"]))
    if (not isinstance(changed_node_ids, list) or not changed_node_ids
            or any(not _text(x) for x in changed_node_ids)
            or len(set(changed_node_ids)) != len(changed_node_ids)):
        raise ValueError("Change requires unique explicit genealogy node IDs")
    if not isinstance(max_nodes, int) or isinstance(max_nodes, bool) or max_nodes <= 0:
        raise ValueError("max_nodes must be a positive integer")
    nodes = {n["id"]: n for n in graph["nodes"]}
    if set(changed_node_ids) - nodes.keys():
        raise ValueError("Unknown change node: " + ", ".join(sorted(set(changed_node_ids)-nodes.keys())))
    adjacency = {ident: [] for ident in nodes}
    for edge in sorted(graph["edges"], key=lambda e:e["id"]):
        a,b,relation=edge["source_id"],edge["target_id"],edge["relation"]
        adjacency[a].append((b,edge,"DESCENT" if relation in _IMPACT_DESCENT else
                              "FEEDBACK" if relation in _IMPACT_FORWARD else "REVIEW_ONLY"))
        adjacency[b].append((a,edge,"ASCENT" if relation in _IMPACT_ASCENT_REVERSE else "REVIEW_ONLY"))
    agenda=deque((ident,[]) for ident in changed_node_ids)
    scheduled=set(changed_node_ids)
    visits=[]
    reviewed=[]
    frontier=[]
    inspected=set()
    while agenda and len(visits)<max_nodes:
        current,witness=agenda.popleft()
        node=nodes[current]
        blocked=node["kind"]=="GAP" or node["status"] in GAP_STATUSES
        visits.append({"node_id":current,"kind":node["kind"],"node_status":node["status"],
                       "witness":witness,"review_state":"SOURCE_OR_EVIDENCE_BLOCKED" if blocked else "PENDING_REVIEW"})
        for target,edge,direction in adjacency[current]:
            key=(current,edge["id"])
            if key in inspected:
                continue
            inspected.add(key)
            step={"edge_id":edge["id"],"from":current,"to":target,
                  "relation":edge["relation"],"relation_status":edge["status"],
                  "direction":direction,"provenance_refs":deepcopy(edge["provenance_refs"]),
                  "evidence_refs":deepcopy(edge.get("evidence_refs",[])),
                  "declared_edge_reason":edge.get("reason")}
            if blocked or edge["status"]=="BLOCKED_SOURCE":
                frontier.append({**step,"reason":"SOURCE_OR_EVIDENCE_BLOCKED"})
                continue
            if edge["status"]=="NOT_APPLICABLE_WITH_REASON":
                frontier.append({**step,"reason":"NOT_APPLICABLE_WITH_REASON"})
                continue
            if direction=="REVIEW_ONLY" or edge["relation"] in _IMPACT_REVIEW_ONLY:
                frontier.append({**step,"reason":"RELATION_REQUIRES_REVIEW_NOT_PROPAGATION"})
                continue
            reviewed.append(step)
            if target not in scheduled:
                scheduled.add(target)
                agenda.append((target,witness+[step]))
    pending=[{"node_id":ident,"witness":witness} for ident,witness in agenda]
    return {"mechanism_id":IMPACT_BINDING,"predecessor_id":IMPACT_PREDECESSOR,
            "genealogy_sha256":_impact_digest(graph),"seed_node_ids":list(changed_node_ids),
            "status":"BLOCKED_PROPAGATION_SATURATION" if pending else "REVIEW_FRONTIER_DISCOVERED",
            "traversal_complete":not pending,"max_nodes":max_nodes,"visits":visits,
            "traversed_relations":reviewed,"review_frontier":frontier,"pending_frontier":pending,
            "semantic_execution":False,"canonical_promotion":False,
            "reopen_trigger":"New evidence, node, relation, source or scope; saturation, conflict or dependency change."}


def route_genealogical_review(queue: Mapping[str, Any], graph: Mapping[str, Any], *,
                              change_id: str, changed_node_ids: list[str], evidence_refs: list[dict[str, str]],
                              evidence_dir: Any, repository_root: Any,
                              max_nodes: int = 1024) -> dict[str, Any]:
    """Reorder only the existing pending review queue, retaining its full inventory.

    Exact IDs or the already verified PR02 historical receipt crosswalk may
    prioritize review. The latter is documentary provenance, not equivalence.
    No completed target or semantic status is changed by this scheduling step.
    """
    from pathlib import Path
    from .engine_v2 import verify_evidence_refs
    from .horizon import build_category_manifest
    from .reapplication_reconciliation import reconcile_pr02
    ok, reason=verify_evidence_refs(evidence_refs,Path(evidence_dir))
    if not ok:
        raise ValueError("Evidence is invalid: "+reason)
    if not _text(change_id):
        raise ValueError("change_id is required")
    if (not isinstance(queue,Mapping) or queue.get("cycle_executed") is not False
            or not isinstance(queue.get("items"),list) or not queue["items"]
            or any(not isinstance(x,dict) or x.get("cycle_executed") is not False for x in queue["items"])):
        raise ValueError("Only a pending existing horizon can be reordered")
    if build_category_manifest(queue["items"])!=queue.get("manifest"):
        raise ValueError("Existing horizon manifest does not match its items")
    history=queue.get("genealogical_review_history",[])
    if not isinstance(history,list) or any(not isinstance(x,dict) for x in history):
        raise ValueError("Existing review history is invalid")
    if any(x.get("change_id")==change_id for x in history):
        raise ValueError("Genealogical change already exists")
    plan=trace_genealogical_impact(graph,changed_node_ids,max_nodes=max_nodes)
    root=Path(repository_root)
    record_path=root/"records/PR02-FORENSIC-REAPPLICATION-RECONCILIATION-20261229.json"
    record=json.loads(record_path.read_text(encoding="utf-8"))
    check=reconcile_pr02(root,record,graph)
    if not check["valid"]:
        raise ValueError("Historical receipt crosswalk is invalid; review before routing: "+str(check["findings"]))
    receipt_map={row["graph_receipt_id"]:row["target_id"] for row in record["rows"]}
    prior_order=[x["target_id"] for x in queue["items"]]
    target_set=set(prior_order)
    mapped=[]
    unmapped=[]
    scheduled=[]
    for visit in plan["visits"]:
        ident=visit["node_id"]
        if visit["review_state"]!="PENDING_REVIEW":
            unmapped.append(ident)
            continue
        target=ident if ident in target_set else receipt_map.get(ident)
        if target not in target_set:
            unmapped.append(ident)
            continue
        mapped.append({"node_id":ident,"target_id":target,
                       "basis":"EXACT_ID" if ident==target else "VERIFIED_PR02_DOCUMENTARY_RECEIPT_REVIEW_ONLY"})
        if target not in scheduled:
            scheduled.append(target)
    if not plan["traversal_complete"]:
        scheduled=[]  # preserve the pending frontier and do not prioritize partial scope
    new_order=scheduled+[x for x in prior_order if x not in scheduled]
    record={**plan,"change_id":change_id,"evidence_refs":deepcopy(evidence_refs),
            "prioritized_target_ids":scheduled,"mapped_reviews":mapped,
            "unmapped_review_node_ids":unmapped,"prior_order":prior_order,"review_order":new_order,
            "queue_status":"PENDING_REVIEW_ONLY; NO_OPERATIONAL_EXECUTION"}
    result=deepcopy(dict(queue))
    by_id={x["target_id"]:x for x in result["items"]}
    result["items"]=[by_id[x] for x in new_order]
    result["genealogical_review_history"]=[*deepcopy(history),record]
    return result


RETURN_BINDING = "PERSPECTIVE-GENEALOGICAL-REVIEW-RETURN-20261230"


def _verified_review_plan(queue, graph, change_id, plan_evidence_dir, repository_root):
    """Replay scheduling from the preserved pending inventory; never trust a label."""
    binding = validate_fplr_binding(graph, mechanism_id=RETURN_BINDING,
                                  chains=IMPACT_CHAINS, code_prefix="RETURN_FPLR",
                                  expected_kind="PERSPECTIVE", predecessor_id=IMPACT_PREDECESSOR)
    if not binding["valid"]:
        raise ValueError("Return genealogy invalid: " + str(binding["findings"]))
    history = queue.get("genealogical_review_history", [])
    if (not isinstance(history, list) or not history
            or history[-1].get("change_id") != change_id
            or sum(x.get("change_id") == change_id for x in history) != 1):
        raise ValueError("Only the latest unique routed review plan can be executed")
    plan = history[-1]
    if plan.get("genealogy_sha256") != _impact_digest(graph):
        raise ValueError("Stale genealogy snapshot; reopen and route against current graph")
    if plan.get("traversal_complete") is not True:
        raise ValueError("Incomplete propagation; keep the frontier pending")
    pending = deepcopy(dict(queue))
    by_id = {x["target_id"]: x for x in pending["items"]}
    prior = plan.get("prior_order", [])
    if len(prior) != len(by_id) or set(prior) != set(by_id):
        raise ValueError("Cannot reproduce the original review inventory")
    pending["items"] = [by_id[x] for x in prior]
    pending["genealogical_review_history"] = history[:-1]
    replayed = route_genealogical_review(
        pending, graph, change_id=change_id, changed_node_ids=plan["seed_node_ids"],
        evidence_refs=plan["evidence_refs"], evidence_dir=plan_evidence_dir,
        repository_root=repository_root, max_nodes=plan["max_nodes"])
    if replayed != queue:
        raise ValueError("Cannot reproduce routed review plan and inventory")
    return plan


def _review_binding(queue, plan, selected):
    if (not isinstance(selected, list) or not selected
            or any(not _text(x) for x in selected)
            or len(set(selected)) != len(selected)
            or not set(selected).issubset(plan["prioritized_target_ids"])):
        raise ValueError("Selected targets must be unique and explicitly routed")
    return {
        "mechanism_id": RETURN_BINDING,
        "impact_mechanism_id": IMPACT_BINDING,
        "change_id": plan["change_id"],
        "genealogy_sha256": plan["genealogy_sha256"],
        "plan_sha256": _impact_digest(plan),
        "pending_queue_sha256": _impact_digest(queue),
        "horizon_id": queue["horizon_id"],
        "source_cycle_id": queue.get("source_cycle_id"),
        "reapplication_id": queue.get("reapplication_id"),
        "selected_target_ids": selected,
        "mapped_reviews": [row for row in plan["mapped_reviews"]
                           if row["target_id"] in selected],
        "scope": "LOCAL_LADDER_STEP_ONLY",
        "reopen_trigger": "New evidence, genealogy or queue change, interrupted return, failed integrity check or corrected target mapping.",
    }


def assimilate_genealogical_review_return(queue, graph, *, change_id, plan_evidence_dir,
                                         repository_root, ledger_path, event_sha256):
    """Replay the return from the existing ledger, without executing a second cycle.

    Pass the original inputs or None, None to restore the ledger preimage.
    This returns an additive graph projection, not canonical promotion.
    """
    from pathlib import Path
    from .horizon import _verify_event_chain
    events, _ = _verify_event_chain(Path(ledger_path))
    matched = [e for e in events if e["event_sha256"] == event_sha256]
    if len(matched) != 1:
        raise ValueError("Unique ledger event not found")
    event = matched[0]
    record = event["cycle_record"]
    recovery = record.get("genealogical_review_recovery")
    if not isinstance(recovery, dict):
        raise ValueError("Ledger recovery context missing")
    # Use the exact persisted preimage even when the caller has lost memory.
    if queue is None and graph is None:
        queue, graph = recovery["pending_queue"], recovery["genealogy"]
    if recovery != {"pending_queue": queue, "genealogy": graph}:
        raise ValueError("Ledger recovery context does not match the original input")
    plan = _verified_review_plan(queue, graph, change_id, plan_evidence_dir, repository_root)
    if (record.get("cycle_executed") is not True
            or record.get("status") != "LADDER_STEP_CC_RO_COMPLETED"
            or record.get("scope_type") != "LADDER_STEP"):
        raise ValueError("Incomplete or non-local cycle cannot generate a return")
    selected = record["rung_pass"]["target_ids"]
    binding = _review_binding(queue, plan, selected)
    if (record.get("genealogical_review_binding") != binding
            or record.get("horizon_id") != binding["horizon_id"]):
        raise ValueError("Ledger review binding mismatch")
    detailed = record.get("target_application_records", [])
    if (len(detailed) != len(selected)
            or {r["target_id"] for r in detailed if r.get("cycle_executed") is True} != set(selected)):
        raise ValueError("Ledger does not demonstrate all selected local target results")
    event_id = "GENEALOGICAL-RETURN-" + event_sha256
    ref = "LEDGER_EVENT_SHA256:" + event_sha256
    refs = [ref, f"{event['series_id']}/events.jsonl#{event_sha256}"]
    recorded_at = record.get("genealogical_review_recorded_at")
    if not _text(recorded_at) or datetime.fromisoformat(recorded_at).tzinfo is None:
        raise ValueError("Ledger return requires an explicit recorded time")
    reopen = binding["reopen_trigger"]
    node = {
        "id": event_id, "kind": "EVENT", "label": "Retorno genealógico de revisão local persistida",
        "status": "REGISTERED", "provenance_refs": refs, "evidence_refs": refs,
        "ledger_event_sha256": event_sha256, "cycle_sha256": event["cycle_sha256"],
        "review_binding": binding, "target_record_sha256": {
            r["target_id"]: _impact_digest(r) for r in detailed},
        "scope_limit": "Local ledger receipt; neither canonical promotion nor federated runtime evidence.",
        "reopen_trigger": reopen,
    }
    def edge(number, source, target, relation):
        return {"id": f"E-{event_id}-{number}", "source_id": source, "target_id": target,
                "relation": relation, "status": "OBSERVED", "provenance_refs": refs,
                "evidence_refs": refs, "reopen_trigger": reopen}
    edges = [edge(0, event_id, RETURN_BINDING, "DEPENDS_ON")]
    affected = list(dict.fromkeys(row["node_id"] for row in binding["mapped_reviews"]))
    for ident in affected:
        edges.append(edge(len(edges), event_id, ident, "AUDITS_BACK_TO"))
        edges.append(edge(len(edges), ident, event_id, "FEEDS_NEXT_CYCLE"))
    projected = append_genealogy_layer(
        graph, layer_id=event_id, source_ref=ref, nodes=[node], edges=edges)
    # Set only the newly appended layer to the persisted event time, not the
    # retry time. A recovered projection has exactly the same genealogy digest.
    projected["layers"][-1]["recorded_at"] = recorded_at
    return projected


CONTINUITY_BINDING = "PERSPECTIVE-GENEALOGICAL-SUCCESSOR-CONTINUITY-20261230"


def _restore_review_queue(record):
    """Reconstruct the exact successor from the durable preimage and local fruit.

    Mirrors the existing horizon's local-step projection, not its semantic engine.
    The predecessor's successor digest and (for new records) complete queue digest
    independently constrain this reconstruction.
    """
    recovery = record.get("genealogical_review_recovery")
    if not isinstance(recovery, dict) or record.get("scope_type") != "LADDER_STEP":
        raise ValueError("Predecessor lacks recoverable genealogical review context")
    queue = deepcopy(recovery["pending_queue"])
    if record.get("cycle_executed") is True:
        rung = record["rung_pass"]
        selected = rung["target_ids"]
        detailed = {r["target_id"]: r for r in record["target_application_records"]
                    if r.get("cycle_executed") is True}
        if set(detailed) != set(selected):
            raise ValueError("Predecessor local evidence does not match selected targets")
        for item in queue["items"]:
            if item["target_id"] in detailed:
                entry = {"cycle_id": record["cycle_id"], "cycle_number": record["cycle_number"],
                         "rung_id": rung["rung_id"], "rung_ordinal": rung["rung_ordinal"],
                         "traversal_direction": rung["traversal_direction"],
                         "status": "LADDER_STEP_CC_RO_COMPLETED",
                         "formula_trace_sha256": _impact_digest(detailed[item["target_id"]]["formula_trace"])}
                item["ladder_step_history"] = [*item.get("ladder_step_history", []), entry]
                item["last_ladder_step"] = entry
    progress = record["horizon_progress"]
    queue["completed_target_count"] = progress["completed_target_count"]
    queue["cycle_executed"] = record["global_horizon_cycle_executed"]
    queue["cycle_status"] = progress["status"]
    ladder = record["rung_state_snapshot"]
    projection = {"ladder_state_sha256": _impact_digest(ladder), "global_target_states": [
        {"target_id": item["target_id"], "cycle_executed": item.get("cycle_executed") is True,
         "status": item.get("status"), "last_ladder_step": item.get("last_ladder_step")}
        for item in queue["items"]]}
    if _impact_digest(projection) != record["successor_state_sha256"]:
        raise ValueError("Predecessor successor projection does not reproduce its digest")
    successor = record.get("genealogical_review_successor")
    if successor is not None and (
            successor.get("queue_sha256") != _impact_digest(queue)
            or successor.get("ladder_sha256") != _impact_digest(ladder)):
        raise ValueError("Predecessor complete successor state digest mismatch")
    return queue


SERIES_LOCK_BINDING = "PERSPECTIVE-REVIEW-SERIES-ISOLATION-20261230"


@contextmanager
def _review_series_lock(directory, *, exclusive, timeout=5.0):
    """Coordinate participating local processes on one stable directory inode."""
    import os
    import time
    try:
        import fcntl
    except ImportError as exc:
        raise RuntimeError("Review series requires local POSIX locking") from exc
    fd = os.open(directory, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        deadline = time.monotonic() + timeout
        mode = fcntl.LOCK_EX if exclusive else fcntl.LOCK_SH
        while True:
            try:
                fcntl.flock(fd, mode | fcntl.LOCK_NB)
                break
            except BlockingIOError as exc:
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    raise TimeoutError("Review series busy. Recover the latest head before retry.") from exc
                time.sleep(min(remaining, 0.025))
        yield
    finally:
        os.close(fd)


def recover_genealogical_review_state(ledger_path, *, expected_head_sha256,
                                      plan_evidence_dir, repository_root):
    """Read the confirmed or attempt chain under the same series lock."""
    from pathlib import Path
    path = Path(ledger_path)
    directory = path.parent
    if directory.name == "attempts":
        # A confirmed series can itself be named attempts. Resolve the ambiguity
        # by locking its parent and itself in a stable order in that case.
        with _review_series_lock(directory.parent, exclusive=False):
            with _review_series_lock(directory, exclusive=False):
                return _recover_review_locked(path, expected_head_sha256=expected_head_sha256,
                                              plan_evidence_dir=plan_evidence_dir, repository_root=repository_root)
    with _review_series_lock(directory, exclusive=False):
        return _recover_review_locked(path, expected_head_sha256=expected_head_sha256,
                                      plan_evidence_dir=plan_evidence_dir, repository_root=repository_root)


def _recover_review_locked(ledger_path, *, expected_head_sha256,
                                      plan_evidence_dir, repository_root):
    """Read the complete latest review state through its verified ledger head.

    Read-only; no cycle is re-executed and no persisted history is replaced.
    An explicit expected head protects callers from accidental stale replay.
    """
    from pathlib import Path
    from .horizon import _verify_event_chain
    events, head = _verify_event_chain(Path(ledger_path))
    if not events or head != expected_head_sha256:
        raise ValueError("Requested review predecessor is not the verified ledger head")
    event = events[-1]
    record = event["cycle_record"]
    successor = record.get("genealogical_review_successor")
    is_attempt = event.get("event_type") == "CCRO_SEMANTIC_CYCLE_ATTEMPT_RECORDED"
    if is_attempt:
        # The existing engine intentionally maintains a distinct attempt chain.
        # A failed attempt does not advance the confirmed predecessor.
        path = Path(ledger_path)
        if path.parent.name != "attempts" or path.name != "events.jsonl" or record["cycle_executed"] is not False:
            raise ValueError("Attempt receipt is not in the existing attempt ledger")
        confirmed, _ = _verify_event_chain(path.parent.parent / "events.jsonl")
        number = record["cycle_number"]
        preceding = [e for e in confirmed if e["cycle_number"] == number - 1]
        if number == 1:
            expected_predecessor = "GENESIS"
        elif len(preceding) == 1 and preceding[0]["cycle_id"] == record["previous_cycle_id"]:
            expected_predecessor = preceding[0]["event_sha256"]
        else:
            raise ValueError("Attempt lacks its confirmed predecessor")
    else:
        expected_predecessor = event["previous_event_sha256"]
    if successor is not None and (
            successor.get("mechanism_id") != CONTINUITY_BINDING
            or successor.get("predecessor_event_sha256") != expected_predecessor):
        raise ValueError("Predecessor event binding does not match the ledger chain")
    queue = _restore_review_queue(record)
    recovery = record["genealogical_review_recovery"]
    pending, original_graph = recovery["pending_queue"], recovery["genealogy"]
    change_id = record["genealogical_review_binding"]["change_id"]
    plan = _verified_review_plan(pending, original_graph, change_id, plan_evidence_dir, repository_root)
    if record["genealogical_review_binding"] != _review_binding(pending, plan, record["rung_pass"]["target_ids"]):
        raise ValueError("Predecessor review binding mismatch")
    if record["cycle_executed"] is True:
        graph = assimilate_genealogical_review_return(
            None, None, change_id=change_id, plan_evidence_dir=plan_evidence_dir,
            repository_root=repository_root, ledger_path=ledger_path, event_sha256=head)
        state = "RETURN_ASSIMILATED"
    else:
        graph = deepcopy(original_graph)
        state = "INCOMPLETE_REVIEW_RECORDED"
    ladder = record["rung_state_snapshot"]
    return {"queue": queue, "ladder": ladder, "genealogy": graph,
            "series_id": record["series_id"], "cycle_id": record["cycle_id"],
            "cycle_number": record["cycle_number"], "event_sha256": head,
            "successor_state_sha256": record["successor_state_sha256"],
            "return_state": state, "scope": "ATTEMPT_ONLY_NOT_COUNTED" if is_attempt else "LOCAL_LEDGER_RECOVERY_ONLY",
            "reopen_trigger": "New ledger head, source/evidence change, digest mismatch or recovery failure."}


def _verify_review_continuity(queue, graph, ladder, cycle_input, plan, *,
                              output_dir, prior_cycles, plan_evidence_dir, repository_root):
    """Bind the next review to actual content inherited from the existing ledger."""
    import re
    from pathlib import Path
    from .horizon import _verify_event_chain
    binding = validate_fplr_binding(graph, mechanism_id=CONTINUITY_BINDING,
                                  chains=IMPACT_CHAINS, code_prefix="CONTINUITY_FPLR",
                                  expected_kind="PERSPECTIVE", predecessor_id=IMPACT_PREDECESSOR)
    if not binding["valid"]:
        raise ValueError("Continuity genealogy invalid: " + str(binding["findings"]))
    series = cycle_input.get("series_id")
    if (not isinstance(series, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,127}", series)
            or ".." in series):
        raise ValueError("Invalid series_id path component")
    ledger = Path(output_dir) / series / "events.jsonl"
    events, head = _verify_event_chain(ledger)
    prior = [e["cycle_record"] for e in events]
    if prior_cycles is not None and prior_cycles != prior:
        raise ValueError("Caller prior cycles differ from the verified ledger")
    if cycle_input.get("cycle_number") != len(events) + 1:
        raise ValueError("Review cycle number must follow the actual ledger predecessor")
    if any(e["cycle_id"] == cycle_input.get("cycle_id") for e in events):
        raise ValueError("Review cycle identity already exists")
    predecessor = prior[-1] if prior else None
    if (cycle_input.get("previous_cycle_id") != (predecessor["cycle_id"] if predecessor else None)
            or cycle_input.get("predecessor_state_sha256") != (
                predecessor["successor_state_sha256"] if predecessor else None)):
        raise ValueError("Review must reference the actual predecessor state")
    if predecessor is not None:
        restored = _recover_review_locked(
            ledger, expected_head_sha256=head, plan_evidence_dir=plan_evidence_dir,
            repository_root=repository_root)
        expected_queue, expected_ladder, expected_graph = (
            restored["queue"], restored["ladder"], restored["genealogy"])
        # Undo only the new scheduling action; no prior history or item may vanish.
        inherited = deepcopy(queue)
        by_id = {item["target_id"]: item for item in inherited["items"]}
        inherited["items"] = [by_id[x] for x in plan["prior_order"]]
        inherited["genealogical_review_history"] = inherited["genealogical_review_history"][:-1]
        if inherited != expected_queue:
            raise ValueError("Review does not inherit the complete predecessor queue")
        if ladder != expected_ladder:
            raise ValueError("Review does not inherit the complete predecessor ladder")
        if graph != expected_graph:
            raise ValueError("Review does not inherit the complete predecessor genealogy")
    return prior, head


def execute_genealogical_review_step(queue, graph, ladder, cycle_input, *, change_id,
                                     plan_evidence_dir, repository_root, evidence_dir,
                                     output_dir, prior_cycles=None, relational_core_model_path=None):
    """Serialize predecessor checks, execution, persistence and return per series."""
    import re
    from pathlib import Path
    series = cycle_input.get("series_id")
    if (not isinstance(series, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,127}", series)
            or ".." in series):
        raise ValueError("Invalid series_id path component")
    binding = validate_fplr_binding(graph, mechanism_id=SERIES_LOCK_BINDING,
                                   chains=IMPACT_CHAINS, code_prefix="SERIES_LOCK_FPLR",
                                   expected_kind="PERSPECTIVE", predecessor_id=IMPACT_PREDECESSOR)
    if not binding["valid"]:
        raise ValueError("Series isolation genealogy invalid: " + str(binding["findings"]))
    directory = Path(output_dir) / series
    directory.mkdir(parents=True, exist_ok=True)
    with _review_series_lock(directory, exclusive=True):
        return _execute_review_locked(
            queue, graph, ladder, cycle_input, change_id=change_id,
            plan_evidence_dir=plan_evidence_dir, repository_root=repository_root,
            evidence_dir=evidence_dir, output_dir=output_dir, prior_cycles=prior_cycles,
            relational_core_model_path=relational_core_model_path)


def _execute_review_locked(queue, graph, ladder, cycle_input, *, change_id,
                                     plan_evidence_dir, repository_root, evidence_dir,
                                     output_dir, prior_cycles=None, relational_core_model_path=None):
    """Extend the existing scheduler with an evidence-bound reciprocal return.

    First assess the routed scope, then execute and persist using the existing
    ladder/horizon, then re-read the actual ledger before projecting a return.
    The ledger is the durable source even if the additive graph projection fails.
    """
    from pathlib import Path
    from .horizon import apply_ladder_step_cycle, persist_horizon_cycle
    plan = _verified_review_plan(queue, graph, change_id, plan_evidence_dir, repository_root)
    binding = _review_binding(queue, plan, cycle_input.get("rung_pass", {}).get("target_ids"))
    verified_prior, prior_head = _verify_review_continuity(
        queue, graph, ladder, cycle_input, plan, output_dir=output_dir, prior_cycles=prior_cycles,
        plan_evidence_dir=plan_evidence_dir, repository_root=repository_root)
    result = apply_ladder_step_cycle(
        queue, ladder, cycle_input, Path(evidence_dir), prior_cycles=verified_prior,
        relational_core_model_path=relational_core_model_path)
    record = result["cycle_record"]
    record["genealogical_review_binding"] = binding
    record["genealogical_review_recorded_at"] = datetime.now(timezone.utc).isoformat()
    record["genealogical_review_recovery"] = {
        "pending_queue": deepcopy(queue), "genealogy": deepcopy(graph)}
    record["genealogical_review_successor"] = {
        "mechanism_id": CONTINUITY_BINDING, "predecessor_event_sha256": prior_head,
        "series_isolation": {"mechanism_id": SERIES_LOCK_BINDING, "scope": "LOCAL_COOPERATING_PROCESSES",
                             "series_id": cycle_input["series_id"], "mode": "EXCLUSIVE"},
        "queue_sha256": _impact_digest(result["updated_queue"]),
        "ladder_sha256": _impact_digest(result["updated_ladder"]),
        "reopen_trigger": "Altered predecessor receipt, incomplete replay, stale queue, ladder or genealogy.",
    }
    if _restore_review_queue(record) != result["updated_queue"]:
        raise ValueError("Cannot reproduce the complete successor queue before persistence")
    receipt = persist_horizon_cycle(record, Path(output_dir))
    result.update({"receipt": receipt, "updated_graph": deepcopy(graph),
                   "return_state": "INCOMPLETE_REVIEW_RECORDED"})
    if record["cycle_executed"] is True:
        try:
            result["updated_graph"] = assimilate_genealogical_review_return(
                queue, graph, change_id=change_id, plan_evidence_dir=plan_evidence_dir,
                repository_root=repository_root, ledger_path=receipt["ledger_path"],
                event_sha256=receipt["event_sha256"])
            result["return_state"] = "RETURN_ASSIMILATED"
        except (ValueError, OSError, KeyError, TypeError) as exc:
            # Do not falsely claim success or re-execute an already persisted cycle.
            result["return_state"] = "LEDGER_PERSISTED_RETURN_PENDING"
            result["return_error"] = str(exc)
    return result
