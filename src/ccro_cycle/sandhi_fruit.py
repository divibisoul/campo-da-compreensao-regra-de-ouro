"""Sandhi as the fruit of a bounded complete relation, not its pause mechanism.

The existing caller-owned raw fact sequence is the sole storage surface.
Observations are evidence *records* whose bytes and ordering are checked here;
their external execution and metaphysical significance are not attested.
"""
from __future__ import annotations

import base64
from copy import deepcopy
from hashlib import sha256
import json
import re
from typing import Any

from .matrix_cycles import capture_sandhi as capture_pause
from .matrix_cycles import load_cycle_foundations, make_fact, snapshot_digest
from .nested_foundations import validate_nested_graph

SOURCE = "Sentinel_8afcf5fc69dc819181a0c06b807e3356"
SOURCE_SHA256 = "1c9c1050dff61387a7c25a2af0b676cbbc5f1e911cfe704bdd712472cb98afce"
PREFIX = "SANDHI-FRUIT:"
PHASES = ("BEGINNING", "MIDDLE", "END")
ID = re.compile(r"^[A-Za-z0-9_.-]{1,64}$")


def _digest(value):
    return sha256(json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(",",":"),allow_nan=False).encode()).hexdigest()


def _identity(value):
    return isinstance(value,str) and ID.fullmatch(value) is not None


def _read_prior(state):
    """Read only immutable records with an internally consistent content identity."""
    result={}
    seen_evidence={}
    for fact in state["facts"]:
        if not fact["id"].startswith(PREFIX):
            seen_evidence[fact["id"]]=fact["sha256"]
            continue
        try:
            value=json.loads(base64.b64decode(fact["raw_b64"],validate=True))
            if not isinstance(value,dict): raise ValueError()
            body={k:v for k,v in value.items() if k!="record_sha256"}
            if (value["record_sha256"]!=_digest(body) or value["fruit_id"]!=fact["id"]
                or value["fruit_id"]!=PREFIX+_digest([value["instance_id"],value["cycle_id"]])
                or value["state"]!="COMPLETE_LOCAL_RECORD" or value["local_record_complete"] is not True
                or value["external_execution_verified"] is not False or value["canonical_promotion"] is not False):
                raise ValueError()
            # The immutable predecessor has to precede its descendant.
            previous=value["prior_fruit_id"]
            if previous is not None and (previous not in result or
                    result[previous]["instance_id"]!=value["instance_id"] or
                    result[previous]["next_cycle_id"]!=value["cycle_id"]):
                raise ValueError()
            if (not isinstance(value["phases"],list) or len(value["phases"])!=3
                or [p["phase"] for p in value["phases"]]!=list(PHASES)
                or any(p["outcome"]!="OBSERVED" or seen_evidence.get(p["evidence_fact_id"])!=p["evidence_sha256"]
                       for p in value["phases"])
                or [p["previous_evidence_fact_id"] for p in value["phases"]]!=[None]+[p["evidence_fact_id"] for p in value["phases"][:-1]]
                or len({p["evidence_fact_id"] for p in value["phases"]})!=3):
                raise ValueError()
            result[fact["id"]]=value
        except (ValueError,KeyError,TypeError,AttributeError) as exc:
            raise ValueError("Malformed or conflicting existing Sandhi fruit fact") from exc
    return result


def assess_sandhi_fruit(graph: Any, raw_state: Any, *, instance_id: str,
                       cycle_id: str, next_cycle_id: str, prior_fruit_id: str | None,
                       fruit_poles: dict[str,str], phases: list[dict]) -> dict:
    """Validate the typed FPLR inherited at the actual scale and the three-phase chain."""
    snapshot_digest(raw_state)
    if not validate_nested_graph(graph)["valid"]: raise ValueError("Invalid nested graph")
    if not all(_identity(x) for x in (instance_id,cycle_id,next_cycle_id)) or cycle_id==next_cycle_id:
        raise ValueError("Distinct explicit cycle and successor identities required")
    instance=next((x for x in graph["instances"] if x["id"]==instance_id),None)
    if instance is None: raise ValueError("Unresolved scale")
    if (not isinstance(fruit_poles,dict) or set(fruit_poles)!={"structuring","manifesting"}
        or not all(isinstance(x,str) and 0<len(x.strip())<=256 for x in fruit_poles.values())
        or fruit_poles["structuring"]==fruit_poles["manifesting"]):
        raise ValueError("Two distinct fruit poles required")
    if not isinstance(phases,list) or len(phases)>3: raise ValueError("Bounded phase chain required")
    records=_read_prior(raw_state)
    fruit_id=PREFIX+_digest([instance_id,cycle_id])
    expected_predecessors=[r for r in records.values() if r["instance_id"]==instance_id and r["next_cycle_id"]==cycle_id]
    if expected_predecessors:
        if len(expected_predecessors)!=1 or prior_fruit_id!=expected_predecessors[0]["fruit_id"]:
            raise ValueError("Prior fruit is mandatory for known successor")
    elif prior_fruit_id is not None:
        raise ValueError("Prior fruit does not open this cycle")
    if any(r["instance_id"]==instance_id and r["cycle_id"]==next_cycle_id
           and r["prior_fruit_id"]!=fruit_id for r in records.values()):
        raise ValueError("Successor would reopen an already recorded cycle")
    if any(r["instance_id"]==instance_id and r["next_cycle_id"]==next_cycle_id
           and r["fruit_id"]!=fruit_id for r in records.values()):
        raise ValueError("Exclusive next-cycle identity already reserved")
    facts={x["id"]:x for x in raw_state["facts"]}
    order={x["id"]:i for i,x in enumerate(raw_state["facts"])}
    prior_used={x["evidence_fact_id"] for r in records.values() if r["fruit_id"]!=fruit_id for x in r["phases"]}
    prev=None
    for index,phase in enumerate(phases):
        if (not isinstance(phase,dict) or set(phase)!={"phase","evidence_fact_id","evidence_sha256","outcome","previous_evidence_fact_id"}
            or phase["phase"]!=PHASES[index] or phase["outcome"] not in ("OBSERVED","FAILED","PENDING")
            or phase["previous_evidence_fact_id"]!=prev):
            raise ValueError("Phase order, provenance or status invalid")
        ref=phase["evidence_fact_id"]
        if (not isinstance(ref,str) or ref not in facts or ref.startswith(PREFIX) or ref in prior_used
            or phase["evidence_sha256"]!=facts[ref]["sha256"] or (prev is not None and order[ref]<=order[prev])):
            raise ValueError("Missing, reused, altered or unordered phase evidence")
        if prior_fruit_id is not None and order[ref]<=order[prior_fruit_id]:
            raise ValueError("New cycle observation must follow predecessor fruit")
        prev=ref
    cycles=load_cycle_foundations()["cycles"]
    bindings=[]
    for pair,cycle,phase in zip(instance["pairs"],cycles,PHASES):
        if pair["phase_anchor"]!=phase: raise ValueError("Phase anchor mismatch")
        refs=[x["id"] for collection in ("foundations","principles","laws","rules") for x in cycle[collection]]
        bindings.append({"phase":phase,"pair_id":pair["id"],"foundation_refs":pair["foundation_refs"],
                         "fplr_refs":refs})
    complete=len(phases)==3 and all(x["outcome"]=="OBSERVED" for x in phases)
    failed=any(x["outcome"]=="FAILED" for x in phases)
    result={"fruit_id":fruit_id,"instance_id":instance_id,"cycle_id":cycle_id,"next_cycle_id":next_cycle_id,
            "prior_fruit_id":prior_fruit_id,"fruit_poles":deepcopy(fruit_poles),"phases":deepcopy(phases),
            "phase_bindings":bindings,"foundation_refs":[x for b in bindings for x in b["foundation_refs"]],
            "fplr_refs":[x for b in bindings for x in b["fplr_refs"]],
            "foundation_return":{"direction":"FRUIT_TO_FOUNDATION_AND_NEXT_CYCLE","instance_id":instance_id,
                                 "prior_fruit_id":prior_fruit_id,"next_cycle_id":next_cycle_id},
            "state":"COMPLETE_LOCAL_RECORD" if complete else "FAILED" if failed else "PARTIAL",
            "source":SOURCE,"source_transcription_sha256":SOURCE_SHA256,"scope":"BOUNDED_RECORDED_OBSERVATIONS_NOT_EXTERNAL_EXECUTION",
            "local_record_complete":complete,"external_execution_verified":False,"canonical_promotion":False,
            "runtime_activation":False,"durable_commit":False}
    return {**result,"record_sha256":_digest(result)}


def record_sandhi_fruit(graph: Any, raw_state: Any, **kwargs: Any) -> dict:
    """Copy-on-write append in the preexisting state; exact repeats do not reapply."""
    from .cc2_ro2_gate import preflight, verify_candidate
    checks=preflight(raw_state, anchor=snapshot_digest(raw_state), poles=kwargs["fruit_poles"])
    receipt=assess_sandhi_fruit(graph,raw_state,**kwargs)
    verify_candidate(checks, raw_state, receipt)
    if not receipt["local_record_complete"]: raise ValueError("Only complete phase records yield Sandhi fruit")
    prior=_read_prior(raw_state).get(receipt["fruit_id"])
    if prior is not None:
        if prior!=receipt: raise ValueError("Fruit identity conflict; preserve history")
        return {"state":deepcopy(raw_state),"receipt":receipt,"appended":False}
    updated=deepcopy(raw_state)
    raw=json.dumps(receipt,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()
    updated["facts"].append(make_fact(receipt["fruit_id"],raw,"SANDHI-FRUIT:LOCAL-RECORD"))
    snapshot_digest(updated)
    return {"state":updated,"receipt":receipt,"appended":True}
