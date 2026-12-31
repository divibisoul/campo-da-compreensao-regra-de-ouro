"""Read-only SOUL index and reverse lookup over validated CC–RO sources."""
import argparse
import json
import re
from collections import defaultdict
from pathlib import Path

from .capability_genealogy import load_capability_genealogy, validate_capability_genealogy
from .matrix_causal_review import describe_matrix_causal_review
from .matrix_cycles import _digest, load_cycle_foundations, validate_cycle_foundations
from .sandhi_relations import _records
from .matrix_fusion import load_matrix_fusion, validate_matrix_fusion

LAYERS = ("foundations", "principles", "laws", "rules")
FORWARD = ("ORIENTS", "SUPPORTS", "OPERATIONALIZES", "PROPOSED_FRUIT")


def _routes(edges, records):
    """Walk typed edges only. Feedback belongs to a later reading."""
    outgoing = defaultdict(list)
    for edge in edges:
        outgoing[edge["from"], edge["relation"]].append(edge["to"])
    paths = [[key] for key, row in records.items() if row["level"] == "F"]
    for relation in FORWARD:
        paths = [path + [target] for path in paths
                 for target in outgoing[path[-1], relation]]
    result = []
    for path in paths:
        fruit = path[-1]
        targets = outgoing[fruit, "FRUIT_TO_FOUNDATION_CANDIDATE"]
        if len(set(path)) != 5 or len(set(targets)) != 2:
            raise ValueError("SOUL_INCOMPLETE_PATH")
        result.append({"chain": path, "next_candidates": targets,
                       "state": "PROJETADO", "generation_verified": False})
    return result


def _versions(refs, observed):
    if not isinstance(observed, dict) or observed.keys() - refs.keys():
        raise ValueError("SOUL_UNKNOWN_REFERENCE")
    for sha in observed.values():
        if not isinstance(sha, str) or not re.fullmatch("[0-9a-f]{40}", sha):
            raise ValueError("SOUL_INVALID_HEAD")
    return {key: {**ref, "observed": observed.get(key),
                  "comparison": ("UNOBSERVED" if key not in observed else
                                 "MATCH" if observed[key] == ref["head"] else "REVIEW_REQUIRED")}
            for key, ref in refs.items()}


def review_structure(observed=None, *, raw_state=None):
    """Caller observations describe versions only and never authorize inheritance."""
    cycles = load_cycle_foundations()
    fusion = load_matrix_fusion()
    catalog = load_capability_genealogy()
    for check in (validate_cycle_foundations(cycles), validate_matrix_fusion(fusion),
                  validate_capability_genealogy(catalog)):
        if not check["valid"]:
            raise ValueError("SOUL_SOURCE_INVALID", check["findings"])
    matrix = describe_matrix_causal_review(raw_state)
    versions = _versions(catalog["refs"], {} if observed is None else observed)
    records, fruits, stages = {}, {}, []
    for cycle in cycles["cycles"]:
        levels = {}
        for level, field in zip("FPLR", LAYERS):
            levels[level] = [row["id"] for row in cycle[field]]
            for row in cycle[field]:
                records[row["id"]] = {**row, "level": level, "cycle": cycle["cycle"]}
        for fruit in cycle["fruits"]:
            # A cycle context is not a fruit's individual constitution.
            fruits[fruit["id"]] = {**fruit, "cycle": cycle["cycle"],
                                   "context_fplr": levels, "individual_fplr": None,
                                   "individual_state": "INDETERMINADO"}
        stages.append({k: cycle[k] for k in ("cycle", "phase", "owner", "positions", "central_fruit")})
    for edge in cycles["relations"]:
        if edge["relation"] == "PROPOSED_FRUIT":
            fruits[edge["to"]].setdefault("contributors", []).append(edge["from"])
    for fruit in fruits.values():
        if set(fruit["contributors"]) != set(fruit["context_fplr"][fruit["level"]]):
            raise ValueError("SOUL_FRUIT_SOURCE_MISMATCH")
    local = {}
    if raw_state is not None:
        receipts, _, facts, _ = _records(raw_state)
        for key, receipt in receipts.items():
            if not set(receipt["fplr_refs"]) <= records.keys():
                raise ValueError("SOUL_UNKNOWN_FPLR")
            local[key] = {"receipt": receipt, "hash_factual_imutavel": facts[key]["sha256"],
                          "individual_fplr": None, "generation_verified": False,
                          "context_fplr": {level: [ref for ref in receipt["fplr_refs"]
                                                   if records[ref]["level"] == level]
                                           for level in "FPLR"}}
    repositories = defaultdict(list)
    capabilities = {}
    for row in catalog["capabilities"]:
        ref = versions[row["ref"]]
        repositories[ref["repo"]].append(row["id"])
        capabilities[row["id"]] = {**row, "comparison": ref["comparison"],
                                   "transfer_verified": False}
    body = {
        "schema": "ccro.soul.structure@1.0.0", "matrix": matrix, "local_records": local,
        "stages": stages, "records": records, "fruits": fruits,
        "cells": fusion["structural_cells"], "positions": fusion["operational_positions"],
        "cross_fruits": fusion["cross_fruits"], "relations": cycles["relations"],
        "routes": _routes(cycles["relations"], records), "return_edge": cycles["return_edge"],
        "versions": versions, "repositories": dict(repositories), "capabilities": capabilities,
        "source_digests": [_digest(v) for v in (cycles, fusion, catalog)],
        "runtime_verified": False, "canonical_promotion": False,
    }
    return {**body, "review_sha256": _digest(body)}


def follow_cycles(report, start, steps=3):
    """Expand one candidate route at a time. Re-entry uses a new reading index."""
    _check_digest(report)
    if type(steps) is not int or not 1 <= steps <= 27:
        raise ValueError("SOUL_FINITE_SCOPE")
    if start not in report["records"] or report["records"][start]["level"] != "F":
        raise ValueError("SOUL_FOUNDATION_REQUIRED")
    frontier = [start]
    readings = []
    for index in range(steps):
        paths = [p for p in report["routes"] if p["chain"][0] in frontier]
        if not paths or {p["chain"][0] for p in paths} != set(frontier):
            raise ValueError("SOUL_DISCONNECTED_CYCLE")
        targets = sorted({key for path in paths for key in path["next_candidates"]})
        readings.append({"reading": index + 1, "inputs": frontier, "paths": paths,
                         "next_candidates": targets, "state": "PROJETADO"})
        frontier = targets
    return readings


def _check_digest(report):
    if report["review_sha256"] != _digest({k: v for k, v in report.items() if k != "review_sha256"}):
        raise ValueError("SOUL_REPORT_CHANGED")


def trace(report, identity):
    """Find incoming and outgoing dependencies without inferring parentage."""
    _check_digest(report)
    if identity in report["local_records"]:
        local = report["local_records"][identity]
        return {"local": local, "sources": [report["records"][key]
                                            for key in local["receipt"]["fplr_refs"]]}
    if identity in report["capabilities"]:
        item = report["capabilities"][identity]
        return {"capability": item, "version": report["versions"][item["ref"]]}
    item = report["fruits"].get(identity) or report["records"].get(identity)
    if not item:
        raise ValueError("SOUL_UNKNOWN_IDENTITY")
    return {"identity": item,
            "incoming": [e for e in report["relations"] if e["to"] == identity],
            "outgoing": [e for e in report["relations"] if e["from"] == identity],
            "routes": [p for p in report["routes"] if identity in p["chain"]]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--heads", type=Path)
    parser.add_argument("--state", type=Path, help="Existing local raw state JSON")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--trace")
    mode.add_argument("--follow")
    mode.add_argument("--foundational-order", action="store_true")
    mode.add_argument("--mission-audit", action="store_true")
    args = parser.parse_args()
    heads = json.loads(args.heads.read_text(encoding="utf8")) if args.heads else None
    state = json.loads(args.state.read_text(encoding="utf8")) if args.state else None
    if args.mission_audit:
        from .soul_mission_audit import load_unified_mission,validate_mission_registry
        registry=load_unified_mission()
        print(json.dumps({"registry":registry,"verification":validate_mission_registry(registry)},
                         ensure_ascii=False,indent=2))
        raise SystemExit(0)
    if args.foundational_order:
        from .soul_foundational_order import describe_foundational_order
        print(json.dumps(describe_foundational_order(), ensure_ascii=False, indent=2))
        raise SystemExit(0)
    review = review_structure(heads, raw_state=state)
    if args.trace:
        review = trace(review, args.trace)
    elif args.follow:
        review = follow_cycles(review, args.follow)
    print(json.dumps(review, ensure_ascii=False, indent=2))
