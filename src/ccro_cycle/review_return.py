"""Finite, versioned return for RO30. Local evidence never authorizes promotion."""
from hashlib import sha256
import json
from math import sqrt

from .learning_gate import Candidate, assess
from .matrix_cycles import _digest
from .sandhi_growth import AXES, DIRECTIONS, _require, _text

PHASES = ("B-Sr", "V-L", "S-Sk")
DIMENSIONS = ("material", "geometry", "function", "identity")
BASE = ("estetica", "funcao", "regeneracao", "dissolucao", "reservado")
REVERSE = {a:b for pair in AXES.values() for a,b in (pair, pair[::-1])}


def windows(coupling):
    """Compare the two cited open intervals without using them as release gates."""
    _require(type(coupling) in (float,int) and 0 <= coupling <= 1, "COUPLING")
    # Squared boundaries avoid rounding a square root into the open interval.
    return dict(coupling=coupling, ratio=sqrt(1-coupling**2),
                by_coupling=.5 < coupling < .8, by_ratio=.6 < coupling < sqrt(.75))


def _form(state):
    _require(type(state) is dict and set(state)==set(DIMENSIONS) and
             all(_text(v) for v in state.values()), "RETURN_FORM")


def review(forecast, *, capabilities, receipts, sources):
    """Replay an ordered prefix. Source bytes are caller-supplied local documents."""
    base = forecast["review"]
    pair = base["birth"]["fields"]["A2"]
    _require(type(capabilities) is dict and set(capabilities)==set(pair) and
             all(type(v) is list and all(map(_text,v)) and len(set(v))==len(v)
                 for v in capabilities.values()), "RETURN_OWNERS")
    _require(type(receipts) is list and len(receipts)<=30 and type(sources) is dict,
             "RETURN_BUDGET")
    root = _digest(["return-1", BASE, forecast["digest"], capabilities])
    head, seen, used, history = root, set(), set(), []
    last = {}
    for event in receipts:
        _require(type(event) is dict and set(event)=={"prior","phase","direction","effects"}
                 and event["prior"]==head, "RETURN_PRIOR")
        phase, direction = event["phase"], event["direction"]
        _require(phase==PHASES[len(history)//10] and direction in DIRECTIONS
                 and (phase,direction) not in seen, "RETURN_ORDER")
        effects = event["effects"]
        _require(type(effects) is dict and set(effects)==set(pair), "RETURN_POLES")
        changes = {}
        for owner in pair:
            effect = effects[owner]
            _require(type(effect) is dict and set(effect)=={"before","after","source"},
                     "RETURN_EFFECT")
            before, after, ref = (effect[k] for k in ("before","after","source"))
            _form(before)
            _form(after)
            _require(before==last.get(owner,before), "RETURN_CONTINUITY")
            _require(_text(ref) and ref in sources and type(sources[ref]) is bytes and
                     sources[ref].strip() and sha256(sources[ref]).hexdigest()==ref and
                     ref not in used, "RETURN_SOURCE")
            # The content must name this exact effect, owner and causal position.
            binding = dict(prior=head,phase=phase,direction=direction,owner=owner,
                           before=before,after=after)
            _require(ref==_digest(binding), "RETURN_BINDING")
            used.add(ref)
            changes[owner] = {k:before[k]==after[k] for k in DIMENSIONS}
            last[owner] = after
        seen.add((phase,direction))
        head = _digest(event)
        history.append(dict(sequence=len(history)+1, phase=phase, direction=direction,
                            reverse=REVERSE[direction], preserved=changes, head=head))
    missing = [[p,d] for p in PHASES for d in DIRECTIONS if (p,d) not in seen]
    reasons = []
    if forecast["status"]!="MODEL_ONLY":
        reasons.append("NO_DIRECTIONAL_MODEL")
    elif forecast["direction"]=="regeneração":
        # wood-1 describes inert material. A new living subject needs its own origin.
        reasons.append("REQUIRES_LIVING_CONTEXT")
    elif "madeira" not in capabilities[pair[1]]:
        reasons.append("MATERIAL_OWNER_UNSUPPORTED")
    if not forecast["meets_minimum"]:
        reasons.append("BELOW_MINIMUM")
    if base["coverage"]["state"]!="CONVERGED_LOCAL":
        reasons.append("MATRIX_PENDING")
    if missing:
        reasons.append("RETURN_PENDING")
    eligibility = assess(Candidate(identity=head, source_refs=(root,*sorted(used)),
                         universes=frozenset(), parent_refs=tuple(pair),
                         reopen_trigger="new evidence"))
    return dict(root=root, head=head, history=history, pending=missing, reasons=reasons,
                learning_status=eligibility[0], learning_reasons=list(eligibility[1]),
                evidence_scope="LOCAL_DOCUMENTS", observed=None, canonical_promotion=False,
                training_authorized=False, transfer_authorized=False)


def checkpoint(db, *, forecast, capabilities, receipts, sources, expected):
    """Own one SQLite transaction. Persist validated prefixes, never replace earlier rows."""
    result = review(forecast, capabilities=capabilities, receipts=receipts, sources=sources)
    root = result["root"]
    _require(not db.in_transaction, "RETURN_TRANSACTION")
    db.execute("BEGIN IMMEDIATE")
    try:
        db.execute("CREATE TABLE IF NOT EXISTS ro30_returns_v1 "
                   "(root TEXT, seq INTEGER, head TEXT, body TEXT, PRIMARY KEY(root,seq))")
        rows = db.execute("SELECT seq,head,body FROM ro30_returns_v1 WHERE root=? ORDER BY seq",
                          (root,)).fetchall()
        _require(len(rows)<=len(receipts) and expected==(rows[-1][1] if rows else root),
                 "RETURN_CONFLICT")
        for i,event in enumerate(receipts):
            body = json.dumps(event,sort_keys=True,ensure_ascii=False,allow_nan=False)
            head = result["history"][i]["head"]
            if i<len(rows):
                _require(tuple(rows[i])==(i+1,head,body), "RETURN_REWRITE")
            else:
                db.execute("INSERT INTO ro30_returns_v1 VALUES (?,?,?,?)",(root,i+1,head,body))
        db.commit()
    except BaseException:
        db.rollback()
        raise
    return result
