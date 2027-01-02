"""Point-in-time mission accounting, distinct from historical abandonment or runtime proof."""
from importlib.resources import files
from collections import Counter
from .matrix_cycles import _digest,load_cycle_foundations
from .soul_mission_audit import (load_unified_mission,validate_mission_registry,
                                 review_cumulative_revision,_require)
from .genealogy_graph import load_genealogy_graph
from .sandhi_network import load_constitution
from .matrix_fusion import load_matrix_fusion
import json

RESOURCE="ccro-mission-accounting.v1.json"
SCHEMA="ccro.soul.mission-accounting@1.0.0"
KINDS=("FOUNDATION","PRINCIPLE","LAW","RULE")
GROUPS=("foundations","principles","laws","rules")


def _resource(name):
    return json.loads(files("ccro_cycle.data").joinpath(name).read_text(encoding="utf-8"))


def load_accounting():
    return _resource(RESOURCE)


def count_identifiable_fplr_records():
    """Count IDs in the five stated sources, not semantically distinct laws or effects."""
    graph=load_genealogy_graph()
    matrix=load_cycle_foundations()
    net=load_constitution()
    mirror=load_matrix_fusion()
    capabilities=_resource("ccro-capability-genealogy.v1.json")["capabilities"]
    seen=set()
    counts={}
    for i,(kind,group) in enumerate(zip(KINDS,GROUPS)):
        sources={
            "genealogy_graph":[r["id"] for r in graph["nodes"] if r["kind"]==kind],
            "matrix_cycles":[r["id"] for cycle in matrix["cycles"] for r in cycle[group]],
            "sandhi_network":[r["id"] for r in net[group]],
            "capability_genealogy":[r["fplr"]["FPLR"[i]]["id"] for r in capabilities],
            "mirror_laws":[r["id"] for r in mirror["audit_laws"]] if kind=="LAW" else []}
        ids=[item for rows in sources.values() for item in rows]
        _require(len(ids)==len(set(ids)) and not seen.intersection(ids),"ACCOUNTING_ID_COLLISION_REVIEW")
        seen.update(ids)
        counts[kind]={"count":len(ids),"by_source":{name:len(rows) for name,rows in sources.items()}}
    return {"counts":counts,"total_identifiers":len(seen),"semantic_equivalence_verified":False,
            "runtime_effect_verified":False,"canonical_promotion":False}


def review_accounting(candidate):
    """Verify the existing source order and count actual open criteria, without closing any."""
    base=load_unified_mission()
    pinned=load_accounting()
    _require(type(candidate) is dict and set(candidate)==set(pinned) and candidate["schema"]==SCHEMA,
             "ACCOUNTING_SHAPE")
    _require(candidate["scope"]==pinned["scope"] and candidate["report_commit"]==pinned["report_commit"]
             and candidate["base_registry_sha256"]==validate_mission_registry(base)["registry_sha256"]
             and candidate["historical_abandonment_count"] is None and candidate["canonical_promotion"] is False,
             "ACCOUNTING_EPISTEMIC_SCOPE")
    rows=candidate["open_checks_by_source"]
    _require(type(rows) is list and len(rows)==50,"ACCOUNTING_SOURCE_COUNT")
    for i,(row,original) in enumerate(zip(rows,base["entries"]),1):
        _require(type(row) is dict and set(row)=={"number","message_id","open_checks"}
            and type(row["number"]) is int and row["number"]==i and row["message_id"]==original["message_id"],
            "ACCOUNTING_SOURCE_BINDING")
        pending=row["open_checks"]
        _require(type(pending) is list and len(pending)<=32 and all(type(t) is str and 0<len(t.strip())<=512 for t in pending),
            "ACCOUNTING_CRITERIA_SHAPE")
        _require(row==pinned["open_checks_by_source"][i-1],"ACCOUNTING_OPEN_CRITERIA_CHANGED_NEED_EVIDENCE_REVISION")
    _require(candidate["append_entries"]==pinned["append_entries"],"ACCOUNTING_APPEND_SOURCE_CHANGED")
    revision=review_cumulative_revision(base["entries"]+candidate["append_entries"])
    physical=validate_mission_registry(base)
    fplr=count_identifiable_fplr_records()
    summary={"schema":SCHEMA,"original_sources":50,"appended_directives":revision["append_count"],
             "text_messages":sum(r["kind"]=="USER_DIRECTIVE" for r in base["entries"]),"image_messages":sum(r["kind"]=="EVIDENCE_IMAGE" for r in base["entries"]),
             "open_criteria_occurrences":sum(len(r["open_checks"]) for r in rows),
             "sources_with_open_criteria":sum(bool(r["open_checks"]) for r in rows),
             "open_by_source":[len(r["open_checks"]) for r in rows],
             "reciprocal_pairs":len(physical["relations"])//2,"reciprocal_directions":len(physical["relations"]),
             "chronological_successors":sum(e["kind"]=="CHRONOLOGICAL_SUCCESSOR" for e in physical["chronology"]),
             "historical_abandonment_count":None,"non_additive":True,
             "fplr":fplr,"original_prefix_preserved":revision["original_prefix_preserved"],
             "source_edition_sha256":_digest(candidate),"revision_sha256":revision["entry_sequence_sha256"],
             "runtime_verified":False,"canonical_promotion":False}
    return summary
