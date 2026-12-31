"""22–24: exercise S4 on actual local index repair and its conflict boundary.

Only a caller-owned derived view is returned. This module cannot authorize a
runtime, mutate facts, or claim a full Sandhi. It uses observed repair results
to form declared local policy options; S4 remains the existing read-only gate.
"""
from copy import deepcopy
from .matrix_cycles import _digest,make_fact,snapshot_digest
from .matrix_initial_pilot import _position,_need,_canonical
from .sandhi_birth import repair_index,_index
from .matrix_audited_synthesis import run_audited_synthesis
from .mission_affinity import verify_combined_coverage
from .mirror_review import assess_s4_conflict

SCOPE="LOCAL_DERIVED_INDEX_ONLY"
SCHEMA="ccro.matrix.reciprocal-guard@1.0.0"


def review_index_candidate(saved,view,policy,*,source_ids):
    """Compute an index candidate and evaluate governing constraints against its actual result."""
    coverage=verify_combined_coverage(source_ids)
    before=snapshot_digest(saved)
    # The protected fruit was already verified by run_reciprocal_guard.
    # Policy/source hash must still match exactly; repair_index revalidates the raw source.
    raw=saved["facts"][:-4]
    result=repair_index(raw,view,policy,expected_facts_sha256=_digest(raw))
    correct=_index(raw)
    outcome=result["status"]
    valid=outcome in ("RECOVERED","UNCHANGED") and result.get("index")==correct
    held=outcome=="REVIEW_REQUIRED" and result.get("index") is None
    _need(valid or held,"RECIPROCAL_RESULT_UNKNOWN")
    action_id="index-review:"+_digest([before,view])
    # These are *derived observations in this local test*, not approvals from a person.
    decisions=[
        ("F3.E","ALLOW","Raw source hash unchanged; operation only derives an index"),
        ("P3.2","ALLOW" if valid else "REQUIRE_REVIEW",
         "Observed candidate equals complete source index" if valid else "Observed ambiguous or conflicting reference; no candidate index"),
        ("L3.3","ALLOW" if valid else "DENY",
         "Bounded reconstruction satisfied exact equality" if valid else "Quarantine: repair_index refused unsupported candidate"),
        ("R3.2","ALLOW" if valid else "REQUIRE_REVIEW",
         "Fidelity test, exact derived index equality" if valid else "Fidelity cannot be satisfied for this input"),
    ]
    temp=deepcopy(saved);options=[];evidence=[]
    for ref,decision,reason in decisions:
        value={"schema":"ccro.sandhi.s4-option@1.0.0","action_id":action_id,"scope":SCOPE,
               "policy_ref":ref,"decision":decision,"reason":reason,
               "observed_candidate_status":outcome,"candidate_result_sha256":_digest(result),
               "source_snapshot_sha256":before}
        fact=make_fact("matrix-s4:"+_digest(value),_canonical(value),SCHEMA)
        temp["facts"].append(fact);evidence.append({"id":fact["id"],"sha256":fact["sha256"]})
        options.append({"policy_ref":ref,"evidence":{"fact_id":fact["id"],"sha256":fact["sha256"]}})
    request={"action_id":action_id,"scope":SCOPE,"options":options,"checkpoint":deepcopy(saved["cursor"])}
    s4=assess_s4_conflict(temp,request)
    _need(not s4["action_authorized"] and s4["source_snapshot_sha256"]==snapshot_digest(temp),
          "RECIPROCAL_S4_AUTHORITY_DRIFT")
    if valid:
        _need(s4["status"]=="NO_DECLARED_CONFLICT" and not s4["pause_affected_operation"],
              "RECIPROCAL_VALID_REVIEW_REJECTED")
    else:
        _need(s4["status"]=="PAUSED_CONFLICT_OR_REVIEW" and s4["pause_affected_operation"],
              "RECIPROCAL_CONFLICT_IGNORED")
    _need(snapshot_digest(saved)==before,"RECIPROCAL_RAW_MUTATION")
    return {"scope":SCOPE,"source_snapshot_sha256":before,"coverage_count":coverage["source_count"],
            "candidate_state":outcome,"candidate_index":result["index"] if valid else None,
            "candidate_sha256":_digest(result),"s4":s4,"s4_evidence":evidence,
            "action_authorized":False,"durable_commit":False}


def run_reciprocal_guard(saved,*,source_ids,n07_root,**verification):
    """Continue 22–24 from a freshly reverified 19–21; compare positive, healthy and conflict paths."""
    before=snapshot_digest(saved)
    prior=run_audited_synthesis(saved,source_ids=source_ids,n07_root=n07_root,**verification)
    _need(prior["local_positions"]==list(range(1,22)) and prior["source_snapshot_sha256"]==before,
          "RECIPROCAL_PREDECESSOR")
    raw=saved["facts"][:-4]
    # The policy is deterministically reconstructed by the same existing owner method.
    from .sandhi_birth import _policy
    policy=_policy(raw);correct=_index(raw)
    dropped=deepcopy(correct);removed=raw[-2]["id"];del dropped[removed]
    ambiguous=deepcopy(dropped);del ambiguous[next(iter(ambiguous))]
    p22=_position(22,"MEASURE_BOUNDED_INDEX_RELATION",{
        "previous_receipt_sha256":prior["positions"][-1]["position_receipt_sha256"],
        "source_count":len(source_ids),"raw_fact_count":len(raw),
        "candidate_reference_count":len(correct),"reference_deficits":[0,1,2],
        "principles":["P3.1","P3.2"],"cost_scope":"FINITE_REFERENCE_COUNTS_NOT_NETWORK_LATENCY"})
    healthy=review_index_candidate(saved,correct,policy,source_ids=source_ids)
    recovered=review_index_candidate(saved,dropped,policy,source_ids=source_ids)
    held=review_index_candidate(saved,ambiguous,policy,source_ids=source_ids)
    _need(healthy["candidate_state"]=="UNCHANGED" and healthy["candidate_index"]==correct and
          recovered["candidate_state"]=="RECOVERED" and recovered["candidate_index"]==correct and
          held["candidate_state"]=="REVIEW_REQUIRED" and held["candidate_index"] is None,
          "RECIPROCAL_COMPARISON")
    p23=_position(23,"REVIEW_BOTH_POLARITIES_WITH_REAL_S4",{
        "previous_receipt_sha256":p22["position_receipt_sha256"],
        "healthy":healthy,"recovered":recovered,"held":held,"law_refs":["L3.1","L3.3"]})
    # Re-evaluate the quarantined and the recovered projections. Their status
    # must be stable; no retry may silently promote an unresolved candidate.
    held_again=review_index_candidate(saved,ambiguous,policy,source_ids=source_ids)
    recovered_again=review_index_candidate(saved,dropped,policy,source_ids=source_ids)
    _need(held_again==held and recovered_again==recovered and snapshot_digest(saved)==before,
          "RECIPROCAL_REPEAT_DRIFT")
    p24=_position(24,"MANIFEST_CONFLICT_QUARANTINE_AND_EXACT_RECONSTRUCTION",{
        "previous_receipt_sha256":p23["position_receipt_sha256"],
        "rule_refs":["R3.1","R3.2"],"protected_source_sha256":before,
        "preventive":"S4_PAUSED_AMBIGUOUS_DERIVED_INDEX",
        "generative":"EXACT_INDEX_RESTORED_AND_REVIEWED_WITH_NO_DECLARED_CONFLICT",
        "affected_operation_only":True,"repeated_cases_equal":True,
        "action_authorized":False,"raw_mutated":False})
    body={"schema":SCHEMA,"parent_fruit":prior["parent_fruit"],"source_snapshot_sha256":before,
          "prior_receipt_sha256":prior["receipt_sha256"],"positions":prior["positions"]+[p22,p23,p24],
          "local_positions":list(range(1,25)),"open_positions":[25,26,27],
          "source_export_lacuna":prior["source_export_lacuna"],
          "scope":SCOPE,"native_manifestation_verified":False,"new_sandhi_registered":False,
          "herdada":False,"durable_commit":False,"canonical_promotion":False}
    return {**body,"receipt_sha256":_digest(body)}
