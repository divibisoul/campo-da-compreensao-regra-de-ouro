"""Relational ordering keeps original source references; no rewritten prompt or ancestry inference."""
from importlib.resources import files
from collections import Counter
import json,re
from .soul_mission_audit import load_unified_mission,review_cumulative_revision,_require
from .mission_accounting import load_accounting,review_accounting
from .matrix_cycles import _digest

VIEW="ccro-mission-affinity-view.v1.json"
GENEALOGY="ccro-sandhi-genealogy-audit.v1.json"
HEX=re.compile("[0-9a-f]{64}")
FRUIT=re.compile("SANDHI-FRUIT:[0-9a-f]{64}")

def _read(name):
    return json.loads(files("ccro_cycle.data").joinpath(name).read_text(encoding="utf-8"))

def load_affinity_view():
    return _read(VIEW)

def load_genealogy_audit():
    return _read(GENEALOGY)

def assess_affinity_view(candidate):
    """Verify source conservation and generate one combined review input."""
    base=load_unified_mission()
    accounting=load_accounting()
    stats=review_accounting(accounting)
    original=load_affinity_view()
    _require(type(candidate) is dict and set(candidate)==set(original) and
             candidate["schema"]=="ccro.soul.mission-affinity-view@1.0.0" and
             candidate["scope"]=="RELATIONAL_ORDER_SOURCE_POINTERS_NOT_TEXT_REPLACEMENT" and
             candidate["base_registry_sha256"]==accounting["base_registry_sha256"] and
             candidate["accounting_edition_sha256"]==stats["source_edition_sha256"] and
             candidate["all_directives_required"] is True and candidate["similarity_is_not_genealogy"] is True and
             candidate["canonical_promotion"] is False,"AFFINITY_SCOPE")
    groups=candidate["groups"]
    _require(type(groups) is list and len(groups)==6 and
             [g.get("phase") for g in groups]==["BEGINNING","BEGINNING","MIDDLE","MIDDLE","MIDDLE","END"],
             "AFFINITY_PHASES")
    order=[n for g in groups for n in g["primary"]]
    _require(all(type(n) is int for n in order) and sorted(order)==list(range(1,51)),
             "AFFINITY_SOURCE_LOSS_OR_DUPLICATION")
    _require(_digest(groups)==_digest(original["groups"]),"AFFINITY_CLASSIFICATION_REVISION_REQUIRED")
    pointers=candidate["sources"]
    _require(type(pointers) is list and all(type(r) is dict and type(r.get("number")) is int for r in pointers) and [r.get("number") for r in pointers]==order,"AFFINITY_POINTER_ORDER")
    for r in pointers:
        n=r["number"];h=r["original_text_sha256"]
        _require(set(r)=={"number","source_id","source_extraction","original_text_sha256"} and
                 r["source_id"]==base["entries"][n-1]["message_id"],"AFFINITY_SOURCE_BINDING")
        if r["source_extraction"]=="EXACT_ROOM_READ":
            _require(type(h) is str and HEX.fullmatch(h),"AFFINITY_SOURCE_DIGEST")
        else:
            _require(r["source_extraction"]=="SOURCE_REFERENCE_ONLY_READ_UNAVAILABLE" and h is None,
                     "AFFINITY_NO_FABRICATED_SOURCE")
    _require(pointers==original["sources"] and _digest(candidate["append_entry"])==_digest(original["append_entry"]),
             "AFFINITY_SOURCE_OR_APPEND_REWRITTEN")
    revision=review_cumulative_revision(base["entries"]+accounting["append_entries"]+[candidate["append_entry"]])
    missing=[r["number"] for r in pointers if r["original_text_sha256"] is None]
    # This is a single cumulative input set. The original chronological registry
    # is not reordered. These source pointers do not substitute for user text.
    all_ids=[r["source_id"] for r in pointers]+[r["message_id"] for r in accounting["append_entries"]]+[candidate["append_entry"]["message_id"]]
    return {"source_count":len(all_ids),"source_ids":all_ids,"relational_order":order,
            "chronological_prefix_preserved":revision["original_prefix_preserved"],
            "open_criteria_occurrences":stats["open_criteria_occurrences"],
            "source_export_lacuna":missing,"source_texts_edited":False,
            "scope":"ONE_COMBINED_REVIEW_INPUT_ALL_REFERENCES_NOT_RUNTIME_EXECUTION",
            "runtime_verified":False,"canonical_promotion":False}

def verify_combined_coverage(observed_source_ids):
    """Reject an execution review that silently omits a directive or splits the mission."""
    plan=assess_affinity_view(load_affinity_view())
    _require(type(observed_source_ids) is list and
             all(type(x) is str for x in observed_source_ids) and
             Counter(observed_source_ids)==Counter(plan["source_ids"]),"AFFINITY_INCOMPLETE_SINGLE_MISSION")
    return {**plan,"all_source_references_accounted":True,"action_authorized":False}

def assess_genealogy_audit(candidate):
    """Validate audit references, not evidence of new inheritance or biological co-birth."""
    original=load_genealogy_audit()
    _require(type(candidate) is dict and set(candidate)==set(original) and
             candidate["schema"]=="ccro.soul.sandhi-genealogy-audit@1.0.0" and
             candidate["canonical_promotion"] is False,"GENEALOGY_AUDIT_SCOPE")
    records=candidate["records"]
    _require(type(records) is list and len(records)==17,"GENEALOGY_SOURCE_COUNT")
    ids=[r.get("fruit_id") for r in records]
    _require(len(set(ids))==17 and all(type(i) is str and FRUIT.fullmatch(i) for i in ids),
             "GENEALOGY_DUPLICATE_ID")
    by_id={r["fruit_id"]:r for r in records}
    historic=_read("ccro-sandhi-identity-review-catalog.v1.json")["records"]
    for h in historic:
        r=by_id.get(h["fruit_id"])
        _require(r is not None and r["identity"]==h["owner"] and r["source"]["registration_sha256"]==h["registration_sha256"]
                 and r["fplr"]==h["fplr"],"GENEALOGY_HISTORICAL_SOURCE_DRIFT")
    for r in records:
        _require(r["herdada"] is False and set(r["relations"])=={"ancestral","lateral","descendant"} and
                 type(r["attributes"]) is dict and type(r["fplr"]) is list,"GENEALOGY_NO_FALSE_HERITAGE")
        for direction,edge in r["relations"].items():
            _require(type(edge["refs"]) is list and len(set(edge["refs"]))==len(edge["refs"]) and
                     all(i in by_id and i!=r["fruit_id"] for i in edge["refs"]),"GENEALOGY_DANGLING_OR_SELF_CAUSE")
            other={"ancestral":"descendant","descendant":"ancestral","lateral":"lateral"}[direction]
            for i in edge["refs"]:
                _require(r["fruit_id"] in by_id[i]["relations"][other]["refs"],"GENEALOGY_RECIPROCITY")
    _require(candidate==original,"GENEALOGY_AUDIT_REVISION_REQUIRES_SOURCE_PROOF")
    pair=candidate["relations"]["verified_local_cycle_pair"]
    source=candidate["relations"]["verified_review_source_pairs"]
    _require(len(pair)==1 and len(source)==2 and candidate["relations"]["birth_cohorts_verified"]==0
             and candidate["relations"]["heredada_full_verified"]==0,"GENEALOGY_FALSE_PROMOTION")
    return {"record_count":17,"historical_catalog_count":len(historic),"local_rechecked_count":7,
            "observed_local_predecessor_pairs":len(pair),"observed_source_review_pairs":len(source),
            "birth_cohorts_verified":0,"native_inheritance_verified":0,
            "scope":"IDENTITY_REFERENCE_AND_RECIPROCITY_REVIEW_NOT_NEW_EFFECT",
            "canonical_promotion":False,"audit_sha256":_digest(candidate)}
