"""Continue the first matrix pilot through positions 4–9, local copy only.

Existing raw state and positions 1–3 receipt remain intact. A disposable
negative observation is an actual local guard exercise, not a past failure,
new canonical fact, native owner effect or proof of historical causation.
"""
from copy import deepcopy
from time import perf_counter_ns
from .matrix_cycles import (snapshot_digest,_digest,_raw,make_fact,distill_four_layers,
                            reconstruct_facts,capture_sandhi,quarantine_transmutation,compare_behavior)
from .matrix_initial_pilot import run_matrix_initial_positions,_position,_canonical,_need

SCHEMA="ccro.matrix.continuation-pilot@1.0.0"
GUARD="ccro_cycle.matrix_initial_pilot.run_matrix_initial_positions"
FAULT_CODE="PILOT_DISTINCT_SOURCE_FACTS"
MAX_FACTS=32
MAX_STATE_BYTES=49152


def _bounded(raw_state):
    digest=snapshot_digest(raw_state)
    _need(len(raw_state["facts"])<=MAX_FACTS and len(_canonical(raw_state))<=MAX_STATE_BYTES,"CONTINUATION_LOCAL_SCOPE_BOUND")
    return digest


def _negative(raw_state,refs):
    duplicate={**refs,"F1.M":refs["F1.E"]}
    try:
        run_matrix_initial_positions(raw_state,fact_refs=duplicate)
    except ValueError as exc:
        _need(str(exc)==FAULT_CODE,"CONTINUATION_UNEXPECTED_NEGATIVE_RESULT")
        return {"accepted":False,"reason":str(exc)}
    raise ValueError("CONTINUATION_DUPLICATE_GUARD_REGRESSION")


def run_matrix_continuation(raw_state,*,fact_refs,initial_receipt):
    """Execute the scoped six new operations; no external I/O or state commit."""
    before=_bounded(raw_state)
    # Position 4: re-open prior fruit projection; accept exact source relation,
    # not its empirical manifestation or universal truth.
    start=perf_counter_ns()
    prior=run_matrix_initial_positions(raw_state,fact_refs=fact_refs)
    elapsed=perf_counter_ns()-start
    _need(isinstance(initial_receipt,dict) and _digest(initial_receipt)==_digest(prior),"CONTINUATION_PRIOR_RECEIPT_MISMATCH")
    p3=prior["position_receipts"][2]
    p4=_position(4,"ACOLHIMENTO_NUTRITIVO",{"accepted_prior_receipt_sha256":prior["pilot_receipt_sha256"],"prior_relation_sha256":p3["proof"]["relation_sha256"],"preserved_snapshot_sha256":before,"acceptance_scope":"EXACT_LOCAL_PROJECTION_NOT_ASSERTION_OF_FRUIT","native_fruit_verified":False})
    # Position 5: real local counts and elapsed time. No invented reciprocity
    # score, cross-owner cost, or claim of general proportionality.
    facts={f["id"]:f for f in raw_state["facts"]}
    measures=[
        {"dimension":"intensity","value":len(prior["position_receipts"][1]["proof"]["resolved_links"]),"unit":"resolved_ORIENTS_edges","method":"count of actual prior position 2 links"},
        {"dimension":"depth","value":len(fact_refs),"unit":"distinct_source_FPLR_records","method":"count of validated source refs"},
        {"dimension":"cost","value":sum(len(_raw(facts[fid])) for fid in fact_refs.values()),"unit":"source_bytes","method":"decoded verified source facts"},
        {"dimension":"fruit","value":len(p3["proof"]["relation_projection"]["resolved_links"]),"unit":"candidate_relation_links","method":"count of actual position 3 projection links"},
    ]
    p5=_position(5,"PROPORCAO_HARMONICA",{"previous_receipt_sha256":p4["position_receipt_sha256"],"measurements":measures,"window":"SINGLE_LOCAL_PURE_REVALIDATION","external_proportionality_verified":False,"time_measurement_scope":"SEPARATE_OBSERVED_LOCAL_DURATION","timing_reproducible":False})
    # Position 6: reuse existing four-layer distillation retaining layer zero.
    distilled=distill_four_layers(raw_state["facts"])
    original_digest=_digest(raw_state["facts"])
    restored=reconstruct_facts(distilled,expected_raw_snapshot_sha256=original_digest)
    original={f["id"]:_raw(f) for f in raw_state["facts"]}
    _need(restored==original,"CONTINUATION_RAW_RECONSTRUCTION")
    p6=_position(6,"CONSOLIDACAO_PROFUNDIDADE",{"previous_receipt_sha256":p5["position_receipt_sha256"],"raw_facts_sha256":original_digest,"reconstructed_count":len(restored),"verified_byte_count":sum(len(b) for b in restored.values()),"byte_identical":True,"raw_pruned":False,"semantic_generalization_verified":False})
    # Position 7: deliberately attempt an invalid alias on a disposable request.
    negative=_negative(raw_state,fact_refs)
    observed={"scope":"DISPOSABLE_LOCAL_NEGATIVE_CASE","guard":GUARD,"violation":"DUPLICATE_SOURCE_BINDING","outcome":negative,"prior_receipt_sha256":prior["pilot_receipt_sha256"],"source_snapshot_sha256":before}
    p7=_position(7,"DISCERNIMENTO_LIMITE",{"previous_receipt_sha256":p6["position_receipt_sha256"],"negative_observation":observed,"observation_sha256":_digest(observed),"historical_defect_inferred":False})
    # Position 8: retain the actual negative observation in a separate candidate
    # copy, freeze only this local case and quarantine interpretation. Never
    # append to caller state, resume live cursor or claim external responsibility.
    working=deepcopy(raw_state)
    observation_id="matrix-pilot-negative:"+_digest(observed)
    signature=observation_id
    _need(all(f["id"]!=observation_id and f["tension_signature"]!=signature for f in working["facts"]),"CONTINUATION_OBSERVATION_COLLISION")
    working["facts"].append(make_fact(observation_id,_canonical(observed),signature))
    working["cursor"]={"position":7,"step_id":"matrix-continuation-disposable","offset":0}
    ticket=capture_sandhi(working,signature=signature,fault_id=observation_id)
    interpretation={"id":"matrix-pilot-interpretation:"+_digest(observed),"fact_id":observation_id,"interpretation":"Reject duplicate source binding through the existing distinct-fact guard; preserve the valid prior projection.","polarity":{"light":"Distinct source records were validated","shadow":"Alias attempt was rejected"},"supersedes":None}
    proposal=quarantine_transmutation(working,ticket,[interpretation],mechanism_id=GUARD)
    quarantined=proposal["candidate"]
    _need(quarantined["facts"]==working["facts"] and quarantined["facts"][:-1]==raw_state["facts"] and quarantined["interpretations"][:-1]==raw_state["interpretations"] and quarantined["links"][:-1]==raw_state["links"],"CONTINUATION_QUARANTINE_FIDELITY")
    p8=_position(8,"DISCIPLINA_TRANSMUTADORA",{"previous_receipt_sha256":p7["position_receipt_sha256"],"negative_fact_id":observation_id,"negative_fact_sha256":working["facts"][-1]["sha256"],"ticket_sha256":_digest(ticket),"candidate_sha256":proposal["candidate_sha256"],"candidate_scope":"DISPOSABLE_COPY_QUARANTINED","fidelity":True,"resume_state":"LACUNA_NO_DURABLE_RESPONSIBILITY_RECORD","live_cursor_advanced":False})
    # Position 9: compare known finite outcomes against the actual existing
    # guard. Oracle is explicit, not a fabricated legacy implementation.
    known_good={"accepted":True,"receipt_sha256":prior["pilot_receipt_sha256"]}
    known_bad={"accepted":False,"reason":FAULT_CODE}
    scenarios=[{"id":"valid-before","input":{"case":"valid"}},{"id":"duplicate","input":{"case":"duplicate"}},{"id":"duplicate-repeat","input":{"case":"duplicate"}},{"id":"valid-after","input":{"case":"valid"}}]
    def expected(case):return known_good if case["case"]=="valid" else known_bad
    def actual(case):
        if case["case"]=="duplicate":return _negative(raw_state,fact_refs)
        receipt=run_matrix_initial_positions(raw_state,fact_refs=fact_refs)
        return {"accepted":True,"receipt_sha256":receipt["pilot_receipt_sha256"]}
    behavior=compare_behavior(scenarios,expected,actual)
    _need(behavior["finite_equivalence_observed"] is True and behavior["matched"]==4,"CONTINUATION_GUARD_REGRESSION")
    p9=_position(9,"EFETIVACAO_TRANSMUTACAO",{"previous_receipt_sha256":p8["position_receipt_sha256"],"comparison_scope":"EXPECTED_FINITE_ORACLE_VS_EXISTING_GUARD","behavior":behavior,"existing_prevention_observed":True,"historical_defect_corrected":False,"new_native_fruit_verified":False,"durable_resume":False})
    _need(snapshot_digest(raw_state)==before,"CONTINUATION_RAW_MUTATION")
    body={"schema":SCHEMA,"matrix_identity":prior["matrix_identity"],"initial_receipt_sha256":prior["pilot_receipt_sha256"],"initial_receipt":deepcopy(prior),"source_snapshot_sha256":before,"position_receipts":[p4,p5,p6,p7,p8,p9],"executed_positions":list(range(4,10)),"cumulative_local_structural_positions":list(range(1,10)),"unexecuted_positions":list(range(10,28)),"unexecuted_state":"LACUNA","scope":"BOUNDED_LOCAL_STRUCTURAL_CONTINUATION_ONLY","raw_state_mutated":False,"new_sandhi_registered":False,"native_manifestation_verified":False,"causal_generation_verified":False,"canonical_promotion":False,"runtime_activation":False,"timing_is_observed_not_reproducible":True}
    receipt_sha=_digest(body)
    timing={"position":5,"dimension":"time","value":elapsed,"unit":"ns","method":"perf_counter_ns around prior local review","continuation_receipt_sha256":receipt_sha,"reproducible":False,"scope":"SINGLE_LOCAL_OBSERVATION"}
    return {**body,"continuation_receipt_sha256":receipt_sha,"observed_timing":{**timing,"measurement_sha256":_digest(timing)}}
