"""CC–RO cycle-foundation candidate and finite local Sandhi/reconstruction contracts.

These are pure bounded transformations. No global agent execution, persistence
authority, destructive pruning or canonical rule promotion is implied.
"""
from __future__ import annotations

import base64
from copy import deepcopy
from hashlib import sha256
from importlib.resources import files
import json
from pathlib import Path
from typing import Any

from .matrix_fusion import validate_matrix_fusion, load_matrix_fusion
from .engine_v2 import verify_evidence_refs

RESOURCE = "ccro-matrix-cycles.v1.json"
MAX_FACTS = 4096
MAX_BYTES_PER_FACT = 16384
MAX_TOTAL_RAW_BYTES = 4 * 1024 * 1024
MAX_INTERPRETATIONS = 8192
MAX_LINKS = 16384


def _digest(value: Any) -> str:
    return sha256(json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(",",":"),
                             allow_nan=False).encode("utf-8")).hexdigest()


def _txt(value: Any, maximum=8192) -> bool:
    return isinstance(value,str) and bool(value.strip()) and len(value)<=maximum


def make_fact(fact_id: str, raw: bytes, signature: str) -> dict[str,Any]:
    if not _txt(fact_id,256) or not _txt(signature,256) or not isinstance(raw,bytes) or len(raw)>MAX_BYTES_PER_FACT:
        raise ValueError("Fact identity, explicit tension signature and bounded raw bytes required")
    return {"id":fact_id,"raw_b64":base64.b64encode(raw).decode("ascii"),"sha256":sha256(raw).hexdigest(),
            "tension_signature":signature}


def _raw(fact: Any) -> bytes:
    if not isinstance(fact,dict) or set(fact)!={"id","raw_b64","sha256","tension_signature"} or not (
            _txt(fact.get("id"),256) and _txt(fact.get("tension_signature"),256)
            and isinstance(fact.get("raw_b64"),str) and len(fact["raw_b64"])<=22000):
        raise ValueError("Invalid fact")
    try:
        data=base64.b64decode(fact["raw_b64"],validate=True)
    except (ValueError,TypeError) as exc:
        raise ValueError("Invalid raw encoding") from exc
    if len(data)>MAX_BYTES_PER_FACT or make_fact(fact["id"],data,fact["tension_signature"])!=fact:
        raise ValueError("Raw fact digest or encoding mismatch")
    return data


def _facts(facts:Any) -> dict[str,bytes]:
    if not isinstance(facts,list) or not 0<len(facts)<=MAX_FACTS:
        raise ValueError("Fact count outside configured finite scope")
    result={}
    total_bytes=0
    for fact in facts:
        data=_raw(fact)
        if fact["id"] in result:
            raise ValueError("Duplicate factual identity")
        total_bytes+=len(data)
        if total_bytes>MAX_TOTAL_RAW_BYTES:
            raise ValueError("Raw bytes exceed review bound")
        result[fact["id"]]=data
    return result


def distill_four_layers(facts: Any) -> dict[str,Any]:
    """Generate reproducible candidate groupings, NOT learned semantic laws.

    Exact signatures supplied by the caller group raw facts; all raw bytes stay
    in layer 0. A rule suggestion and constitution placeholder do not execute.
    """
    _facts(facts)
    groups={}
    for fact in facts:
        groups.setdefault(fact["tension_signature"],[]).append(fact["id"])
    patterns=[];rules=[];constitution=[]
    for sig,ids in sorted(groups.items()):
        key=_digest([sig,ids])
        pattern={"id":"PATTERN-"+key,"signature":sig,"fact_ids":ids,
                 "scope":"EXACT_CALLER_SIGNATURE_GROUP_NOT_CAUSAL_PATTERN"}
        rule={"id":"PROCEDURE-CANDIDATE-"+key,"pattern_id":pattern["id"],
              "state":"HIPÓTESE","proposal":"Investigar a assinatura e testar condição de recorrência antes de executar."}
        const={"id":"CONSTITUTION-CANDIDATE-"+key,"procedure_id":rule["id"],
               "state":"HIPÓTESE","proposal":"Submeter a regra candidata a F/P/L/R, evidência e autorização; não canonizar."}
        patterns.append(pattern);rules.append(rule);constitution.append(const)
    result={"layers":[
        {"layer":0,"kind":"EPISODIC","state":"RAW_BYTES_RETAINED","records":deepcopy(facts)},
        {"layer":1,"kind":"SARASWATI_PATTERN","state":"STRUCTURAL_GROUPING_ONLY","records":patterns},
        {"layer":2,"kind":"LAKSHMI_SHAKTI_PROCEDURAL","state":"HIPÓTESE","records":rules},
        {"layer":3,"kind":"CONSTITUTIONAL","state":"HIPÓTESE","records":constitution}],
        "raw_snapshot_sha256":_digest(facts),"semantic_generalization_demonstrated":False,
        "global_behavioral_equivalence":False,"raw_pruned":False}
    return result


def reconstruct_facts(distilled:Any, *, expected_raw_snapshot_sha256: str | None = None) -> dict[str,bytes]:
    """Verify faithful byte reconstruction from the retained raw layer.

    Exact reconstruction does not prove that shortened patterns predict all
    possible behavior or that the original raw facts can safely be discarded.
    """
    try:
        facts=distilled["layers"][0]["records"]
    except (KeyError,TypeError,IndexError) as exc:
        raise ValueError("Missing raw layer") from exc
    expected=distill_four_layers(facts)
    if distilled!=expected or (expected_raw_snapshot_sha256 is not None and expected["raw_snapshot_sha256"]!=expected_raw_snapshot_sha256):
        raise ValueError("Distillation changed raw data, ancestral snapshot, lineage, grouping or status")
    return _facts(facts)


def _validate_cursor(cursor: Any) -> None:
    if not isinstance(cursor,dict) or set(cursor)!={"position","step_id","offset"} or not (
            type(cursor["position"]) is int and 1<=cursor["position"]<=27
            and type(cursor["offset"]) is int and cursor["offset"]>=0
            and _txt(cursor["step_id"],256)):
        raise ValueError("Exact bounded operational cursor required")


def _valid_interpretation(interp:Any) -> bool:
    return (isinstance(interp,dict) and set(interp)=={"id","fact_id","interpretation","polarity","supersedes"}
            and all(_txt(interp.get(k)) for k in ("id","fact_id","interpretation"))
            and isinstance(interp.get("polarity"),dict) and set(interp["polarity"])=={"light","shadow"}
            and all(_txt(x) for x in interp["polarity"].values())
            and interp["polarity"]["light"]!=interp["polarity"]["shadow"]
            and (interp["supersedes"] is None or _txt(interp["supersedes"])))


def _validate_state(state:Any) -> None:
    if not isinstance(state,dict) or not {"facts","interpretations","cursor","links"}<=set(state) or set(state)-{
            "facts","interpretations","cursor","links","resume","resume_history"}:
        raise ValueError("Invalid candidate state")
    facts=_facts(state["facts"])
    _validate_cursor(state["cursor"])
    items=state["interpretations"]
    links=state["links"]
    if not isinstance(items,list) or len(items)>MAX_INTERPRETATIONS or not isinstance(links,list) or len(links)>MAX_LINKS:
        raise ValueError("Candidate state is outside finite limits")
    known={};expected=[]
    for it in items:
        if not _valid_interpretation(it) or it["id"] in facts or it["id"] in known or it["fact_id"] not in facts:
            raise ValueError("Invalid interpretation identity")
        if it["supersedes"] is not None and (it["supersedes"] not in known or known[it["supersedes"]]["fact_id"]!=it["fact_id"]):
            raise ValueError("Logical supersession may reference only an earlier interpretation of the same fact")
        expected.append({"source":it["id"],"target":it["fact_id"],"relation":"INTERPRETS"})
        if it["supersedes"] is not None:
            expected.append({"source":it["id"],"target":it["supersedes"],"relation":"SUPERSEDES_INTERPRETATION_ONLY"})
        known[it["id"]]=it
    if links!=expected:
        raise ValueError("Interpretation lineage incomplete or forged")
    history=state.get("resume_history",[])
    if not isinstance(history,list) or len(history)>MAX_INTERPRETATIONS or any(not isinstance(r,dict) for r in history):
        raise ValueError("Invalid Sandhi receipt history")
    if ("resume" in state or history) and (not history or state.get("resume")!=history[-1]):
        raise ValueError("Latest Sandhi receipt must project the append-only history")
    ticket_ids=set()
    for r in history:
        ticket=r.get("ticket_sha256")
        if not _txt(ticket,64) or ticket in ticket_ids or r.get("state")!="LOCAL_CANDIDATE_RESUMED":
            raise ValueError("Repeated or malformed Sandhi ticket history")
        ticket_ids.add(ticket)


def snapshot_digest(state:Any)->str:
    _validate_state(state)
    return _digest(state)


def capture_sandhi(state: Any, *, signature: str, fault_id: str) -> dict[str,Any]:
    """Freeze the exact local cursor and relevant raw lineage (explicit signature only)."""
    digest=snapshot_digest(state)
    if not _txt(signature,256) or not _txt(fault_id,256):
        raise ValueError("Sandhi identity and tension signature required")
    matched=[f["id"] for f in state["facts"] if f["tension_signature"]==signature]
    if not matched:
        raise ValueError("No explicit matching lineage; investigate rather than invent")
    return {"state":"PAUSED","fault_id":fault_id,"signature":signature,"affected_fact_ids":matched,
            "cursor":deepcopy(state["cursor"]),"snapshot_sha256":digest,
            "scope":"LOCAL_PURE_CANDIDATE_NOT_GLOBAL_PAUSE"}


def _check_ticket(state,ticket):
    if not isinstance(ticket,dict):
        raise ValueError("Sandhi ticket required")
    try:
        expected=capture_sandhi(state,signature=ticket["signature"],fault_id=ticket["fault_id"])
    except KeyError as exc:
        raise ValueError("Invalid Sandhi ticket") from exc
    if expected!=ticket:
        raise ValueError("Sandhi ticket no longer binds the active snapshot")


def quarantine_transmutation(state:Any,ticket:Any,interpretations:Any,*,mechanism_id:str) -> dict[str,Any]:
    """Prepare an append-only new interpretation in an in-memory quarantine."""
    _check_ticket(state,ticket)
    if not _txt(mechanism_id,256) or not isinstance(interpretations,list) or not (
            len(interpretations)==len(ticket["affected_fact_ids"]) and all(_valid_interpretation(i) for i in interpretations)
            and sorted(i["fact_id"] for i in interpretations)==sorted(ticket["affected_fact_ids"])):
        raise ValueError("Explicit dual interpretation for every affected fact required")
    if any(i["supersedes"] in ticket["affected_fact_ids"] for i in interpretations):
        raise ValueError("Destructive raw-fact supersession prohibited")
    new=deepcopy(state)
    new["interpretations"].extend(deepcopy(interpretations))
    for it in interpretations:
        new["links"].append({"source":it["id"],"target":it["fact_id"],"relation":"INTERPRETS"})
        if it["supersedes"] is not None:
            new["links"].append({"source":it["id"],"target":it["supersedes"],"relation":"SUPERSEDES_INTERPRETATION_ONLY"})
    _validate_state(new)
    result={"state":"QUARANTINED","ticket_sha256":_digest(ticket),"mechanism_id":mechanism_id,
            "interpretations":deepcopy(interpretations),"candidate":new,
            "scope":"LOCAL_PURE_IN_MEMORY_QUARANTINE"}
    return {**result,"candidate_sha256":_digest(result)}


def _check_proposal(state,ticket,proposal):
    if not isinstance(proposal,dict):
        raise ValueError("Quarantined candidate required")
    try:
        expected=quarantine_transmutation(state,ticket,proposal["interpretations"],mechanism_id=proposal["mechanism_id"])
    except KeyError as exc:
        raise ValueError("Invalid quarantine contract") from exc
    if proposal!=expected:
        raise ValueError("Quarantined candidate content changed")


def verify_triune_candidate(state:Any,ticket:Any,proposal:Any,*,evidence_dir:Path,responsibility_ref:Any)->dict[str,Any]:
    """Compute structural fidelity and coherence, verify a bounded evidence *record*.

    Responsibility is test-record identity/hash/format verification; it is not an
    independent witness that a test ran, and not certification of causal benefit.
    """
    _check_ticket(state,ticket)
    _check_proposal(state,ticket,proposal)
    new=proposal["candidate"]
    fidelity=new["facts"]==state["facts"] and new["interpretations"][:len(state["interpretations"])]==state["interpretations"]
    # Deep copy and exact equality check make preservation a concrete invariant.
    coherence=new["links"][:len(state["links"])]==state["links"] and new["cursor"]==state["cursor"]
    findings=[]
    responsibility=False
    try:
        if not isinstance(responsibility_ref,dict) or set(responsibility_ref)!={"path","sha256"}:
            raise ValueError("Evidence reference format")
        relative=Path(responsibility_ref["path"])
        base=Path(evidence_dir).resolve()
        path=(base/relative).resolve()
        if relative.is_absolute() or ".." in relative.parts or base not in path.parents or path.stat().st_size>65536:
            raise ValueError("Evidence path or size bound")
        valid,_=verify_evidence_refs([responsibility_ref],evidence_dir)
        if valid:
            # Revalidate the bytes read, not just earlier metadata (TOCTOU).
            raw=path.read_bytes()
            if sha256(raw).hexdigest()!=responsibility_ref["sha256"].lower():raise ValueError("Evidence changed")
            proof=json.loads(raw)
            responsibility=(isinstance(proof,dict)
                and proof.get("candidate_sha256")==proposal["candidate_sha256"]
                and proof.get("mechanism_id")==proposal["mechanism_id"] and proof.get("scope")=="LOCAL_FIXTURE"
                and isinstance(proof.get("checks"),dict)
                and set(proof["checks"])=={"negative_reproduced","corrected_behavior_observed","regression_passed"}
                and all(x is True for x in proof["checks"].values()))
    except (OSError,ValueError,KeyError,TypeError):
        responsibility=False
    for result,code in ((fidelity,"FIDELITY_RAW_PREFIX_MISMATCH"),(coherence,"COHERENCE_LINEAGE_MISMATCH"),(responsibility,"RESPONSIBILITY_EVIDENCE_RECORD_INVALID")):
        if not result:findings.append(code)
    report={"valid":not findings,"findings":findings,"fidelity":fidelity,"coherence":coherence,
            "responsibility_record_hash_and_shape_verified":responsibility,
            "candidate_sha256":proposal["candidate_sha256"],"responsibility_ref":deepcopy(responsibility_ref),
            "evidence_scope":"LOCAL_RECORD_AND_STRUCTURAL_TEST_CONTRACT_NOT_PROOF_OF_EXTERNAL_EXECUTION",
            "global_behavioral_equivalence":False,"semantic_canonization":False}
    return {**report,"report_sha256":_digest(report)}


def resume_sandhi(state:Any,ticket:Any,proposal:Any,triad:Any,*,evidence_dir:Path,responsibility_ref:Any)->dict[str,Any]:
    """Atomic in-memory result: revalidate state, candidate and triune receipt before return.

    The old object is unchanged. Durable atomic commit by the owner's ledger,
    live cursor advance and real runtime effect remain outside this candidate.
    """
    expected=verify_triune_candidate(state,ticket,proposal,evidence_dir=evidence_dir,responsibility_ref=responsibility_ref)
    if not expected["valid"] or expected!=triad:
        raise ValueError("Cannot resume without fresh valid triune candidate evidence record")
    new=deepcopy(proposal["candidate"])
    new["resume"]={"state":"LOCAL_CANDIDATE_RESUMED","durable_commit_state":"NÃO DEMONSTRADO",
                   "cursor":deepcopy(ticket["cursor"]),"ticket_sha256":_digest(ticket),
                   "candidate_sha256":proposal["candidate_sha256"],"triune_report_sha256":triad["report_sha256"],
                   "scope":"COPY_ONLY_NO_DURABLE_WRITE_OR_RUNTIME_ACTIVATION"}
    new.setdefault("resume_history",[]).append(deepcopy(new["resume"]))
    _validate_state(new)
    return new


CYCLE_SOURCE = "Sentinel_a7d2f32f35f48191b1a387cb10c9091f"
CYCLE_SOURCE_PATH = "records/sources/USER-MATRIX-CYCLES-20261230.md"
CYCLE_SOURCE_SHA256 = "82f29f51ac0154fa765d3a77090a6db2b877add8cdca70aee1e8746ac1b042be"
CYCLE_MODEL_DIGEST = "5d3408f39e26dbdd0a74a4748b8b0db8ebdf656a2091d809b066db2f1bff2dbc"
PREDECESSOR_COMMIT = "ed1588af663622f3042c48c27777bce317f0a9e6"


def load_cycle_foundations()->dict[str,Any]:
    return json.loads(files("ccro_cycle.data").joinpath(RESOURCE).read_text(encoding="utf-8"))


def validate_cycle_foundations(model:Any)->dict[str,Any]:
    """Validate the exact received candidate inventory and graph, not its universality."""
    from .genealogy_graph import load_genealogy_graph
    findings=[]
    def require(condition,code):
        if not condition:findings.append({"code":code,"path":"matrix-cycle-foundations"})
    if not isinstance(model,dict):
        return {"valid":False,"findings":[{"code":"CYCLE_MODEL_REQUIRED"}],"canonicalized":False,"semantic_execution":False}
    try:
        require(_digest(model)==CYCLE_MODEL_DIGEST,"CYCLE_DOCUMENT_DIGEST_MISMATCH")
    except (TypeError,ValueError,RecursionError):
        require(False,"CYCLE_DOCUMENT_DIGEST_MISMATCH")
    require(model.get("matrix_id")=="CCRO-27-POSITION-UNIFIED-001" and model.get("schema_version")=="1.0.0"
            and model.get("canonicalized") is False and model.get("semantic_execution") is False
            and model.get("state")=="PROJETADO","CYCLE_STATE_OR_IDENTITY")
    source=model.get("source")
    require(isinstance(source,dict) and source.get("message_id")==CYCLE_SOURCE
            and source.get("path")==CYCLE_SOURCE_PATH and source.get("sha256")==CYCLE_SOURCE_SHA256,"CYCLE_SOURCE_INVALID")
    local=Path(__file__).resolve().parents[2]/CYCLE_SOURCE_PATH
    if local.is_file():
        require(sha256(local.read_bytes()).hexdigest()==CYCLE_SOURCE_SHA256,"CYCLE_SOURCE_CHANGED")
    prev=model.get("predecessor")
    prev_raw=files("ccro_cycle.data").joinpath("ccro-matrix-fusion.v1.json").read_bytes()
    require(isinstance(prev,dict) and prev.get("commit")==PREDECESSOR_COMMIT
            and prev.get("sha256")==sha256(prev_raw).hexdigest(),"CYCLE_PREDECESSOR_CHANGED")
    legacy=load_matrix_fusion()
    require(validate_matrix_fusion(legacy)["valid"],"CYCLE_PREDECESSOR_INVALID")
    graph=load_genealogy_graph()
    kinds={n["id"]:n["kind"] for n in graph["nodes"]}
    cycles=model.get("cycles")
    if not isinstance(cycles,list) or len(cycles)!=3 or not all(isinstance(x,dict) for x in cycles):
        require(False,"CYCLE_COUNT");cycles=[]
    all_ids=[];fruit_ids=[]
    for i,c in enumerate(cycles,1):
        require(type(c.get("cycle")) is int and c["cycle"]==i
                and c.get("matrix_id")==legacy["operational_positions"][(i-1)*9]["matrix_id"]
                and c.get("positions")==list(range((i-1)*9+1,i*9+1))
                and c.get("range")==[(i-1)*9+1,i*9]
                and c.get("state")=="PROJETADO" and c.get("semantic_execution") is False,
                "CYCLE_POSITION_BINDING")
        for prefix,field,kind,suffixes in (("F","foundations","FOUNDATION",("E","M")),
                    ("P","principles","PRINCIPLE",("1","2","3")),("L","laws","LAW",("1","2","3")),("R","rules","RULE",("1","2","3"))):
            expected=[f"{prefix}{i}.{j}" for j in suffixes]
            rows=c.get(field)
            if not isinstance(rows,list) or len(rows)!=len(expected) or not all(isinstance(x,dict) for x in rows):
                require(False,"CYCLE_FPLR_COVERAGE");continue
            require([x.get("id") for x in rows]==expected,"CYCLE_FPLR_IDENTITY")
            for x in rows:
                if isinstance(x.get("id"),str):all_ids.append(x["id"])
                w=x.get("scientific_crosswalk")
                require(_txt(x.get("definition")) and _txt(x.get("source_line")) and _txt(x.get("name"))
                        and x.get("scope")=="RECEIVED_20261230_1423_NOT_CANONICAL"
                        and x.get("epistemic_state") in ("PROJETADO","HIPÓTESE")
                        and isinstance(w,dict) and isinstance(w.get("existing_id"),str) and kinds.get(w["existing_id"])==kind
                        and isinstance(w.get("source_id"),str) and kinds.get(w["source_id"])=="DISCIPLINE_SOURCE"
                        and w.get("relation")=="CANDIDATE_FUNCTIONAL_SUPPORT_NOT_EQUIVALENCE"
                        and _txt(w.get("limit")),"CYCLE_FPLR_SCIENTIFIC_LINK")
        fruits=c.get("fruits")
        expected_fruits=[f"CYCLE-{i}-FRUIT-{prefix}" for prefix in ("F","P","L","R")]
        if not isinstance(fruits,list) or len(fruits)!=4 or not all(isinstance(x,dict) for x in fruits):
            require(False,"CYCLE_FRUIT_COVERAGE");continue
        require([x.get("id") for x in fruits]==expected_fruits,"CYCLE_FRUIT_IDENTITY")
        for f in fruits:
            if isinstance(f.get("id"),str):fruit_ids.append(f["id"])
            poles=f.get("poles")
            require(isinstance(poles,list) and len(poles)==2 and all(_txt(x) for x in poles)
                    and poles[0]!=poles[1] and f.get("state")=="NÃO DEMONSTRADO","CYCLE_DUAL_FRUIT")
    require(len(all_ids)==len(set(all_ids))==33 and len(fruit_ids)==len(set(fruit_ids))==12,"CYCLE_UNIQUE_COVERAGE")
    ids=set(all_ids+fruit_ids)
    relations=model.get("relations")
    keys=set()
    if not isinstance(relations,list) or len(relations)!=183:
        require(False,"CYCLE_RELATION_COVERAGE");relations=[]
    for r in relations:
        if not isinstance(r,dict) or any(not isinstance(r.get(k),str) for k in ("from","to","relation","scope","state")):
            require(False,"CYCLE_RELATION_FORMAT");continue
        key=(r["from"],r["to"],r["relation"],r["scope"])
        require(r["from"] in ids and r["to"] in ids and key not in keys and r["state"]=="PROJETADO"
                and r["scope"] in ("INTRACYCLE","INTERCYCLE"),"CYCLE_RELATION_IDENTITY")
        keys.add(key)
    for a,b,k,s in tuple(keys):
        if k in ("FEEDS_NEXT_CYCLE","FRUIT_FEEDBACK"):
            require((b,a,"RETROACTIVE_REVIEW",s) in keys,"CYCLE_RECIPROCAL_RETURN_REQUIRED")
    require(model.get("law_refs")==[x["id"] for x in legacy["audit_laws"]]
            and model.get("operator_refs")==[x["id"] for x in legacy["recursive_operators"]]
            and model.get("return_edge")==[27,"1_PRIME"]
            and model.get("relation_semantics")=="CANDIDATE_TYPED_REVIEW_LINKS_NOT_CAUSAL_FACTS",
            "CYCLE_GOVERNANCE_BOUNDARY")
    return {"valid":not findings,"findings":findings,"cycle_count":len(cycles),"fplr_count":len(all_ids),
            "fruit_count":len(fruit_ids),"relation_count":len(keys),
            "canonicalized":False,"semantic_execution":False,
            "state":"PROJETADO" if not findings else "BLOQUEADO",
            "source_scope":"LOCAL_TRANSCRIPTION_HASH_VERIFIED" if local.is_file() else "PINNED_TRANSCRIPTION_REFERENCE_ONLY"}


def compare_behavior(scenarios:Any,legacy,candidate)->dict[str,Any]:
    """Run bounded number of explicitly caller-authorized pure fixture scenarios.

    This is NOT a sandbox for arbitrary code; callers may provide only trusted
    finite pure fixture functions with external timeout control. No universal
    behavior, network calls or production consequences may be inferred.
    """
    if not isinstance(scenarios,list) or not 0<len(scenarios)<=128 or not callable(legacy) or not callable(candidate):
        raise ValueError("Explicit finite fixture corpus and comparators required")
    ids=set();results=[];mismatches=[]
    for case in scenarios:
        if not isinstance(case,dict) or set(case)!={"id","input"} or not _txt(case["id"],128) or case["id"] in ids:
            raise ValueError("Unique scenario IDs required")
        if len(json.dumps(case["input"],ensure_ascii=False,allow_nan=False).encode())>65536:
            raise ValueError("Scenario input too large")
        ids.add(case["id"])
        def observe(fn):
            try:
                value=fn(deepcopy(case["input"]))
                encoded=json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
                if len(encoded)>65536:raise ValueError("Bounded fixture result required")
                return {"return_sha256":sha256(encoded).hexdigest()}
            except Exception as exc:
                return {"error_type":type(exc).__qualname__,"unverified":True}
        a,b=observe(legacy),observe(candidate)
        equal=a==b and "return_sha256" in a
        if not equal:mismatches.append(case["id"])
        results.append({"scenario_id":case["id"],"input_sha256":_digest(case["input"]),"legacy":a,"candidate":b,"matched":equal})
    return {"total":len(results),"matched":len(results)-len(mismatches),"mismatches":mismatches,"results":results,
            "finite_equivalence_observed":not mismatches,"global_behavioral_equivalence":False,
            "next_state":"FINITE_CORPUS_MATCH_OBSERVED" if not mismatches else "NOVA_INVESTIGAÇÃO",
            "scope":"CALLER_AUTHORIZED_PURE_FINITE_FIXTURE_OUTPUT_DIGESTS"}


def assess_neighbor_budgets(expected_owners:Any,measures:Any)->dict[str,Any]:
    """Evaluate declared finite neighbor budget data without extrapolating to the ecosystem."""
    import math
    if not isinstance(expected_owners,list) or not 0<len(expected_owners)<=256 or not all(_txt(x,256) for x in expected_owners) or len(set(expected_owners))!=len(expected_owners) or not isinstance(measures,list) or len(measures)>2048:
        raise ValueError("Explicit finite owner set and measurement records required")
    seen=set();keys=set();findings=[]
    for m in measures:
        if not isinstance(m,dict) or set(m)!={"owner","metric","unit","window","method","before","after","limit"} or not all(_txt(m[k],256) for k in ("owner","metric","unit","window","method")) or not all(type(m[k]) in (float,int) and 0<=m[k]<=1e300 and math.isfinite(m[k]) for k in ("before","after","limit")):
            findings.append("NEIGHBOR_MEASUREMENT_INVALID");continue
        key=(m["owner"],m["metric"],m["unit"],m["window"])
        if key in keys:findings.append("NEIGHBOR_MEASUREMENT_DUPLICATE")
        keys.add(key);seen.add(m["owner"])
        if m["after"]>m["limit"]:findings.append("NEIGHBOR_BUDGET_EXCEEDED:"+m["owner"])
    if seen!=set(expected_owners):findings.append("NEIGHBOR_COVERAGE_INCOMPLETE")
    return {"valid":not findings,"findings":findings,"global_ecosystem_health_demonstrated":False,
            "scope":"DECLARED_FINITE_MEASUREMENT_RECORDS_NOT_RUNTIME_MONITOR"}


def verify_cross_fruit_measurements(measures:Any,*,evidence_dir:Path)->dict[str,Any]:
    """Check all five dimensions have explicit method, unit and hash-bound records.

    No universal threshold or common scalar is introduced. Evidence file integrity
    does not establish measurement accuracy, proportionality or benefit; these
    remain for the owner's instrument/calibration and criteria.
    """
    import math
    required={"intensity","depth","cost","time","fruit"}
    seen=set();findings=[]
    if not isinstance(measures,list) or len(measures)!=len(required):
        return {"valid":False,"findings":["CROSS_FRUIT_DIMENSION_COVERAGE"],"fruit_validated":False}
    for m in measures:
        if not isinstance(m,dict) or set(m)!={"dimension","value","unit","method","window","owner","evidence_ref"} or not (
                isinstance(m["dimension"],str) and m["dimension"] in required
                and type(m["value"]) in (float,int) and 0<=m["value"]<=1e300 and math.isfinite(m["value"])
                and all(_txt(m[k],256) for k in ("unit","method","window","owner"))):
            findings.append("CROSS_FRUIT_MEASURE_INVALID");continue
        if m["dimension"] in seen:findings.append("CROSS_FRUIT_DIMENSION_DUPLICATE")
        seen.add(m["dimension"])
        ref=m["evidence_ref"]
        try:
            if not isinstance(ref,dict) or set(ref)!={"path","sha256"}: raise ValueError("reference")
            relative=Path(ref["path"]);base=Path(evidence_dir).resolve();path=(base/relative).resolve()
            if relative.is_absolute() or ".." in relative.parts or base not in path.parents or path.stat().st_size>65536:
                raise ValueError("Evidence path or size bound")
            ok,_=verify_evidence_refs([ref],evidence_dir)
            if not ok:raise ValueError("evidence integrity")
        except (OSError,ValueError,TypeError,KeyError):
            findings.append("CROSS_FRUIT_EVIDENCE_INVALID:"+m["dimension"])
    if seen!=required:findings.append("CROSS_FRUIT_DIMENSION_COVERAGE")
    return {"valid":not findings,"findings":findings,"fruit_validated":False,
            "scope":"FIVE_MEASUREMENT_RECORDS_HASH_BOUND_NOT_EMPIRICAL_VALIDATION",
            "proportion_index_state":"HIPÓTESE"}
