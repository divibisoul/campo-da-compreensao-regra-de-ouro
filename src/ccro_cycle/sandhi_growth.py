"""Append-only review of Sandhi attributes. No native inheritance or L1 writes."""
from copy import deepcopy
from .matrix_cycles import _digest

KINDS = ("F", "P", "L", "R")
AXES = {"vertical": ("subida", "descida"), "horizontal": ("frente", "trás"),
        "lateral": ("direita", "esquerda"), "radial": ("dentro", "fora"),
        "temporal": ("futuro", "passado")}
DIRECTIONS = tuple(d for pair in AXES.values() for d in pair)


def _require(ok, code):
    if not ok:
        raise ValueError(code)


def _text(value):
    return type(value) is str and value == value.strip() and bool(value)


def _snapshot(identities, evidence):
    _require(type(identities) is dict and identities and type(evidence) is dict,
             "GROWTH_INPUT")
    rows = {}
    for owner, attributes in identities.items():
        _require(_text(owner) and type(attributes) is dict and set(attributes) == set(KINDS),
                 "GROWTH_BASE")
        for kind in KINDS:
            group = attributes[kind]
            _require(type(group) is list and group, "GROWTH_EMPTY_CLASS")
            for ref in group:
                _require(_text(ref) and ref not in rows, "GROWTH_REFERENCE")
                rows[ref] = (owner, kind)
    _require(all(_text(k) and _text(v) for k, v in evidence.items()), "GROWTH_EVIDENCE")
    return rows


def seed(owner, attributes):
    """A new identity starts with one distinct reference per class."""
    _require(type(attributes) is dict and set(attributes) == set(KINDS), "GROWTH_SEED")
    result = {owner: {k: [attributes[k]] for k in KINDS}}
    _snapshot(result, {})
    return result


def review(identities, evidence, events, *, anchor):
    """Replay a finite journal against a caller-held base. Evidence is referenced only."""
    groups = deepcopy(identities)
    rows = _snapshot(groups, evidence)
    base = _digest([groups, evidence])
    _require(base == anchor and type(events) is list, "GROWTH_DRIFT")
    head, journal, seen = base, [], set()
    pending = set()
    for event in events:
        _require(type(event) is dict and set(event) == {
            "id", "from", "to", "direction", "kind", "attribute", "definition",
            "preventive", "generative", "prior"
        } and all(_text(v) for v in event.values()), "GROWTH_CONTRACT")
        _require(event["prior"] == head and event["id"] not in seen, "GROWTH_ORDER")
        _require(event["direction"] in DIRECTIONS and event["kind"] in KINDS, "GROWTH_AXIS")
        left, right = event["from"], event["to"]
        _require(left in rows and right in rows, "GROWTH_MISSING_RELATION")
        proof = (event["preventive"], event["generative"])
        _require(all(p in evidence for p in proof) and evidence[proof[0]] != evidence[proof[1]],
                 "GROWTH_DUAL_EVIDENCE")
        ref = event["attribute"]
        _require(ref not in rows, "GROWTH_REWRITE")
        owner = rows[right][0]
        groups[owner][event["kind"]].append(ref)
        rows[ref] = (owner, event["kind"])
        pending.add(owner)
        seen.add(event["id"])
        head = _digest(event)
        journal.append({"event": deepcopy(event), "head": head, "owner": owner,
                        "state": "CANDIDATE_ONLY"})
    return {"base": base, "head": head, "journal": journal, "groups": groups,
            "pending_review": sorted(pending), "reference_count": len(rows),
            "ordered_questions": len(rows)**2, "native_inheritance": False,
            "canonical_promotion": False, "training_authorized": False}


def resume(saved, identities, evidence, events, *, trusted_head):
    """Require a separately held checkpoint, including when a suffix was removed."""
    previous = [row["event"] for row in saved["journal"]]
    rebuilt = review(identities, evidence, previous, anchor=saved["base"])
    _require(rebuilt["head"] == trusted_head and _digest(rebuilt) == _digest(saved),
             "GROWTH_CHECKPOINT")
    return review(identities, evidence, previous + events, anchor=saved["base"])


def catalogue_inputs():
    """Keep occurrence IDs distinct. Do not guess the initial four of older snapshots."""
    from .mission_affinity import load_genealogy_audit, assess_genealogy_audit
    data = load_genealogy_audit()
    assess_genealogy_audit(data)
    groups, sources, gaps = {}, {}, []
    for i, record in enumerate(data["records"], 1):
        owner = record["fruit_id"]
        groups[owner] = {k: [] for k in KINDS}
        for j, item in enumerate(record["fplr"], 1):
            ref = f"{i:02}.{j:02}"
            groups[owner][item["kind"][0].upper()].append(ref)
            sources[ref] = _digest(item)
            if not (item.get("definition") or item.get("label")):
                gaps.append(ref)
    return groups, sources, gaps


def catalogue_review():
    groups, sources, gaps = catalogue_inputs()
    result = review(groups, sources, [], anchor=_digest([groups, sources]))
    return {**result, "source_gaps": gaps, "scope": "HISTORICAL_OCCURRENCES_ONLY"}
