"""Cumulative SOUL mission evidence index; neither authority nor runtime proof."""
from datetime import datetime
from importlib.resources import files
import json
import re

from .matrix_cycles import _digest

RESOURCE="ccro-unified-mission-audit.v1.json"
SCHEMA="ccro.soul.unified-mission-audit@1.0.0"
ID=re.compile(r"Sentinel_[a-f0-9]{32}")


def load_unified_mission():
    source=json.loads(files("ccro_cycle.data").joinpath(RESOURCE).read_text(encoding="utf-8"))
    validate_mission_registry(source)
    return source


def _require(valid,code):
    if not valid:
        raise ValueError(code)


def _validate_entries(entries):
    _require(isinstance(entries,list) and 50<=len(entries)<=384,"MISSION_SEQUENCE_BOUND")
    ids=set();prior=None;previous_time=None;links=set()
    required={"number","message_id","timestamp_utc","source_verification","kind","title",
              "requirements","related","evidence_and_gap","predecessor","scope","canonical_promotion"}
    for number,row in enumerate(entries,1):
        _require(isinstance(row,dict) and set(row)==required and type(row["number"]) is int
                 and row["number"]==number,"MISSION_SEQUENCE_POSITION")
        mid=row["message_id"]
        _require(isinstance(mid,str) and ID.fullmatch(mid) and mid not in ids and row["predecessor"]==prior,
                 "MISSION_SOURCE_OR_PREDECESSOR")
        try:
            stamp=datetime.fromisoformat(row["timestamp_utc"].replace("Z","+00:00"))
        except (ValueError,AttributeError,TypeError) as exc:
            raise ValueError("MISSION_SOURCE_TIME") from exc
        _require(stamp.tzinfo is not None and (previous_time is None or stamp>previous_time),
                 "MISSION_SOURCE_TIME_ORDER")
        _require(row["source_verification"] in ("ROOM_MESSAGE_READ","USER_SUPPLIED_CURRENT_CONTEXT")
                 and row["kind"] in ("USER_DIRECTIVE","EVIDENCE_IMAGE")
                 and row["scope"]=="ONE_CUMULATIVE_SOUL_MISSION" and row["canonical_promotion"] is False
                 and all(isinstance(row[k],str) and 0<len(row[k])<=8192
                         for k in ("title","requirements","evidence_and_gap")),"MISSION_SOURCE_SCOPE")
        related=row["related"]
        _require(isinstance(related,list) and 0<len(related)<=len(entries)
                 and all(type(k) is int and 1<=k<=len(entries) and k!=number for k in related)
                 and len(related)==len(set(related)),"MISSION_RELATION_BOUND")
        links.update(tuple(sorted((number,k))) for k in related)
        ids.add(mid);prior=mid;previous_time=stamp
    edges=[{"from":a,"to":b,"kind":"MUTUAL_REVIEW_REFERENCE","causal_verified":False}
           for a,b in sorted(links) for a,b in ((a,b),(b,a))]
    # Sequence is chronological evidence, not generation. The reverse is
    # a re-examination link, never a rewrite of the prior prompt.
    chronology=[{"from":a,"to":b,"kind":kind,"causal_verified":False}
                for n in range(1,len(entries))
                for a,b,kind in ((n,n+1,"CHRONOLOGICAL_SUCCESSOR"),(n+1,n,"RETROACTIVE_REVIEW"))]
    return edges,chronology


def validate_mission_registry(registry):
    """Verify exactly the 50 prior prompts in the initial source edition."""
    _require(isinstance(registry,dict) and set(registry)=={"schema","mission_id","scope","audit_request",
        "source_coverage","master_prompt","entries","epistemic_boundary","canonical_promotion"}
        and registry["schema"]==SCHEMA and registry["mission_id"]=="SOUL-CCRO-CUMULATIVE-MISSION"
        and registry["scope"]=="AUDIT_OF_50_PRECEDING_USER_MESSAGES_EXPLICIT_BOUNDARY"
        and registry["canonical_promotion"] is False
        and registry["epistemic_boundary"]=="SOURCE_REQUIREMENTS_AND_SCOPED_EVIDENCE_NOT_RUNTIME_AUTHORIZATION",
        "MISSION_REGISTRY_SCOPE")
    _require(isinstance(registry["master_prompt"],str) and len(registry["master_prompt"])>1000,
             "MISSION_MASTER_REQUIRED")
    rows=registry["entries"]
    _require(isinstance(rows,list) and len(rows)==50,"MISSION_BASE_COUNT")
    edges,chronology=_validate_entries(rows)
    coverage=registry["source_coverage"]
    _require(coverage=={"room_read":47,"current_user_context":3,"image_only":1,"total":50}
             and sum(r["source_verification"]=="ROOM_MESSAGE_READ" for r in rows)==47
             and sum(r["kind"]=="EVIDENCE_IMAGE" for r in rows)==1,"MISSION_COVERAGE")
    audit=registry["audit_request"]
    _require(isinstance(audit,dict) and audit.get("scope")=="AUDIT_INTEGRATOR_NOT_COUNTED_AS_PRECEDING_PROMPT"
             and audit.get("message_id") not in {r["message_id"] for r in rows}
             and audit.get("timestamp_utc")>rows[-1]["timestamp_utc"],"MISSION_AUDIT_BOUNDARY")
    return {"mission_id":registry["mission_id"],"entry_count":50,
            "registry_sha256":_digest(registry),"relations":edges,"chronology":chronology,
            "scope":"REQUIREMENTS_PROVENANCE_ONLY","runtime_verified":False,"canonical_promotion":False}


def review_cumulative_revision(entries):
    """The original 50 messages cannot be erased, reordered or silently edited.

    Later messages may add evidence, revise the interpretation, or add a
    direction as a new entry with links to old ones. This is review, not write.
    """
    base=load_unified_mission()
    _require(isinstance(entries,list) and entries[:50]==base["entries"],
             "MISSION_ANCESTRAL_PREFIX_CHANGED")
    links,chronology=_validate_entries(entries)
    return {"mission_id":base["mission_id"],"predecessor_registry_sha256":_digest(base),
            "entry_count":len(entries),"append_count":len(entries)-50,"entry_sequence_sha256":_digest(entries),
            "relations":links,"chronology":chronology,"original_prefix_preserved":True,
            "scope":"CUMULATIVE_REQUIREMENTS_REVIEW_ONLY","runtime_verified":False,"canonical_promotion":False}
