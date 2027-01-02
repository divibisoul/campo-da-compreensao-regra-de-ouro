"""19–21: actual local audit of the inherited protected index mechanism.

The new review couples the *existing* verified protected cycle to the complete
mission source set; it does not claim execution of all user directives, external
authority, native learning, durable commits or a third completed Sandhi.
"""
from copy import deepcopy
from .matrix_cycles import _digest,snapshot_digest
from .matrix_initial_pilot import _position,_need
from .sandhi_birth import reopen_protected_cycle,repair_index,_index,_challenge
from .cc2_ro2_gate import preflight
from .mission_affinity import load_affinity_view,assess_affinity_view,verify_combined_coverage

def apply_audited_index_repair(saved, view, *, source_ids, n07_root, **verification):
    """Fail closed before touching the protected mechanism if one source is omitted."""
    before=snapshot_digest(saved)
    preflight(saved, anchor=before)
    coverage=verify_combined_coverage(source_ids)
    verified=reopen_protected_cycle(saved,n07_root=n07_root,**verification)
    raw=verified["state"]["facts"][:-4]
    policy=verified["positions"][1]["proof"]["policy"]
    result=repair_index(raw,view,policy,expected_facts_sha256=policy["facts_sha256"])
    _need(snapshot_digest(saved)==before,"AUDITED_REPAIR_RAW_MUTATION")
    return {"result":result,"coverage":coverage,"protected_fruit":verified["summary"]["fruit"],
            "source_snapshot_sha256":before,"scope":"LOCAL_DERIVED_INDEX_ONLY_NOT_GLOBAL_EXECUTION"}

def run_audited_synthesis(saved,*,source_ids,n07_root,**verification):
    before=snapshot_digest(saved)
    preflight(saved, anchor=before)
    coverage=verify_combined_coverage(source_ids)
    reopened=reopen_protected_cycle(saved,n07_root=n07_root,**verification)
    summary=reopened["summary"]
    _need(summary["local_positions"]==list(range(1,19)) and summary["open_positions"]==list(range(19,28)),
          "AUDITED_PREDECESSOR_SCOPE")
    raw=reopened["state"]["facts"][:-4]
    policy=reopened["positions"][1]["proof"]["policy"]
    # Exercise the actual inherited repair policy before position 19.
    trial=_challenge(raw,policy)
    _need(trial==summary["trial"] and trial["mutant_policy_rejected"]
          and trial["healthy_unchanged"] and trial["ambiguous_held"]==3
          and snapshot_digest(saved)==before,"RO2_REPAIR_POLICY_DRIFT")
    correct=_index(raw)
    trimmed=deepcopy(correct)
    removed=raw[-2]["id"];del trimmed[removed]
    p19=_position(19,"REOPEN_PROTECTED_MATRIX_AND_ALL_DIRECTIVE_SOURCES",{
        "parent_fruit":summary["fruit"],"parent_record_sha256":summary["record_sha256"],
        "structural_scope":"PROTECTED_INDEX_CYCLE_LOCAL",
        "foundational_refs":["F3.E","F3.M"],"source_count":coverage["source_count"],
        "source_refs_sha256":_digest(coverage["source_ids"]),
        "source_export_lacuna":coverage["source_export_lacuna"],"raw_snapshot_sha256":before})
    # Both the missing original directive and a damaged derived index must
    # be handled: no mutation, no false completion, preserve the healthy case.
    try:verify_combined_coverage(source_ids[:-1])
    except ValueError as exc:
        _need(str(exc)=="AFFINITY_INCOMPLETE_SINGLE_MISSION","AUDITED_UNEXPECTED_REJECTION")
    else:raise ValueError("AUDITED_MISSING_DIRECTIVE_ACCEPTED")
    recovered=repair_index(raw,trimmed,policy,expected_facts_sha256=policy["facts_sha256"])
    _need(recovered.get("restored_ref")==removed and recovered["index"]==correct,
          "AUDITED_RECOVERY_FAILED")
    ambiguous=deepcopy(trimmed);del ambiguous[next(iter(ambiguous))]
    held=repair_index(raw,ambiguous,policy,expected_facts_sha256=policy["facts_sha256"])
    _need(held["status"]=="REVIEW_REQUIRED" and held["index"] is None,"AUDITED_UNSUPPORTED_REPAIR")
    same=repair_index(raw,correct,policy,expected_facts_sha256=policy["facts_sha256"])
    _need(same=={"status":"UNCHANGED","index":correct},"AUDITED_HEALTHY_OVERREACH")
    p20=_position(20,"ABSORB_POSITIVE_AND_NEGATIVE_CASES_BEFORE_REPAIR",{
        "previous_receipt_sha256":p19["position_receipt_sha256"],"principles":["P3.1","P3.2"],
        "missing_directive_rejected":True,"one_reference_restored":removed,
        "ambiguous_held":True,"healthy_unchanged":True,"raw_preserved":True})
    # Actual repeat through the new combined guard, not fabricated next fruit.
    acted=apply_audited_index_repair(saved,trimmed,source_ids=source_ids,n07_root=n07_root,**verification)
    _need(acted["result"]==recovered and acted["protected_fruit"]==summary["fruit"] and
          snapshot_digest(saved)==before,"AUDITED_GUARD_INCONSISTENCY")
    p21=_position(21,"MANIFEST_BOUNDED_AUDITED_REPAIR",{
        "previous_receipt_sha256":p20["position_receipt_sha256"],
        "laws":["L3.1","L3.3"],"rules":["R3.1","R3.2"],
        "preventive":"MISSING_DIRECTIVE_REJECTED_AND_AMBIGUOUS_INDEX_HELD",
        "generative":"EXACT_DERIVED_REFERENCE_RESTORED_USING_COMPLETE_SOURCE_REVIEW",
        "result_index_sha256":_digest(recovered["index"]),"raw_mutated":False,
        "source_count":coverage["source_count"]})
    body={"schema":"ccro.matrix.audited-synthesis@1.0.0","parent_fruit":summary["fruit"],
          "source_snapshot_sha256":before,"positions":[p19,p20,p21],
          "local_positions":list(range(1,22)),"open_positions":list(range(22,28)),
          "source_set_verified":True,"source_export_lacuna":coverage["source_export_lacuna"],
          "scope":"LOCAL_AUDITED_DERIVED_INDEX_RECOVERY",
          "new_sandhi_registered":False,"native_manifestation_verified":False,
          "herdada":False,"durable_commit":False,"canonical_promotion":False}
    return {**body,"receipt_sha256":_digest(body)}
