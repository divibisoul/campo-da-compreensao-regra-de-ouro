"""Ordered, synchronous checks. No caller-provided 'passed' flags or reusable permit."""
from .matrix_cycles import _digest, load_cycle_foundations, snapshot_digest

LAYERS = ("foundations", "principles", "laws", "rules")
CYCLES = "22c2ca76e350a2195c7aa861b9569d5128d699c8b44a5f529e218428a83483af"
ROOT = ("CCRO-27-POSITION-UNIFIED-001", "PRAKRITI_MANIFESTATION")


def _require(ok, code):
    if not ok:
        raise ValueError(code)


def _cc2(state, anchor):
    from .sandhi_fruit import _read_prior
    h0 = snapshot_digest(state)
    _require(h0 == anchor, "CC2_SNAPSHOT_DRIFT")
    prior = _read_prior(state)
    cycles = load_cycle_foundations()["cycles"]
    _require(_digest(cycles) == CYCLES, "CC2_LAYER_SOURCE_DRIFT")
    groups = [[tuple(x["id"] for x in c[k]) for k in LAYERS] for c in cycles]
    layers = [list(sum(row, ())) for row in groups]
    depths = {}
    for identity, record in prior.items():
        bindings = record.get("phase_bindings")
        _require(isinstance(bindings, list) and len(bindings) == 3
                 and all(isinstance(b, dict) and b.get("fplr_refs") == layer
                         for b, layer in zip(bindings, layers))
                 and record.get("fplr_refs") == sum(layers, []), "CC2_PARENT_LAYER_DRIFT")
        parent = record["prior_fruit_id"]
        depths[identity] = depths[parent] + 1 if parent is not None else 0
    return {"h0": h0, "layers": layers, "depths": depths, "cycles": CYCLES}


def _admit(a, b):
    return (type(a) is str and type(b) is str and 0 < len(a.strip()) <= 256
            and 0 < len(b.strip()) <= 256 and a.strip() != b.strip())


def _ro2(cc, poles):
    _require(type(poles) is dict and set(poles) == {"structuring","manifesting"},
             "RO2_DUAL_REQUIRED")
    a,b = poles["structuring"], poles["manifesting"]
    _require(_admit(a,b) and _admit(b,a), "RO2_DUAL_REQUIRED")
    for left,right in ((a,b),(b,a)):
        for invalid in ("", " ", right, "x"*257):
            _require(not _admit(invalid,right) and not _admit(right,invalid),
                     "RO2_POLICY_OVERREACH")
    return {"cc2": _digest(cc), "dual": _digest(poles)}


def preflight(state, *, anchor, poles=None):
    cc = _cc2(state, anchor)
    if poles is None:
        poles = dict(zip(("structuring","manifesting"), ROOT))
    ro = _ro2(cc, poles)
    _require(ro == {"cc2": _digest(cc), "dual": _digest(poles)}, "RO2_BINDING")
    _require(snapshot_digest(state) == anchor, "RO2_SNAPSHOT_DRIFT")
    return {"observer": __name__, "CC2": cc, "RO2": ro}


def verify_candidate(checks, state, candidate):
    cc = checks["CC2"]
    _require(snapshot_digest(state) == cc["h0"], "PRE_APPEND_DRIFT")
    _require(_digest(candidate["fruit_poles"]) == checks["RO2"]["dual"], "DUAL_DRIFT")
    _require([b["fplr_refs"] for b in candidate["phase_bindings"]] == cc["layers"]
             and candidate["fplr_refs"] == sum(cc["layers"], []), "FPLR_DRIFT")
    parent = candidate["prior_fruit_id"]
    _require(parent is None or parent in cc["depths"], "UNKNOWN_PARENT")


def validate_tree(tree):
    """Validate the source contract in CI, without assuming a repository at runtime."""
    spec = tree["engineering"]
    _require(spec["preflight"] == ["CC2", "RO2"] and tuple(spec["root"]) == ROOT
             and tuple(spec["layers"]) == LAYERS and spec["cycles_sha256"] == CYCLES
             and spec["crossing"] == list(range(19,25)) and spec["recheck"] == [25,26]
             and spec["return"] == [27,1] and spec["native_inheritance"] is False,
             "TREE_PRECEDENCE")
    _require(_digest(tree) == "91fdee57a17ca5c882776a3611c301a1af481d4d677c73bb5e4ce9468279952c", "TREE_REVISION_REQUIRED")
