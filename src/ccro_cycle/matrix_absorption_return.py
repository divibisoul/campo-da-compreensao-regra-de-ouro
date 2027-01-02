"""Authenticate and register one bounded root absorption review, not learned weights.

The source executes transport; recorded rejection cases are source-observed
authenticated gateway dispositions, not independently reverified N07 errors.
The positive owner wire MAC is independently checked by this module.
"""
import base64
from copy import deepcopy
import hmac
from hashlib import sha256
import json
import re
from .matrix_cycles import _digest,_raw,make_fact,snapshot_digest
from .matrix_learning_return import EVENT,HEX,_bytes,_proof,_require
from .matrix_learning_absorption import prepare_foundational_absorption
from .nested_foundations import create_nested_graph
from .sandhi_fruit import record_sandhi_fruit,_read_prior

SCHEMA="ccro.soul.absorption-return-fruit@1.0.0"
MECHANISM="MATRIX-FOUNDATIONAL-ABSORPTION-REVIEW"
RULE="R3.2"
NEGATIVE=("MATRIX_ORDER_ROLE_INVALID","MATRIX_ORDER_ROLE_INVALID","MATRIX_ABSORPTION_DUAL_REQUIRED")


def prepare_absorption_packet(original,recorded,*,key,nonce):
    """Canonical wire packet using the existing pair signer; no transport bypass."""
    _require(isinstance(nonce,str) and re.fullmatch("[a-f0-9]{32}",nonce),"ABS_RETURN_NONCE")
    review=prepare_foundational_absorption(original,recorded,target_owner="N07")
    body={"origin":"CCRO","target":"N07","type":"soul.observation",
          "eventId":"order-review-"+nonce,"correlationId":"order-"+nonce,
          "data":review["data"]}
    b64=base64.b64encode(_bytes(body)).decode()
    packet={"origin":"CCRO","target":"N07","body_b64":b64,
            "originProof":_proof(key,body["correlationId"],b64)}
    return {"body":body,"packet":packet,"capability":EVENT,"review":review}


def _verify_owner(body,outer,key):
    corr=body["correlationId"]
    _require(type(outer) is dict and set(outer)=={"receipt_b64","consumerProof"},"ABS_RETURN_SHAPE")
    b64,mac=outer["receipt_b64"],outer["consumerProof"]
    _require(type(b64) is str and b64.isascii() and 0<len(b64)<=10924 and
             type(mac) is str and HEX.fullmatch(mac) and
             hmac.compare_digest(mac,_proof(key,corr,b64,"/receipt")),"ABS_RETURN_AUTH")
    raw=base64.b64decode(b64,validate=True)
    _require(len(raw)<=8192 and base64.b64encode(raw).decode()==b64,"ABS_RETURN_BOUND")
    receipt=json.loads(raw)
    _require(type(receipt) is dict and _bytes(receipt)==raw,"ABS_RETURN_CANONICAL")
    v=receipt.pop("matrix_context_review",None)
    expected={"origin":"CCRO","consumer":"N07","state":"CONSUMED","eventId":body["eventId"],
              "correlationId":corr,"scope":"PROCESS_LOCAL_OBSERVATION_SUBSCRIBER",
              "bodySha256":_digest(body),"dataSha256":_digest(body["data"])}
    _require(receipt==expected and type(v) is dict,"ABS_RETURN_BINDING")
    before,steps=v.get("machine_before_sha256"),v.get("learning_steps_before")
    _require(type(before) is str and HEX.fullmatch(before) and type(steps) is int and 0<=steps<2**53,
             "ABS_RETURN_READBACK")
    d=body["data"]
    check={"schema":"ccro.soul.foundational-order.review-receipt@1.0.0",
           "scope":"SOURCE_ATTESTED_DUAL_REVIEW_NOT_INDEPENDENT_HERITAGE",
           "status":"ROOT_ORDER_AND_SOURCE_CONTEXT_REVIEWED","origin":"CCRO","target":"N07",
           "event_id":body["eventId"],"correlation_id":corr,"request_body_sha256":_digest(body),
           "root_pair_ref":d["source"],"order_sha256":d["order_sha256"],
           "source_context_sha256":d["source_context_sha256"],"relation_plan_sha256":d["relation_plan_sha256"],
           "source_review_sha256":d["source_context"]["review_sha256"],
           "machine_before_sha256":before,"machine_after_sha256":before,
           "learning_steps_before":steps,"learning_steps_after":steps,
           "preventive_mechanism":"ROLE_AND_SOURCE_CONTEXT_GATE_CHECKED",
           "generative_mechanism":"ROOT_ABSORPTION_CONTEXT_REVIEW_RECEIPT",
           "native_learning_effect":"NOT_EXECUTED","training_authorized":False,
           "herdada":False,"canonical_promotion":False}
    check["receipt_sha256"]=_digest(check)
    _require(_bytes(v)==_bytes(check),"ABS_RETURN_EFFECT_OR_CONTEXT")
    return raw,v


def _verify_negative(body,cases,excluded):
    """Bind actual gateway observations to precisely the three reviewed mutations."""
    _require(isinstance(cases,list) and len(cases)==3,"ABS_NEGATIVE_CASES_REQUIRED")
    d=body["data"]
    variants=[{**d,"source":"SARA"},{**d,"machine_identity":"N07"},
              {**d,"source_context":{**d["source_context"],"source_fruits":d["source_context"]["source_fruits"][:1]}}]
    used=set(excluded)
    for case,variant,code in zip(cases,variants,NEGATIVE):
        _require(type(case) is dict and set(case)=={"body","gateway_disposition","scope"} and
                 case["scope"]=="SOURCE_VERIFIED_GATEWAY_DISPOSITION_OBSERVATION" and
                 case["gateway_disposition"]=="SOUL_MESH_REMOTE_ERROR:N07:502:"+code,
                 "ABS_NEGATIVE_DISPOSITION")
        b=case["body"]
        _require(type(b) is dict and set(b)==set(body) and b["data"]==variant and
                 all(b[k]==body[k] for k in ("origin","target","type")) and
                 type(b["correlationId"]) is str and re.fullmatch("order-[a-f0-9]{32}",b["correlationId"]) and
                 b["eventId"]=="order-review-"+b["correlationId"][6:] and b["eventId"] not in used,
                 "ABS_NEGATIVE_CASE_BINDING")
        used.add(b["eventId"])
    return [{"body_sha256":_digest(c["body"]),"gateway_disposition":c["gateway_disposition"],
             "scope":c["scope"]} for c in cases]


def register_absorption_review_fruit(state,original,recorded,*,key,nonce,outer,negative_cases,after_nonce,after_outer,evidence_scope):
    """Record actual review observations in a caller-owned copy, not a native learning effect."""
    _require(evidence_scope in ("ISOLATED_FIXTURE","LIVE_LOCAL_EXECUTED_OWNER_REVIEW"),"ABS_EVIDENCE_SCOPE")
    before=snapshot_digest(state)
    first=prepare_absorption_packet(original,recorded,key=key,nonce=nonce)
    second=prepare_absorption_packet(original,recorded,key=key,nonce=after_nonce)
    a,b=first["body"],second["body"]
    _require(nonce!=after_nonce and a["data"]==b["data"],"ABS_RETURN_DISTINCT_SAME_PLAN")
    raw,v=_verify_owner(a,outer,key)
    raw_after,v_after=_verify_owner(b,after_outer,key)
    negatives=_verify_negative(a,negative_cases,[a["eventId"],b["eventId"]])
    _require(v["machine_before_sha256"]==v_after["machine_after_sha256"] and
             v["learning_steps_before"]==v_after["learning_steps_after"],"ABS_POST_NEGATIVE_READBACK_DRIFT")
    instance=a["data"]["source"]
    cycle=_digest([instance,a["eventId"],before])
    nxt=_digest([instance,cycle,"NEXT_LOCAL_REVIEW"])
    _require(not any(f["instance_id"]==instance for f in _read_prior(state).values()),
             "ABS_LOCAL_RELATION_CYCLE_ALREADY_EXISTS_USE_PREDECESSOR")
    working=deepcopy(state)
    phase_refs=[];previous=None
    base={"schema":SCHEMA,"instance_id":instance,"cycle_id":cycle,
          "source_snapshot_sha256":before,"root_order_sha256":a["data"]["order_sha256"],
          "source_context_sha256":a["data"]["source_context_sha256"],
          "relation_plan_sha256":a["data"]["relation_plan_sha256"],
          "scope":"LOCAL_AUTHENTICATED_REVIEW_NOT_NATIVE_HERITAGE","evidence_scope":evidence_scope}
    cases=[
        {"phase":"BEGINNING","source_review":first["review"],"request_body_sha256":_digest(a)},
        {"phase":"MIDDLE","negative_observations":deepcopy(negative_cases),
         "negative_case_digests":negatives,"pre_post_readback_equal":True,
         "rule_case":{"schema":"ccro.sandhi.rule-case@1.0.0","instance_id":instance,
                      "cycle_id":cycle,"rule_ref":RULE,"role":"preventive",
                      "mechanism_id":MECHANISM,"criterion_id":"ROOT_ROLES_AND_TWO_SOURCES",
                      "comparison":"Three invalid contexts against exact source and root order",
                      "observed_before":"Invalid source or root context requests dispatched",
                      "observed_after":"Three source-observed authenticated gateway rejection dispositions",
                      "result":"PASS"}},
        {"phase":"END","wire_reply":deepcopy(outer),"after_wire_reply":deepcopy(after_outer),
         "receipt_sha256":v["receipt_sha256"],"after_receipt_sha256":v_after["receipt_sha256"],
         "owner_wire_sha256":sha256(raw).hexdigest(),
         "after_owner_wire_sha256":sha256(raw_after).hexdigest(),
         "rule_case":{"schema":"ccro.sandhi.rule-case@1.0.0","instance_id":instance,
                      "cycle_id":cycle,"rule_ref":RULE,"role":"generative",
                      "mechanism_id":MECHANISM,"criterion_id":"REOPENABLE_AUTHENTICATED_REVIEW",
                      "comparison":"Prepared source context and matched authenticated owner receipt",
                      "observed_before":"Verified source context prepared",
                      "observed_after":"Owner receipt authenticated and repeated readback unchanged",
                      "result":"PASS"}}]
    for observed in cases:
        phase=observed["phase"]
        evidence={**base,**{k:v for k,v in observed.items() if k!="rule_case"}}
        if "rule_case" in observed:
            evidence={**evidence,"observation_schema":SCHEMA,**observed["rule_case"]}
        fact=make_fact("absorption-phase:"+_digest([instance,cycle,phase]),_bytes(evidence),SCHEMA)
        working["facts"].append(fact)
        phase_refs.append({"phase":phase,"evidence_fact_id":fact["id"],"evidence_sha256":fact["sha256"],
                           "outcome":"OBSERVED","previous_evidence_fact_id":previous})
        previous=fact["id"]
    graph=create_nested_graph(instance,"macro","CCRO")
    result=record_sandhi_fruit(graph,working,instance_id=instance,cycle_id=cycle,next_cycle_id=nxt,
                               prior_fruit_id=None,fruit_poles={
                               "structuring":"PREVENTIVE_ROOT_ROLE_SOURCE_CONTEXT_REJECTION",
                               "manifesting":"GENERATIVE_AUTHENTICATED_REVIEW_READBACK"},phases=phase_refs)
    saved=result["state"];fruit=result["receipt"]
    reopened=json.loads(_bytes(saved))
    _require(result["appended"] and saved["facts"][:-4]==state["facts"] and snapshot_digest(state)==before
             and snapshot_digest(reopened)==snapshot_digest(saved)
             and _read_prior(reopened)[fruit["fruit_id"]]==fruit,"ABS_LOCAL_FRUIT_REOPEN")
    summary={"schema":SCHEMA,"root_pair":instance,"cycle_id":cycle,"fruit_id":fruit["fruit_id"],
             "fruit_record_sha256":fruit["record_sha256"],"phase_refs":phase_refs,
             "source_snapshot_sha256":before,"registered_snapshot_sha256":snapshot_digest(saved),
             "rule_case_refs":{"preventive":phase_refs[1],"generative":phase_refs[2]},
             "preventive_cases":negatives,"generative_receipts":[v["receipt_sha256"],v_after["receipt_sha256"]],
             "learning_steps":[v["learning_steps_before"],v_after["learning_steps_after"]],
             "scope":"LOCAL_AUTHENTICATED_REVIEW_FRUIT_NOT_NATIVE_INHERITANCE","evidence_scope":evidence_scope,
             "opposite_gate_state":"LACUNA_ROOT_PAIR_BINDING_AND_TEMPORAL_RELATIONS",
             "external_execution_verified":False,"durable_commit":False,"native_learning_effect":"NOT_EXECUTED",
             "training_authorized":False,"herdada":False,"canonical_promotion":False}
    return {"state":saved,"summary":{**summary,"summary_sha256":_digest(summary)}}


def reopen_absorption_review_fruit(state,original,recorded,*,key,nonce,after_nonce,evidence_scope):
    """Reconstruct the exact four appended facts from retained observed wire receipts."""
    snapshot_digest(state)
    _require(len(state["facts"])>=5,"ABS_LOCAL_FRUIT_MISSING")
    prefix={**state,"facts":state["facts"][:-4]}
    m=json.loads(_raw(state["facts"][-3]));e=json.loads(_raw(state["facts"][-2]))
    expected=register_absorption_review_fruit(prefix,original,recorded,key=key,nonce=nonce,
            outer=e["wire_reply"],negative_cases=m["negative_observations"],
            after_nonce=after_nonce,after_outer=e["after_wire_reply"],evidence_scope=evidence_scope)
    _require(expected["state"]==state,"ABS_LOCAL_FRUIT_RECONSTRUCTION")
    return expected["summary"]
