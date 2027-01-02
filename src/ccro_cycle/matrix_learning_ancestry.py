"""Declared discipline ancestry plus a bounded, prospective local source pilot.

The existing Matrix/Machine predate these observations. No historical genesis,
native owner attestation, individual FPLR certificate or authority is inferred.
"""
from copy import deepcopy
import json
from .matrix_cycles import (snapshot_digest,make_fact,_digest,_raw,
                            distill_four_layers,reconstruct_facts)
from .matrix_initial_pilot import _canonical,_need
from .genealogy_graph import load_genealogy_graph
from .regenerative_contract import describe_regenerative_contract
from .matrix_learning_pair_review import describe_matrix_learning_pair
from .nested_foundations import create_nested_graph
from .sandhi_fruit import record_sandhi_fruit,_read_prior
from .opposite_gate import assess_causal_record

SCHEMA="ccro.matrix-learning.declared-ancestral-source@1.0.0"
SOURCE="Sentinel_9fc3e8611b58819185e06993598c0ea1"
DATA="SANDHI-DATA"
CS="SANDHI-COMPUTER-SCIENCE-CANDIDATE"
PARENTS=(DATA,CS)
PHASES=("BEGINNING","MIDDLE","END")
REFS={DATA:("DF-F04","DF-P04","DF-L08","DF-R10"),
      CS:("DF-F02","DF-P09","DF-L14","DF-R03")}
ATTRS={DATA:"REPRESENTATION_PROVENANCE_AND_BYTE_FIDELITY",
       CS:"TYPED_EVENT_ORDER_DISTINCT_FROM_CAUSATION"}
SOURCE_BLOB="32684c02e5b8dd73bec3f350c5a5cf652614e289"
SOURCE_HEAD="a2f14caac05ea7167206a9df857a40004ac9a58d"


def describe_declared_ancestry():
    graph=load_genealogy_graph()
    nodes={n["id"]:n for n in graph["nodes"]}
    candidate=next(x for x in describe_regenerative_contract()["candidate_identities"]
                   if x["identity"]==DATA)
    pair=describe_matrix_learning_pair()
    children=[{"identity":p["identity"],"owner":p["owner"],
               "prior_attribute_record_sha256":p["attribute_predecessor_sha256"]}
              for p in pair["participants"]]
    parents=[]
    for identity,name,primary,poles in (
            (DATA,"Processamento de Dados",["DISCIPLINE-SRC-02","DISCIPLINE-SRC-03"],
             ["REPRESENTATION","PROVENANCE_AND_TRANSFORMATION"]),
            (CS,"Ciência da Computação",["DISCIPLINE-SRC-05","DISCIPLINE-SRC-06"],
             ["FORMAL_RELATION","BOUNDED_EXECUTION"])):
        typed=[]
        for kind,ref in zip(("FOUNDATION","PRINCIPLE","LAW","RULE"),REFS[identity]):
            n=nodes[ref]
            _need(n["kind"]==kind and n["status"]=="CANDIDATE","ANCESTRAL_FPLR_SOURCE")
            typed.append({"id":ref,"kind":kind,"record_sha256":_digest(n),
                          "source_record":deepcopy(n["source_record"]),
                          "scope":"HISTORICAL_DISCIPLINE_CANDIDATE_NOT_INDIVIDUAL_PROOF"})
        parents.append({"identity":identity,"label":name,
                        "identity_scope":"EXISTING_DATA_CANDIDATE" if identity==DATA else "NEW_NONCANONICAL_CS_REFERENCE",
                        "poles":poles,"phases":list(PHASES),"fplr":typed,
                        "primary_source_refs":[{"id":n,"record_sha256":_digest(nodes[n]),
                                                "url":nodes[n]["source_record"]["url"]}
                                               for n in primary],
                        "scope":"USER_DECLARED_CONSTITUTIONAL_ANCESTRAL_IDENTITY",
                        "actual_ancestral_fruit_id":None,"verified_historical_generation":False})
    body={"schema":SCHEMA,"source":{"message_id":SOURCE,"scope":"USER_DECLARATION_NOT_EXECUTION"},
          "prior_matrix_review_sha256":pair["matrix_identity_review_sha256"],
          "pair_ref":pair["pair_ref"],"source_graph":{"commit":SOURCE_HEAD,"blob":SOURCE_BLOB,
             "record_sha256":_digest(graph)},
          "legacy_data_candidate_sha256":_digest(candidate),"parents":parents,"children":children,
          "declared_links":[{"ancestor":p["identity"],"descendant":c["identity"],
             "kind":"DECLARED_CONSTITUTIONAL_ANCESTRY","temporal_generation":"LACUNA"}
             for p in parents for c in children],
          "engineering_identity_preserved":"SANDHI-ENG",
          "candidate_cross_preserved":"SANDHI-DATA-X-ENG",
          "new_attributes_require_proven_sandhi":True,"individual_fplr_inheritance":"LACUNA",
          "historical_generation_verified":False,"canonical_promotion":False}
    return {**body,"declaration_sha256":_digest(body)}


def _ref(fact):
    return {"fact_id":fact["id"],"sha256":fact["sha256"]}


def _source_claim(first,last):
    return {"pattern":"LINEAR","cause":_ref(first),"effect":_ref(last),
            "control":{"dependency":"ORDER_OF_THIS_LOCAL_SOURCE_REVIEW_ONLY"},
            "epistemic_state":"REAL","alternatives":["No historical causal generation inferred"],
            "grade":"ORDER_ONLY"}


def record_ancestral_source_pilots(state):
    """Actually execute two bounded source mechanisms and register their two local fruits."""
    before=snapshot_digest(state)
    _need(len(state["facts"])<=32 and len(_canonical(state))<=131072,"ANCESTRAL_PILOT_BOUND")
    declared=describe_declared_ancestry()
    working=deepcopy(state);proofs=[]
    _need(not any(r["instance_id"] in PARENTS for r in _read_prior(working).values()),
          "ANCESTRAL_SOURCE_ALREADY_RECORDED")
    for parent in declared["parents"]:
        identity=parent["identity"]
        # Exact typed historical source rows. These are not parent fruits.
        nodes=load_genealogy_graph()["nodes"]
        rows={r["id"]:r for r in nodes}
        facts=[]
        for v in parent["fplr"]:
            row=rows[v["id"]]
            _need(_digest(row)==v["record_sha256"],"ANCESTRAL_SOURCE_DRIFT")
            facts.append(make_fact("ancestor-source:"+_digest([identity,v["id"],v["record_sha256"]]),
                                   _canonical(row),"ANCESTRAL-SOURCE-RECORD"))
        _need(len({f["id"] for f in facts})==4,"ANCESTRAL_SOURCE_DUPLICATE")
        start=snapshot_digest(working)
        working["facts"].extend(facts)
        begin={"source_fplr_refs":[{"kind":r["kind"],"id":r["id"],**_ref(f)}
                                  for r,f in zip(parent["fplr"],facts)],
               "actual_source_record_count":4}
        if identity==DATA:
            distilled=distill_four_layers(facts);raw_hash=_digest(facts)
            restored=reconstruct_facts(distilled,expected_raw_snapshot_sha256=raw_hash)
            _need(restored=={f["id"]:_raw(f) for f in facts},"ANCESTRAL_DATA_RECONSTRUCTION")
            middle={"raw_snapshot_sha256":raw_hash,"reconstructed_count":len(restored),
                    "byte_identical":True}
            try:
                reconstruct_facts(distill_four_layers(facts[:-1]),expected_raw_snapshot_sha256=raw_hash)
            except ValueError:
                rejected=True
            else:
                rejected=False
            _need(rejected,"ANCESTRAL_DATA_OMISSION")
            end={"removed_source_rejected":True,"raw_pruned":False,
                 "semantic_truth_verified":False}
        else:
            good=_source_claim(facts[0],facts[-1])
            reverse=_source_claim(facts[-1],facts[0])
            same=_source_claim(facts[0],facts[0])
            measures=[assess_causal_record(working,c) for c in (good,reverse,same)]
            _need(measures[0]["valid"] is True and all(m["causal_verified"] is False for m in measures)
                  and all("FACTUAL_ORDER_REVERSED_OR_EQUAL" in m["findings"] for m in measures[1:]),
                  "ANCESTRAL_CS_ORDER_GUARD")
            middle={"forward_order_accepted":True,"causal_verified":False}
            end={"reverse_order_rejected":True,"equal_order_rejected":True,
                 "cases":3,"historical_genesis_verified":False}
        cycle=_digest([identity,start,declared["declaration_sha256"]])
        nxt=_digest([identity,"NEXT_PROSPECTIVE_SOURCE_CYCLE",cycle])
        phase_refs=[];prior=None
        for phase,observed in zip(PHASES,(begin,middle,end)):
            body={"schema":SCHEMA,"identity":identity,"phase":phase,"cycle_id":cycle,
                  "source_snapshot_sha256":start,"observation":observed,
                  "scope":"LOCAL_DISCIPLINE_MECHANISM_NOT_HISTORICAL_GENESIS"}
            fact=make_fact("ancestor-phase:"+_digest([identity,cycle,phase]),_canonical(body),
                           "ANCESTRAL-SOURCE-PHASE")
            working["facts"].append(fact)
            phase_refs.append({"phase":phase,"evidence_fact_id":fact["id"],"evidence_sha256":fact["sha256"],
                               "outcome":"OBSERVED","previous_evidence_fact_id":prior})
            prior=fact["id"]
        graph=create_nested_graph(identity,"meso","CCRO")
        result=record_sandhi_fruit(graph,working,instance_id=identity,cycle_id=cycle,next_cycle_id=nxt,
                                  prior_fruit_id=None,fruit_poles={"structuring":parent["poles"][0],
                                  "manifesting":parent["poles"][1]},phases=phase_refs)
        _need(result["appended"] is True,"ANCESTRAL_SOURCE_FRUIT_APPEND")
        working=result["state"];receipt=result["receipt"]
        proofs.append({"identity":identity,"fruit_id":receipt["fruit_id"],
                       "record_sha256":receipt["record_sha256"],"source_fplr":begin["source_fplr_refs"],
                       "phase_observations":[begin,middle,end],"attribute_candidate":ATTRS[identity],
                       "scope":"COMPLETE_LOCAL_SOURCE_RECORD_NOT_INDIVIDUAL_FPLR_CERTIFICATE"})
    reopened=json.loads(_canonical(working))
    _need(reopened["facts"][:len(state["facts"])]==state["facts"] and snapshot_digest(state)==before
          and snapshot_digest(reopened)==snapshot_digest(working),"ANCESTRAL_RAW_PREFIX")
    known=_read_prior(reopened)
    _need(all(known[p["fruit_id"]]["record_sha256"]==p["record_sha256"] for p in proofs),
          "ANCESTRAL_FRUIT_REOPEN")
    return {"state":working,"declaration":declared,"source_fruits":proofs,
            "source_snapshot_sha256":before,"recorded_snapshot_sha256":snapshot_digest(working),
            "scope":"PROSPECTIVE_LOCAL_SOURCE_REGISTRATION","durable_commit":False,"herdada":False}


def review_prospective_inheritance(original, recorded):
    """Only exact freshly verified source fruits can suggest new target attributes.
    Actual inheritance still requires individual source FPLR and target-owner proof.
    """
    result=record_ancestral_source_pilots(original)
    _need(recorded==result["state"],"ANCESTRAL_PROOF_MISSING_OR_CHANGED")
    children=result["declaration"]["children"]
    candidates=[{"target_identity":target["identity"],"prior_attribute_record_sha256":target["prior_attribute_record_sha256"],
                 "source_identity":p["identity"],"source_fruit_id":p["fruit_id"],
                 "source_record_sha256":p["record_sha256"],"source_fplr":p["source_fplr"],
                 "attribute":p["attribute_candidate"],"state":"SOURCE_LOCAL_RECORD_VERIFIED_TARGET_EFFECT_LACUNA"}
                for target in children for p in result["source_fruits"]]
    body={"schema":"ccro.matrix-learning.ancestral-attribute-review@1.0.0",
          "declaration_sha256":result["declaration"]["declaration_sha256"],
          "source_snapshot_sha256":result["recorded_snapshot_sha256"],
          "candidate_attributes":candidates,"attributes_added":False,"herdada":False,
          "canonical_promotion":False,"individual_fplr_inheritance":"LACUNA",
          "historical_generation_verified":False,"target_owner_effect":"NOT_EXECUTED"}
    return {**body,"review_sha256":_digest(body)}
