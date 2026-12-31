"""Materialize the actual initial matrix local structural cycle as one Sandhi.

Uses the existing caller-owned copy-on-write raw state and Sandhi fruit
mechanism. Only the proven local 1–9 receipt chain is recorded; this is not
historical genesis, a two-parent causal declaration, native owner effect,
SARA persistence, or universal matrix execution.
"""
from copy import deepcopy
import json
from .matrix_sandhi_identity import describe_matrix_sandhi_identity,IDENTITY
from .matrix_cycles import snapshot_digest,_digest,make_fact
from .matrix_initial_pilot import run_matrix_initial_positions,_canonical,_need
from .matrix_continuation_pilot import run_matrix_continuation
from .nested_foundations import create_nested_graph
from .sandhi_fruit import record_sandhi_fruit,assess_sandhi_fruit,_read_prior
from .sandhi_relations import project_fruit_network

SCHEMA="ccro.matrix.local-structural-fruit@1.0.0"


def _phase_fact(phase,positions,rows,receipt_sha,matrix_cycle,source_snapshot,participants):
    _need([r["position"] for r in rows]==positions and all(r["state"]=="EXECUTED_LOCAL_STRUCTURAL_OPERATION" and r["native_manifestation_verified"] is False for r in rows),"MATRIX_FRUIT_PHASE_NOT_EXECUTED")
    for r in rows:
        _need(_digest({k:v for k,v in r.items() if k!="position_receipt_sha256"})==r["position_receipt_sha256"],"MATRIX_FRUIT_PHASE_RECEIPT_DRIFT")
    observation={"schema":SCHEMA,"matrix_identity":IDENTITY,"cycle_id":matrix_cycle,"phase":phase,"positions":positions,"position_receipts":rows,"origin_receipt_sha256":receipt_sha,"source_snapshot_sha256":source_snapshot,"source_record_participants":participants,"participant_scope":"SOURCE_RECORDS_NOT_CAUSAL_PARENT_IDENTITIES","generation_parent_ids_verified":False,"scope":"OBSERVED_LOCAL_STRUCTURAL_OPERATIONS_ONLY","native_effect_verified":False,"causal_generation_verified":False}
    fact=make_fact("matrix-local-phase:"+_digest([matrix_cycle,phase]),_canonical(observation),"MATRIX-LOCAL-STRUCTURAL-PHASE")
    return fact


def record_initial_matrix_local_fruit(raw_state,*,fact_refs):
    """Execute 1–9 and append exactly one local fruit to a separate state copy."""
    original=snapshot_digest(raw_state)
    existing=_read_prior(raw_state)
    _need(not any(r["instance_id"]==IDENTITY for r in existing.values()),"MATRIX_LOCAL_FRUIT_ALREADY_RECORDED_USE_PREDECESSOR")
    identity=describe_matrix_sandhi_identity()
    _need(identity["identity"]==IDENTITY and identity["native_manifestation_verified"] is False,"MATRIX_FRUIT_IDENTITY_SCOPE")
    initial=run_matrix_initial_positions(raw_state,fact_refs=fact_refs)
    continuation=run_matrix_continuation(raw_state,fact_refs=fact_refs,initial_receipt=initial)
    _need(continuation["initial_receipt"]==initial and continuation["source_snapshot_sha256"]==original and continuation["cumulative_local_structural_positions"]==list(range(1,10)) and continuation["new_sandhi_registered"] is False,"MATRIX_FRUIT_PRIOR_SCOPE")
    cycle_id=_digest([IDENTITY,"LOCAL_STRUCTURAL_CYCLE_1_9",original,continuation["continuation_receipt_sha256"]])
    next_cycle_id=_digest([IDENTITY,"NEXT_LOCAL_CYCLE_10_18",cycle_id])
    # Local fruit poles describe the observed outcome, not the declared
    # Matrix/learning-machine poles, since no learning-machine action occurred.
    poles={"structuring":"PRESERVED_FPLR_RELATION_AND_RECONSTRUCTED_BYTES","manifesting":"OBSERVED_DUPLICATE_GUARD_AND_QUARANTINED_INTERPRETATION"}
    participants=deepcopy(initial["position_receipts"][0]["proof"]["opened_sources"])
    _need([p["source_id"] for p in participants]==["F1.E","F1.M"],"MATRIX_FRUIT_SOURCE_PARTICIPANTS")
    graph=create_nested_graph(IDENTITY,"macro","CCRO")
    groups=[("BEGINNING",list(range(1,4)),initial["position_receipts"],initial["pilot_receipt_sha256"]),
            ("MIDDLE",list(range(4,7)),continuation["position_receipts"][:3],continuation["continuation_receipt_sha256"]),
            ("END",list(range(7,10)),continuation["position_receipts"][3:],continuation["continuation_receipt_sha256"])]
    working=deepcopy(raw_state);phase_refs=[];previous=None
    for phase,positions,rows,receipt_sha in groups:
        fact=_phase_fact(phase,positions,rows,receipt_sha,cycle_id,original,participants)
        working["facts"].append(fact)
        phase_refs.append({"phase":phase,"evidence_fact_id":fact["id"],"evidence_sha256":fact["sha256"],"outcome":"OBSERVED","previous_evidence_fact_id":previous})
        previous=fact["id"]
    recorded=record_sandhi_fruit(graph,working,instance_id=IDENTITY,cycle_id=cycle_id,next_cycle_id=next_cycle_id,prior_fruit_id=None,fruit_poles=poles,phases=phase_refs)
    state=recorded["state"];fruit=recorded["receipt"]
    _need(recorded["appended"] is True and fruit["state"]=="COMPLETE_LOCAL_RECORD" and fruit["local_record_complete"] is True and fruit["external_execution_verified"] is False and fruit["canonical_promotion"] is False,"MATRIX_FRUIT_LOCAL_RECORD")
    _need(state["facts"][:-4]==raw_state["facts"] and len(state["facts"])==len(raw_state["facts"])+4,"MATRIX_FRUIT_RAW_PREFIX")
    _need({k:v for k,v in state.items() if k!="facts"}=={k:v for k,v in raw_state.items() if k!="facts"},"MATRIX_FRUIT_NONFACT_STATE_MUTATION")
    # Actual roundtrip/readback of the existing raw sequence, not persistence.
    reopened=json.loads(_canonical(state))
    recorded_snapshot=snapshot_digest(state)
    _need(snapshot_digest(reopened)==recorded_snapshot and _read_prior(reopened)[fruit["fruit_id"]]==fruit,"MATRIX_FRUIT_READBACK")
    network=project_fruit_network(reopened)
    _need(not any(fruit["fruit_id"] in (e["send"],e["receive"]) for e in network["edges"]),"MATRIX_FRUIT_UNPROVEN_ANCESTRY_EDGE")
    # The next cycle may consume this exact predecessor only; with zero actual
    # next-cycle observations it remains partial and creates no fruit.
    next_args={"instance_id":IDENTITY,"cycle_id":next_cycle_id,"next_cycle_id":_digest([IDENTITY,"FUTURE_LOCAL_CYCLE",next_cycle_id]),"fruit_poles":poles,"phases":[]}
    next_gate=assess_sandhi_fruit(graph,reopened,prior_fruit_id=fruit["fruit_id"],**next_args)
    _need(next_gate["state"]=="PARTIAL" and next_gate["local_record_complete"] is False and next_gate["prior_fruit_id"]==fruit["fruit_id"],"MATRIX_FRUIT_NEXT_GATE")
    rejected=False
    try:assess_sandhi_fruit(graph,reopened,prior_fruit_id=None,**next_args)
    except ValueError as exc:rejected=str(exc)=="Prior fruit is mandatory for known successor"
    _need(rejected and snapshot_digest(reopened)==recorded_snapshot and snapshot_digest(raw_state)==original,"MATRIX_FRUIT_READ_ONLY_NEXT_GATE")
    summary={"schema":SCHEMA,"matrix_identity":IDENTITY,"identity_review_sha256":identity["review_sha256"],"matrix_declared_poles":identity["poles"],"source_record_participants":participants,"participant_scope":"SOURCE_RECORDS_NOT_CAUSAL_PARENT_IDENTITIES","generation_parent_ids_verified":False,"learning_machine_effect_verified":False,"source_snapshot_sha256":original,"recorded_snapshot_sha256":recorded_snapshot,"initial_pilot_sha256":initial["pilot_receipt_sha256"],"continuation_pilot_sha256":continuation["continuation_receipt_sha256"],"fruit_id":fruit["fruit_id"],"fruit_record_sha256":fruit["record_sha256"],"cycle_id":cycle_id,"next_cycle_id":next_cycle_id,"phase_fact_refs":phase_refs,"appended_fact_count":4,"state":"COMPLETE_LOCAL_RECORD","local_readback_verified":True,"prior_local_cycle_state":"LACUNA_NO_PREDECESSOR_DEMONSTRATED","matrix_origin_state":"LACUNA","next_cycle_gate":{"state":"PARTIAL","prior_fruit_id":fruit["fruit_id"],"cycle_id":next_cycle_id,"missing_predecessor_rejected":True,"receipt_sha256":next_gate["record_sha256"],"execution_verified":False},"new_native_fruit_verified":False,"durable_commit":False,"sara_persisted":False,"causal_generation_verified":False,"canonical_promotion":False,"herdada":False,"raw_input_mutated":False}
    return {"state":state,"fruit_receipt":fruit,"summary":{**summary,"summary_sha256":_digest(summary)},"observed_timing":continuation["observed_timing"]}
