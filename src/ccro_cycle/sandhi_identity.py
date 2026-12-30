"""Additive identity of an observed Sandhi; storage remains the caller's ledger.

A registration describes an already validated fruit, never creates/replays it.
Unknown participants, promotions and runtime proof remain explicit gaps.
"""
from __future__ import annotations
import base64
from copy import deepcopy
import json
from .matrix_cycles import snapshot_digest, load_cycle_foundations
from .sandhi_fruit import _digest, _read_prior
from .sandhi_relations import project_fruit_network, trace_fruit_network
from .sandhi_network import verify_domain_trace
from .nested_foundations import create_nested_graph

SCHEMA="ccro.sandhi.identity-registration@1.0.0"
POLICY="SANDHI-IDENTITY-REGISTRATION/1"
SOURCE={"message_id":"Sentinel_41105ec456088191953e3b9ca28ada9a",
        "sha256":"ca786fa550edf011e06c82fd985c14ece7498a66cee306f20be313f999412d65",
        "path":"docs/progress/2026-12-30-1922/identidade-sandhi-diretriz-integral.txt"}
OWNERS={*(f"N0{i}" for i in range(1,8)),"SARA","CCRO","JEV"}
IDENTITY_FPLR={"scope":"REGISTRATION_POLICY",
    "foundations":[{"id":POLICY+"/F","definition":"A manifest relation has the identity of its fruit, not a new identity for its record."}],
    "principles":[{"id":POLICY+"/P","definition":"Preserve each pole, observed evidence and provenance; missing proof remains a gap."}],
    "laws":[{"id":POLICY+"/L","definition":"Record each validated fruit once in existing SOUL memory; identity equals the immutable fruit identifier."}],
    "rules":[{"id":POLICY+"/R","definition":"Derive a versioned registration from immutable fruit/phase bytes; if metadata fails, retain the observed fruit and mark registration pending without repeating effect."}]}

def _gap(reason):
    return {"state":"LACUNA","reason":reason}

def _record(state,receipt,owner,domain_events):
    if owner not in OWNERS or not isinstance(receipt,dict):
        raise ValueError("INVALID_IDENTITY_OWNER")
    snapshot_digest(state)
    fruit=receipt.get("fruit_id")
    records=_read_prior(state)
    if not isinstance(fruit,str) or records.get(fruit)!=receipt or receipt["instance_id"]!=owner.lower():
        raise ValueError("IDENTITY_FRUIT_MISMATCH")
    # Always reconstruct the same historical prefix, even when later facts exist.
    index=next(i for i,f in enumerate(state["facts"]) if f["id"]==fruit)
    prefix=deepcopy(state);prefix["facts"]=prefix["facts"][:index+1]
    # Interpretations/links/cursor are caller views, not part of original factual identity.
    # Existing SARA raw-state wrapper leaves them unchanged; no rollback mutation.
    facts={f["id"]:f for f in prefix["facts"]}
    proof=[{"fact_id":p["evidence_fact_id"],"sha256":p["evidence_sha256"],"phase":p["phase"],"outcome":p["outcome"]} for p in receipt["phases"]]
    refs=set(receipt["fplr_refs"])
    model=load_cycle_foundations()
    typed={kind:[v["id"] for c in model["cycles"] for v in c[kind] if v["id"] in refs]
           for kind in ("foundations","principles","laws","rules")}
    if set(x for values in typed.values() for x in values)!=refs or not all(typed.values()):
        raise ValueError("IDENTITY_UNRESOLVED_FPLR")
    network=project_fruit_network(prefix)
    trace=trace_fruit_network(prefix,seed_fruit_id=fruit,foundation_refs=list(dict.fromkeys(receipt["foundation_refs"])),max_visits=128,max_edges=1024)
    partner=_gap("NO_VERIFIED_RUNTIME_PARTNER_IN_OWNER_OBSERVATION")
    triune=_gap("NO_NATIVE_TRIUNE_CHECK_RECEIPT")
    cases={k:_gap("NO_REGISTERED_TYPED_CASE_AT_FRUIT_CREATION") for k in ("preventive","generative")}
    if domain_events is not None:
        graph=create_nested_graph(receipt["instance_id"],"MESO",owner)
        checked=verify_domain_trace(graph,prefix,domain_events)
        if not checked["local_record_complete"] or domain_events[-1]["fruit_id"]!=fruit:
            raise ValueError("IDENTITY_RECOVERY_TRACE_MISMATCH")
        payloads=[json.loads(base64.b64decode(facts[p["fact_id"]]["raw_b64"],validate=True)) for p in proof]
        if [p.get("kind") for p in payloads]!=["SPANDA_PULSE","DHARMA_CHECK","SANDHI_COMMIT"] or payloads[1]["proof"].get("checks")!=domain_events[1]["checks"] or payloads[1]["proof"].get("authenticated_correction") is not True:
            raise ValueError("IDENTITY_RECOVERY_CHECK_MISMATCH")
        raw=base64.b64decode(payloads[1]["proof"]["request"]["body_b64"],validate=True)
        request=payloads[1]["proof"]["request"]
        from hashlib import sha256
        control=json.loads(raw)
        if sha256(raw).hexdigest()!=request["sha256"] or control.get("origin") not in OWNERS or control.get("target")!=owner:
            raise ValueError("IDENTITY_RECOVERY_PARTNER_MISMATCH")
        partner={"state":"REAL_LOCAL_RECORD","id":control["origin"],"owner":owner,"scope":"NATIVE_AUTHENTICATION_RECORDED_NOT_INDEPENDENTLY_ATTESTED","evidence_fact_id":proof[1]["fact_id"]}
        triune={"state":"REAL_LOCAL_RECORD","checks":deepcopy(domain_events[1]["checks"]),"domain_trace_sha256":checked["domain_trace_sha256"],"scope":"NATIVE_RECORDED_RECOVERY_ONLY"}
    scopes={"E0":{"state":"REAL_LOCAL_RECORD","scope":"FRUIT_AND_PHASE_IDENTITY","ref":fruit},
            "E1":{"state":"REAL_LOCAL_RECORD","scope":"LOCAL_RECEIPT_OWNER_AND_TYPED_INHERITED_CONSTITUTION","ref":receipt["record_sha256"]},
            "E2":_gap("EXACT_OWNER_HEAD_AND_EXECUTED_TEST_ARTIFACT_NOT_BOUND"),
            "E3":_gap("SHADOW_CANARY_NOT_ATTESTED"),
            "E4":_gap("ACTIVE_ENVIRONMENT_NOT_ATTESTED"),
            "E5":_gap("REVERSAL_AND_ACCEPTANCE_NOT_ATTESTED")}
    return {"schema":SCHEMA,"policy":POLICY,"source":deepcopy(SOURCE),"identity_id":fruit,
            "identity_kind":"MANIFESTED_RELATION_IDENTITY","version":1,"previous_registration_sha256":None,
            "owner":owner,"partner":partner,"identity_fplr":deepcopy(IDENTITY_FPLR),
            "fruit_fplr":{"scope":"INHERITED_TYPED_CONSTITUTION_NOT_OPERATION_SPECIFIC",**typed},
            "operation_fplr":_gap("OWNER_SPECIFIC_FPLR_NOT_BOUND"),
            "fruit_poles":deepcopy(receipt["fruit_poles"]),"phases":proof,
            "fruit_fact_sha256":facts[fruit]["sha256"],"receipt_sha256":receipt["record_sha256"],
            "fact_prefix_sha256":_digest([(f["id"],f["sha256"]) for f in prefix["facts"]]),
            "genealogy":{"prior_fruit_id":receipt["prior_fruit_id"],"next_cycle_id":receipt["next_cycle_id"],
                         "instance_id":receipt["instance_id"],"cycle_id":receipt["cycle_id"],
                         "observed_edges":[deepcopy(e) for e in network["edges"] if fruit in (e["send"],e["receive"])],
                         "scope":"LOGICAL_RECORDED_NOT_PHYSICAL_TRANSPORT"},
            "stage_dominant":_gap("NO_MEASURED_STAGE_DOMINANCE"),
            "triune_validation":triune,"fruit_dual_cases":cases,
            "review":_gap("NO_BOUND_GATE_OR_MIRROR_REVIEW_AT_CREATION"),
            "s4":_gap("NO_BOUND_S4_DECISION_AT_CREATION"),
            "manifestation":_gap("NO_BOUND_EXACT_HEAD_TEST_RUNTIME_ROLLBACK_RECEIPT"),
            "evidence_scale":scopes,
            "review360":{"scope":"FINITE_LOCAL_FACT_PREFIX_NOT_GLOBAL","visited":trace["visits"],"frontier":trace["pending_frontier"],"trace_sha256":trace["trace_sha256"],"global_complete":False},
            "epistemic_state":"REAL_LOCAL_RECORD_ONLY","herdada":False,"canonical_promotion":False,
            "deployment":"NOT_EXECUTED"}

def register_identity(state,receipt,*,owner,domain_events=None):
    """Produce metadata for the existing ledger version, not a second fact."""
    body=_record(state,receipt,owner,domain_events)
    body.update(registration_state="PREPARED_FOR_EXISTING_LEDGER",registered=True)
    return {**body,"registration_sha256":_digest(body)}

def verify_identity(state,receipt,registration,*,owner,domain_events=None):
    expected=register_identity(state,receipt,owner=owner,domain_events=domain_events)
    if registration!=expected:
        raise ValueError("INVALID_IDENTITY_REGISTRATION")
    return expected

def project_identity(state,receipt,*,owner,domain_events=None):
    """Read-only legacy view; does not backfill or count as registered."""
    body=_record(state,receipt,owner,domain_events)
    body.update(registration_state="LEGACY_REGISTRATION_LACUNA",registered=False)
    return {**body,"registration_sha256":None}
