"""Versioned source genealogy snapshot; descriptive only, never executes a capability."""
from hashlib import sha256
from importlib.resources import files
import json
import re

_SCHEMA = "ccro.capability-genealogy@1.0.0"
# The reviewed canonical JSON digest is filled when this immutable snapshot is built.
_EXPECTED_SHA = "db32dc98c8b20eced7180df8772cfcc71b5c9a85f4b3afaf2e5e1159bf7891c1"
_HEX40 = re.compile(r"[0-9a-f]{40}\Z")
_HEX64 = re.compile(r"[0-9a-f]{64}\Z")
_IDS = set("guarded-vagus mem0-history ouro-reflection decision-trace-integrity bijux-octacore fedml-snapshot langfuse-trace matrix-six-role n01-native n02-peer-reference n03-peer-reference n04-native n05-native n06-native jev-native nats-receipt".split())
_ORIGINS = set("ECC Bijux Autogenesis FedML Recuris Langfuse Octos Mem0 Mycelium nats.go Ravana OpenMind-Conductor Cognitive-Workspace Ouro-Loop".split())
_REFS = set("SARA67 SARA68 SARA69 SARA70 N07-205 N07-206 N07-207 N07-208 N01-124 N02-75 N03-58 N04-59 N05-61 N06-55 JEV-11".split())
_GROUPS = {"n01-native":"n01jev","jev-native":"n01jev","n02-peer-reference":"peer","n03-peer-reference":"peer","n04-native":"n456","n05-native":"n456","n06-native":"n456","mem0-history":"mem","nats-receipt":"mem"}

def load_capability_genealogy():
    return json.loads(files("ccro_cycle.data").joinpath("ccro-capability-genealogy.v1.json").read_text(encoding="utf-8"))

def digest(v):
    return sha256(json.dumps(v,sort_keys=True,ensure_ascii=False,separators=(",",":"),allow_nan=False).encode()).hexdigest()

def validate_capability_genealogy(m):
    """Check the exact reviewed snapshot and structural invariants; no source network call."""
    findings=[]
    def fail(s): findings.append(s)
    def hx(v,pat=_HEX40): return isinstance(v,str) and pat.fullmatch(v) is not None
    def nonempty(v): return isinstance(v,str) and bool(v.strip())
    if not isinstance(m,dict):
        return {"valid":False,"findings":["object_required"],"scope":"STRUCTURAL_ONLY"}
    try:
        snapshot=digest(m)
    except (TypeError,ValueError):
        return {"valid":False,"findings":["noncanonical_json"],"scope":"STRUCTURAL_ONLY"}
    if snapshot!=_EXPECTED_SHA:fail("snapshot_digest")
    if m.get("schema")!=_SCHEMA or m.get("knowledge_state")!="PROJETADO" or m.get("canonical_promotion") is not False or m.get("runtime_execution") is not False:fail("identity_or_promotion")
    a=m.get("audit_anchor",{})
    if not isinstance(a,dict) or (a.get("heads"),a.get("gitlinks"),a.get("historical_sources"),a.get("sha256"))!=(964,3699,14,"8e59019cb1ba02cbfd08521be447e9fd31982323307950736d60636b104b6ba3") or a.get("scope")!="SOURCE_AUDIT_ONLY":fail("audit_anchor")
    p=m.get("prior_inventory",{})
    # Explicit historical reference, not a replacement or a claim of complete inventory.
    if not isinstance(p,dict) or p.get("sha256")!="0b374bc9243ce4a70c9e36c47d0b08eb38dafbe2935f12a74cc66ef341222ee1" or p.get("origin_count")!=51 or p.get("superseded") is not False:fail("prior_inventory")
    refs=m.get("refs",{});rows=m.get("capabilities");historical=m.get("historical_sources")
    if not isinstance(refs,dict):refs={};fail("refs")
    if set(refs)!=_REFS:fail("ref_identity")
    for k,r in refs.items():
        if not isinstance(r,dict) or not all(hx(r.get(f)) for f in ("head","tree","base")) or r.get("draft") is not True or r.get("merged") is not False or type(r.get("pr")) is not int or not nonempty(r.get("repo")) or r.get("scope")!="PINNED_REVIEW_CANDIDATE":fail("ref:"+str(k))
    for a,b in [("SARA67","SARA68"),("SARA68","SARA69"),("SARA69","SARA70"),("N07-205","N07-206"),("N07-206","N07-207"),("N07-207","N07-208")]:
        x,y=refs.get(a,{}),refs.get(b,{})
        if not isinstance(x,dict) or not isinstance(y,dict) or x.get("head") is None or x.get("head")!=y.get("base"):fail("ancestry:"+a+":"+b)
    from .sandhi_network import load_constitution
    known={x["id"] for key in ("foundations","principles","laws","rules") for x in load_constitution()[key]}
    if not isinstance(rows,list) or not all(isinstance(r,dict) and nonempty(r.get("id")) for r in rows):rows=[];fail("capabilities")
    if len(rows)!=len(_IDS) or {r["id"] for r in rows}!=_IDS:fail("capability_identity")
    groups={}
    for r in rows:
        i=r["id"];f=r.get("fplr");src=r.get("source");ref=r.get("ref")
        if not isinstance(ref,str) or ref not in refs or r.get("deployment_state")!="NOT_EXECUTED" or r.get("canonical_promotion") is not False or r.get("evidence_state")!=("HISTORICAL_LOCAL_TREE_CARRY" if i=="nats-receipt" else "REAL_LOCAL"):fail(i+":scope")
        if not isinstance(src,dict) or not nonempty(src.get("identity")) or not hx(src.get("pin")):fail(i+":source")
        if not all(nonempty(r.get(k)) for k in ("evidence","limitation","reversal","evidence_group")):fail(i+":incomplete")
        group=r.get("evidence_group");ev=r.get("evidence_artifact")
        if not nonempty(group) or (_GROUPS.get(i) is not None and group!=_GROUPS[i]) or not isinstance(ev,dict) or not nonempty(ev.get("title")) or not hx(ev.get("sha256"),_HEX64):fail(i+":evidence")
        else:
            old=groups.get(group)
            if old is not None and old!=ev:fail(i+":group_conflict")
            groups[group]=ev
        if not isinstance(f,dict) or set(f)!=set("FPLR") or not all(isinstance(f[k],dict) and f[k].get("id")==f"CAPABILITY-GENEALOGY:{i}:{k}" and f[k]["id"] not in known and nonempty(f[k].get("definition")) for k in "FPLR"):fail(i+":fplr")
        inherited=r.get("inherits")
        if not isinstance(inherited,list) or not inherited or not all(isinstance(x,str) and x in known for x in inherited):fail(i+":inherits")
    if not isinstance(historical,list) or not all(isinstance(r,dict) and nonempty(r.get("id")) for r in historical):historical=[];fail("historical")
    if len(historical)!=len(_ORIGINS) or {r["id"] for r in historical}!=_ORIGINS:fail("historical_identity")
    for r in historical:
        i=r["id"]
        if i=="OpenMind-Conductor":
            if r.get("pin") is not None or r.get("current_state")!="LACUNA" or r.get("historical_scope")!="LACUNA":fail(i+":unknown_promotion")
        elif not hx(r.get("pin")) or r.get("historical_scope")!="LOCAL_MECHANISM_ONLY" or r.get("current_state") not in ("RESTORED_BOUNDED_LOCAL","HISTORICAL_LOCAL_TREE_CARRY","CURRENT_LACUNA"):fail(i+":scope")
    case=m.get("unresolved_concurrent")
    if not isinstance(case,dict) or case.get("four_owner_case")!={"requested":4,"confirmed":4,"reopened":4} or case.get("same_session_serial")!={"requested":10,"confirmed":10,"reopened":10} or case.get("ten_owner_case")!={"requested":10,"file_records_observed":10,"origin_ack_observed":1,"native_receipts_observed":8,"independent_reopen":"NOT_EXECUTED","raw_evidence":"UNAVAILABLE_AFTER_RESET","state":"UNCONFIRMED"}:fail("concurrency_scope")
    if any(m.get(k) is not False for k in ("all_27_positions_executed","all_964_branches_executed","all_30_physical_sends_executed")):fail("promotion")
    return {"valid":not findings,"findings":findings,"scope":"STRUCTURAL_ONLY","capability_count":len(rows),"historical_source_count":len(historical),"snapshot_sha256":snapshot if not findings else None}
