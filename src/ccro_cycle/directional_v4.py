"""Independent RO30 directional review. A forecast never certifies an event."""
from math import hypot, isclose
from .matrix_cycles import _digest
from .omni_review import examine, _measure
from .sandhi_growth import _require

WOOD = (
    ("estética", "escultura", "arte_mineral", True),
    ("função", "mobília", "doméstico", True),
    ("regeneração", "floresta", "vegetal", True),
    ("combustão", "lenha → cinza", "mineral", False),
)


def classify(*, gamma, profiles, **inputs):
    """Axes are ordered as WOOD followed by an unclassified coordinate."""
    _require(profiles is not None, "DIRECTION_CONTEXT")
    review = examine(profiles=profiles, **inputs)
    legacy = type(gamma) in (int, float)
    if legacy:
        magnitude, vector = gamma, None
    else:
        _require(type(gamma) is dict and set(gamma) == {"magnitude", "direction"},
                 "DIRECTION_SCHEMA")
        magnitude, vector = gamma["magnitude"], gamma["direction"]
        _require(type(vector) is list and len(vector) == 5 and
                 all(type(x) in (float, int) and -1 <= x <= 1 for x in vector) and
                 isclose(hypot(*vector), 1, rel_tol=0, abs_tol=1e-9), "DIRECTION_UNIT")
    _require(_measure(magnitude) and magnitude > 0, "DIRECTION_DEPTH")
    state, result = "LEGACY", ("unspecified", None, None, None)
    if not legacy:
        state = "UNMAPPED"
        i = vector.index(max(vector))
        if (min(vector) >= 0 and i < len(WOOD) and
                all(i == j or vector[i]-v > 1e-9 for j,v in enumerate(vector)) and
                [p["owner"] for p in profiles] == ["pessoa", "madeira"] and
                [p["realm"] for p in profiles] == ["animal", "material vegetal"]):
            result, state = WOOD[i], "MODEL_ONLY"
    direction, fruit, realm, form = result
    record = dict(policy="wood-1", status=state, _compat_mode=legacy, magnitude=magnitude,
                  vector=None if legacy else vector.copy(), direction=direction,
                  fruto=fruit, reino_fruto_emergente=realm, forma_preservada=form,
                  observed=None, meets_minimum=magnitude >= inputs["minimum"],
                  review=review, canonical_promotion=False, transfer_authorized=False)
    return {**record, "digest":_digest(record)}


def revisit(*, capabilities, receipts, sources, db=None, expected=None, reflection=None, **inputs):
    """Rebuild the forecast from original inputs, then verify the bilateral return."""
    from .review_return import checkpoint, review
    forecast = classify(**inputs)
    args = dict(forecast=forecast, capabilities=capabilities, receipts=receipts, sources=sources)
    extra = {}
    if reflection is not None:
        from .review_return import self_review
        _require(type(reflection) is dict and set(reflection)=={"notes","documents"},
                 "SELF_REQUEST")
        # Check before any write. Optional commentary has no transaction authority.
        preview = review(**args)
        extra["self_review"] = self_review(**reflection,anchor=inputs["anchor"],
                                          return_head=preview["head"])
    if db is None:
        result = preview if reflection is not None else review(**args)
    else:
        result = checkpoint(db, expected=expected, **args)
    return {"forecast":forecast, "return":result, **extra}
