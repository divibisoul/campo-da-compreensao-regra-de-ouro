"""Finite tri-temporal review and candidate discovery over Sandhi facts."""
from __future__ import annotations
import base64
from collections import deque
from copy import deepcopy
import json
from .matrix_cycles import make_fact, snapshot_digest, load_cycle_foundations
from .sandhi_fruit import _read_prior, _digest, _identity, PREFIX as FRUIT_PREFIX

SOURCE="Sentinel_63285881d8848191bd0a10e85ed31dc5"
SOURCE_SHA256="761f39c636805fca53b6fd722f0bcccdde54360a29553b4445708d6806ba1357"
DISCOVERY_SOURCE="Sentinel_a66b0e6296248191acfd09dac979d0c5"
DISCOVERY_SHA256="64acee552a89e10dfcf2d1c45b8eff4ab0a6fcacc84c0a05e2ece1e546ebc1db"
PREFIX="SANDHI-COHORT:"
MAX_EDGES=8192
MAX_VISITS=4096

def _ancestors(fruits, fruit_id):
    seen=set()
    prev=fruits[fruit_id]["prior_fruit_id"]
    while prev is not None:
        if prev in seen or prev not in fruits: raise ValueError("Invalid ancestor lineage")
        seen.add(prev);prev=fruits[prev]["prior_fruit_id"]
    return seen

def _build_cohort(fruits, facts, order, *, fruit_a,fruit_b,cohort_id,scope_id,
                  evidence_fact_id,evidence_sha256,foundation_refs):
    if (not all(isinstance(v,str) for v in (fruit_a,fruit_b,evidence_fact_id,evidence_sha256))
        or fruit_a==fruit_b or fruit_a not in fruits or fruit_b not in fruits
        or not _identity(cohort_id) or not _identity(scope_id)):
        raise ValueError("Two known distinct fruits and declared cohort/scope are required")
    a,b=sorted((fruit_a,fruit_b))
    if a in _ancestors(fruits,b) or b in _ancestors(fruits,a):
        raise ValueError("Ancestor/descendant is not a contemporaneous peer")
    common=set(fruits[a]["foundation_refs"]) & set(fruits[b]["foundation_refs"])
    if (not isinstance(foundation_refs,list) or not foundation_refs
            or any(not isinstance(f,str) or f not in common for f in foundation_refs)
            or len(set(foundation_refs))!=len(foundation_refs)):
        raise ValueError("Explicit shared typed foundation references required")
    if (evidence_fact_id not in facts or evidence_fact_id.startswith((FRUIT_PREFIX,PREFIX))
        or facts[evidence_fact_id]["sha256"]!=evidence_sha256
        or order[evidence_fact_id]<=max(order[a],order[b])):
        raise ValueError("Cohort declaration must reference verified record bytes after both fruit records")
    fplr=sorted(set(fruits[a]["fplr_refs"]) & set(fruits[b]["fplr_refs"]))
    value={"relation_id":PREFIX+_digest([a,b,cohort_id]),"fruit_a":a,"fruit_b":b,
           "cohort_id":cohort_id,"scope_id":scope_id,"evidence_fact_id":evidence_fact_id,"evidence_sha256":evidence_sha256,
           "foundation_refs":sorted(foundation_refs),"shared_fplr_candidate_refs":fplr,
           "source":SOURCE,"source_transcription_sha256":SOURCE_SHA256,"scope":"DECLARED_COHORT_NOT_INFERRED_SIMULTANEITY_OR_CAUSALITY",
           "external_execution_verified":False}
    return {**value,"record_sha256":_digest(value)}

def _records(state):
    snapshot_digest(state)
    fruits=_read_prior(state)
    facts={x["id"]:x for x in state["facts"]}
    order={x["id"]:i for i,x in enumerate(state["facts"])}
    cohorts={}
    for fact in state["facts"]:
        if not fact["id"].startswith(PREFIX): continue
        try:
            value=json.loads(base64.b64decode(fact["raw_b64"],validate=True))
            keys=("fruit_a","fruit_b","cohort_id","scope_id","evidence_fact_id","evidence_sha256","foundation_refs")
            expected=_build_cohort(fruits,facts,order,**{k:value[k] for k in keys})
            if (expected!=value or fact["id"]!=value["relation_id"]
                or order[value["evidence_fact_id"]]>=order[fact["id"]]): raise ValueError()
            cohorts[fact["id"]]=value
        except (ValueError,TypeError,KeyError) as exc:
            raise ValueError("Malformed or ungrounded contemporary fruit relation") from exc
    return fruits,cohorts,facts,order

def record_contemporary_relation(state, **kwargs):
    fruits,cohorts,facts,order=_records(state)
    value=_build_cohort(fruits,facts,order,**kwargs)
    prior=cohorts.get(value["relation_id"])
    if prior is not None:
        if prior!=value: raise ValueError("Cohort identity conflict; prior record preserved")
        return {"state":deepcopy(state),"receipt":value,"appended":False}
    updated=deepcopy(state)
    raw=json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()
    updated["facts"].append(make_fact(value["relation_id"],raw,"SANDHI-COHORT:LOCAL-DECLARATION"))
    _records(updated)
    return {"state":updated,"receipt":value,"appended":True}

def _edge(a,b,relation,view,reverse_view,refs,causal):
    id_a="EDGE:"+_digest([relation,a,b]);id_b="EDGE:"+_digest([relation,b,a])
    return [{"edge_id":id_a,"reciprocal_id":id_b,"send":a,"receive":b,"relation_id":relation,
             "temporal_view":view,"foundation_refs":refs,"causal_lineage":causal,"transport_observed":False},
            {"edge_id":id_b,"reciprocal_id":id_a,"send":b,"receive":a,"relation_id":relation,
             "temporal_view":reverse_view,"foundation_refs":refs,"causal_lineage":causal,"transport_observed":False}]

def project_fruit_network(state):
    fruits,cohorts,_,_=_records(state)
    edges=[]
    for fruit in fruits.values():
        p=fruit["prior_fruit_id"]
        if p is not None:
            refs=sorted(set(fruits[p]["foundation_refs"]) & set(fruit["foundation_refs"]))
            if not refs: raise ValueError("Unfounded ancestry relation")
            edges.extend(_edge(p,fruit["fruit_id"],"LINEAGE:"+fruit["fruit_id"],"DESCENDANT","ANCESTOR",refs,True))
    for peer in cohorts.values():
        edges.extend(_edge(peer["fruit_a"],peer["fruit_b"],peer["relation_id"],"CONTEMPORARY","CONTEMPORARY",peer["foundation_refs"],False))
    if len(edges)>MAX_EDGES: raise ValueError("Finite edge budget exceeded")
    result={"fruit_ids":list(fruits),"edges":edges,"snapshot_sha256":snapshot_digest(state),
            "physical_runtime_observed":False,"infinite_execution":False,"canonical_promotion":False,
            "scope":"FINITE_TRI_TEMPORAL_LOGICAL_PROJECTION"}
    return {**result,"network_sha256":_digest(result)}

def trace_fruit_network(state,*,seed_fruit_id,foundation_refs,max_visits=MAX_VISITS,max_edges=MAX_EDGES):
    net=project_fruit_network(state)
    fruits=_read_prior(state)
    if (not isinstance(seed_fruit_id,str) or seed_fruit_id not in net["fruit_ids"]
        or type(max_visits) is not int or not 1<=max_visits<=MAX_VISITS
        or type(max_edges) is not int or not 1<=max_edges<=MAX_EDGES
        or not isinstance(foundation_refs,list) or not foundation_refs
        or any(not isinstance(f,str) or f not in fruits[seed_fruit_id]["foundation_refs"] for f in foundation_refs)
        or len(set(foundation_refs))!=len(foundation_refs)):
        raise ValueError("Valid seed, typed foundation and finite budgets required")
    adjacency={f:[] for f in net["fruit_ids"]}
    for e in net["edges"]:adjacency[e["send"]].append(e)
    agenda=deque([seed_fruit_id]);scheduled={seed_fruit_id};witness={seed_fruit_id:[]}
    visits=[];edges=[];frontier=[];inspected=0;refs=set(foundation_refs)
    while agenda and len(visits)<max_visits:
        current=agenda.popleft();visits.append(current)
        for idx,e in enumerate(adjacency[current]):
            if inspected>=max_edges:
                frontier.append({"fruit_id":current,"next_edge_index":idx});break
            inspected+=1
            if not refs.intersection(e["foundation_refs"]):continue
            edges.append(e["edge_id"]);other=e["receive"]
            if other not in scheduled:
                scheduled.add(other);agenda.append(other);witness[other]=witness[current]+[e["edge_id"]]
        if frontier:break
    frontier.extend({"fruit_id":f,"next_edge_index":0} for f in agenda)
    out={"network_sha256":net["network_sha256"],"seed_fruit_id":seed_fruit_id,"foundation_refs":foundation_refs,
         "visits":visits,"traversed_edges":edges,"witnesses":witness,"edges_inspected":inspected,
         "pending_frontier":frontier,"complete":not frontier,"infinite_execution":False,"physical_runtime_observed":False}
    return {**out,"trace_sha256":_digest(out)}

def discover_relation_opportunities(state,*,seed_fruit_id,opportunities,max_candidates=128):
    """Find typed support for explicit local research questions, not causal proof.

    Shared IDs alone never make a relation: a distinct target, reason, needed
    evidence and existing evidence record are mandatory. Candidate typed edges
    are inherited from the versioned cycle model, not guessed from names.
    """
    from .matrix_cycles import validate_cycle_foundations
    fruits,_,facts,order=_records(state)
    if (not isinstance(seed_fruit_id,str) or seed_fruit_id not in fruits or
            type(max_candidates) is not int or not 1<=max_candidates<=128 or
            not isinstance(opportunities,list) or len(opportunities)>max_candidates):
        raise ValueError("Known causal seed and bounded opportunity scope required")
    model=load_cycle_foundations()
    if not validate_cycle_foundations(model)["valid"]:raise ValueError("Invalid FPLR model")
    source=fruits[seed_fruit_id]
    refs={x["id"]:kind for cycle in model["cycles"] for kind in ["foundations","principles","laws","rules"] for x in cycle[kind]}
    out={}
    for request in opportunities:
        if (not isinstance(request,dict) or set(request)!={"target_fruit_id","source_ref","target_ref","reason","required_evidence","evidence_fact_id","evidence_sha256"}
            or any(not isinstance(v,str) or not v.strip() or len(v)>1024 for v in request.values())):
            raise ValueError("Explicit reason, required evidence and typed reference question required")
        target_id=request["target_fruit_id"]; left=request["source_ref"];right=request["target_ref"]
        evidence=request["evidence_fact_id"]
        if (target_id==seed_fruit_id or target_id not in fruits or left not in refs or right not in refs
            or left not in source["fplr_refs"] or right not in fruits[target_id]["fplr_refs"]
            or evidence not in facts or evidence.startswith((FRUIT_PREFIX,PREFIX))
            or facts[evidence]["sha256"]!=request["evidence_sha256"]
            or order[evidence]<=max(order[seed_fruit_id],order[target_id])):
            raise ValueError("Unresolved typed source/target or evidence origin")
        support=[deepcopy(r) for r in model["relations"] if r["from"]==left and r["to"]==right]
        if left!=right and not support:
            raise ValueError("No directed typed complementarity in the inherited model; leave a gap")
        identity="OPPORTUNITY:"+_digest([seed_fruit_id,target_id,left,right])
        record={"candidate_id":identity,"seed_fruit_id":seed_fruit_id,**deepcopy(request),
                "source_kind":refs[left],"target_kind":refs[right],"typed_support":support,
                "matching_mode":"SHARED_REF_WITH_DECLARED_REASON" if left==right else "CANDIDATE_TYPED_COMPLEMENTARY_RELATION",
                "source":DISCOVERY_SOURCE,"source_transcription_sha256":DISCOVERY_SHA256,
                "inherited_state":"PROJETADO","state":"HIPÓTESE",
                "causal_generation_verified":False,"new_fruit_manifested":False,"canonical_promotion":False}
        if identity in out and out[identity]!=record: raise ValueError("Conflicting research opportunity; no silent overwrite")
        out[identity]=record
    result={"seed_fruit_id":seed_fruit_id,"candidates":list(out.values()),"snapshot_sha256":snapshot_digest(state),
            "scope":"FINITE_CANDIDATE_DISCOVERY_NOT_RUNTIME_OR_CAUSAL_PROOF","infinite_execution":False}
    return {**result,"discovery_sha256":_digest(result)}
