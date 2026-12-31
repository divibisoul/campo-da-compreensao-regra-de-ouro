"""Append-only retrospective review of six source gaps in the existing capability registry.

The earlier edition remains authoritative as the historical record. This
read-only projection checks identity, scope and source continuity, not external
CI signatures, field effectiveness or activation.
"""
from hashlib import sha1
from importlib.resources import files
import json,re

RESOURCE="ccro-capability-genealogy-evidence-review.v1.json"
BASE="ccro-capability-genealogy.v1.json"
HEX40=re.compile("[0-9a-f]{40}")
CURRENT_NATIVE={
    "ECC":"CURRENT_SOURCE_DERIVED_NATIVE_COMPARISON_AND_SIGNED_LOCAL_GATEWAY",
    "Mycelium":"CURRENT_PINNED_SOURCE_WINDOW_AND_CACHE_GUARD",
    "Cognitive-Workspace":"CURRENT_SOURCE_DERIVED_LEXICAL_SCORER",
    "Ravana":"CURRENT_SOURCE_DERIVED_AGGREGATION",
}
BOUNDARY={"Octos":"CURRENT_UNREVIEWED_BINARY_REJECTION_ONLY",
          "Recuris":"CURRENT_PARSER_AND_CONTRACT_BOUNDARIES_ONLY"}

def _require(x,code):
    if not x:raise ValueError(code)

def load_evidence_review():
    return json.loads(files("ccro_cycle.data").joinpath(RESOURCE).read_text(encoding="utf8"))

def assess_recovery_evidence_review(candidate):
    original=load_evidence_review()
    raw=files("ccro_cycle.data").joinpath(BASE).read_bytes()
    blob=sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
    _require(type(candidate) is dict and set(candidate)==set(original) and
             candidate["source_registry_blob"]==blob=="4f77a92b64a192d254635600098c48ad60e531f0",
             "RECOVERY_REVIEW_ANCESTRAL_REGISTRY")
    old=json.loads(raw);known={r["id"]:r for r in old["historical_sources"]}
    rows=candidate["rows"]
    _require(type(rows) is list and len(rows)==6 and {r["id"] for r in rows}==set(CURRENT_NATIVE)|set(BOUNDARY),
             "RECOVERY_REVIEW_IDENTITY_SET")
    for row in rows:
        i=row["id"];a=row["ancestral_source"];c=row["current"];h=row["historical_proof"]
        _require(a==known[i] and a["current_state"]=="CURRENT_LACUNA" and
                 row["genealogy"]["ancestral_pin"]==a["pin"],"RECOVERY_REVIEW_PREDECESSOR")
        _require(c["scope"]==(CURRENT_NATIVE|BOUNDARY)[i],"RECOVERY_REVIEW_SCOPE_PROMOTION")
        _require(all(type(x) is str and HEX40.fullmatch(x) for x in
                     (h["head"],h["code_blob"],h["source_document_blob"],c["head"],c["code_blob"])) and
                 type(c["run"]) is int and type(c["job"]) is int and
                 c["byte_identical_to_historical"]==(h["code_blob"]==c["code_blob"]),
                 "RECOVERY_REVIEW_PROVENANCE")
        _require(not c["runtime_activation"] and not c["canonical_promotion"] and not c["herdada"]
                 and row["genealogy"]["descendant_heredada"]=="LACUNA","RECOVERY_REVIEW_NO_AUTHORITY")
    _require(candidate["unreopened_remaining"]==[r for r in old["historical_sources"] if r["id"] not in set(CURRENT_NATIVE)|set(BOUNDARY)],
             "RECOVERY_REVIEW_OMITTED_SOURCE")
    _require(candidate==original,"RECOVERY_REVIEW_VERSIONED_EVIDENCE_REQUIRED")
    return {"historical_sources_total":len(known),"historical_gaps_reviewed":6,
            "current_local_native_mechanisms_referenced":4,"current_boundary_only_referenced":2,
            "openmind":"LACUNA","runtime_activation":False,"canonical_promotion":False,
            "external_ci_independently_attested":False,"herdada":False,
            "scope":"VERSIONED_SOURCE_EVIDENCE_REFERENCE_VALIDATION"}
