"""Read-only causal/feedback review; no new ledger or empirical causal proof."""
from .matrix_sandhi_identity import describe_matrix_sandhi_identity,IDENTITY
from .matrix_cycles import snapshot_digest,_digest,load_cycle_foundations
from .sandhi_relations import _records,_ancestors,project_fruit_network
from .opposite_gate import assess_causal_record

SCHEMA="ccro.matrix.causal-review@1.0.0"
SOURCE="Sentinel_50c01c7ccbe08191aaa8496268e87f36"
V1_SHA256="de95778d470c049d3b92240ae7ec31b8793c9f132cfe2ef5925a7d62a8831dbf"
MAX_FRUITS=64

def _need(ok,reason):
    if not ok:raise ValueError(reason)

def _context(raw_state):
    digest=snapshot_digest(raw_state)
    fruits,_,facts,order=_records(raw_state)
    _need(len(fruits)<=MAX_FRUITS,"CAUSAL_REVIEW_FINITE_SCOPE")
    model=load_cycle_foundations()
    cycle_foundations={r["id"] for c in model["cycles"] for r in c["foundations"]}
    # Existing reader resolves predecessor and raw evidence. Check phase order
    # in addition: a self-consistent record hash is not chronological proof.
    for identity,record in fruits.items():
        _need(identity not in _ancestors(fruits,identity),"CAUSAL_SELF_ANCESTRY")
        prior=record["prior_fruit_id"]
        phases=[order[p["evidence_fact_id"]] for p in record["phases"]]
        _need(phases==sorted(set(phases)) and phases[-1]<order[identity],"CAUSAL_PHASE_ORDER")
        if prior is not None:
            _need(order[prior]<phases[0],"CAUSAL_PRIOR_ORDER")
    return digest,fruits,facts,order,cycle_foundations

def _successor(raw_state,context,parent,child,parent_sha,child_sha):
    digest,fruits,facts,order,foundations=context
    _need(isinstance(parent,str) and isinstance(child,str) and parent!=child and parent in fruits and child in fruits,"CAUSAL_DISTINCT_KNOWN_FRUITS")
    _need(fruits[child]["prior_fruit_id"]==parent and parent in _ancestors(fruits,child),"CAUSAL_DIRECT_RECORDED_PREDECESSOR_REQUIRED")
    _need(child not in _ancestors(fruits,parent) and order[parent]<order[child],"CAUSAL_ORDER_OR_CYCLE")
    _need(facts[parent]["sha256"]==parent_sha and facts[child]["sha256"]==child_sha,"CAUSAL_RAW_DIGEST")
    common=sorted(set(fruits[parent]["foundation_refs"]) & set(fruits[child]["foundation_refs"]))
    _need(bool(common) and set(common)<=foundations,"CAUSAL_TYPED_FOUNDATION")
    for identity in (parent,child):
        poles=fruits[identity]["fruit_poles"]
        _need(isinstance(poles,dict) and set(poles)=={"structuring","manifesting"} and all(isinstance(p,str) and 0<len(p.strip())<=256 for p in poles.values()) and poles["structuring"]!=poles["manifesting"],"CAUSAL_DUAL_IDENTITY")
    evidence={"pattern":"LINEAR","cause":{"fact_id":parent,"sha256":parent_sha},"effect":{"fact_id":child,"sha256":child_sha},
              "control":{"dependency":"Existing direct predecessor and distinct later phase records"},"epistemic_state":"LACUNA",
              "alternatives":["Logical succession is not empirical causal generation"],"grade":"ORDER_ONLY"}
    checked=assess_causal_record(raw_state,evidence)
    _need(checked["valid"] is True and checked["causal_verified"] is False and checked["source_snapshot_sha256"]==digest,"CAUSAL_EXISTING_GATE")
    return {"kind":"CYCLE_SUCCESSOR_ORDER","source":parent,"target":child,"state":"LOCAL_RECORD_ORDER_VERIFIED_ONLY",
            "foundation_refs":common,"parent_record_sha256":parent_sha,"child_record_sha256":child_sha,
            "parent_poles":dict(fruits[parent]["fruit_poles"]),"child_poles":dict(fruits[child]["fruit_poles"]),
            "source_snapshot_sha256":digest,"causal_verified":False,"physical_generation_verified":False,
            "existing_gate":checked}

def review_cycle_successor(raw_state,*,parent_fruit_id,child_fruit_id,parent_fact_sha256,child_fact_sha256):
    """Require actual existing direct lineage; caller cannot construct a new edge."""
    context=_context(raw_state)
    result=_successor(raw_state,context,parent_fruit_id,child_fruit_id,parent_fact_sha256,child_fact_sha256)
    _need(snapshot_digest(raw_state)==context[0],"CAUSAL_READ_ONLY")
    return {**result,"review_sha256":_digest(result)}

def describe_matrix_causal_review(raw_state=None):
    """Prior matrix identity retained. Normative ancestry is not historic causation."""
    v1=describe_matrix_sandhi_identity()
    _need(v1["identity"]==IDENTITY and v1["review_sha256"]==V1_SHA256,"CAUSAL_MATRIX_PREDECESSOR")
    successors=[];feedback=[];communication=[];snapshot=None
    if raw_state is not None:
        context=_context(raw_state);snapshot,fruits,facts,_,_=context
        network=project_fruit_network(raw_state)
        _need(network["snapshot_sha256"]==snapshot,"CAUSAL_NETWORK_SNAPSHOT")
        for e in network["edges"]:
            a,b=e["send"],e["receive"]
            _need(a!=b and a in fruits and b in fruits,"CAUSAL_EDGE_IDENTITY")
            if e["temporal_view"]=="DESCENDANT" and e["causal_lineage"] is True:
                successors.append(_successor(raw_state,context,a,b,facts[a]["sha256"],facts[b]["sha256"]))
            elif e["temporal_view"]=="ANCESTOR" and e["causal_lineage"] is True:
                _need(fruits[a]["prior_fruit_id"]==b,"CAUSAL_FEEDBACK_ANCESTRY")
                feedback.append({"kind":"INTERPRETIVE_FEEDBACK","source":a,"target":b,"relation_ref":e["relation_id"],"state":"PROJETADO","causal_verified":False,"native_feedback_verified":False})
            else:
                _need(e["temporal_view"]=="CONTEMPORARY" and e["causal_lineage"] is False,"CAUSAL_RELATION_KIND")
            communication.append({"kind":"RELATIONAL_COMMUNICATION","source":a,"target":b,"relation_ref":e["relation_id"],"reciprocal_ref":e["reciprocal_id"],"edge_ref":e["edge_id"],"state":"PROJETADO","transport_verified":False,"causal_verified":False})
        _need(snapshot_digest(raw_state)==snapshot,"CAUSAL_READ_ONLY")
    body={"schema":SCHEMA,"identity":IDENTITY,"version":2,"previous_review_sha256":V1_SHA256,
          "source":{"message_id":SOURCE,"scope":"USER_REQUIREMENT_PARAPHRASE_NOT_EVIDENCE"},
          "declared_constitutional_dependency":{"source":IDENTITY,"target_scope":"SOUL_NUCLEI","kind":"DECLARED_CONSTITUTIONAL_DEPENDENCY","state":"PROJETADO","historical_generation_verified":False},
          "matrix_origin":{"parent_identity":None,"other_parent_identity":None,"state":"LACUNA","self_generation_permitted":False},
          "model_correspondence":{"left":{"identity":"PURUSHA_CONSTITUTION","operator":"CC","symbol":"SHIVA"},"right":{"identity":"PRAKRITI_MANIFESTATION","operator":"RO","symbol":"SHAKTI"},"scope":"DECLARED_MODEL_CORRESPONDENCE_NOT_GENESIS_PROOF","state":"PROJETADO"},
          "local_fruit_projection":{"source_snapshot_sha256":snapshot,"scope":"EXISTING_LOCAL_FRUIT_RECORDS_NOT_MATRIX_HISTORIC_ORIGIN","causal_generation":[],"cycle_successor":successors,"causal_generation_state":"LACUNA_REQUIRES_EXPLICIT_TWO_DISTINCT_PARENT_IDENTITIES_AND_SOURCE_EVIDENCE","interpretive_feedback":feedback,"relational_communication":communication},
          "state":"LACUNA","canonical_promotion":False,"native_manifestation_verified":False,"causal_verified":False,"record_mutated":False,"authority_changed":False}
    return {**body,"review_sha256":_digest(body)}
