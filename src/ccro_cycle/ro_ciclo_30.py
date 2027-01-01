"""RO-CICLO-30. A bounded L1 derived from a verified next-cycle return.

The owner supplies the trusted state digest and original verification material.
Only the local derived index may change. No global policy or training permission.
"""
import json
from copy import deepcopy
from .cc2_ro2_gate import preflight, ROOT
from .matrix_cycles import _digest, _raw, make_fact, snapshot_digest
from .matrix_initial_pilot import _canonical, _need
from .matrix_next_cycle_review import reopen_next_review
from .sandhi_birth import _challenge, _policy, repair_index
from .sandhi_fruit import _read_prior
from .sandhi_relations import project_fruit_network

SCHEMA = "RO-CICLO-30.v1"
V2 = "RO-CICLO-30.v2"
PHASES = ("abertura_BS", "sustentacao_VL", "transmutacao_SS")


def _descent(records, current):
    path, seen = [], set()
    while current is not None:
        _need(current in records and current not in seen, "RO30_BROKEN_ANCESTRY")
        seen.add(current)
        row = records[current]
        if path:
            _need(row["next_cycle_id"] == path[-1]["cycle_id"]
                  and row["instance_id"] == path[-1]["instance_id"], "RO30_WRONG_LINEAGE")
        path.append({k: row[k] for k in ("fruit_id","record_sha256","cycle_id","instance_id")})
        current = row["prior_fruit_id"]
    return path


def _absorb(facts, prior_policy, prior_facts):
    # Only rebind the facts digest. Never enlarge the inherited action.
    _need(_digest(prior_policy) == _digest(_policy(prior_facts)), "RO30_DONOR_DRIFT")
    policy = {**prior_policy, "facts_sha256": _digest(facts)}
    _need(_digest(policy) == _digest(_policy(facts)), "RO30_POLICY_DRIFT")
    trial = _challenge(facts, policy)
    _need(trial["healthy_unchanged"] and trial["mutant_policy_rejected"]
          and trial["ambiguous_held"] == 3 and trial["rechecked"] == len(facts),
          "RO30_GUARD_INCOMPLETE")
    return policy, trial


def _legacy(state, *, anchor, **wire):
    """Verify the signed return, then append one local L1 without changing its source."""
    checks = preflight(state, anchor=anchor)
    facts = state["facts"]
    _need(not any(f["tension_signature"] in (SCHEMA,V2) for f in facts), "RO30_ALREADY_RECORDED")
    review = reopen_next_review(state, **wire)
    _need(review["identity_pair"] == list(ROOT) and review["reopened"]
          and review["raw_receipt_sha256"] == facts[-2]["sha256"], "RO30_RETURN")
    records = _read_prior(state)
    path = _descent(records, review["prior_fruit_id"])
    _need(len(path) == 3 and path[0]["instance_id"] == ROOT[0], "RO30_EXPECTED_THIRD")
    current, parent = (records[p["fruit_id"]] for p in path[:2])
    _need(current["next_cycle_id"] == review["new_cycle_id"], "RO30_WRONG_TARGET")
    by_id = {f["id"]:i for i,f in enumerate(facts)}
    source = facts[:by_id[parent["phases"][0]["evidence_fact_id"]]]
    evidence = facts[by_id[parent["phases"][2]["evidence_fact_id"]]]
    p17 = json.loads(_raw(evidence))["observation"][1]
    _need(p17["position"] == 17, "RO30_MISSING_GUARD")
    policy, trial = _absorb(facts, p17["proof"]["policy"], source)
    network = project_fruit_network(state)
    peers = [e["receive"] for e in network["edges"]
             if e["send"] == current["fruit_id"] and e["temporal_view"] == "CONTEMPORARY"]
    triad = {name: {"phase": p["phase"], "fact": p["evidence_fact_id"],
                    "hash": p["evidence_sha256"], "layers": b["fplr_refs"]}
             for name,p,b in zip(PHASES,current["phases"],current["phase_bindings"],strict=True)}
    identity = "L1:" + _digest([review["new_cycle_id"], anchor, policy])
    body = {
        "schema": SCHEMA, "hash_factual": anchor, "observer": checks["observer"],
        "dual_par": list(ROOT), "review_id": review["id"],
        "cycle": review["new_cycle_id"], "source_rule_receipt": p17["position_receipt_sha256"],
        "profundidade_relacao": {"verified_parent_links": len(path)-1,
            "authenticated_round_trips_used": 1, "layers_per_phase": 4},
        "relacao_triuna": triad, "promovido_a_fundamento": identity,
        "degrau_jaco_e_retorno": {"completed_local_fruits": len(path), "descent": path,
                                  "next_position": 1},
        "contemporaries": peers, "cohort_status": "OBSERVED" if peers else "LACUNA",
        "preventivo": trial, "generativo": policy, "scope": "LOCAL_INDEX_ONLY",
        "training_authorized": False, "canonical_promotion": False, "native_inheritance": False}
    _need(snapshot_digest(state) == anchor, "RO30_SOURCE_CHANGED")
    saved = deepcopy(state)
    saved["facts"].append(make_fact(identity, _canonical(body), SCHEMA))
    return {"state":saved, "entry":body, "anchor":snapshot_digest(saved)}


def promote(state, *, anchor, **wire):
    """Version 2 stores an additional view in the same single append."""
    from .matrix_3x1 import materialize
    checked = _legacy(state, anchor=anchor, **wire)
    body = checked["entry"]
    matrix = materialize(body, _read_prior(state))
    entry = {**body, "schema":V2, "matriz_3x1":matrix}
    saved = deepcopy(state)
    saved["facts"].append(make_fact(entry["promovido_a_fundamento"],_canonical(entry),V2))
    _need(snapshot_digest(state)==anchor,"RO30_SOURCE_CHANGED")
    return {"state":saved, "entry":entry, "anchor":snapshot_digest(saved)}


def use_foundation(saved, view, *, anchor, **wire):
    """Rebuild the record from owner evidence before using its stored rule."""
    preflight(saved, anchor=anchor)
    last = saved["facts"][-1]
    _need(last["tension_signature"] in (SCHEMA,V2), "RO30_INACTIVE")
    prefix = {**saved,"facts":saved["facts"][:-1]}
    expected = promote(prefix, anchor=snapshot_digest(prefix), **wire)
    if last["tension_signature"] == SCHEMA:
        old = dict(expected["entry"])
        del old["matriz_3x1"]
        old["schema"] = SCHEMA
        original = make_fact(old["promovido_a_fundamento"],_canonical(old),SCHEMA)
        _need(original == last,"RO30_LEGACY_DRIFT")
        return _apply(saved, prefix, view, anchor)
    _need(expected["anchor"] == anchor, "RO30_RECORD_DRIFT")
    return _apply(saved, prefix, view, anchor)


def _apply(saved, prefix, view, anchor):
    last = saved["facts"][-1]
    rule = json.loads(_raw(last))["generativo"]
    result = repair_index(prefix["facts"], view, rule,
                          expected_facts_sha256=_digest(prefix["facts"]))
    _need(snapshot_digest(saved) == anchor, "RO30_REPLAY_MUTATION")
    return result


def withdraw(saved, *, anchor, reason):
    """Append a compensating record. Earlier snapshots require independent custody."""
    preflight(saved, anchor=anchor)
    last = saved["facts"][-1]
    _need(last["tension_signature"] in (SCHEMA,V2), "RO30_INACTIVE")
    _need(type(reason) is str and 0 < len(reason.strip()) <= 256, "RO30_REASON")
    result = deepcopy(saved)
    body = {"withdrawn":last["id"],"reason":reason,"prior":anchor}
    result["facts"].append(make_fact("RO30-WITHDRAW:"+_digest(body),_canonical(body),last["tension_signature"]+".withdraw"))
    snapshot_digest(result)
    return result
