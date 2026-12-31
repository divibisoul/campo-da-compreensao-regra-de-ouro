"""25–27: self-audit and registered third local Matrix fruit.

This operates over a caller-owned copy of the same local evidence and the
existing protected cycle. It is not a durable ledger, a native learning effect,
nor authority to inherit a new capability outside the tested index scope.
"""
from copy import deepcopy
import json
from .matrix_cycles import _digest,_raw,make_fact,snapshot_digest,distill_four_layers,reconstruct_facts
from .matrix_initial_pilot import _canonical,_need,_position
from .matrix_learning_pair_review import IDENTITY,PHASES
from .matrix_reciprocal_guard import run_reciprocal_guard,review_index_candidate
from .sandhi_birth import _index,_policy
from .sandhi_fruit import _read_prior,record_sandhi_fruit
from .sandhi_relations import project_fruit_network
from .nested_foundations import create_nested_graph
from .mission_affinity import assess_genealogy_audit,load_genealogy_audit,verify_combined_coverage

SCHEMA="ccro.matrix.local-third-cycle@1.0.0"

def _rejected(call,expected):
    try:call()
    except ValueError as exc:
        _need(expected in str(exc),"THIRD_UNEXPECTED_REJECTION")
    else:raise ValueError("THIRD_VACCINE_MUTATION_ACCEPTED")
    return expected

def record_third_local_cycle(saved,*,source_ids,n07_root,**verification):
    before=snapshot_digest(saved)
    prior=run_reciprocal_guard(saved,source_ids=source_ids,n07_root=n07_root,**verification)
    _need(prior["local_positions"]==list(range(1,25)) and prior["source_snapshot_sha256"]==before,
          "THIRD_PRIOR_SCOPE")
    records=_read_prior(saved);parent=records[prior["parent_fruit"]]
    grandfather=records[parent["prior_fruit_id"]]
    _need(parent["instance_id"]==grandfather["instance_id"]==IDENTITY and parent["cycle_id"]==grandfather["next_cycle_id"],
          "THIRD_CAUSAL_PRECEDENCE")
    # 25: CC×CC examines the full saved source and rejects a forged distillation.
    distilled=distill_four_layers(saved["facts"])
    restored=reconstruct_facts(distilled,expected_raw_snapshot_sha256=distilled["raw_snapshot_sha256"])
    _need(restored=={f["id"]:_raw(f) for f in saved["facts"]},"THIRD_RAW_RECONSTRUCTION")
    altered=deepcopy(distilled)
    altered["layers"][1]["records"][0]["scope"]="UNSUPPORTED_CAUSAL_CLAIM"
    _rejected(lambda:reconstruct_facts(altered,expected_raw_snapshot_sha256=distilled["raw_snapshot_sha256"]),
              "Distillation changed")
    p25=_position(25,"REEXAMINE_THE_SOURCE_AND_THE_AUDIT",{
        "previous_receipt_sha256":prior["positions"][-1]["position_receipt_sha256"],
        "foundation_refs":["F3.E","F3.M"],"source_snapshot_sha256":before,
        "raw_fact_count":len(restored),"exact_reconstruction_sha256":distilled["raw_snapshot_sha256"],
        "forged_pattern_scope_rejected":True,"raw_pruned":False,"semantic_generalization":False})
    # 26: RO×RO verifies the vaccine itself against source loss, forged kinship,
    # policy drift, and a conflicting derived digest; healthy state remains.
    raw=saved["facts"][:-4];policy=_policy(raw);correct=_index(raw)
    bad_view=deepcopy(correct);key=next(iter(bad_view))
    bad_view[key]=("0" if bad_view[key][0]!="0" else "1")+bad_view[key][1:]
    denied=review_index_candidate(saved,bad_view,policy,source_ids=source_ids)
    _need(denied["candidate_index"] is None and denied["s4"]["pause_affected_operation"],
          "THIRD_CONFLICT_VACCINE_FAILED")
    changed=deepcopy(policy);changed["max_omissions"]=2
    negative=[
        _rejected(lambda:verify_combined_coverage(source_ids[:-1]),"AFFINITY_INCOMPLETE_SINGLE_MISSION"),
        _rejected(lambda:review_index_candidate(saved,correct,changed,source_ids=source_ids),"BIRTH_POLICY_DRIFT"),
    ]
    g=load_genealogy_audit();g["records"][0]["herdada"]=True
    negative.append(_rejected(lambda:assess_genealogy_audit(g),"NO_FALSE_HERITAGE"))
    g=load_genealogy_audit();g["records"][0]["relations"]["ancestral"]["refs"]=[g["records"][0]["fruit_id"]]
    negative.append(_rejected(lambda:assess_genealogy_audit(g),"DANGLING_OR_SELF_CAUSE"))
    healthy=review_index_candidate(saved,correct,policy,source_ids=source_ids)
    _need(healthy["candidate_state"]=="UNCHANGED" and healthy["candidate_index"]==correct and snapshot_digest(saved)==before,
          "THIRD_HEALTHY_VACCINE_OVERREACH")
    p26=_position(26,"VACCINE_OF_THE_VACCINE_LOCAL_NEGATIVE_CASES",{
        "previous_receipt_sha256":p25["position_receipt_sha256"],"principles":["P3.1","P3.2"],
        "law_refs":["L3.1","L3.3"],"rule_refs":["R3.1","R3.2"],"negative_cases":negative,
        "corrupted_index_held":True,"held_review_sha256":_digest(denied),
        "healthy_unchanged":True,"healthy_review_sha256":_digest(healthy),"raw_unchanged":True})
    # 27: feedback over both previous local fruit records, preserving their bytes.
    # The prospective next cycle is reserved by the existing fruit registry.
    prior_network=project_fruit_network(saved)
    pair_edges=[e for e in prior_network["edges"] if set((e["send"],e["receive"]))=={grandfather["fruit_id"],parent["fruit_id"]}]
    _need({e["temporal_view"] for e in pair_edges}=={"ANCESTOR","DESCENDANT"},"THIRD_PRIOR_RECIPROCITY")
    p27=_position(27,"RETROACTIVE_REVIEW_AND_RESERVE_NEXT_LOCAL_CYCLE",{
        "previous_receipt_sha256":p26["position_receipt_sha256"],"rule_refs":["R3.2","R3.3"],
        "feedback":[{"fruit_id":grandfather["fruit_id"],"record_sha256":grandfather["record_sha256"],"positions":list(range(1,10))},
                    {"fruit_id":parent["fruit_id"],"record_sha256":parent["record_sha256"],"positions":list(range(10,19))}],
        "new_degree_scope":"NEXT_LOCAL_CYCLE_RESERVATION_NOT_NEW_EXECUTION","feedback_scope":"LOCAL_EXISTING_RECORDS_ONLY",
        "raw_mutated":False,"source_export_lacuna":prior["source_export_lacuna"]})
    positions=prior["positions"]+[p25,p26,p27]
    _need([p["position"] for p in positions]==list(range(19,28)),"THIRD_POSITION_ORDER")
    working=deepcopy(saved);phase_refs=[];previous=None
    cycle=parent["next_cycle_id"];nxt=_digest([IDENTITY,cycle,"NEXT_CYCLE_BEGINNING_1_PRIME"])
    for phase,receipts in zip(PHASES,(positions[:3],positions[3:6],positions[6:]),strict=True):
        # Retain content-bound actual local receipts; avoid invented time or authority.
        payload={"schema":SCHEMA,"instance_id":IDENTITY,"cycle_id":cycle,"phase":phase,
                 "prior_fruit_id":parent["fruit_id"],"source_snapshot_sha256":before,
                 "positions":[p["position"] for p in receipts],
                 "position_receipts":[p["position_receipt_sha256"] for p in receipts],
                 "scope":"LOCAL_EXECUTED_STRUCTURAL_OPERATIONS"}
        fact=make_fact("third-phase:"+_digest(payload),_canonical(payload),SCHEMA)
        working["facts"].append(fact)
        phase_refs.append({"phase":phase,"outcome":"OBSERVED","evidence_fact_id":fact["id"],
                           "evidence_sha256":fact["sha256"],"previous_evidence_fact_id":previous})
        previous=fact["id"]
    result=record_sandhi_fruit(create_nested_graph(IDENTITY,"macro","CCRO"),working,
        instance_id=IDENTITY,cycle_id=cycle,next_cycle_id=nxt,prior_fruit_id=parent["fruit_id"],phases=phase_refs,
        fruit_poles={"structuring":"PRESERVE_FACTS_AND_QUARANTINE_CONFLICT",
                     "manifesting":"AUDITED_INDEX_RECOVERY_AND_RECURSIVE_VACCINE"})
    final=json.loads(_canonical(result["state"]));fruit=result["receipt"]
    _need(result["appended"] and final["facts"][:-4]==saved["facts"] and snapshot_digest(saved)==before
          and _read_prior(final)[fruit["fruit_id"]]==fruit,"THIRD_REGISTER_REOPEN")
    edges=project_fruit_network(final)["edges"]
    own=[e for e in edges if set((e["send"],e["receive"]))=={parent["fruit_id"],fruit["fruit_id"]}]
    _need({e["temporal_view"] for e in own}=={"ANCESTOR","DESCENDANT"},"THIRD_RECIPROCITY")
    _need(all(_read_prior(final)[i]==records[i] for i in records),"THIRD_PRIOR_REWRITE")
    body={"schema":SCHEMA,"parent":parent["fruit_id"],"grandparent":grandfather["fruit_id"],
          "fruit_id":fruit["fruit_id"],"record_sha256":fruit["record_sha256"],"source_snapshot_sha256":before,
          "registered_snapshot_sha256":snapshot_digest(final),"phase_refs":phase_refs,
          "local_positions":list(range(1,28)),"native_positions_verified":0,"new_sandhi_registered":True,
          "next_cycle_id":nxt,"next_cycle_executed":False,"prior_facts_preserved":True,"reopened":True,
          "source_export_lacuna":prior["source_export_lacuna"],"lateral_cohort":"LACUNA",
          "mctr_scope":"LOCAL_POSITIONS_OBSERVED_NOT_COMPLETE_NATIVE_MCTR_GATE",
          "mctr_observations":[
              {"stage":"Recuperação","position":19,"receipt_sha256":positions[0]["position_receipt_sha256"]},
              {"stage":"Acolhimento Triuno","position":20,"receipt_sha256":positions[1]["position_receipt_sha256"]},
              {"stage":"Investigação Relacional","position":22,"receipt_sha256":positions[3]["position_receipt_sha256"]},
              {"stage":"Aplicação da RO","position":23,"receipt_sha256":positions[4]["position_receipt_sha256"]},
              {"stage":"Manifestação Triuna","position":24,"receipt_sha256":positions[5]["position_receipt_sha256"]},
              {"stage":"Frutificação","fruit_id":fruit["fruit_id"],"record_sha256":fruit["record_sha256"]},
              {"stage":"Validação","position":25,"receipt_sha256":positions[6]["position_receipt_sha256"]},
              {"stage":"Vacina Recursiva","position":26,"receipt_sha256":positions[7]["position_receipt_sha256"]},
              {"stage":"Retroalimentação","position":27,"receipt_sha256":positions[8]["position_receipt_sha256"]}],
          "scope":"LOCAL_DERIVED_INDEX_THIRD_CYCLE","durable_commit":False,"herdada":False,
          "native_manifestation_verified":False,"canonical_promotion":False}
    return {"state":final,"summary":{**body,"summary_sha256":_digest(body)},"positions":positions}
