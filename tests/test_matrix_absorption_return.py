"""Isolated signed protocol fixture. Not evidence of a live native effect."""
from copy import deepcopy
import base64
import pytest
from ccro_cycle.matrix_cycles import make_fact,_digest
from ccro_cycle.matrix_initial_pilot import _canonical
from ccro_cycle.genealogy_graph import load_genealogy_graph
from ccro_cycle.matrix_learning_ancestry import record_ancestral_source_pilots
from ccro_cycle.matrix_learning_return import _bytes,_proof
from ccro_cycle.matrix_absorption_return import (prepare_absorption_packet,
    register_absorption_review_fruit,reopen_absorption_review_fruit,NEGATIVE)

KEY=b"only-isolated-protocol-fixture-0123456789"

def _fixture_owner(body):
    d=body["data"];h="0"*64
    v={"schema":"ccro.soul.foundational-order.review-receipt@1.0.0",
       "scope":"SOURCE_ATTESTED_DUAL_REVIEW_NOT_INDEPENDENT_HERITAGE",
       "status":"ROOT_ORDER_AND_SOURCE_CONTEXT_REVIEWED","origin":"CCRO","target":"N07",
       "event_id":body["eventId"],"correlation_id":body["correlationId"],"request_body_sha256":_digest(body),
       "root_pair_ref":d["source"],"order_sha256":d["order_sha256"],"source_context_sha256":d["source_context_sha256"],
       "relation_plan_sha256":d["relation_plan_sha256"],"source_review_sha256":d["source_context"]["review_sha256"],
       "machine_before_sha256":h,"machine_after_sha256":h,"learning_steps_before":0,"learning_steps_after":0,
       "preventive_mechanism":"ROLE_AND_SOURCE_CONTEXT_GATE_CHECKED",
       "generative_mechanism":"ROOT_ABSORPTION_CONTEXT_REVIEW_RECEIPT","native_learning_effect":"NOT_EXECUTED",
       "training_authorized":False,"herdada":False,"canonical_promotion":False}
    v["receipt_sha256"]=_digest(v)
    receipt={"origin":"CCRO","consumer":"N07","state":"CONSUMED","eventId":body["eventId"],
             "correlationId":body["correlationId"],"scope":"PROCESS_LOCAL_OBSERVATION_SUBSCRIBER",
             "bodySha256":_digest(body),"dataSha256":_digest(d),"matrix_context_review":v}
    b64=base64.b64encode(_bytes(receipt)).decode()
    return {"receipt_b64":b64,"consumerProof":_proof(KEY,body["correlationId"],b64,"/receipt")}

def test_bounded_absorption_review_fixture_and_reconstruction():
    anchor=next(r for r in load_genealogy_graph()["nodes"] if r["id"]=="DF-F04")
    original={"facts":[make_fact("ancestral-source-anchor",_canonical(anchor),"HISTORICAL_SOURCE_RECORD")],
              "interpretations":[],"links":[],"cursor":{"position":1,"step_id":"discipline-source-local","offset":0}}
    recorded=record_ancestral_source_pilots(original)["state"];prior=deepcopy(recorded)
    a=prepare_absorption_packet(original,recorded,key=KEY,nonce="01"*16)["body"]
    b=prepare_absorption_packet(original,recorded,key=KEY,nonce="02"*16)["body"]
    d=a["data"]
    variants=[{**d,"source":"SARA"},{**d,"machine_identity":"N07"},
              {**d,"source_context":{**d["source_context"],"source_fruits":d["source_context"]["source_fruits"][:1]}}]
    negatives=[]
    for i,(variant,code) in enumerate(zip(variants,NEGATIVE),3):
        n=f"{i:02x}"*16
        negatives.append({"body":{**a,"data":variant,"eventId":"order-review-"+n,"correlationId":"order-"+n},
                          "gateway_disposition":"SOUL_MESH_REMOTE_ERROR:N07:502:"+code,
                          "scope":"SOURCE_VERIFIED_GATEWAY_DISPOSITION_OBSERVATION"})
    inputs=dict(key=KEY,nonce="01"*16,outer=_fixture_owner(a),negative_cases=negatives,
                after_nonce="02"*16,after_outer=_fixture_owner(b),evidence_scope="ISOLATED_FIXTURE")
    result=register_absorption_review_fruit(recorded,original,recorded,**inputs)
    assert recorded==prior and result["state"]["facts"][:-4]==prior["facts"]
    assert result["summary"]["evidence_scope"]=="ISOLATED_FIXTURE"
    assert not result["summary"]["herdada"] and result["summary"]["native_learning_effect"]=="NOT_EXECUTED"
    assert reopen_absorption_review_fruit(result["state"],original,recorded,key=KEY,
                nonce=inputs["nonce"],after_nonce=inputs["after_nonce"],evidence_scope="ISOLATED_FIXTURE")==result["summary"]
    bad=deepcopy(inputs);bad["outer"]["consumerProof"]="f"*64
    with pytest.raises(ValueError,match="ABS_RETURN_AUTH"):
        register_absorption_review_fruit(recorded,original,recorded,**bad)
    bad=deepcopy(inputs);bad["negative_cases"]=bad["negative_cases"][:-1]
    with pytest.raises(ValueError,match="ABS_NEGATIVE_CASES_REQUIRED"):
        register_absorption_review_fruit(recorded,original,recorded,**bad)
