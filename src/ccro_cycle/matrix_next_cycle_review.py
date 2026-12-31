"""Reopen the third local Matrix fruit and recognize the first position of its next cycle.

Uses the existing authenticated N07 read-only review, no new endpoint, authority,
learner mutation or canonical FPLR promotion. The prior Matrix fixture is a
local structural proof, not a native ancestor of the Machine.
"""
import json
import base64
from copy import deepcopy
from .matrix_cycles import _digest,_raw,make_fact,snapshot_digest,load_cycle_foundations
from .matrix_initial_pilot import _canonical,_need
from .matrix_learning_pair_review import IDENTITY,MACHINE,MATRIX_SOURCE_PIN,describe_matrix_learning_pair
from .matrix_learning_return import EVENT,_packet,_verify
from .matrix_third_local_cycle import record_third_local_cycle
from .sandhi_fruit import _read_prior
from .sandhi_relations import project_fruit_network
from .mission_affinity import verify_combined_coverage

SCHEMA="ccro.matrix.next-cycle-review@1.0.0"


def recognize_next_cycle(third_state,*,source_ids,n07_root,**verification):
    """Actual local first-position recognition; verify the preceding fruit byte for byte."""
    coverage=verify_combined_coverage(source_ids)
    before=snapshot_digest(third_state)
    _need(len(third_state["facts"])>4,"NEXT_CYCLE_MISSING_PRIOR")
    prefix={**third_state,"facts":third_state["facts"][:-4]}
    rebuilt=record_third_local_cycle(prefix,source_ids=source_ids,n07_root=n07_root,**verification)
    _need(rebuilt["state"]==third_state,"NEXT_CYCLE_PREDECESSOR_DRIFT")
    summary=rebuilt["summary"];records=_read_prior(third_state)
    _need(summary["local_positions"]==list(range(1,28)) and summary["new_sandhi_registered"]
          and not summary["native_manifestation_verified"] and not summary["herdada"],"NEXT_CYCLE_PRIOR_SCOPE")
    fruit=records[summary["fruit_id"]];parent=records[fruit["prior_fruit_id"]]
    _need(fruit["instance_id"]==parent["instance_id"]==IDENTITY and parent["next_cycle_id"]==fruit["cycle_id"]
          and fruit["next_cycle_id"]==summary["next_cycle_id"] and fruit["record_sha256"]==summary["record_sha256"],
          "NEXT_CYCLE_PRIOR_RELATION")
    _need(not any(r["instance_id"]==IDENTITY and r["cycle_id"]==fruit["next_cycle_id"] for r in records.values()),
          "NEXT_CYCLE_ALREADY_BORN")
    pair=describe_matrix_learning_pair()
    _need([x["identity"] for x in pair["participants"]]==[IDENTITY,MACHINE],"NEXT_CYCLE_ROOT_PAIR")
    cycle=load_cycle_foundations()["cycles"][0]
    roots=[{"id":r["id"],"record_sha256":_digest(r)} for r in cycle["foundations"] if r["id"] in ("F1.E","F1.M")]
    _need({r["id"] for r in roots}=={"F1.E","F1.M"},"NEXT_CYCLE_SOURCE_FOUNDATIONS")
    net=project_fruit_network(third_state)
    edges=[e for e in net["edges"] if set((e["send"],e["receive"]))=={parent["fruit_id"],fruit["fruit_id"]}]
    _need({e["temporal_view"] for e in edges}=={"ANCESTOR","DESCENDANT"},"NEXT_CYCLE_RECIPROCITY")
    position={"schema":SCHEMA,"position":1,"degree":"NEXT_LOCAL_CYCLE","cycle_id":fruit["next_cycle_id"],
              "operation":"RECOGNIZE_FOUNDATION_FROM_VERIFIED_PRIOR_FRUIT",
              "scope":"LOCAL_STRUCTURAL_RECOGNITION_ONLY_NOT_NATIVE_MANIFESTATION",
              "source_snapshot":before,"prior_fruit_id":fruit["fruit_id"],"prior_record_sha256":fruit["record_sha256"],
              "ancestor_parent_id":parent["fruit_id"],"foundations":roots,
              "mission_source_count":coverage["source_count"],"mission_source_ids_sha256":_digest(coverage["source_ids"]),
              "source_export_lacuna":coverage["source_export_lacuna"],"inherited_context_refs":fruit["fruit_poles"],
              "attribute_promotion":False,"runtime_effect_verified":False}
    position["position_receipt_sha256"]=_digest(position)
    plan={"scope":"RECIPROCAL_REVIEW_OF_NEW_LOCAL_CYCLE_POSITION_NOT_ACTION_PERMIT",
          "pair_ref":pair["pair_ref"],"participants":pair["participants"],"directions":pair["directions"],
          "phases":pair["phases"],"position_receipt_sha256":position["position_receipt_sha256"],
          "third_summary_sha256":summary["summary_sha256"],"prior_fruit_id":fruit["fruit_id"],
          "local_predecessor_edges":edges,"lateral_cohort":"LACUNA","joint_native_effect":"LACUNA",
          "individual_pole_fplr_promotion":False,"training_authorized":False,"herdada":False}
    plan_sha=_digest(plan)
    context={"kind":"ccro.matrix.learning-context.review@1.0.0","matrix_identity":IDENTITY,
             "matrix_identity_review_sha256":pair["matrix_identity_review_sha256"],
             "matrix_source_pin":MATRIX_SOURCE_PIN,"prior_local_fruit_id":fruit["fruit_id"],
             "prior_cycle_id":fruit["cycle_id"],"prior_record_sha256":fruit["record_sha256"],
             "prior_snapshot_sha256":before,"prior_manifest_scope":"COMPLETE_LOCAL_RECORD_NOT_NATIVE_OR_CAUSAL_PARENT",
             "matrix_position_receipt_sha256":position["position_receipt_sha256"],"next_cycle_id":fruit["next_cycle_id"],
             "requested_review_kind":"LEARNING_REPAIR_AUDIT_ONLY","pair_ref":pair["pair_ref"],
             "pair_repair_plan_sha256":plan_sha}
    _need(snapshot_digest(third_state)==before,"NEXT_CYCLE_SOURCE_MUTATION")
    return {"schema":SCHEMA,"position":position,"plan":plan,"pair_repair_plan_sha256":plan_sha,
            "learning_context":context,"learning_context_sha256":_digest(context),
            "registration_scope":"RECOGNITION_ONLY_NO_NEW_COMPLETE_FRUIT","cycle_remaining":list(range(2,28)),
            "native_effect":"NOT_EXECUTED","training_authorized":False,"herdada":False}


def prepare_next_review(third_state,*,wire_key,wire_nonce,**inputs):
    review=recognize_next_cycle(third_state,**inputs)
    body,packet=_packet(review,wire_key,wire_nonce)
    return {"review":review,"body":body,"packet":packet,"capability":EVENT,"correlation":body["correlationId"]}


def register_next_review(third_state,*,wire_key,wire_nonce,outer,**inputs):
    """Record the actual feedback from the second pole; no durable claim."""
    p=prepare_next_review(third_state,wire_key=wire_key,wire_nonce=wire_nonce,**inputs)
    raw,receipt=_verify(p["body"],outer,wire_key)
    review=p["review"];context=review["learning_context"]
    identity="NEXT-CYCLE-REVIEW:"+_digest(p["body"])
    _need(not any(x["id"]==identity for x in third_state["facts"]),"NEXT_CYCLE_RETURN_ALREADY_RECORDED")
    fact=make_fact(identity+":receipt",raw,SCHEMA)
    value={"schema":SCHEMA,"id":identity,"consumerProof":outer["consumerProof"],
           "source_snapshot":snapshot_digest(third_state),"prior_fruit_id":context["prior_local_fruit_id"],
           "prior_cycle_id":context["prior_cycle_id"],"new_cycle_id":context["next_cycle_id"],
           "phase":"BEGINNING","position":1,"identity_pair":[IDENTITY,MACHINE],
           "foundation_recognition_receipt_sha256":review["position"]["position_receipt_sha256"],
           "plan_sha256":review["pair_repair_plan_sha256"],"owner_receipt_sha256":receipt["receipt_sha256"],
           "raw_receipt_sha256":fact["sha256"],"learning_steps":[receipt["learning_steps_before"],receipt["learning_steps_after"]],
           "scope":"RECIPROCAL_LOCAL_REVIEW_NOT_NATIVE_CYCLE_OR_INHERITANCE",
           "new_sandhi_registered":False,"training_authorized":False,"herdada":False,"durable_commit":False}
    result=deepcopy(third_state)
    result["facts"].extend([fact,make_fact(identity,_canonical(value),SCHEMA)])
    snapshot_digest(result)
    return result


def reopen_next_review(state,*,wire_key,wire_nonce,**inputs):
    snapshot_digest(state)
    _need(len(state["facts"])>=2,"NEXT_CYCLE_RETURN_MISSING")
    prefix={**state,"facts":state["facts"][:-2]}
    wire,record=state["facts"][-2:]
    meta=json.loads(_raw(record))
    _need(record["tension_signature"]==SCHEMA and wire["id"]==record["id"]+":receipt" and meta.get("schema")==SCHEMA,
          "NEXT_CYCLE_RETURN_RECORD")
    outer={"receipt_b64":base64.b64encode(_raw(wire)).decode(),"consumerProof":meta.get("consumerProof")}
    rebuilt=register_next_review(prefix,wire_key=wire_key,wire_nonce=wire_nonce,outer=outer,**inputs)
    _need(rebuilt==state,"NEXT_CYCLE_RETURN_RECONSTRUCTION")
    # The returned proof never exposes a raw HMAC.
    return {**{k:v for k,v in meta.items() if k!="consumerProof"},"reopened":True,
            "new_cycle_position_1_recognized_locally":True,"native_positions_verified":0}
