"""Execute three bounded, local structural matrix operations without a new ledger.

Raw facts are caller-owned; the opened source records are canonical projections
of the pinned resource, not new ontological claims or external observations.
No genomic/co-parent, runtime transport, training or authority claim follows.
"""
from hashlib import sha256
import json
from .matrix_sandhi_identity import describe_matrix_sandhi_identity,IDENTITY
from .matrix_causal_review import describe_matrix_causal_review
from .matrix_cycles import snapshot_digest,_raw,_digest,make_fact,load_cycle_foundations

SCHEMA="ccro.matrix.initial-position-pilot@1.0.0"
IDS=("F1.E","F1.M","P1.1")


def _need(ok,reason):
    if not ok:raise ValueError(reason)


def _canonical(value):
    return json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(",",":"),allow_nan=False).encode("utf-8")


def _model_context():
    identity=describe_matrix_sandhi_identity()
    causal=describe_matrix_causal_review()
    _need(identity["identity"]==causal["identity"]==IDENTITY and causal["previous_review_sha256"]==identity["review_sha256"] and causal["version"]==2 and causal["causal_verified"] is False,"PILOT_MATRIX_ANCESTRY")
    cycle=load_cycle_foundations()
    rows={r["id"]:r for field in ("foundations","principles") for r in cycle["cycles"][0][field] if r["id"] in IDS}
    refs={r["id"]:r for r in identity["cycles"][0]["fplr_refs"]}
    _need(set(rows)==set(IDS) and all(_digest(rows[k])==refs[k]["record_sha256"] for k in IDS),"PILOT_SOURCE_BINDING")
    _need([refs[k]["kind"] for k in IDS]==["FOUNDATION","FOUNDATION","PRINCIPLE"],"PILOT_TYPED_SOURCE")
    return identity,causal,cycle,rows,refs


def source_fixture_facts():
    """Construct disposable facts of exact source rows, not a native owner effect."""
    _,_,_,rows,_=_model_context()
    return [make_fact("matrix-pilot:"+k,_canonical(rows[k]),"MATRIX-PILOT:CANONICAL-SOURCE-ROW") for k in IDS]


def _open_source(fact,expected,expected_digest):
    raw=_raw(fact)
    try:value=json.loads(raw.decode("utf-8"))
    except (ValueError,UnicodeError) as exc:raise ValueError("PILOT_MALFORMED_SOURCE") from exc
    _need(isinstance(value,dict) and raw==_canonical(value),"PILOT_NONCANONICAL_SOURCE")
    _need(raw==_canonical(expected) and _digest(value)==expected_digest and value["id"]==expected["id"],"PILOT_SOURCE_DRIFT")
    return {"source_id":value["id"],"fact_id":fact["id"],"fact_sha256":sha256(raw).hexdigest(),"record_sha256":expected_digest}


def _edge(rows,source,target,relation):
    matching=[r for r in rows if (r["from"],r["to"],r["relation"],r["scope"],r["state"])==(source,target,relation,"INTRACYCLE","PROJETADO")]
    _need(len(matching)==1,"PILOT_TYPED_RELATION_MISSING_OR_DUPLICATE")
    return {"source":source,"target":target,"relation":relation,"record_sha256":_digest(matching[0]),"inherited_state":"PROJETADO"}


def _position(number,operation,proof):
    value={"position":number,"operation":operation,"state":"EXECUTED_LOCAL_STRUCTURAL_OPERATION","scope":"PINNED_SOURCE_RECORDS_ONLY","proof":proof,"native_manifestation_verified":False}
    return {**value,"position_receipt_sha256":_digest(value)}


def run_matrix_initial_positions(raw_state,*,fact_refs):
    """Validate three source facts, perform positions 1–3, preserve all raw bytes."""
    before=snapshot_digest(raw_state)
    identity,causal,cycle,rows,refs=_model_context()
    _need(isinstance(fact_refs,dict) and set(fact_refs)==set(IDS) and all(isinstance(x,str) for x in fact_refs.values()) and len(set(fact_refs.values()))==3,"PILOT_DISTINCT_SOURCE_FACTS")
    facts={f["id"]:f for f in raw_state["facts"]}
    _need(all(fid in facts for fid in fact_refs.values()),"PILOT_SOURCE_FACT_MISSING")
    # Position 1: open and discriminate the actual two source identities.
    opened=[_open_source(facts[fact_refs[k]],rows[k],refs[k]["record_sha256"]) for k in IDS[:2]]
    _need(opened[0]["source_id"]!=opened[1]["source_id"] and opened[0]["fact_sha256"]!=opened[1]["fact_sha256"],"PILOT_DISTINCT_POLES")
    p1=_position(1,"ABERTURA_INTELIGIVEL",{"opened_sources":opened,"explicit_scope":"No unrecorded premise introduced; exact existing source assertions only."})
    # Position 2: sustain both opened identities through one actual principle.
    principle=_open_source(facts[fact_refs[IDS[2]]],rows[IDS[2]],refs[IDS[2]]["record_sha256"])
    coherence=[_edge(cycle["relations"],k,"P1.1","ORIENTS") for k in IDS[:2]]
    p2=_position(2,"COERENCIA_CONCEITUAL",{"previous_receipt_sha256":p1["position_receipt_sha256"],"principle":principle,"resolved_links":coherence})
    # Position 3: compute the candidate relation sense, retaining both sources.
    fruit_id="CYCLE-1-FRUIT-F"
    candidates=[f for f in cycle["cycles"][0]["fruits"] if f["id"]==fruit_id]
    _need(len(candidates)==1 and candidates[0]["state"]=="NÃO DEMONSTRADO","PILOT_FRUIT_SOURCE")
    fruit=candidates[0]
    relation_links=[_edge(cycle["relations"],k,fruit_id,"PROPOSED_FRUIT") for k in IDS[:2]]
    relation={"matrix_identity":IDENTITY,"source_facts":opened,"principle_ref":principle,"candidate_fruit_ref":fruit_id,"candidate_fruit_record_sha256":_digest(fruit),"candidate_fruit_poles":list(fruit["poles"]),"resolved_links":relation_links,"native_fruit_verified":False,"causal_generation_verified":False,"state":"PROJETADO"}
    p3=_position(3,"GENESE_RELACAO_E_SENTIDO",{"previous_receipt_sha256":p2["position_receipt_sha256"],"relation_projection":relation,"relation_sha256":_digest(relation)})
    _need(snapshot_digest(raw_state)==before,"PILOT_RAW_MUTATION")
    body={"schema":SCHEMA,"matrix_identity":IDENTITY,"identity_review_sha256":identity["review_sha256"],"causal_review_sha256":causal["review_sha256"],"source_snapshot_sha256":before,"position_receipts":[p1,p2,p3],"executed_positions":[1,2,3],"unexecuted_positions":list(range(4,28)),"unexecuted_state":"LACUNA","scope":"BOUNDED_LOCAL_STRUCTURAL_EXECUTION_ONLY","raw_state_mutated":False,"new_sandhi_registered":False,"native_manifestation_verified":False,"causal_generation_verified":False,"canonical_promotion":False,"runtime_activation":False}
    return {**body,"pilot_receipt_sha256":_digest(body)}


def validate_initial_pilot_receipt(raw_state,*,fact_refs,receipt):
    try:return _digest(run_matrix_initial_positions(raw_state,fact_refs=fact_refs))==_digest(receipt)
    except (ValueError,TypeError,KeyError,OSError,RecursionError):return False
