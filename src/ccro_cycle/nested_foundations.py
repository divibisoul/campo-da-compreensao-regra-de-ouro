"""Bounded reusable CCRO triune scale template.

Explicit caller-owned structural view; not deployed nuclei, physical endpoints,
a second ledger or an infinite executor. Containment is acyclic; feedback may cycle.
"""
from __future__ import annotations
from collections import deque
from copy import deepcopy
from hashlib import sha256
from importlib.resources import files
import json
from pathlib import Path
import re
from typing import Any

from .matrix_cycles import load_cycle_foundations, validate_cycle_foundations, snapshot_digest
from .matrix_fusion import load_matrix_fusion
from .relational_core import validate_dual_triad_cycle
from .genealogy_graph import load_genealogy_graph

RESOURCE = "ccro-nested-template.v1.json"
TEMPLATE_ID = "CCRO-TRIUNE-FOUNDATION-NESTING-20261230-1433"
TEMPLATE_DIGEST = "015d9cf04a49c8e2a8dfe61096b0e8c8e0387e86a2dc21a9f936694cbf2a397e"
SOURCE = "Sentinel_7387a615a4788191901d43099940b6fa"
SOURCE_PATH = "records/sources/USER-MATRIX-NESTED-FOUNDATIONS-20261230.md"
SOURCE_DIGEST = "35b8884aa2975706cc7255b61a62477f315a3bded19e828fb7367da661b33a09"
PREDECESSOR_COMMIT = "544a6c17214418a6ccd0c87e3116b83736abc0df"
REVIEW_RULE_ID = "CCRO-NESTED-FOUNDATION-REVIEW-20261230"
ABS_MAX_DEPTH, ABS_MAX_INSTANCES, ABS_MAX_VISITS, ABS_MAX_EDGES = 8, 64, 384, 4096
_ID = re.compile(r"^[A-Za-z0-9_.-]{1,64}$")


def _digest(value: Any) -> str:
    return sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                             separators=(",", ":"), allow_nan=False).encode()).hexdigest()


def _id(value: Any) -> bool:
    return isinstance(value, str) and _ID.fullmatch(value) is not None


def _int(value: Any, minimum: int, maximum: int) -> bool:
    return type(value) is int and minimum <= value <= maximum


def load_nested_template() -> dict[str, Any]:
    return json.loads(files("ccro_cycle.data").joinpath(RESOURCE).read_text(encoding="utf-8"))


def validate_nested_template(template: Any) -> dict[str, Any]:
    """Validate pinned source, predecessors and typed candidate foundation refs."""
    issues = []
    def require(condition, code):
        if not condition: issues.append({"code": code, "path": "nested_foundations"})
    if not isinstance(template, dict):
        return {"valid": False, "findings": [{"code": "NESTED_TEMPLATE_OBJECT_REQUIRED"}],
                "infinite_execution": False}
    require(template.get("template_id") == TEMPLATE_ID and template.get("state") == "PROJETADO"
            and template.get("matrix_id") == "CCRO-27-POSITION-UNIFIED-001"
            and template.get("infinite_execution") is False, "NESTED_TEMPLATE_IDENTITY")
    try: require(_digest(template) == TEMPLATE_DIGEST, "NESTED_TEMPLATE_DIGEST")
    except (ValueError, TypeError, RecursionError): require(False, "NESTED_TEMPLATE_DIGEST")
    source = template.get("source")
    require(isinstance(source, dict) and source.get("message_id") == SOURCE
            and source.get("path") == SOURCE_PATH and source.get("sha256") == SOURCE_DIGEST,
            "NESTED_SOURCE_REFERENCE")
    path = Path(__file__).resolve().parents[2] / SOURCE_PATH
    if path.is_file():
        require(sha256(path.read_bytes()).hexdigest() == SOURCE_DIGEST, "NESTED_SOURCE_CHANGED")
    prev = template.get("predecessor")
    require(isinstance(prev, dict) and prev.get("commit") == PREDECESSOR_COMMIT
            and prev.get("cycle_resource_sha256") == sha256(files("ccro_cycle.data").joinpath("ccro-matrix-cycles.v1.json").read_bytes()).hexdigest()
            and prev.get("fusion_resource_sha256") == sha256(files("ccro_cycle.data").joinpath("ccro-matrix-fusion.v1.json").read_bytes()).hexdigest(),
            "NESTED_PREDECESSOR_CHANGED")
    cycles = load_cycle_foundations()
    require(validate_cycle_foundations(cycles)["valid"], "NESTED_PREDECESSOR_INVALID")
    fusion = load_matrix_fusion()
    kinds = {n["id"]: n["kind"] for n in load_genealogy_graph()["nodes"]}
    pairs = template.get("pairs")
    if not isinstance(pairs, list) or len(pairs) != 3 or not all(isinstance(x, dict) for x in pairs):
        require(False, "NESTED_PAIR_COUNT"); pairs = []
    identities = []
    for pair, cyc, nuc, phase in zip(pairs, cycles["cycles"], fusion["nuclei"], ["BEGINNING", "MIDDLE", "END"]):
        expected = [x["id"] for x in cyc["foundations"]]
        canonical = [x["scientific_crosswalk"]["existing_id"] for x in cyc["foundations"]]
        require(pair.get("nucleus_ref") == nuc["id"] and pair.get("identity_refs") == nuc["members"]
                and pair.get("phase_anchor") == phase and pair.get("foundation_refs") == expected
                and pair.get("canonical_foundation_candidate_refs") == canonical
                and all(kinds.get(x) == "FOUNDATION" for x in canonical)
                and pair.get("phase_order") == ["BEGINNING", "MIDDLE", "END"]
                and pair.get("simultaneous_modes") == ["CREATE", "PRESERVE", "TRANSFORM"]
                and pair.get("cycle_matrix_ref") == cyc["matrix_id"], "NESTED_FPLR_PAIR_BINDING")
        if isinstance(pair.get("identity_refs"), list):
            identities.extend(x for x in pair["identity_refs"] if isinstance(x, str))
    require(len(identities) == len(set(identities)) == 6, "NESTED_SIX_DISTINCT_IDENTITIES")
    require(template.get("bounds") == {"max_depth": ABS_MAX_DEPTH, "max_instances": ABS_MAX_INSTANCES,
            "max_visits": ABS_MAX_VISITS, "max_edges": ABS_MAX_EDGES}, "NESTED_TEMPLATE_BOUND")
    basis=template.get("scientific_basis")
    if not isinstance(basis,list) or len(basis)!=3:require(False,"NESTED_SCIENTIFIC_CANDIDATE_REFERENCE");basis=[]
    for support in basis:
        require(isinstance(support, dict) and isinstance(support.get("source"), str)
                and kinds.get(support["source"]) == "DISCIPLINE_SOURCE"
                and isinstance(support.get("refs"), list) and all(isinstance(x, str) and x in kinds for x in support["refs"]),
                "NESTED_SCIENTIFIC_CANDIDATE_REFERENCE")
    return {"valid": not issues, "findings": issues, "identity_count": len(identities),
            "pair_count": len(pairs), "state": "PROJETADO" if not issues else "BLOQUEADO",
            "infinite_execution": False,
            "source_scope": "LOCAL_TRANSCRIPTION_HASH_VERIFIED" if path.is_file() else "PINNED_TRANSCRIPTION_REFERENCE_ONLY"}


def _template_bundle():
    t = load_nested_template()
    if not validate_nested_template(t)["valid"]: raise ValueError("Nested template failed pinned validation")
    return (t, {m: p for p in t["pairs"] for m in p["identity_refs"]},
            {(x["left"], x["right"]): x for x in load_matrix_fusion()["structural_cells"]})


def _identity(iid, identity): return f"{iid}/{identity}"
def _pair_id(iid, nucleus): return f"{iid}/PAIR/{nucleus}"
def _ordered_unique(items): return list(dict.fromkeys(items))


def _instance(d, template, members, cells, prior):
    iid, parent, host, scale, owner = (d[k] for k in ("id", "parent_id", "host_identity", "scale", "owner"))
    if not all(_id(x) for x in (iid, scale, owner)):
        raise ValueError("Explicit stable instance, scale and owner IDs required")
    if parent is None:
        if prior or host is not None: raise ValueError("Single root; no parent host for root")
        depth, parent_pair = 0, None
    else:
        if not isinstance(parent, str) or parent not in prior or not isinstance(host, str) or host not in members:
            raise ValueError("Parent and host identity must resolve in the same template")
        depth, parent_pair = prior[parent]["depth"] + 1, _pair_id(parent, members[host]["nucleus_ref"])
    identities, pairs, self_reviews = [], [], []
    for spec in template["pairs"]:
        pid = _pair_id(iid, spec["nucleus_ref"])
        pairmembers = []
        for role, name in zip(("STRUCTURING", "MANIFESTING"), spec["identity_refs"]):
            record = {"id": _identity(iid, name), "identity_ref": name, "role": role,
                      "nucleus_id": pid, "foundation_refs": spec["foundation_refs"]}
            identities.append(record)
            pairmembers.append({k: record[k] for k in ("id", "identity_ref", "role")})
            self_reviews.append({"identity_id": record["id"], "structural_cell_ref": cells[(name, name)]["id"],
                                 "foundation_refs": spec["foundation_refs"], "kind": "SELF_REVIEW_NOT_PHYSICAL_SEND"})
        pair = {"id": pid, "scale": scale, "domain": "matrix_nested_scale_review", "depth": depth,
              "simultaneous": True, "parent_cycle_ref": parent_pair, "poles": pairmembers,
              "relation": {"id": "REL:"+pid, "kind": "foundation_dual_reciprocal",
                  "directions": ["A_TO_B","B_TO_A"], "interaction_pattern": "RECIPROCAL", "feedback_enabled": True,
                  "feedback_state": "PROPOSED_NOT_IMPLEMENTED", "fruit_ref": "FRUIT:"+pid, "fruit_status": "NOT_OBSERVED"},
              "triune_modes": [{"mode": mode, "simultaneous": True, "mechanism_ref": f"PENDING_OWNER_REVIEW:{owner}:{mode}"}
                              for mode in spec["simultaneous_modes"]],
              "axes": {"temporal": ["PAST","PRESENT","FUTURE"], "spatial": ["HEIGHT","LENGTH","DEPTH"], "process": spec["phase_order"]},
              "active_coordinates": [], "nested_cycle_refs": [], "epistemic_status": "PROJETADO",
              "nucleus_ref": spec["nucleus_ref"], "phase_anchor": spec["phase_anchor"],
              "internal_phase_order": spec["phase_order"], "foundation_refs": spec["foundation_refs"],
              "owner": owner, "fruit_state": "NÃO DEMONSTRADO"}
        if not validate_dual_triad_cycle(pair, max_depth=ABS_MAX_DEPTH)["valid"]:
            raise ValueError("Existing dual-triad validation rejected scale pair")
        pairs.append(pair)
    return {**d, "depth": depth, "template_sha256": TEMPLATE_DIGEST, "identities": identities, "pairs": pairs,
            "self_reviews": self_reviews, "epistemic_state": "PROJETADO"}


def _edge(send, receive, refs, *, scope, cell, view, lineage_id):
    return {"id": f"EDGE:{send}->{receive}", "reciprocal_id": f"EDGE:{receive}->{send}", "send": send,
            "receive": receive, "foundation_refs": refs, "scope": scope, "structural_cell_ref": cell,
            "view": view, "lineage_id": lineage_id, "state": "PROJETADO", "transport_observed": False}


def _edges(instance, template, members, cells):
    iid = instance["id"]
    identities = [x["identity_ref"] for x in instance["identities"]]
    out = []
    for a in identities:
        for b in identities:
            if a == b: continue
            cell = cells.get((a, b))
            if cell is None: cell = cells[(b, a)]; view = "CROSS_INVERSE_VIEW"
            else: view = "DIRECT_STRUCTURAL_VIEW"
            refs = _ordered_unique(members[a]["foundation_refs"] + members[b]["foundation_refs"])
            out.append(_edge(_identity(iid, a), _identity(iid, b), refs, scope="INTRA_SCALE",
                             cell=cell["id"], view=view, lineage_id=None))
    return out


def _inter_edges(instance, parent, template, members):
    iid, pid, host = instance["id"], parent["id"], instance["host_identity"]
    pair = members[host]
    lineage_id = f"LINEAGE:{pid}->{iid}"
    refs = [f for x in template["pairs"] for f in x["foundation_refs"]]
    edges = []
    for member in pair["identity_refs"]:
        a, b = _identity(pid, member), _identity(iid, member)
        edges.extend([_edge(a, b, refs, scope="INTER_SCALE", cell=None, view="CONTAINS_REVIEW", lineage_id=lineage_id),
                      _edge(b, a, refs, scope="INTER_SCALE", cell=None, view="NESTED_IN_REVIEW", lineage_id=lineage_id)])
    return edges, {"id": lineage_id, "parent_id": pid, "child_id": iid, "host_identity": host,
             "host_pair_id": _pair_id(pid, pair["nucleus_ref"]), "child_pair_ids": [x["id"] for x in instance["pairs"]],
             "directions": ["CONTAINS","NESTED_IN"], "foundation_refs": refs, "state": "PROJETADO"}


def _build(descriptors, max_depth, max_instances):
    if not _int(max_depth, 0, ABS_MAX_DEPTH) or not _int(max_instances, 1, ABS_MAX_INSTANCES):
        raise ValueError("Nested scale bounds invalid")
    if not isinstance(descriptors, list) or not 0 < len(descriptors) <= max_instances:
        raise ValueError("Explicit scale inventory exceeds bound or is empty")
    template, members, cells = _template_bundle()
    prior = {}; instances, edges, lineage = [], [], []
    for d in descriptors:
        if not isinstance(d, dict) or set(d) != {"id","parent_id","host_identity","scale","owner"} or not _id(d["id"]) or d["id"] in prior:
            raise ValueError("Duplicate/invalid instance descriptor")
        instance = _instance(d, template, members, cells, prior)
        if instance["depth"] > max_depth: raise ValueError("Nested depth bound reached; future scale remains uninstantiated")
        edges.extend(_edges(instance, template, members, cells))
        if instance["parent_id"] is not None:
            extra, relation = _inter_edges(instance, prior[instance["parent_id"]], template, members)
            edges.extend(extra); lineage.append(relation)
        prior[d["id"]] = instance; instances.append(instance)
    if len(edges) > ABS_MAX_EDGES: raise ValueError("Declared graph edge budget exceeded")
    return {"matrix_id": template["matrix_id"], "template_id": TEMPLATE_ID, "template_sha256": TEMPLATE_DIGEST,
            "scope": "EXPLICIT_NESTED_LOGICAL_REVIEW_NOT_RUNTIME", "max_depth": max_depth,
            "max_instances": max_instances, "instances": instances, "edges": edges, "lineage": lineage,
            "infinite_execution": False, "semantic_execution": False}


def _descriptors(graph):
    if not isinstance(graph, dict) or not isinstance(graph.get("instances"), list) or not 0 < len(graph["instances"]) <= ABS_MAX_INSTANCES:
        raise ValueError("Nested graph object required")
    try: return [{k: node[k] for k in ("id","parent_id","host_identity","scale","owner")} for node in graph["instances"]]
    except (KeyError, TypeError) as exc: raise ValueError("Invalid instance record") from exc


def create_nested_graph(instance_id: str, scale: str, owner: str, *, max_depth: int=ABS_MAX_DEPTH, max_instances: int=ABS_MAX_INSTANCES):
    return _build([{"id": instance_id, "parent_id": None, "host_identity": None, "scale": scale, "owner": owner}], max_depth, max_instances)


def add_nested_scale(graph: Any, *, parent_id: str, host_identity: str, instance_id: str, scale: str, owner: str):
    """Append one explicit child; no automated spawning."""
    if not validate_nested_graph(graph)["valid"]: raise ValueError("Existing nested graph is invalid")
    d = {"id": instance_id, "parent_id": parent_id, "host_identity": host_identity, "scale": scale, "owner": owner}
    return _build(_descriptors(graph)+[d], graph["max_depth"], graph["max_instances"])


def validate_nested_graph(graph: Any) -> dict[str, Any]:
    """Reconstruct projection to reject identity loss, broken reciprocal edges or containment cycles."""
    try:
        expected = _build(_descriptors(graph), graph["max_depth"], graph["max_instances"])
        if graph != expected: raise ValueError("Template, identity, lineage or reciprocal edge projection mismatch")
    except (ValueError, TypeError, KeyError, RecursionError) as exc:
        return {"valid": False, "findings": [{"code":"NESTED_GRAPH_INVALID","detail":str(exc)}],
                "runtime_network_observed": False}
    count = len(graph["instances"])
    return {"valid": True, "findings": [], "instance_count": count, "identity_count": 6*count, "pair_count": 3*count,
            "directed_edge_count": len(graph["edges"]), "lineage_count": len(graph["lineage"]),
            "max_depth_observed": max(x["depth"] for x in graph["instances"]),
            "runtime_network_observed": False, "semantic_execution": False, "canonical_promotion": False}


def trace_foundation_review(graph: Any, raw_state: Any, *, foundation_ids: list[str], seed_instance_id: str,
                            max_visits: int=ABS_MAX_VISITS, max_edges: int=ABS_MAX_EDGES) -> dict[str, Any]:
    """Finite directed review traversal. Complete only when the reachable agenda is empty."""
    if not validate_nested_graph(graph)["valid"]: raise ValueError("Invalid nested graph")
    if not _int(max_visits, 1, ABS_MAX_VISITS) or not _int(max_edges, 1, ABS_MAX_EDGES):
        raise ValueError("Explicit finite traversal budgets required")
    template = load_nested_template()
    all_f = {f:c for pair in template["pairs"] for f,c in zip(pair["foundation_refs"],pair["canonical_foundation_candidate_refs"])}
    if not isinstance(foundation_ids,list) or not foundation_ids or not all(isinstance(f,str) and f in all_f for f in foundation_ids) or len(set(foundation_ids))!=len(foundation_ids):
        raise ValueError("Unique typed foundation references required")
    active = set(foundation_ids)
    instances = {n["id"]:n for n in graph["instances"]}
    if not isinstance(seed_instance_id,str) or seed_instance_id not in instances: raise ValueError("Seed instance unresolved")
    seeds = [x["id"] for x in instances[seed_instance_id]["identities"] if active.intersection(x["foundation_refs"])]
    identities = {x["id"]:node["id"] for node in graph["instances"] for x in node["identities"]}
    adjacency = {key:[] for key in identities}
    for edge in graph["edges"]: adjacency[edge["send"]].append(edge)
    agenda = deque((seed,[]) for seed in seeds); scheduled = set(seeds)
    visits, traversed, frontier = [], [], []; inspected = 0
    while agenda and len(visits) < max_visits:
        current, witness = agenda.popleft()
        visits.append({"identity_id":current,"instance_id":identities[current],"witness":witness,
                       "review_state":"PROJETADO_PENDING_OWNER_ASSESSMENT"})
        for index, edge in enumerate(adjacency[current]):
            if inspected >= max_edges:
                frontier.append({"identity_id":current,"next_edge_index":index,"witness":witness,"reason":"EDGE_BUDGET_REACHED"})
                break
            inspected += 1
            overlap = sorted(active.intersection(edge["foundation_refs"]))
            if not overlap: continue
            step = {"edge_id":edge["id"],"send":current,"receive":edge["receive"],"foundation_refs":overlap,"direction":edge["view"]}
            traversed.append(step)
            if edge["receive"] not in scheduled:
                scheduled.add(edge["receive"])
                agenda.append((edge["receive"],witness+[edge["id"]]))
        if frontier: break
    frontier.extend({"identity_id":ident,"witness":witness,"next_edge_index":0,"reason":"PENDING_VISIT"} for ident,witness in agenda)
    result = {"graph_sha256":_digest(graph),"raw_snapshot_sha256":snapshot_digest(raw_state),
            "raw_facts_sha256":_digest(raw_state["facts"]),"foundation_ids":foundation_ids,
            "canonical_seed_refs":_ordered_unique(all_f[f] for f in foundation_ids),
            "seed_instance_id":seed_instance_id,"max_visits":max_visits,"max_edges":max_edges,
            "visits":visits,"edges_inspected":inspected,"traversed_relations":traversed,
            "pending_frontier":frontier,"traversal_complete":not frontier,
            "scope":"BOUNDED_LOGICAL_FOUNDATION_REVIEW_DISCOVERY_ONLY","semantic_execution":False,"canonical_promotion":False}
    return {**result,"review_sha256":_digest(result)}


def apply_foundation_review(graph: Any, raw_state: Any, ladder: Any, plan: Any, *, cycle_id: str, reasons: Any) -> dict[str, Any]:
    """Bind a complete review to existing Jacob ladder owner; raw state stays unchanged."""
    from .rung_ladder import register_rule_definition,retroactively_apply_rule,validate_ladder
    if not isinstance(plan,dict): raise ValueError("Nested review plan required")
    try:
        expected=trace_foundation_review(graph,raw_state,foundation_ids=plan["foundation_ids"],seed_instance_id=plan["seed_instance_id"],
                     max_visits=plan["max_visits"],max_edges=plan["max_edges"])
    except KeyError as exc: raise ValueError("Incomplete review plan") from exc
    if plan != expected or not expected["traversal_complete"]: raise ValueError("Stale, altered or incomplete nested review")
    if not isinstance(ladder,dict) or validate_ladder(ladder): raise ValueError("Existing valid ladder required")
    ids=[r["rung_id"] for r in ladder["rungs"]]
    if not isinstance(reasons,dict) or set(reasons)!=set(ids) or not all(isinstance(v,str) and v.strip() and len(v)<=8192 for v in reasons.values()):
        raise ValueError("Explicit reason needed for every existing rung")
    definition={"rule_id":REVIEW_RULE_ID,"principle":"Fundamentos vinculam escalas; revisar ida e retorno sem apagar fatos",
                "foundation":"Identidades distintas, vínculo tipado e expansão finita do mesmo template",
                "purpose":"Revisar a genealogia preexistente sem inventar degraus",
                "source_ref":SOURCE,"epistemic_status":"PROJETADO","status":"ASSESSMENT_ONLY"}
    known=next((d for d in ladder["rule_definitions"] if d["rule_id"]==REVIEW_RULE_ID),None)
    if known is not None and known!=definition:raise ValueError("Rule identity conflict; preserve previous genealogy")
    base=register_rule_definition(ladder,definition) if known is None else ladder
    apps={rid:{"rule_id":REVIEW_RULE_ID,"principle":definition["principle"],"foundation":definition["foundation"],
              "purpose":definition["purpose"],"mechanism":"retroactively_apply_rule",
              "effect":reasons[rid],"source_ref":SOURCE+"#review:"+plan["review_sha256"],
              "epistemic_status":"PROJETADO","application_status":"APPLIED"} for rid in ids}
    updated=retroactively_apply_rule(base,rule_id=REVIEW_RULE_ID,cycle_id=cycle_id,applications_by_rung=apps,
                                   changed_genealogy_ids=plan["canonical_seed_refs"])
    if validate_ladder(updated):raise ValueError("Requested return violates existing ladder contract")
    return {"ladder":updated,"raw_snapshot_sha256":expected["raw_snapshot_sha256"],
            "raw_facts_sha256":expected["raw_facts_sha256"],"review_sha256":expected["review_sha256"],
            "scope":"ASSESSMENT_RECORD_ONLY_EXISTING_LADDER_OWNER","semantic_execution":False,"canonical_promotion":False}


def project_nested_cycles(graph:Any)->list[dict[str,Any]]:
    """Regenerate the existing cycle contract's parent/child references, without changing parent history."""
    if not validate_nested_graph(graph)["valid"]:raise ValueError("Invalid nested graph")
    cycles=[deepcopy(pair) for instance in graph["instances"] for pair in instance["pairs"]]
    by_id={pair["id"]:pair for pair in cycles}
    for pair in cycles:
        parent=pair["parent_cycle_ref"]
        if parent is not None:by_id[parent]["nested_cycle_refs"].append(pair["id"])
    for pair in cycles:
        if any(by_id[c]["parent_cycle_ref"]!=pair["id"] for c in pair["nested_cycle_refs"]):
            raise ValueError("Reciprocal parent/child projection conflict")
        if not validate_dual_triad_cycle(pair,max_depth=ABS_MAX_DEPTH)["valid"]:
            raise ValueError("Existing cycle validator rejected projection")
    return cycles
