"""Append-only genealogy graph for recursive CC–RO/Jacob-ladder descent.

The graph records candidate foundations, principles, laws, rules, gaps and
cross-version hypotheses without canonizing incomplete sources.
"""
from __future__ import annotations

from copy import deepcopy
from datetime import datetime, timezone
from typing import Any, Mapping

NODE_KINDS = {
    "FOUNDATION", "PRINCIPLE", "LAW", "RULE", "MECHANISM", "CONTRACT",
    "TEST", "EVENT", "FRUIT", "PERSPECTIVE", "GAP", "RUNG",
    "CAPABILITY", "PROCESS", "ORGANISM",
}
NODE_STATUSES = {
    "RECEIVED", "CANDIDATE", "REGISTERED", "IMPLEMENTED", "TESTED",
    "OBSERVED", "UNKNOWN", "SOURCE_MISSING", "NOT_DEFINED",
    "BLOCKED_SOURCE", "NOT_MEASURABLE", "NOT_APPLICABLE",
}
EDGE_RELATIONS = {
    "DERIVES_FROM", "MANIFESTS_AS", "PAIRED_WITH", "AUDITS_BACK_TO",
    "POTENTIAL_CROSSWALK_TO", "DEPENDS_ON", "SUPPORTS", "COMPLEMENTS",
    "EXTENDS", "NARROWS", "CONFLICTS_WITH", "APPLIES_TO",
    "RETROACTIVELY_UPDATES", "PRODUCES", "FEEDS_NEXT_CYCLE",
    "HAS_INTERNAL_CAPABILITY", "HAS_INTERNAL_MODULE", "HAS_INTERNAL_FUNCTION",
    "USES_MODULE", "AUDITS_CAPABILITY", "AUDITS_INTEGRATING_SYSTEM",
    "EVALUATES_AND_REFINES_CAPABILITY", "COORDINATES_RECIPROCAL_REVIEW",
    "GOVERNS_RELATIONSHIP_NOT_HIERARCHY",
}
EDGE_STATUSES = {
    "PROPOSED", "OBSERVED", "VALIDATED", "BLOCKED_SOURCE",
    "NOT_APPLICABLE_WITH_REASON",
}
TRACE_RELATIONS = {"DERIVES_FROM", "DEPENDS_ON", "AUDITS_BACK_TO"}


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
        if kind == "GAP" and (not isinstance(status_value, str) or status_value not in {"SOURCE_MISSING", "NOT_DEFINED", "UNKNOWN", "BLOCKED_SOURCE"}):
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
