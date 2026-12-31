"""A bounded certificate of dual F/P/L/R source linkage, not semantic entailment.

Only explicit isolated fixtures can supply the new source record shape. Production
pole-specific provenance is not in the current catalogue; pair-level constitutional
references remain context, not evidence of each pole's individual F/P/L/R.
"""
from __future__ import annotations

import base64
import json
from copy import deepcopy
from .matrix_cycles import make_fact, snapshot_digest, load_cycle_foundations
from .nested_foundations import validate_nested_graph
from .sandhi_fruit import _digest
from .sandhi_identity import verify_identity

SCHEMA="ccro.sandhi.fplr-inheritance-review@1.0.0"
SOURCE_SCHEMA="ccro.sandhi.fplr-fixture-source@1.0.0"
PREFIX="FPLR-FIXTURE:"
KINDS={"F":"foundations","P":"principles","L":"laws","R":"rules"}
MAX_VISITS=64
MAX_TEXT=1024


def _text(value, bound=MAX_TEXT):
    return isinstance(value,str) and 0<len(value.strip())<=bound and len(value)<=bound


def _need(ok, reason):
    if not ok:
        raise ValueError(reason)


def _source_body(*,pole_id,kind,element_id,version,definition,prior):
    _need(_text(pole_id,128) and isinstance(kind,str) and kind in KINDS and _text(element_id,128)
          and type(version) is int and 1<=version<=4096 and _text(definition),
          "FPLR_INVALID_SOURCE")
    _need((version==1 and prior is None) or (version>1 and isinstance(prior,dict)
          and set(prior)=={"fact_id","sha256"} and all(_text(v,128) for v in prior.values())),
          "FPLR_INVALID_SOURCE_PREDECESSOR")
    return {"schema":SOURCE_SCHEMA,"scope":"ISOLATED_FIXTURE","pole_id":pole_id,
            "kind":kind,"element_id":element_id,"version":version,"definition":definition,
            "content_sha256":_digest(definition),"prior":deepcopy(prior)}


def fixture_source_fact(**kwargs):
    """Construct a synthetic source record; never authenticate or promote it."""
    body=_source_body(**kwargs)
    fact_id=PREFIX+_digest([body["pole_id"],body["kind"],body["element_id"],body["version"]])
    return make_fact(fact_id,json.dumps(body,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode(),
                     "FPLR:ISOLATED-FIXTURE-NOT-AUTHENTICATION")


def _resolve(ref, *,facts,order,before,pole,kind,visits,frontier):
    """Traverse one immutable same-element version chain backwards, bounded.
    Strictly decreasing ledger index and version exclude causal cycles.
    """
    if ref is None:
        return None
    _need(isinstance(ref,dict) and set(ref)=={"fact_id","sha256"} and all(_text(v,128) for v in ref.values()),
          "FPLR_INVALID_REFERENCE")
    root=None
    seen=set()
    expected=None
    while ref is not None:
        fact_id=ref["fact_id"]
        _need(fact_id not in seen and fact_id.startswith(PREFIX) and fact_id in facts
              and facts[fact_id]["sha256"]==ref["sha256"] and order[fact_id]<before,
              "FPLR_ORPHAN_DIGEST_OR_CAUSAL_ORDER")
        if len(visits)>=MAX_VISITS:
            frontier.append(deepcopy(ref))
            return None
        fact=facts[fact_id]
        try:
            body=json.loads(base64.b64decode(fact["raw_b64"],validate=True))
            reconstructed=fixture_source_fact(**{k:body[k] for k in
                ("pole_id","kind","element_id","version","definition","prior")})
        except (ValueError,KeyError,TypeError,AttributeError) as exc:
            raise ValueError("FPLR_INVALID_SOURCE_BYTES") from exc
        _need(fact==reconstructed and body["pole_id"]==pole and body["kind"]==kind,
              "FPLR_SOURCE_SCOPE_KIND_OR_POLE")
        if expected is not None:
            _need((body["element_id"],body["version"])==expected,"FPLR_SOURCE_VERSION_CONFLICT")
        if root is None:
            root={**body,"fact_id":fact_id,"fact_sha256":fact["sha256"],
                  "provenance":"IMMUTABLE_ISOLATED_FIXTURE_RECORD_NOT_AUTHENTICATION"}
        seen.add(fact_id)
        _need(fact_id not in visits,"FPLR_DUPLICATE_SOURCE")
        visits.append(fact_id)
        before=order[fact_id]
        expected=(body["element_id"],body["version"]-1)
        ref=body["prior"]
    return root


def assess_inheritance(graph,raw,receipt,registration,*,owner,proposal,domain_events=None,
                       prior_identity_review=None,evidence_dir=None):
    """Review an exact existing fruit. No writes, no execution, no authority.
    A fixture proves only typed linkage; an archive without proven individual
    pole sources produces explicit gaps, even with independently attested E2.
    """
    raw_sha=snapshot_digest(raw)
    _need(validate_nested_graph(graph)["valid"],"FPLR_INVALID_GRAPH")
    v1=verify_identity(raw,receipt,registration,owner=owner,domain_events=domain_events)
    v2sha=None
    if prior_identity_review is not None:
        from .sandhi_identity_review import verify_review
        v2=verify_review(raw,receipt,registration,prior_identity_review,owner=owner,evidence_dir=evidence_dir)
        v2sha=v2["review_sha256"]
    _need(isinstance(proposal,dict) and set(proposal)=={"scope","pair_id","rows"}
          and proposal["scope"] in ("ISOLATED_FIXTURE","ARCHIVED_IDENTITY_REVIEW"),"FPLR_INVALID_PROPOSAL")
    pair=next((p for i in graph["instances"] if i["id"]==receipt["instance_id"]
               for p in i["pairs"] if p["id"]==proposal["pair_id"]),None)
    _need(pair is not None and any(b["pair_id"]==pair["id"] for b in receipt["phase_bindings"]),"FPLR_PAIR_BINDING")
    poles=[p["id"] for p in pair["poles"]]
    rows=proposal["rows"]
    _need(isinstance(rows,list) and len(rows)==4 and all(isinstance(x,dict) for x in rows)
          and [x.get("kind") for x in rows]==list(KINDS),"FPLR_REQUIRED_KINDS")
    facts={f["id"]:f for f in raw["facts"]};order={f["id"]:i for i,f in enumerate(raw["facts"])}
    before=order[receipt["fruit_id"]]
    model=load_cycle_foundations()
    cycle=next(c for c in model["cycles"] if c["owner"]==pair["nucleus_ref"])
    result=[];gaps=[];edges=[];visits=[];frontier=[]
    for row in rows:
        _need(set(row)=={"kind","definition","justification","inputs"} and _text(row["definition"])
              and _text(row["justification"]) and isinstance(row["inputs"],list)
              and len(row["inputs"])==2,"FPLR_INVALID_ROW")
        kind=row["kind"]
        rid="FPLR-INHERITANCE:"+_digest([receipt["fruit_id"],pair["id"],kind])
        context=[{"id":c["id"],"content_sha256":_digest(c),"source":{"resource":"ccro-matrix-cycles.v1.json","schema_version":model["schema_version"],"model_sha256":_digest(model)},"scope":"PAIR_CONSTITUTION_CANDIDATE_NOT_INDIVIDUAL_POLE_PROOF"}
                 for c in cycle[KINDS[kind]]]
        inputs=[]
        for pole,ref in zip(poles,row["inputs"]):
            _need(proposal["scope"]=="ISOLATED_FIXTURE" or ref is None,"FPLR_FIXTURE_NOT_ARCHIVE_EVIDENCE")
            source=_resolve(ref,facts=facts,order=order,before=before,pole=pole,kind=kind,
                            visits=visits,frontier=frontier)
            if source is None:
                gap={"kind":kind,"pole_id":pole,"state":"LACUNA",
                     "reason":"SOURCE_NOT_BOUND_OR_TRAVERSAL_INCOMPLETE"}
                gaps.append(gap);inputs.append(gap)
            else:
                inputs.append({"state":"LOCAL_FIXTURE_LINKAGE_VERIFIED","pole_id":pole,"source":source})
                edges.append({"source_fact_id":source["fact_id"],"target_element_id":rid,
                              "kind":"DERIVATION_REVIEW","causal_execution_verified":False,
                              "physical_transport_verified":False})
        result.append({"kind":kind,"element_id":rid,"version":1,"definition":row["definition"],
                       "content_sha256":_digest(row["definition"]),"justification":row["justification"],
                       "scope":proposal["scope"],"inputs":inputs,"constitutional_context":context,
                       "semantic_entailment_verified":False})
    body={"schema":SCHEMA,"version":1,"fruit_id":receipt["fruit_id"],"owner":owner,
          "receipt_sha256":receipt["record_sha256"],"registration_sha256":v1["registration_sha256"],
          "prior_identity_review_sha256":v2sha,"original_four_fact_hashes":
              [facts[p["evidence_fact_id"]]["sha256"] for p in receipt["phases"]]+[facts[receipt["fruit_id"]]["sha256"]],
          "raw_snapshot_sha256":raw_sha,"graph_sha256":_digest(graph),"pair_id":pair["id"],
          "scope":proposal["scope"],"rows":result,"gaps":gaps,"edges":edges,
          "traversal":{"visits":visits,"frontier":frontier,"max_visits":MAX_VISITS,"global_complete":False},
          "ontology":{"relation_as_mother":"PROPOSTA","cc_as_sandhi":"PROPOSTA","ro_as_sandhi":"PROPOSTA",
                      "four_aspects_and_three_pairs":"DISTINCT_LENSES_NOT_AUTOMATIC_EQUIVALENCE",
                      "native_facts_created":False},
          "state":"LACUNA" if gaps else "LOCAL_FIXTURE_LINKAGE_VERIFIED","semantic_truth_verified":False,
          "herdada":False,"canonical_promotion":False,"runtime_activation":False,
          "canonical_fact_mutated":False,"effects_reexecuted":False}
    return {**body,"certificate_sha256":_digest(body)}


def verify_inheritance(graph,raw,receipt,registration,certificate,**kwargs):
    expected=assess_inheritance(graph,raw,receipt,registration,**kwargs)
    _need(certificate==expected,"FPLR_CERTIFICATE_CONFLICT")
    return expected
