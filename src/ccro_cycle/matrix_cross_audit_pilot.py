"""Cumulative matrix II local source/continuity audit, positions 10–12.

Uses verified prior local operations, not native generated fruits. Existing
matrix, raw facts, authority and causal gaps remain intact. Timing is separate
from the deterministic structural receipt; old timing linkage is not attestation.
"""
from copy import deepcopy
from .matrix_cycles import snapshot_digest,_digest
from .matrix_27 import load_27_position_matrix
from .matrix_initial_pilot import _model_context,_need,_position
from .matrix_continuation_pilot import run_matrix_continuation
from .matrix_local_fruit import _phase_fact
from .sandhi_fruit import _read_prior,assess_sandhi_fruit
from .nested_foundations import create_nested_graph

SCHEMA="ccro.matrix.cross-audit-pilot@1.0.0"
SECOND_REFS=("F2.E","F2.M","P2.1","P2.2","L2.1","R2.1","R2.2","R2.3")


def _without_timing(receipt):
    return {k:v for k,v in receipt.items() if k!="observed_timing"}


def _timing_link(old,fresh,expected_receipt):
    _need(isinstance(old,dict) and set(old)==set(fresh),"CROSS_TIMING_SHAPE")
    # The prior timing may come from another process. Its exact value is not
    # reproducible, nor externally attested by a self-reported hash.
    steady={k:v for k,v in fresh.items() if k not in ("value","measurement_sha256")}
    _need({k:v for k,v in old.items() if k not in ("value","measurement_sha256")}==steady and type(old["value"]) is int and 0<=old["value"]<=2**63-1 and old["continuation_receipt_sha256"]==expected_receipt,"CROSS_TIMING_SCOPE")
    _need(_digest({k:v for k,v in old.items() if k!="measurement_sha256"})==old["measurement_sha256"],"CROSS_TIMING_HASH")


def _link(rows,a,b,kind):
    matches=[r for r in rows if (r["from"],r["to"],r["relation"],r["scope"],r["state"])==(a,b,kind,"INTERCYCLE","PROJETADO")]
    _need(len(matches)==1,"CROSS_TYPED_LINK_REQUIRED")
    return {"source":a,"target":b,"relation":kind,"record_sha256":_digest(matches[0]),"state":"PROJETADO"}


def _chain(fresh):
    initial=fresh["initial_receipt"]
    first=initial["position_receipts"]
    later=fresh["position_receipts"]
    all_rows=first+later
    _need([r["position"] for r in all_rows]==list(range(1,10)),"CROSS_PRIOR_CHAIN_ORDER")
    for r in all_rows:
        _need(_digest({k:v for k,v in r.items() if k!="position_receipt_sha256"})==r["position_receipt_sha256"],"CROSS_PRIOR_POSITION_DIGEST")
    for a,b in zip(all_rows,all_rows[1:]):
        if b["position"]==4:
            _need(b["proof"]["accepted_prior_receipt_sha256"]==initial["pilot_receipt_sha256"],"CROSS_PRIOR_CYCLE_BRIDGE")
        else:
            _need(b["proof"]["previous_receipt_sha256"]==a["position_receipt_sha256"],"CROSS_PRIOR_STEP_BRIDGE")
    return [r["position_receipt_sha256"] for r in all_rows]


def _open_registered_predecessor(recorded_state,prior_fruit_id,expected_recorded_snapshot_sha256):
    registered=snapshot_digest(recorded_state)
    _need(registered==expected_recorded_snapshot_sha256,"CROSS_REGISTERED_SNAPSHOT_MISMATCH")
    fruits=_read_prior(recorded_state)
    _need(isinstance(prior_fruit_id,str) and prior_fruit_id in fruits,"CROSS_REGISTERED_PREDECESSOR_REQUIRED")
    fruit=fruits[prior_fruit_id]
    _need(fruit["state"]=="COMPLETE_LOCAL_RECORD" and fruit["local_record_complete"] is True and fruit["external_execution_verified"] is False and fruit["prior_fruit_id"] is None,"CROSS_PREDECESSOR_SCOPE")
    suffix=[p["evidence_fact_id"] for p in fruit["phases"]]+[prior_fruit_id]
    _need(len(recorded_state["facts"])>=5 and [f["id"] for f in recorded_state["facts"][-4:]]==suffix,"CROSS_PREDECESSOR_SUFFIX_REQUIRED")
    base=deepcopy(recorded_state);base["facts"]=base["facts"][:-4]
    source=snapshot_digest(base)
    _need(not any(r["instance_id"]==fruit["instance_id"] for r in _read_prior(base).values()),"CROSS_PREDECESSOR_ROOT_SCOPE")
    return registered,source,fruit,base


def _bind_registered_predecessor(recorded_state,fruit,base_snapshot,fresh,identity):
    _need(fruit["instance_id"]==identity["identity"],"CROSS_MATRIX_PREDECESSOR_OWNER")
    cycle_id=_digest([identity["identity"],"LOCAL_STRUCTURAL_CYCLE_1_9",base_snapshot,fresh["continuation_receipt_sha256"]])
    next_cycle_id=_digest([identity["identity"],"NEXT_LOCAL_CYCLE_10_18",cycle_id])
    _need(fruit["cycle_id"]==cycle_id and fruit["next_cycle_id"]==next_cycle_id,"CROSS_PREDECESSOR_CYCLE_ID")
    poles={"structuring":"PRESERVED_FPLR_RELATION_AND_RECONSTRUCTED_BYTES","manifesting":"OBSERVED_DUPLICATE_GUARD_AND_QUARANTINED_INTERPRETATION"}
    initial=fresh["initial_receipt"]
    participants=deepcopy(initial["position_receipts"][0]["proof"]["opened_sources"])
    groups=[("BEGINNING",list(range(1,4)),initial["position_receipts"],initial["pilot_receipt_sha256"]),("MIDDLE",list(range(4,7)),fresh["position_receipts"][:3],fresh["continuation_receipt_sha256"]),("END",list(range(7,10)),fresh["position_receipts"][3:],fresh["continuation_receipt_sha256"])]
    expected=[_phase_fact(phase,positions,rows,receipt_sha,cycle_id,base_snapshot,participants) for phase,positions,rows,receipt_sha in groups]
    _need(recorded_state["facts"][-4:-1]==expected,"CROSS_PREDECESSOR_PHASE_BYTES_MISMATCH")
    working=deepcopy(recorded_state);working["facts"]=working["facts"][:-1]
    graph=create_nested_graph(identity["identity"],"macro","CCRO")
    expected_receipt=assess_sandhi_fruit(graph,working,instance_id=identity["identity"],cycle_id=cycle_id,next_cycle_id=next_cycle_id,prior_fruit_id=None,fruit_poles=poles,phases=fruit["phases"])
    _need(expected_receipt==fruit,"CROSS_PREDECESSOR_FRUIT_RECORD_DRIFT")
    return {"prior_fruit_id":fruit["fruit_id"],"fruit_record_sha256":fruit["record_sha256"],"prior_cycle_id":cycle_id,"next_cycle_id":next_cycle_id,"source_snapshot_sha256":base_snapshot,"registered_snapshot_sha256":snapshot_digest(recorded_state),"phase_bytes_verified":True,"scope":"COMPLETE_LOCAL_RECORD_NOT_NATIVE_OR_CAUSAL_PARENT"}


def run_matrix_cross_audit(recorded_state,*,fact_refs,continuation_receipt,prior_fruit_id,expected_recorded_snapshot_sha256):
    """Require the exact recorded local fruit before the next bounded audit."""
    registered,before,fruit,raw_state=_open_registered_predecessor(recorded_state,prior_fruit_id,expected_recorded_snapshot_sha256)
    _need(isinstance(continuation_receipt,dict) and isinstance(continuation_receipt.get("initial_receipt"),dict),"CROSS_PRIOR_REQUIRED")
    fresh=run_matrix_continuation(raw_state,fact_refs=fact_refs,initial_receipt=continuation_receipt["initial_receipt"])
    _need(_digest(_without_timing(continuation_receipt))==_digest(_without_timing(fresh)),"CROSS_PRIOR_RECOMPUTATION_MISMATCH")
    _timing_link(continuation_receipt.get("observed_timing"),fresh["observed_timing"],fresh["continuation_receipt_sha256"])
    identity,_,cycle,_,_=_model_context()
    predecessor=_bind_registered_predecessor(recorded_state,fruit,before,fresh,identity)
    refs={r["id"]:r for r in identity["cycles"][1]["fplr_refs"]}
    actual={r["id"]:r for field in ("foundations","principles","laws","rules") for r in cycle["cycles"][1][field]}
    _need(all(k in refs and k in actual and refs[k]["record_sha256"]==_digest(actual[k]) for k in SECOND_REFS),"CROSS_SECOND_CYCLE_SOURCE")
    def bind(keys):return [{"id":k,"kind":refs[k]["kind"],"record_sha256":refs[k]["record_sha256"]} for k in keys]
    # Position 10: actual two-way source lineage, not causal generation.
    connections=[]
    for a,b in (("F1.E","F2.E"),("F1.M","F2.M")):
        connections.extend([_link(cycle["relations"],a,b,"FEEDS_NEXT_CYCLE"),_link(cycle["relations"],b,a,"RETROACTIVE_REVIEW")])
    connections.append(_link(cycle["relations"],"P2.1","P1.1","RETROACTIVE_REVIEW"))
    matrix=load_27_position_matrix()
    crosses=[r for r in matrix["cross_fruits"] if r["id"]=="FRUIT-CROSS-BSVL"]
    _need(len(crosses)==1,"CROSS_CANDIDATE_IDENTITY")
    cross=crosses[0]
    owners={r["id"]:r for r in matrix["dual_nuclei"]}
    _need(cross["pair"]==["BRAHMA_SARASWATI","VISHNU_LAKSHMI"] and len(set(cross["source_fruits"]))==2 and cross["source_fruits"]==[owners[k]["fruit"]["id"] for k in cross["pair"]],"CROSS_SOURCE_FRUIT_IDENTITIES")
    sources=[{"id":owners[k]["fruit"]["id"],"nucleus":k,"record_sha256":_digest(owners[k]["fruit"]),"native_fruit_verified":False} for k in cross["pair"]]
    local_relation=fresh["initial_receipt"]["position_receipts"][2]["proof"]["relation_projection"]
    _need(local_relation["native_fruit_verified"] is False and local_relation["causal_generation_verified"] is False,"CROSS_NO_FALSE_NATIVE_PARENT")
    p10=_position(10,"ENRAIZAMENTO_SENTIDO",{"registered_predecessor":predecessor,"prior_continuation_sha256":fresh["continuation_receipt_sha256"],"next_foundations":bind(("F2.E","F2.M","P2.1")),"source_links":connections,"candidate_cross_fruit_ref":cross["id"],"candidate_cross_record_sha256":_digest(cross),"declared_source_fruits":sources,"prior_local_relation_sha256":_digest(local_relation),"actual_cross_fruit_state":"LACUNA","causal_generation_verified":False})
    # Position 11: recomputation verifies local counts; true cross-owner cost,
    # proportionality and consent require a separate native evidence path.
    local_measures=fresh["position_receipts"][1]["proof"]["measurements"]
    _need({r["dimension"] for r in local_measures}=={"intensity","depth","cost","fruit"} and len(local_measures)==4 and all(type(r["value"]) is int and r["value"]>=0 for r in local_measures),"CROSS_LOCAL_MEASURE_SCOPE")
    p11=_position(11,"RECIPROCIDADE_MENSURAVEL",{"previous_receipt_sha256":p10["position_receipt_sha256"],"governing_refs":bind(("F2.M","P2.2","L2.1","R2.2","R2.3")),"local_counts_recomputed":local_measures,"prior_timing_record_hash_shape_checked":True,"timing_equality_claim":False,"fresh_timing_scope":"SEPARATE_LOCAL_OBSERVATION","true_cross_measures_state":"LACUNA","reason":"Neither native source fruit is demonstrated. No cross-fruit measurement evidence is available.","neighbor_impact_verified":False,"external_proportion_verified":False})
    # Position 12: check ordered immutable local receipts and byte recovery on
    # a second independent local invocation. No owner agreement or durable life.
    chain=_chain(fresh)
    recovery=fresh["position_receipts"][2]["proof"]
    _need(recovery["byte_identical"] is True and recovery["raw_facts_sha256"]==_digest(raw_state["facts"]) and recovery["reconstructed_count"]==len(raw_state["facts"]),"CROSS_CONTINUITY_RECONSTRUCTION")
    _need(snapshot_digest(raw_state)==before and snapshot_digest(recorded_state)==registered,"CROSS_RAW_MUTATION")
    p12=_position(12,"CONTINUIDADE_ESTRUTURADA",{"previous_receipt_sha256":p11["position_receipt_sha256"],"governing_refs":bind(("R2.1","R2.3","L2.1")),"verified_prior_position_chain":chain,"raw_facts_sha256":recovery["raw_facts_sha256"],"deterministic_local_replay_matched":True,"prior_raw_reconstruction_rechecked":True,"runtime_continuity_state":"LACUNA","real_owner_consent_state":"LACUNA","durable_new_fruit_verified":False})
    body={"schema":SCHEMA,"matrix_identity":identity["identity"],"identity_review_sha256":identity["review_sha256"],"registered_predecessor":predecessor,"prior_receipt_sha256":fresh["continuation_receipt_sha256"],"source_snapshot_sha256":before,"position_receipts":[p10,p11,p12],"executed_positions":[10,11,12],"cumulative_local_structural_positions":list(range(1,13)),"unexecuted_positions":list(range(13,28)),"unexecuted_state":"LACUNA","scope":"BOUNDED_LOCAL_STRUCTURAL_CROSS_AUDIT_ONLY","new_sandhi_registered":False,"native_manifestation_verified":False,"causal_generation_verified":False,"canonical_promotion":False,"raw_state_mutated":False,"runtime_activation":False}
    receipt_sha=_digest(body)
    timing={"position":11,"scope":"FRESH_LOCAL_PRIOR_REVALIDATION_NOT_CROSS_FRUIT","dimension":"time","value":fresh["observed_timing"]["value"],"unit":"ns","cross_audit_receipt_sha256":receipt_sha,"reproducible":False}
    return {**body,"cross_audit_receipt_sha256":receipt_sha,"observed_timing":{**timing,"measurement_sha256":_digest(timing)}}
