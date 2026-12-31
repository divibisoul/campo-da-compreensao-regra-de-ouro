"""One cumulative audit. Historical pairings are review links, never execution units."""
from .matrix_cycles import _digest
from .matrix_27 import load_27_position_matrix, validate_27_position_matrix, matrix_sandhi
from .mission_affinity import (load_affinity_view, verify_combined_coverage,
                               load_genealogy_audit, assess_genealogy_audit)
from .mission_accounting import load_accounting
from .soul_foundational_order import describe_foundational_order
from .soul_mission_audit import load_unified_mission, _require

REVIEW_PAIRS = ((1,22),(2,23),(3,4),(5,47),(6,49),(7,8),(9,10),(11,21),(12,17),
                (13,14),(15,19),(16,18),(20,48),(24,25),(26,30),(27,29),(28,31),
                (32,33),(34,45),(35,50),(36,37),(38,39),(40,41),(42,43),(44,46))


def apply_unified_mission():
    base, ledger, view = load_unified_mission(), load_accounting(), load_affinity_view()
    entries = base["entries"] + ledger["append_entries"] + [view["append_entry"]]
    coverage = verify_combined_coverage([r["message_id"] for r in entries])
    _require(sorted(n for pair in REVIEW_PAIRS for n in pair) == list(range(1,51)), "PAIR_PARTITION")
    matrix = load_27_position_matrix()
    _require(validate_27_position_matrix(matrix)["valid"] is True, "INVALID_ROOT_MATRIX")
    checks, links = {}, []
    for row in ledger["open_checks_by_source"]:
        n = row["number"]
        _require(row["message_id"] == entries[n-1]["message_id"], "CHECK_SOURCE")
        for index, label in enumerate(row["open_checks"], 1):
            checks.setdefault(label, []).append([n, index])
    _require(sum(map(len, checks.values())) == coverage["open_criteria_occurrences"], "CHECK_LOSS")
    for a,b in REVIEW_PAIRS:
        edges = [[x,y] for x,y in ((a,b),(b,a)) if y in entries[x-1]["related"]]
        _require(bool(edges), "UNSUPPORTED_PAIR")
        links.append({"chronology":[a,b], "recorded_references":edges,
                      "impact_review":[ref for refs in checks.values() for ref in refs if ref[0] in (a,b)]})
    reviews = []
    for group in view["groups"]:
        owned = [ref for refs in checks.values() for ref in refs if ref[0] in group["primary"]]
        reviews.append({**group, "criteria":owned, "amendments":[51,52,53]})
    _require(sorted(ref for g in reviews for ref in g["criteria"]) ==
             sorted(ref for refs in checks.values() for ref in refs), "SHARED_REVIEW_LOSS")
    body = dict(mission_id=base["mission_id"], command=base["master_prompt"],
                foundation=describe_foundational_order(), matrix_digest=_digest(matrix),
                genealogy=assess_genealogy_audit(load_genealogy_audit()),
                sources=entries, review_links=links, open_checks=checks,
                shared_reviews=reviews, export_gaps=coverage["source_export_lacuna"],
                runtime_verified=False, canonical_promotion=False)
    return {"manifest":body, "digest":_digest(body)}


def receipt(mission, history):
    """Recompute each local effect from its inputs before binding the run."""
    _require(len(history) == 3 and _digest(mission) == _digest(apply_unified_mission()), "MISSION_DRIFT")
    prior = []
    for n,record in enumerate(history,1):
        _require(record["cycle"] == f"matrix-review-{n}" and
                 _digest(matrix_sandhi(record["events"],prior)) == _digest(record), "RETURN_DRIFT")
        prior.append(record)
    binding = {"mission":mission["digest"], "cycles":[_digest(r) for r in prior]}
    return {**binding, "receipt":_digest(binding), "scope":"LOCAL_REPLAY_ONLY"}
