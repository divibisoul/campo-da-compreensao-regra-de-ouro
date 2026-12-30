"""Deterministic, non-destructive affinity analysis for CC–RO/SOUL components.

This module proposes relations and fusion modes. It never merges, deletes, renames,
executes, or changes source components.
"""
from __future__ import annotations

from collections.abc import Mapping, Sequence
import re
import unicodedata
from typing import Any

from .relational_core import validate_dual_triad_cycle

FEATURE_WEIGHTS = {
    "purpose": 0.25,
    "contract": 0.20,
    "operation": 0.20,
    "dependencies": 0.15,
    "constraints": 0.10,
    "evidence_and_fruit": 0.10,
}
TOTAL_WEIGHT = sum(FEATURE_WEIGHTS.values())
DIRECTIONAL_THRESHOLD = 0.60
SAME_FUNCTION_THRESHOLD = 0.85
SHARED_CONTRACT_THRESHOLD = 0.85
OVERLAP_THRESHOLD = 0.55
MIN_PROFILE_COVERAGE = 0.45

STOP_WORDS = {
    "a", "as", "ao", "aos", "da", "das", "de", "do", "dos", "e", "em",
    "for", "from", "in", "is", "it", "of", "on", "or", "para", "por",
    "que", "the", "to", "um", "uma", "with",
}

FUSION_MODE_BY_CLASS = {
    "SAME_FUNCTION_CANDIDATE": "ALIAS_REVIEW",
    "SHARED_CONTRACT_CANDIDATE": "SHARED_CONTRACT",
    "COMPLEMENTARY_CANDIDATE": "COMPOSITION",
    "OVERLAP_CANDIDATE": "ADAPTER_REVIEW",
    "KEEP_DISTINCT": "KEEP_DISTINCT",
    "UNRESOLVED_INSUFFICIENT_PROFILE": "BLOCKED_SOURCE",
    "BLOCKED_UNKNOWN_OWNER": "BLOCKED_OWNER",
}


def _flatten(value: Any) -> list[str]:
    if value is None:
        return []
    if isinstance(value, str):
        return [value] if value.strip() else []
    if isinstance(value, Mapping):
        result: list[str] = []
        for key, item in value.items():
            result.extend(_flatten(key))
            result.extend(_flatten(item))
        return result
    if isinstance(value, Sequence) and not isinstance(value, (bytes, bytearray)):
        result = []
        for item in value:
            result.extend(_flatten(item))
        return result
    return [str(value)]


def _tokens(value: Any) -> frozenset[str]:
    text = " ".join(_flatten(value)).casefold()
    normalized = unicodedata.normalize("NFKD", text)
    ascii_text = "".join(ch for ch in normalized if not unicodedata.combining(ch))
    tokens = re.findall(r"[a-z0-9_]+", ascii_text)
    return frozenset(token for token in tokens if token not in STOP_WORDS and len(token) > 1)


def _jaccard(left: Any, right: Any) -> float | None:
    a = _tokens(left)
    b = _tokens(right)
    if not a or not b:
        return None
    return len(a & b) / len(a | b)


def _mean(values: Sequence[float | None]) -> float | None:
    present = [value for value in values if value is not None]
    if not present:
        return None
    return sum(present) / len(present)


def _owner(node: Mapping[str, Any]) -> str | None:
    value = node.get("owner")
    return value.strip() if isinstance(value, str) and value.strip() else None


def score_affinity(left: Mapping[str, Any], right: Mapping[str, Any]) -> dict[str, Any]:
    """Return an explainable pair score; missing evidence lowers coverage, not truth."""
    left_id = left.get("id")
    right_id = right.get("id")
    left_owner = _owner(left)
    right_owner = _owner(right)

    features = {
        "purpose": _mean([
            _jaccard(left.get("purpose"), right.get("purpose")),
            _jaccard(left.get("function_tags"), right.get("function_tags")),
        ]),
        "contract": _mean([
            _jaccard(left.get("inputs"), right.get("inputs")),
            _jaccard(left.get("outputs"), right.get("outputs")),
        ]),
        "operation": _jaccard(left.get("operation_tags"), right.get("operation_tags")),
        "dependencies": _jaccard(left.get("dependency_tags"), right.get("dependency_tags")),
        "constraints": _mean([
            _jaccard(left.get("constraint_tags"), right.get("constraint_tags")),
            _jaccard(left.get("failure_modes"), right.get("failure_modes")),
        ]),
        "evidence_and_fruit": _mean([
            _jaccard(left.get("evidence_kinds"), right.get("evidence_kinds")),
            _jaccard(left.get("fruit_signals"), right.get("fruit_signals")),
        ]),
    }

    available_weight = sum(
        FEATURE_WEIGHTS[name] for name, value in features.items() if value is not None
    )
    coverage = available_weight / TOTAL_WEIGHT if TOTAL_WEIGHT else 0.0
    score = None
    if available_weight:
        score = sum(
            FEATURE_WEIGHTS[name] * value
            for name, value in features.items()
            if value is not None
        ) / available_weight

    left_to_right = _jaccard(left.get("outputs"), right.get("inputs"))
    right_to_left = _jaccard(right.get("outputs"), left.get("inputs"))
    directional = {
        "left_to_right": left_to_right,
        "right_to_left": right_to_left,
    }

    if not left_owner or not right_owner:
        classification = "BLOCKED_UNKNOWN_OWNER"
    elif score is None or coverage < MIN_PROFILE_COVERAGE:
        classification = "UNRESOLVED_INSUFFICIENT_PROFILE"
    elif left_owner == right_owner and score >= SAME_FUNCTION_THRESHOLD and (
        features["contract"] is not None
        and features["contract"] >= SAME_FUNCTION_THRESHOLD
    ):
        classification = "SAME_FUNCTION_CANDIDATE"
    elif left_owner != right_owner and (
        features["contract"] is not None
        and features["contract"] >= SHARED_CONTRACT_THRESHOLD
    ):
        classification = "SHARED_CONTRACT_CANDIDATE"
    elif any(
        value is not None and value >= DIRECTIONAL_THRESHOLD
        for value in directional.values()
    ):
        classification = "COMPLEMENTARY_CANDIDATE"
    elif score >= OVERLAP_THRESHOLD:
        classification = "OVERLAP_CANDIDATE"
    else:
        classification = "KEEP_DISTINCT"

    return {
        "left_id": left_id,
        "right_id": right_id,
        "left_owner": left_owner,
        "right_owner": right_owner,
        "score": round(score, 6) if score is not None else None,
        "coverage": round(coverage, 6),
        "features": {
            name: round(value, 6) if value is not None else None
            for name, value in features.items()
        },
        "directional_compatibility": {
            name: round(value, 6) if value is not None else None
            for name, value in directional.items()
        },
        "classification": classification,
        "automatic_merge": False,
        "preserve_source_nodes": True,
    }


def build_affinity_graph(
    nodes: Sequence[Mapping[str, Any]],
    *,
    min_score: float = 0.25,
) -> list[dict[str, Any]]:
    """Build candidate pair relations without mutating or collapsing input nodes."""
    if not 0.0 <= min_score <= 1.0:
        raise ValueError("min_score must be between 0 and 1")

    edges: list[dict[str, Any]] = []
    for index, left in enumerate(nodes):
        for right in nodes[index + 1:]:
            result = score_affinity(left, right)
            directional = result["directional_compatibility"]
            has_direction = any(
                value is not None and value >= DIRECTIONAL_THRESHOLD
                for value in directional.values()
            )
            if result["score"] is None:
                if not has_direction:
                    continue
            elif result["score"] < min_score and not has_direction:
                continue
            edges.append({
                "id": "AFF:" + str(left.get("id")) + "::" + str(right.get("id")),
                "from": left.get("id"),
                "to": right.get("id"),
                "relation": result["classification"],
                **result,
            })
    return edges


def build_dual_triad_group(
    members: Sequence[str],
    owner_refs: Sequence[str] = (),
    proposal_id: str = "FUSION-CANDIDATE",
    relation_kind: str = "candidate_composition",
) -> dict[str, Any]:
    """Represent a fusion group as pairwise 3×1 relations plus a higher-order group relation."""
    member_ids = list(dict.fromkeys(member.strip() for member in members if isinstance(member, str) and member.strip()))
    safe_id = re.sub(r"[^A-Za-z0-9_.:-]+", "-", proposal_id).strip("-") or "FUSION-CANDIDATE"
    pairs: list[dict[str, Any]] = []
    for i in range(len(member_ids)):
        for j in range(i + 1, len(member_ids)):
            left_id, right_id = member_ids[i], member_ids[j]
            suffix = re.sub(r"[^A-Za-z0-9_.:-]+", "-", left_id + "--" + right_id)
            pair_id = "DUAL-TRIAD:" + safe_id + ":" + suffix
            pairs.append({
                "id": pair_id, "parent_cycle_ref": None, "depth": 0,
                "scale": "component_pair", "domain": "software_capability_composition",
                "simultaneous": True,
                "poles": [
                    {"id": left_id, "identity_ref": left_id, "role": "candidate_member_a"},
                    {"id": right_id, "identity_ref": right_id, "role": "candidate_member_b"},
                ],
                "relation": {
                    "id": "REL:" + pair_id, "kind": relation_kind,
                    "directions": ["A_TO_B", "B_TO_A"], "feedback_enabled": True,
                    "feedback_state": "PROPOSED_NOT_IMPLEMENTED",
                    "fruit_ref": "FRUIT:" + pair_id, "fruit_status": "NOT_OBSERVED",
                },
                "triune_modes": [
                    {"mode": mode, "simultaneous": True, "mechanism_ref": "PENDING_OWNER_REVIEW:" + mode}
                    for mode in ("CREATE", "PRESERVE", "TRANSFORM")
                ],
                "axes": {
                    "temporal": ["PAST", "PRESENT", "FUTURE"],
                    "spatial": ["HEIGHT", "LENGTH", "DEPTH"],
                    "process": ["BEGINNING", "MIDDLE", "END"],
                },
                "active_coordinates": [], "nested_cycle_refs": [],
                "epistemic_status": "PROJETADO", "status": "CANDIDATE_NOT_EXECUTED",
                "owner_refs": list(owner_refs),
            })
    return {
        "status": "PROPOSED_NOT_EXECUTED", "pair_count": len(pairs), "pairs": pairs,
        "composition_relation": {
            "id": "GROUP-REL:" + safe_id, "participant_refs": member_ids,
            "kind": relation_kind, "fruit_ref": "GROUP-FRUIT:" + safe_id,
            "fruit_status": "NOT_OBSERVED",
            "triune_modes": ["CREATE", "PRESERVE", "TRANSFORM"],
            "simultaneous": True, "status": "PROPOSED_NOT_EXECUTED",
        },
        "simultaneous_modes": True,
    }


def propose_fusion(edge: Mapping[str, Any]) -> dict[str, Any]:
    """Turn one affinity edge into a dual–triad review proposal, never an automatic merge."""
    classification = edge.get("classification", "UNRESOLVED_INSUFFICIENT_PROFILE")
    owners = sorted({owner for owner in (edge.get("left_owner"), edge.get("right_owner")) if isinstance(owner, str) and owner})
    members = [edge.get("left_id"), edge.get("right_id")]
    return {
        "id": "FUSION:" + str(edge.get("left_id")) + "::" + str(edge.get("right_id")),
        "members": members,
        "mode": FUSION_MODE_BY_CLASS.get(classification, "BLOCKED_SOURCE"),
        "status": "CANDIDATE_REQUIRES_REVIEW",
        "rationale": "Deterministic affinity classification: " + str(classification),
        "owner_refs": owners, "evidence_refs": list(edge.get("evidence_refs", [])),
        "approval_required": True, "automatic_merge": False, "preserve_source_nodes": True,
        "dual_triad": build_dual_triad_group(
            [member for member in members if isinstance(member, str)],
            owner_refs=owners,
            proposal_id="FUSION:" + str(edge.get("left_id")) + "::" + str(edge.get("right_id")),
            relation_kind="candidate_" + str(classification).lower(),
        ),
    }


def _finding(code: str, severity: str, path: str, message: str) -> dict[str, str]:
    return {"code": code, "severity": severity, "path": path, "message": message}


def _contains_cycle(edges: Sequence[Mapping[str, Any]]) -> bool:
    graph: dict[str, list[str]] = {}
    for edge in edges:
        if edge.get("relation") in {"CONTAINS", "FOUNDATION_CONTAINS"}:
            graph.setdefault(str(edge.get("from")), []).append(str(edge.get("to")))
    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(node: str) -> bool:
        if node in visiting:
            return True
        if node in visited:
            return False
        visiting.add(node)
        for child in graph.get(node, []):
            if visit(child):
                return True
        visiting.remove(node)
        visited.add(node)
        return False

    return any(visit(node) for node in graph)


def validate_registry(registry: Mapping[str, Any]) -> dict[str, Any]:
    """Validate references and non-destructive governance; incompleteness is explicit."""
    findings: list[dict[str, str]] = []
    if not isinstance(registry, Mapping):
        return {
            "valid": False,
            "findings": [_finding("REGISTRY_INVALID", "ERROR", "$", "Registry must be an object.")],
        }

    matrix_ref = registry.get("operational_matrix_ref")
    matrix_ref_present = matrix_ref is not None
    if matrix_ref_present:
        if not isinstance(matrix_ref, Mapping):
            findings.append(_finding("MATRIX_REFERENCE_INVALID", "ERROR", "operational_matrix_ref", "Operational matrix reference must be an object."))
        else:
            expected_matrix_ref = {
                "record_id": "CCRO-27-POSITION-UNIFIED-001",
                "schema_path": "schemas/ccro-27-position-matrix.v1.schema.json",
                "data_path": "data/ccro-27-position-matrix.v1.json",
            }
            for key, expected in expected_matrix_ref.items():
                if matrix_ref.get(key) != expected:
                    findings.append(_finding("MATRIX_REFERENCE_UNRESOLVED", "ERROR", "operational_matrix_ref." + key, "Operational matrix reference must resolve to the canonical candidate artifact."))
            if matrix_ref.get("status") not in {"CANDIDATE_NOT_CANONIZED", "STRUCTURALLY_VALIDATED", "PARTIALLY_VALIDATED", "VALIDATED"}:
                findings.append(_finding("MATRIX_REFERENCE_STATUS_INVALID", "ERROR", "operational_matrix_ref.status", "Matrix promotion state must use a recognized evidence-bounded status."))

    nodes = registry.get("nodes", [])
    if not isinstance(nodes, list):
        nodes = []
        findings.append(_finding("NODES_INVALID", "ERROR", "nodes", "nodes must be a list."))

    node_ids: set[str] = set()
    for index, node in enumerate(nodes):
        if not isinstance(node, Mapping):
            findings.append(_finding("NODE_INVALID", "ERROR", "nodes[" + str(index) + "]", "Node must be an object."))
            continue
        node_id = node.get("id")
        if not isinstance(node_id, str) or not node_id.strip():
            findings.append(_finding("NODE_ID_REQUIRED", "ERROR", "nodes[" + str(index) + "]", "Node id is required."))
        elif node_id in node_ids:
            findings.append(_finding("NODE_ID_DUPLICATE", "ERROR", "nodes[" + str(index) + "].id", "Node identity must be unique."))
        else:
            node_ids.add(node_id)
        if not _owner(node):
            findings.append(_finding("NODE_OWNER_REQUIRED", "ERROR", "nodes[" + str(index) + "].owner", "Every executable component needs one accountable owner."))

    edges = registry.get("edges", [])
    if not isinstance(edges, list):
        edges = []
        findings.append(_finding("EDGES_INVALID", "ERROR", "edges", "edges must be a list."))
    for index, edge in enumerate(edges):
        if not isinstance(edge, Mapping):
            findings.append(_finding("EDGE_INVALID", "ERROR", "edges[" + str(index) + "]", "Edge must be an object."))
            continue
        for field in ("from", "to"):
            if edge.get(field) not in node_ids:
                findings.append(_finding("EDGE_ENDPOINT_UNRESOLVED", "ERROR", "edges[" + str(index) + "]." + field, "Edge endpoint must resolve to a preserved node."))
    if _contains_cycle(edges):
        findings.append(_finding("CONTAINMENT_CYCLE", "ERROR", "edges", "Containment must be acyclic; relational edges may be recursive."))

    proposals = registry.get("proposals", [])
    if not isinstance(proposals, list):
        proposals = []
        findings.append(_finding("PROPOSALS_INVALID", "ERROR", "proposals", "proposals must be a list."))
    for index, proposal in enumerate(proposals):
        path = "proposals[" + str(index) + "]"
        if not isinstance(proposal, Mapping):
            findings.append(_finding("PROPOSAL_INVALID", "ERROR", path, "Proposal must be an object."))
            continue
        members = proposal.get("members", [])
        if not isinstance(members, list) or not members or any(not isinstance(member, str) or member not in node_ids for member in members):
            findings.append(_finding("PROPOSAL_MEMBER_UNRESOLVED", "ERROR", path + ".members", "Every proposal member must be a string identity resolving to a preserved node."))
        if proposal.get("approval_required") is not True:
            findings.append(_finding("APPROVAL_GATE_REQUIRED", "ERROR", path + ".approval_required", "Fusion requires explicit review/approval."))
        if proposal.get("automatic_merge") is not False:
            findings.append(_finding("AUTOMATIC_MERGE_FORBIDDEN", "ERROR", path + ".automatic_merge", "Similarity never authorizes automatic merging."))
        if proposal.get("preserve_source_nodes") is not True:
            findings.append(_finding("SOURCE_PRESERVATION_REQUIRED", "ERROR", path + ".preserve_source_nodes", "Original identities and owners must be preserved."))
        if not proposal.get("rationale"):
            findings.append(_finding("PROPOSAL_RATIONALE_REQUIRED", "ERROR", path + ".rationale", "A proposal needs an explainable rationale."))
        if not proposal.get("evidence_refs"):
            findings.append(_finding("PROPOSAL_EVIDENCE_PENDING", "WARNING", path + ".evidence_refs", "No evidence refs: proposal remains unverified."))
        dual = proposal.get("dual_triad")
        if not isinstance(dual, Mapping):
            findings.append(_finding("PROPOSAL_DUAL_TRIAD_REQUIRED", "ERROR", path + ".dual_triad", "Every fusion proposal must preserve pairwise duality, relation and simultaneous triune modes."))
        else:
            pairs = dual.get("pairs")
            if not isinstance(pairs, list):
                findings.append(_finding("PROPOSAL_DUAL_TRIAD_PAIRS_INVALID", "ERROR", path + ".dual_triad.pairs", "Pairwise 3×1 cycles must be an array."))
                pairs = []
            valid_members = [x for x in members if isinstance(x, str)]
            expected_pairs = {tuple(sorted((valid_members[i], valid_members[j]))) for i in range(len(valid_members)) for j in range(i + 1, len(valid_members))}
            seen_pairs: set[tuple[str, str]] = set()
            for pair_index, pair in enumerate(pairs):
                pair_path = path + ".dual_triad.pairs[" + str(pair_index) + "]"
                pair_result = validate_dual_triad_cycle(pair)
                for item in pair_result["findings"]:
                    findings.append(_finding(item["code"], item["severity"], pair_path + "." + item["path"], item["detail"]))
                poles = pair.get("poles", []) if isinstance(pair, Mapping) else []
                if isinstance(poles, list) and len(poles) == 2 and all(isinstance(x, Mapping) and isinstance(x.get("id"), str) for x in poles):
                    pair_key = tuple(sorted((poles[0]["id"], poles[1]["id"])))
                    if pair_key not in expected_pairs:
                        findings.append(_finding("PROPOSAL_DUAL_TRIAD_MEMBER_MISMATCH", "ERROR", pair_path + ".poles", "Pair poles must be preserved proposal members."))
                    if pair_key in seen_pairs:
                        findings.append(_finding("PROPOSAL_DUAL_TRIAD_PAIR_DUPLICATE", "ERROR", pair_path, "Each unordered member pair must appear once."))
                    seen_pairs.add(pair_key)
            if seen_pairs != expected_pairs:
                findings.append(_finding("PROPOSAL_DUAL_TRIAD_COVERAGE_INCOMPLETE", "ERROR", path + ".dual_triad.pairs", "Every unordered member pair needs one dual–triad relation."))
            if dual.get("pair_count") != len(pairs):
                findings.append(_finding("PROPOSAL_DUAL_TRIAD_COUNT_MISMATCH", "ERROR", path + ".dual_triad.pair_count", "Declared pair count must match the pair list."))
            if dual.get("simultaneous_modes") is not True:
                findings.append(_finding("PROPOSAL_TRIUNE_SIMULTANEITY_REQUIRED", "ERROR", path + ".dual_triad.simultaneous_modes", "Create, preserve and transform must be co-present."))
            composition = dual.get("composition_relation")
            if not isinstance(composition, Mapping):
                findings.append(_finding("PROPOSAL_COMPOSITION_RELATION_REQUIRED", "ERROR", path + ".dual_triad.composition_relation", "The group relation needs its own identity."))
            else:
                if composition.get("participant_refs") != members:
                    findings.append(_finding("PROPOSAL_COMPOSITION_PARTICIPANTS_MISMATCH", "ERROR", path + ".dual_triad.composition_relation.participant_refs", "Group relation must retain all proposal members."))
                composition_modes = composition.get("triune_modes", [])
                if composition.get("simultaneous") is not True or not isinstance(composition_modes, list) or any(not isinstance(x, str) for x in composition_modes) or set(composition_modes) != {"CREATE", "PRESERVE", "TRANSFORM"}:
                    findings.append(_finding("PROPOSAL_COMPOSITION_TRIUNE_INVALID", "ERROR", path + ".dual_triad.composition_relation", "Group relation requires all three simultaneous modes."))

    nuclei = registry.get("nuclei", [])
    if not isinstance(nuclei, list):
        nuclei = []
        findings.append(_finding("NUCLEI_INVALID", "ERROR", "nuclei", "nuclei must be a list."))
    for index, nucleus in enumerate(nuclei):
        path = "nuclei[" + str(index) + "]"
        if not isinstance(nucleus, Mapping):
            findings.append(_finding("NUCLEUS_INVALID", "ERROR", path, "Nucleus must be an object."))
            continue
        for aspect in ("structure", "function", "relation"):
            value = nucleus.get(aspect)
            if not value:
                findings.append(_finding("NUCLEUS_TRIAD_INCOMPLETE", "WARNING", path + "." + aspect, "Structure, function and relation must all be described."))
        governance = nucleus.get("governance_refs", {})
        genealogy_for_nucleus = registry.get("genealogy", {})
        governance_layers = {
            "foundation": "foundations",
            "principle": "principles",
            "law": "laws",
            "rule": "rules",
        }
        if not isinstance(governance, Mapping):
            findings.append(_finding("NUCLEUS_GOVERNANCE_INVALID", "ERROR", path + ".governance_refs", "Governance references must be an object."))
        else:
            for key, layer in governance_layers.items():
                ref = governance.get(key)
                records = genealogy_for_nucleus.get(layer, []) if isinstance(genealogy_for_nucleus, Mapping) else []
                allowed = {
                    record.get("id") for record in records
                    if isinstance(record, Mapping) and isinstance(record.get("id"), str)
                } if isinstance(records, list) else set()
                if not ref:
                    findings.append(_finding("NUCLEUS_GOVERNANCE_INCOMPLETE", "WARNING", path + ".governance_refs." + key, "Nucleus governance chain reference is not supplied."))
                elif ref not in allowed:
                    findings.append(_finding("NUCLEUS_GOVERNANCE_REFERENCE_UNRESOLVED", "ERROR", path + ".governance_refs." + key, "Nucleus governance reference does not resolve to its canonical layer."))
        if matrix_ref_present:
            binding = nucleus.get("matrix_governance")
            binding_path = path + ".matrix_governance"
            if not isinstance(binding, Mapping):
                findings.append(_finding("NUCLEUS_MATRIX_INHERITANCE_MISSING", "ERROR", binding_path, "Every federated nucleus must inherit the central 27-position matrix by reference."))
            else:
                expected_binding = {
                    "matrix_id": "CCRO-27-POSITION-UNIFIED-001",
                    "inheritance_mode": "REFERENCE_INHERITANCE",
                    "dual_nucleus_refs": ["BRAHMA_SARASWATI", "VISHNU_LAKSHMI", "SHIVA_SHAKTI"],
                    "inherited_layers": ["FOUNDATIONS", "PRINCIPLES", "LAWS", "SITUATED_RULES", "CROSS_FRUITS", "POSITIONS", "AUDIT_LAWS"],
                    "local_translation_required": True,
                    "feedback_route": "RETURN_TO_CCRO_WITH_PROVENANCE_AND_EVIDENCE",
                    "conflict_policy": "PAUSE_AFFECTED_OPERATION_AND_ESCALATE_TO_CCRO",
                }
                for key, expected in expected_binding.items():
                    if binding.get(key) != expected:
                        findings.append(_finding("NUCLEUS_MATRIX_INHERITANCE_INVALID", "ERROR", binding_path + "." + key, "Nucleus inheritance must preserve the complete central matrix contract."))
                if binding.get("runtime_binding_state") not in {"PENDING_OWNER_ADAPTER", "CONTRACT_BOUND", "RUNTIME_OBSERVED"}:
                    findings.append(_finding("NUCLEUS_MATRIX_RUNTIME_STATE_INVALID", "ERROR", binding_path + ".runtime_binding_state", "Runtime binding state must remain explicit and evidence-bounded."))
        if not nucleus.get("fruit_refs"):
            findings.append(_finding("NUCLEUS_FRUIT_NOT_PROVEN", "WARNING", path + ".fruit_refs", "A declared function is not a verified fruit."))

    if matrix_ref_present:
        expected_federated_owners = {*(f"N0{i}" for i in range(1, 8)), "SARA"}
        actual_federated_owners = {
            nucleus.get("id") for nucleus in nuclei
            if isinstance(nucleus, Mapping) and isinstance(nucleus.get("id"), str)
        }
        missing_owners = sorted(expected_federated_owners - actual_federated_owners)
        if missing_owners:
            findings.append(_finding("MATRIX_FEDERATION_OWNER_COVERAGE_INCOMPLETE", "ERROR", "nuclei", "Matrix inheritance is missing for federated owners: " + ", ".join(missing_owners)))

    fruits = registry.get("fruits", [])
    if not isinstance(fruits, list):
        fruits = []
        findings.append(_finding("FRUITS_INVALID", "ERROR", "fruits", "fruits must be a list."))
    for index, fruit in enumerate(fruits):
        if not isinstance(fruit, Mapping):
            findings.append(_finding("FRUIT_INVALID", "ERROR", "fruits[" + str(index) + "]", "Fruit must be an object."))
            continue
        if fruit.get("status") == "VERIFIED":
            if not fruit.get("observed_behavior") or not fruit.get("evidence_refs"):
                findings.append(_finding("FRUIT_EVIDENCE_REQUIRED", "ERROR", "fruits[" + str(index) + "]", "Verified fruit requires observed behavior and evidence refs."))

    genealogy = registry.get("genealogy", {})
    if not isinstance(genealogy, Mapping):
        findings.append(_finding("GENEALOGY_INVALID", "ERROR", "genealogy", "Genealogy must be an object."))
    else:
        links = genealogy.get("links", [])
        if not isinstance(links, list):
            findings.append(_finding("GENEALOGY_LINKS_INVALID", "ERROR", "genealogy.links", "Genealogy links must be a list."))
        else:
            layer_ids: set[str] = set()
            for layer in ("foundations", "principles", "laws", "rules", "mechanisms"):
                records = genealogy.get(layer, [])
                if not isinstance(records, list):
                    findings.append(_finding("GENEALOGY_LAYER_INVALID", "ERROR", "genealogy." + layer, "Genealogy layer must be a list."))
                    continue
                for record in records:
                    if isinstance(record, Mapping) and isinstance(record.get("id"), str):
                        layer_ids.add(record["id"])
            for index, link in enumerate(links):
                if not isinstance(link, Mapping) or link.get("from") not in layer_ids or link.get("to") not in layer_ids:
                    findings.append(_finding("GENEALOGY_LINK_UNRESOLVED", "ERROR", "genealogy.links[" + str(index) + "]", "Genealogy link endpoints must resolve."))

            layer_records = {
                layer: genealogy.get(layer, [])
                for layer in ("foundations", "principles", "laws", "rules", "mechanisms")
            }
            layer_id_sets = {
                layer: {
                    record.get("id") for record in records
                    if isinstance(record, Mapping) and isinstance(record.get("id"), str)
                }
                for layer, records in layer_records.items()
            }
            required_edges = (
                ("principles", "FOUNDATION_TO_PRINCIPLE"),
                ("laws", "PRINCIPLE_TO_LAW"),
                ("rules", "LAW_TO_RULE"),
                ("mechanisms", "RULE_TO_MECHANISM"),
            )
            for layer, relation in required_edges:
                connected = {
                    link.get("to") for link in links
                    if isinstance(link, Mapping) and link.get("relation") == relation
                }
                for record in layer_records[layer]:
                    if not isinstance(record, Mapping) or not isinstance(record.get("id"), str):
                        continue
                    if record["id"] not in connected:
                        severity = "ERROR" if record.get("status") in {"CANONICAL", "ACTIVE", "VERIFIED"} else "WARNING"
                        findings.append(_finding("GENEALOGY_CHAIN_INCOMPLETE", severity, "genealogy." + layer + "." + record["id"], "The required upstream genealogy relation is not recorded."))

            for index, rule in enumerate(layer_records["rules"]):
                if not isinstance(rule, Mapping):
                    continue
                required_refs = {
                    "foundation_ref": layer_id_sets["foundations"],
                    "principle_ref": layer_id_sets["principles"],
                }
                missing = [key for key in ("foundation_ref", "principle_ref", "law_refs", "mechanism_refs") if not rule.get(key)]
                if missing:
                    findings.append(_finding("RULE_GENEALOGY_INCOMPLETE", "WARNING", "genealogy.rules[" + str(index) + "]", "Missing genealogy references: " + ", ".join(missing)))
                for key, allowed in required_refs.items():
                    value = rule.get(key)
                    if value and value not in allowed:
                        findings.append(_finding("RULE_GENEALOGY_REFERENCE_UNRESOLVED", "ERROR", "genealogy.rules[" + str(index) + "]." + key, "Rule reference does not resolve to its canonical layer."))
                for key, allowed in (("law_refs", layer_id_sets["laws"]), ("mechanism_refs", layer_id_sets["mechanisms"])):
                    values = rule.get(key, [])
                    if isinstance(values, list) and any(value not in allowed for value in values):
                        findings.append(_finding("RULE_GENEALOGY_REFERENCE_UNRESOLVED", "ERROR", "genealogy.rules[" + str(index) + "]." + key, "Rule reference does not resolve to its canonical layer."))

    source_refs = registry.get("source_refs", [])
    if not isinstance(source_refs, list):
        findings.append(_finding("SOURCE_REFS_INVALID", "ERROR", "source_refs", "source_refs must be a list."))
    else:
        for index, source in enumerate(source_refs):
            path = "source_refs[" + str(index) + "]"
            if not isinstance(source, Mapping):
                findings.append(_finding("SOURCE_REF_INVALID", "ERROR", path, "Source reference must be an object."))
                continue
            if not isinstance(source.get("repository"), str) or not source.get("repository").strip():
                findings.append(_finding("SOURCE_REPOSITORY_REQUIRED", "ERROR", path + ".repository", "Repository is required."))
            if not isinstance(source.get("path"), str) or not source.get("path").strip():
                findings.append(_finding("SOURCE_PATH_REQUIRED", "ERROR", path + ".path", "Source path is required."))
            if not isinstance(source.get("commit_sha"), str) or not re.fullmatch(r"[a-f0-9]{40}", source.get("commit_sha", "")):
                findings.append(_finding("SOURCE_COMMIT_INVALID", "ERROR", path + ".commit_sha", "Source commit must be a full 40-character SHA."))
            blob_sha = source.get("blob_sha")
            if blob_sha is not None and (
                not isinstance(blob_sha, str) or not re.fullmatch(r"[a-f0-9]{40}", blob_sha)
            ):
                findings.append(_finding("SOURCE_BLOB_SHA_INVALID", "ERROR", path + ".blob_sha", "Blob SHA must be a full 40-character SHA."))
            elif not blob_sha:
                findings.append(_finding("SOURCE_BLOB_SHA_PENDING", "WARNING", path + ".blob_sha", "Blob hash is not yet pinned."))

    errors = [item for item in findings if item["severity"] == "ERROR"]
    return {
        "valid": not errors,
        "error_count": len(errors),
        "warning_count": len(findings) - len(errors),
        "findings": findings,
        "node_count": len(node_ids),
        "edge_count": len(edges),
        "proposal_count": len(proposals),
        "nucleus_count": len(nuclei),
    }
