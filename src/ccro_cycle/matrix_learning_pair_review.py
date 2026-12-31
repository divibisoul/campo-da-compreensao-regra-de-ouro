"""Read-only reciprocal Matrix–Machine repair review. No action admission.

Pair context comes from the existing identity and registered local fruit, plus
scoped historical N07 catalog source. It is not a second identity/ledger,
Machine execution, coercive repair, causal genesis, or a training permit.
"""
from hashlib import sha1,sha256
from importlib.resources import files
import json,re
from .matrix_sandhi_identity import describe_matrix_sandhi_identity,IDENTITY
from .matrix_causal_review import describe_matrix_causal_review
from .matrix_cross_audit_pilot import run_matrix_cross_audit
from .matrix_cycles import _digest,snapshot_digest

SCHEMA="ccro.matrix-learning.reciprocal-repair-review@1.0.0"
SOURCE="Sentinel_ac2d746d25d88191929e8d183a6d3102"
MATRIX_SOURCE_PIN="14668ab14d2aae3897ebc05bc8aec67fde62a48b"
MACHINE="PRAKRITI_MANIFESTATION"
N07_CATALOG="ccro-sandhi-identity-review-catalog.v1.json"
N07_CATALOG_BLOB="c974a157676dc561276b98c3b802f3da4b53c29f"
N07_CATALOG_HEAD="448c30493ff153492591090a37d98a0ac61e02c2"
N07_OWNER_SOURCE_HEAD="e38e6bffa3d1f0e0d883bdef911a64582e2c6974"
N07_OWNER_SOURCE_REFS=(("learning/machine.go","b52b29f8834b3597ddc3d0545867301f63151439"),("learning/sandhi_guard.go","1f79b0dec4fcaa4c0e614a5fdc1590338c7b7e4b"),("learning/sandhi_observation.go","701fd08805ee3bbb77220bebf6fbdab56bf5c8b2"),("circulation/learning_sandhi.go","0e635af09158d2800e242d6223691fb34990e45e"))
KINDS=("FOUNDATION","PRINCIPLE","LAW","RULE")
PHASES=("BEGINNING","MIDDLE","END")
REQUEST_KEYS={"schema","pair_ref","proposal_id","sides","directions","phases","genealogy","generation_parent_ids"}
SIDE_KEYS={"identity","owner","fplr_refs","change","expected_consequence","evidence","native_effect_state","attribute_delta"}


def _need(ok,reason):
    if not ok:raise ValueError(reason)


def _txt(value):return isinstance(value,str) and 0<len(value.strip())<=512 and len(value)<=512


def _catalog_n07():
    raw=files("ccro_cycle.data").joinpath(N07_CATALOG).read_bytes()
    _need(sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==N07_CATALOG_BLOB,"PAIR_CATALOG_DRIFT")
    model=json.loads(raw)
    matches=[r for r in model["records"] if r["owner"]=="N07"]
    _need(len(matches)==1,"PAIR_N07_CATALOG_IDENTITY")
    record=matches[0];source=record["source"]
    _need(record["operation"]=="neural.learn@1.0.0" and source["head"]==N07_CATALOG_HEAD and source["blob"]=="afa27b9d43e049759615a7494763e8f429cc7adb" and source["sha256"]=="0f8422299412bd7b756a5cdbe269e0763a7744f39936e06d6d5ae88d8af84d7f" and record["fplr_provenance"]=={"not_canonical_rg":True,"registry_id":None,"state":"CANDIDATE_SOURCE_DERIVED"},"PAIR_N07_SCOPE")
    rows=record["fplr"]
    _need([r["kind"] for r in rows]==list(KINDS) and [r["id"] for r in rows]==["SANDHI-NATIVE-CANDIDATE:N07:"+k for k in "FPLR"],"PAIR_N07_TYPED_REFS")
    return record,sha256(raw).hexdigest()


def describe_matrix_learning_pair():
    matrix=describe_matrix_sandhi_identity();causal=describe_matrix_causal_review()
    _need(matrix["identity"]==causal["identity"]==IDENTITY and matrix["poles"]==["PURUSHA_CONSTITUTION",MACHINE],"PAIR_MATRIX_IDENTITY")
    correspondence=causal["model_correspondence"]
    _need(correspondence["left"]["operator"]=="CC" and correspondence["right"]["operator"]=="RO","PAIR_OPERATOR_CONTEXT")
    native,catalog_sha=_catalog_n07()
    pair_ref=_digest([IDENTITY,MACHINE,"DECLARED_RECIPROCAL_PAIR_REVIEW"])
    directions=[{"from":IDENTITY,"to":MACHINE,"investigator":IDENTITY,"mine":MACHINE,"kind":"RELATIONAL_COMMUNICATION","operator_context":"CC_TO_RO","state":"PROJETADO"},{"from":MACHINE,"to":IDENTITY,"investigator":MACHINE,"mine":IDENTITY,"kind":"RELATIONAL_COMMUNICATION","operator_context":"RO_TO_CC","state":"PROJETADO"}]
    genealogy={name:{"state":"LACUNA","refs":[]} for name in ("ANCESTRAL","CONTEMPORARY","DESCENDANT")}
    matrix_refs=[{"id":r["id"],"kind":r["kind"],"record_sha256":r["record_sha256"],"scope":"EXISTING_MATRIX_CANDIDATE_FPLR"} for c in matrix["cycles"] for r in c["fplr_refs"]]
    machine_refs=[{"id":r["id"],"kind":r["kind"],"record_sha256":_digest(r),"scope":"CANDIDATE_SOURCE_DERIVED_OPERATION_NOT_INDIVIDUAL_IDENTITY"} for r in native["fplr"]]
    return {"pair_ref":pair_ref,"source":{"message_id":SOURCE,"related_message_id":"Sentinel_ab1ce63636fc8191a0922ea12820d97f","scope":"USER_REQUIREMENT_PARAPHRASE_NOT_EVIDENCE"},"matrix_identity_review_sha256":matrix["review_sha256"],"matrix_causal_review_sha256":causal["review_sha256"],"participants":[{"identity":IDENTITY,"owner":"CCRO","role_context":"CC_STRUCTURING","fplr_refs":matrix_refs,"attribute_predecessor_sha256":matrix["review_sha256"],"individual_pole_fplr_state":"LACUNA"},{"identity":MACHINE,"owner":"N07","implementation_alias":"N07.learning.Machine","role_context":"RO_MANIFESTING","fplr_refs":machine_refs,"attribute_predecessor_sha256":_digest(native),"individual_pole_fplr_state":"LACUNA","scope":"CONTEXTUAL_ALIAS_NOT_CANONICAL_IDENTITY"}],"directions":directions,"role_scope":"SITUATED_INVESTIGATOR_AND_MINE_EXCHANGE_NOT_INTRINSIC_OR_EXCLUSIVE_IDENTITY","operator_self_and_cross_review":["CCxCC","ROxRO","CCxRO","ROxCC"],"phases":list(PHASES),"genealogy":genealogy,"generation_parent_ids":[],"machine_independent_source":{"kind":"HISTORICAL_N07_CATALOG_SOURCE_REFERENCE","catalog_blob_sha1":N07_CATALOG_BLOB,"catalog_sha256":catalog_sha,"catalog_record_sha256":_digest(native),"fruit_id":native["fruit_id"],"recorded_scope":"SINGLE_LOCAL_NATIVE_CASE_NOT_MATRIX_GENERATED","source":native["source"],"owner_code_refs":[{"path":p,"blob_sha1":b,"head":N07_OWNER_SOURCE_HEAD,"scope":"AUDITED_SOURCE_REFERENCE_NOT_NEW_EXECUTION"} for p,b in N07_OWNER_SOURCE_REFS]},"joint_native_effect_state":"LACUNA","pair_fruit_generated":False,"causal_genesis_verified":False}


def _typed_refs(refs,participant):
    allowed={r["id"]:r["kind"] for r in participant["fplr_refs"]}
    _need(isinstance(refs,list) and len(refs)==4 and all(isinstance(r,str) and r in allowed for r in refs) and len(set(refs))==4 and [allowed[r] for r in refs]==list(KINDS),"PAIR_TYPED_BOTH_SIDE_FPLR")


def _attribute_delta(delta,participant):
    _need(isinstance(delta,dict) and set(delta)=={"prior_record_sha256","dimension","candidate_additions","state"} and delta["prior_record_sha256"]==participant["attribute_predecessor_sha256"] and delta["dimension"] in ("LOCAL_STRUCTURAL","NATIVE_RUNTIME","DURABLE") and delta["state"]=="LACUNA","PAIR_ATTRIBUTE_PREDECESSOR_OR_STATE")
    additions=delta["candidate_additions"]
    _need(isinstance(additions,list) and len(additions)<=4,"PAIR_ATTRIBUTE_BOUND")
    names=[]
    for item in additions:
        _need(isinstance(item,dict) and set(item)=={"name","fplr_refs"} and _txt(item["name"]),"PAIR_ATTRIBUTE_SHAPE")
        _typed_refs(item["fplr_refs"],participant)
        names.append(item["name"])
    _need(len(set(names))==len(names),"PAIR_ATTRIBUTE_DUPLICATE")


def _review_reciprocal_plan(context,request):
    """Generic two-distinct-participant structural invariant; context is internal."""
    _need(isinstance(request,dict) and set(request)==REQUEST_KEYS and request["schema"]==SCHEMA and request["pair_ref"]==context["pair_ref"] and isinstance(request["proposal_id"],str) and re.fullmatch(r"[A-Za-z0-9_.:-]{1,96}",request["proposal_id"]),"PAIR_REQUEST_SHAPE")
    participants=context["participants"]
    ids=[p["identity"] for p in participants]
    _need(len(ids)==len(set(ids))==2,"PAIR_DISTINCT_IDENTITIES")
    sides=request["sides"]
    _need(isinstance(sides,list) and len(sides)==2 and all(isinstance(s,dict) and set(s)==SIDE_KEYS for s in sides) and [s["identity"] for s in sides]==ids,"PAIR_BOTH_SIDES_REQUIRED")
    for actual,expected in zip(sides,participants):
        _need(actual["owner"]==expected["owner"] and _txt(actual["change"]) and _txt(actual["expected_consequence"]) and actual["native_effect_state"]=="LACUNA" and actual["evidence"]==expected["evidence"],"PAIR_SIDE_CONTEXT_OR_EFFECT")
        _typed_refs(actual["fplr_refs"],expected)
        _attribute_delta(actual["attribute_delta"],expected)
    _need(len(context["directions"])==2 and [(d["from"],d["to"],d["investigator"],d["mine"]) for d in context["directions"]]==[(ids[0],ids[1],ids[0],ids[1]),(ids[1],ids[0],ids[1],ids[0])] and all(d["kind"]=="RELATIONAL_COMMUNICATION" and d["state"]=="PROJETADO" for d in context["directions"]),"PAIR_CONTEXT_RECIPROCITY")
    directions=request["directions"]
    _need(isinstance(directions,list) and len(directions)==2,"PAIR_RECIPROCAL_DIRECTIONS")
    for actual,expected in zip(directions,context["directions"]):
        _need(isinstance(actual,dict) and set(actual)==set(expected)|{"fplr_by_side","intended_impact"} and {k:actual[k] for k in expected}==expected and _txt(actual["intended_impact"]),"PAIR_DIRECTION_CONTEXT")
        bindings=actual["fplr_by_side"]
        _need(isinstance(bindings,list) and len(bindings)==2 and all(isinstance(b,dict) and set(b)=={"identity","fplr_refs"} for b in bindings) and [b["identity"] for b in bindings]==ids,"PAIR_DIRECTION_BOTH_SIDE_FPLR")
        for b,p in zip(bindings,participants):_typed_refs(b["fplr_refs"],p)
    phases=request["phases"]
    _need(isinstance(phases,list) and len(phases)==3,"PAIR_TRIUNE_PHASES")
    for phase,row in zip(PHASES,phases):
        _need(isinstance(row,dict) and set(row)=={"phase","actions"} and row["phase"]==phase and isinstance(row["actions"],list) and len(row["actions"])==2,"PAIR_PHASE_SHAPE")
        _need(all(isinstance(a,dict) and set(a)=={"identity","action","fplr_refs","intended_impact"} and _txt(a["action"]) and _txt(a["intended_impact"]) for a in row["actions"]) and [a["identity"] for a in row["actions"]]==ids,"PAIR_BOTH_PHASE_ACTIONS")
        for a,p in zip(row["actions"],participants):_typed_refs(a["fplr_refs"],p)
    _need(request["genealogy"]==context["genealogy"] and request["generation_parent_ids"]==[],"PAIR_UNPROVEN_GENEALOGY_OR_GENESIS")
    return {"request_sha256":_digest(request),"structural_review_valid":True,"operational_approval":False,"joint_native_effect_state":"LACUNA"}


def review_matrix_learning_repair(recorded_state,*,fact_refs,continuation_receipt,prior_fruit_id,expected_recorded_snapshot_sha256,request):
    """Review a plan on both existing identities without granting execution."""
    before=snapshot_digest(recorded_state)
    from .cc2_ro2_gate import preflight
    preflight(recorded_state,anchor=expected_recorded_snapshot_sha256,
              poles={"structuring":IDENTITY,"manifesting":MACHINE})
    _need(isinstance(request,dict) and set(request)==REQUEST_KEYS,"PAIR_REQUEST_SHAPE")
    context=describe_matrix_learning_pair()
    cross=run_matrix_cross_audit(recorded_state,fact_refs=fact_refs,continuation_receipt=continuation_receipt,prior_fruit_id=prior_fruit_id,expected_recorded_snapshot_sha256=expected_recorded_snapshot_sha256)
    prior=cross["registered_predecessor"]
    context["participants"][0]["evidence"]={"kind":"REGISTERED_MATRIX_LOCAL_FRUIT",**prior}
    context["participants"][1]["evidence"]=context["machine_independent_source"]
    review=_review_reciprocal_plan(context,request)
    plan_core={"pair_ref":context["pair_ref"],"request_sha256":review["request_sha256"],"source_snapshot_sha256":before,"registered_predecessor":prior,"matrix_position_receipt_sha256":cross["position_receipts"][2]["position_receipt_sha256"]}
    plan_sha=_digest(plan_core)
    learning_context={"kind":"ccro.matrix.learning-context.review@1.0.0","matrix_identity":IDENTITY,"matrix_identity_review_sha256":context["matrix_identity_review_sha256"],"matrix_source_pin":MATRIX_SOURCE_PIN,"prior_local_fruit_id":prior["prior_fruit_id"],"prior_cycle_id":prior["prior_cycle_id"],"prior_record_sha256":prior["fruit_record_sha256"],"prior_snapshot_sha256":prior["registered_snapshot_sha256"],"prior_manifest_scope":"COMPLETE_LOCAL_RECORD_NOT_NATIVE_OR_CAUSAL_PARENT","matrix_position_receipt_sha256":cross["position_receipts"][2]["position_receipt_sha256"],"next_cycle_id":prior["next_cycle_id"],"requested_review_kind":"LEARNING_REPAIR_AUDIT_ONLY","pair_ref":context["pair_ref"],"pair_repair_plan_sha256":plan_sha}
    _need(snapshot_digest(recorded_state)==before,"PAIR_RAW_MUTATION")
    body={"schema":SCHEMA,"pair_audit":context,"review":review,"pair_repair_plan":plan_core,"pair_repair_plan_sha256":plan_sha,"attribute_review":{"state":"LACUNA","prior_records_preserved":True,"attributes_added":False,"individual_fplr_promotion":False},"source_snapshot_sha256":before,"learning_context":learning_context,"learning_context_sha256":_digest(learning_context),"state":"LACUNA","missing":["JOINT_NATIVE_OBSERVATION","INDIVIDUAL_POLE_FPLR","VERIFIED_PAIR_GENEALOGY","OWNER_ACTION_AUTHORIZATION_AND_TEST"],"training_authorized":False,"automatic_mutation":False,"external_effect_verified":False,"canonical_promotion":False,"raw_state_mutated":False}
    return {**body,"repair_review_sha256":_digest(body)}
