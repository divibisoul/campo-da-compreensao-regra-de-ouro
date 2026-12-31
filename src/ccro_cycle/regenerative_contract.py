"""Read-only DATA × ENG candidate structural contract; not a gate or executor."""
from __future__ import annotations
from copy import deepcopy
from hashlib import sha256
import re
from .matrix_27 import load_27_position_matrix,validate_27_position_matrix
from .matrix_cycles import _digest

SCHEMA="ccro.sandhi.regenerative-contract@1.0.0"
RECEIPT_SCHEMA="ccro.sandhi.regenerative-contract-receipt@1.0.0"
MATRIX_SHA256="df35fbb77422eed73919850893af4d6abf0d017f8f63c8fe3c622c0ac5efdce0"
SOURCE={"message_id":"Sentinel_2d7591c014008191a0edb64790576f4b",
        "scope":"USER_REQUIREMENT_PARAPHRASE_NOT_EVIDENCE"}
MATRIX_SOURCE={"commit":"3689363fbb88289f074092f1f8f530329193b689",
               "path":"src/ccro_cycle/data/ccro-27-position-matrix.v1.json",
               "blob_sha1":"748b6a2076e6262d2f55fb675333a3849bd21c4a"}
SARA_PHASE_SOURCE={"commit":"9c251a5b177b7e7babd90a38a4dcba8a56e6e22b",
                   "path":"src/sara/contracts/base.py",
                   "blob_sha1":"3bcae76764b0c2d49245446c3b1d2f51b005285b",
                   "scope":"DECLARED_ENUM_ORDER_NOT_EXECUTION_TRACE"}
OWNERS={*(f"N0{i}" for i in range(1,8)),"SARA","CCRO","JEV"}
DATA_KINDS={"RAW_FACT","SCHEMA","PROVENANCE","INTERPRETATION"}
ENG_KINDS={"CONTRACT","ADMISSION","MECHANISM","NEGATIVE_TEST","REGRESSION_TEST","BOUND","ROLLBACK"}
FIELDS={"schema","owner","operation","correlation_id","trace_id","action_sha256","source_commit",
        "artifact_sha256","contract_sha256","matrix_sha256","degree","positions","data_refs","eng_refs"}
ID=re.compile(r"[A-Za-z0-9_.:@-]{1,128}")
SHA=re.compile(r"[0-9a-f]{64}")
GIT=re.compile(r"[0-9a-f]{40}")


def _need(ok,reason):
    if not ok:raise ValueError(reason)


def _matches(pattern,value):
    return isinstance(value,str) and pattern.fullmatch(value) is not None


def _candidate(identity,poles,stages,definitions):
    fplr=[{"id":f"SANDHI-REGENERATIVE/{identity}/{kind}","kind":kind,"definition":definition,
           "state":"CANDIDATE_NOT_CANONICAL","source":deepcopy(SOURCE)}
          for kind,definition in zip("FPLR",definitions)]
    return {"identity":identity,"poles":poles,
            "stages":[{"phase":p,"candidate_function":s} for p,s in zip(("BEGINNING","MIDDLE","END"),stages)],
            "fplr":fplr,"state":"PROJETADO","canonical_promotion":False}


def describe_regenerative_contract():
    """Fresh deterministic policy; no caller-supplied model or operation authority."""
    m=load_27_position_matrix()
    _need(_digest(m)==MATRIX_SHA256 and validate_27_position_matrix(m)["valid"] is True,"REGENERATIVE_MATRIX_PIN")
    candidates=[
        _candidate("SANDHI-DATA",["RAW_IDENTITY","CONTEXTUAL_INTERPRETATION"],
                   ["Identify raw bytes and scope","Verify schema and provenance","Propose versioned interpretation"],
                   ["Immutable raw identity anchors interpretation.",
                    "Distinguish schema, provenance and temporal interpretation.",
                    "Raw content identity must not change; absence is not fact.",
                    "Validate typed source before proposing append-only interpretation references."]),
        _candidate("SANDHI-ENG",["CONTRACT_AND_OWNER","BOUNDED_NATIVE_MECHANISM"],
                   ["Identify capability and owner","Check constraints and authorization","Require measured native effect"],
                   ["Exact contract and capability owner anchor an operation.",
                    "Isolation, least effects and bounded time preserve recipients.",
                    "Denied action has no effect; uncertain effect is not automatically retried.",
                    "Verify schema, authorization, owner and actual proof before any separate owner execution."]),
        _candidate("SANDHI-DATA-X-ENG",["DATA_PROVENANCE","ENGINEERING_CONTRACT"],
                   ["Bind both sources","Check candidate optimization against invariants","Propose evidence-bound review"],
                   ["Data and software identities remain distinct and correlated.",
                    "Optimization does not supersede an invariant.",
                    "Action, contract and evidence references preserve immutable digest linkage.",
                    "Only a separately authorized selected native operation and existing ledger review may support reopening."]),
    ]
    body={"schema":SCHEMA,"source":deepcopy(SOURCE),"matrix_source":deepcopy(MATRIX_SOURCE),
          "matrix_sha256":MATRIX_SHA256,"sara_phase_source":deepcopy(SARA_PHASE_SOURCE),
          "candidate_identities":candidates,"phase_order":["ingestion","audit","regeneration","identity","ethics","strategy",
              "execution","validation","persistence","snapshot","monitoring","governance"],
          "matrix_projection":[{"matrix":"MATRIX_I","positions":list(range(1,10)),"phases":["ingestion","audit","identity","ethics"]},
              {"matrix":"MATRIX_II","positions":list(range(10,19)),"phases":["strategy","execution","validation","persistence"]},
              {"matrix":"MATRIX_III","positions":list(range(19,28)),"phases":["regeneration","snapshot","monitoring","governance"]}],
          "projection_scope":"CONCEPTUAL_AFFINITY_NOT_DISPATCH_OR_EXECUTION_ORDER",
          "dispatch_order_changed":False,"canonical_promotion":False,"runtime_activation":False}
    return {**body,"contract_sha256":_digest(body)}


def evaluate_regenerative_contract(request,*,expected_owner,expected_operation,expected_correlation_id,
                                    expected_trace_id,observed_action_bytes,expected_source_commit,expected_artifact_sha256):
    """Compare request to independently supplied adapter context, without authenticating it.

    Reference shapes and digests are declarative. This function never resolves
    external evidence, produces a permit, changes state or actuates a mechanism.
    """
    policy=describe_regenerative_contract()
    _need(isinstance(request,dict) and set(request)==FIELDS and request["schema"]==SCHEMA,"REGENERATIVE_REQUEST_SHAPE")
    _need(isinstance(expected_owner,str) and expected_owner in OWNERS and request["owner"]==expected_owner,
          "REGENERATIVE_OWNER")
    for k,v in (("operation",expected_operation),("correlation_id",expected_correlation_id),("trace_id",expected_trace_id)):
        _need(_matches(ID,v) and request[k]==v,"REGENERATIVE_CONTEXT_"+k.upper())
    _need(isinstance(observed_action_bytes,bytes) and 1<=len(observed_action_bytes)<=65536
          and request["action_sha256"]==sha256(observed_action_bytes).hexdigest(),"REGENERATIVE_ACTION_DIGEST")
    _need(_matches(GIT,expected_source_commit) and request["source_commit"]==expected_source_commit,
          "REGENERATIVE_SOURCE_COMMIT")
    _need(_matches(SHA,expected_artifact_sha256) and request["artifact_sha256"]==expected_artifact_sha256,
          "REGENERATIVE_ARTIFACT_DIGEST")
    _need(request["contract_sha256"]==policy["contract_sha256"] and request["matrix_sha256"]==MATRIX_SHA256,
          "REGENERATIVE_POLICY_OR_MATRIX_PIN")
    _need(type(request["degree"]) is int and 0<=request["degree"]<=64,"REGENERATIVE_DEGREE")
    positions=request["positions"]
    _need(isinstance(positions,list) and 1<=len(positions)<=27 and all(type(i) is int and 1<=i<=27 for i in positions)
          and positions==sorted(set(positions)),"REGENERATIVE_POSITION_ORDER")
    rows=[{"position":i,"selected":i in positions,"state":"LACUNA",
           "gap":"NO_VERIFIED_ANTI_REPETITION" if i==24 else "NO_VERIFIED_NATIVE_POSITION_EVIDENCE",
           "data_refs":[],"eng_refs":[]} for i in range(1,28)]
    seen=set()
    for field,kinds in (("data_refs",DATA_KINDS),("eng_refs",ENG_KINDS)):
        refs=request[field]
        _need(isinstance(refs,list) and len(refs)<=64,"REGENERATIVE_REFERENCE_BOUND")
        for ref in refs:
            _need(isinstance(ref,dict) and set(ref)=={"position","kind","ref_id","sha256"}
                  and type(ref["position"]) is int and ref["position"] in positions
                  and isinstance(ref["kind"],str) and ref["kind"] in kinds
                  and _matches(ID,ref["ref_id"]) and _matches(SHA,ref["sha256"])
                  and ref["ref_id"] not in seen,"REGENERATIVE_REFERENCE_SHAPE_OR_DUPLICATE")
            seen.add(ref["ref_id"])
            rows[ref["position"]-1][field].append({**deepcopy(ref),"verification":"DECLARED_REFERENCE_NOT_VERIFIED"})
    body={"schema":RECEIPT_SCHEMA,"state":"STRUCTURAL_CHECKED_ONLY","decision":"NOT_AUTHORIZED",
          "scope":"EXACT_STRUCTURE_AND_CONTEXT_LINKAGE_NOT_AUTHENTICATION_OR_EXECUTION",
          "request_sha256":_digest(request),"contract_sha256":policy["contract_sha256"],"matrix_sha256":MATRIX_SHA256,
          "owner":expected_owner,"operation":expected_operation,"correlation_id":expected_correlation_id,
          "trace_id":expected_trace_id,"action_sha256":request["action_sha256"],"source_commit":expected_source_commit,
          "artifact_sha256":expected_artifact_sha256,"degree":request["degree"],
          "positions":rows,"evidence_scale":{x:{"state":"LACUNA","reason":"NO_VERIFIED_EVIDENCE_OF_EXECUTION"} for x in ("E2","E3","E4","E5")},
          "authentication_verified":False,"runtime_activation":False,"canonical_promotion":False,
          "action_authorized":False,"state_mutated":False,"external_execution_verified":False,"automatic_rollback":False,
          "deployment":"NOT_EXECUTED"}
    return {**body,"evaluation_sha256":_digest(body)}
