"""RO30 documentary review. The four birth fields and the four FPLR classes coexist."""
from copy import deepcopy
from hashlib import sha256
from math import isfinite
from .matrix_cycles import _digest
from .matrix_3x1 import audit
from .sandhi_growth import DIRECTIONS, _require, _text, seed

MODES = {"B-Sr": "abertura", "V-L": "preservacao", "S-Sk": "transmutacao"}
ROLES = ("V_prev", "H_gen", "R_Sandhi", "T_Jaco")


def _measure(x):
    return type(x) in (float, int) and 0 <= x <= 1 and isfinite(x)


def birth(fields, classes, *, original, anchor):
    """Caller retains a separate, trusted origin. Gamma here is normalized, not a frequency."""
    _require(type(fields) is dict and set(fields) == {"A1","A2","A3","A4"}, "OMNI_FIELDS")
    _require(type(original) is bytes and original.strip() and
             sha256(original).hexdigest() == anchor == fields["A1"], "OMNI_H0")
    pair = fields["A2"]
    _require(type(pair) is list and len(pair) == 2 and all(_text(s) for s in pair)
             and pair[0].casefold() != pair[1].casefold(), "OMNI_PAIR")
    v = fields["A3"]
    _require(type(v) is dict and set(v) == {"stage","mode","phase"} and
             _text(v["stage"]) and v["stage"] in MODES and v["mode"] == MODES[v["stage"]]
             and type(v["phase"]) in (float,int) and 0 <= v["phase"] <= 360, "OMNI_STAGE")
    s = fields["A4"]
    _require(type(s) is dict and set(s) == {"partner","gamma0"} and
             s["partner"] == pair[1] and _measure(s["gamma0"]), "OMNI_SEED")
    return {"fields": deepcopy(fields), "classes": seed(pair[0], classes)}


def examine(fields, classes, events, *, original, anchor, evidence, available, minimum, profiles=None):
    """Finite re-examination. No supplied PASS, automatic inheritance or global convergence."""
    start = birth(fields, classes, original=original, anchor=anchor)
    _require(_measure(minimum) and minimum > 0 and type(events) is list
             and type(evidence) is dict, "OMNI_POLICY")
    coverage = audit(available, scope="OMNI_LOCAL")
    head = _digest([start,minimum])
    domain = None
    if profiles is not None:
        from .domain_review import bind
        domain = bind(fields["A2"], profiles, classes)
        head = _digest([head, domain])
    journal, seen, used = [], set(), set()
    for event in events:
        _require(type(event) is dict and set(event) == {
            "origin","prior","pair","direction","gamma","attributes"
        } and event["prior"] == head, "OMNI_ORDER")
        owner = event["origin"]
        _require(_text(owner) and owner not in seen and event["pair"] == fields["A2"]
                 and event["direction"] in DIRECTIONS, "OMNI_LINEAGE")
        _require(_measure(event["gamma"]) and event["gamma"] >= minimum, "OMNI_GAMMA")
        attrs = event["attributes"]
        _require(type(attrs) is dict and set(attrs) in (set(ROLES[:3]),set(ROLES)),
                 "OMNI_FRUIT")
        proofs = {}
        for role, key in attrs.items():
            _require(_text(key) and key in evidence and type(evidence[key]) is bytes
                     and evidence[key].strip(), "OMNI_SOURCE")
            digest = sha256(evidence[key]).hexdigest()
            _require(digest not in used, "OMNI_REPEATED_EVIDENCE")
            used.add(digest)
            proofs[role] = digest
        seen.add(owner)
        head = _digest([event,proofs])
        journal.append({"event":deepcopy(event),"proofs":proofs,"head":head})
    return {**({"domain":domain} if domain is not None else {}), "birth":start,"journal":journal,"head":head,"coverage":coverage,
            "candidate_count":len(used),"review_directions":list(DIRECTIONS) if events else [],
            "reported_directions":sorted({e["direction"] for e in events}),
            "pending_directions":sorted(set(DIRECTIONS)-{e["direction"] for e in events}),
            "status":"DOCUMENTARY_REVIEW_ONLY","canonical_promotion":False,
            "native_inheritance":False,"training_authorized":False}


def reopen(saved, *, trusted_head, **inputs):
    expected = examine(**inputs)
    _require(expected["head"] == trusted_head and _digest(expected)==_digest(saved),
             "OMNI_REPLAY")
    return expected
