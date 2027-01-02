"""Protected local Matrix cycle 10–18. No transport, ledger write or training."""
from copy import deepcopy
from hashlib import sha256
import json

from .matrix_cycles import (_digest, _raw, make_fact, snapshot_digest,
                            distill_four_layers, reconstruct_facts)
from .matrix_initial_pilot import _canonical, _need, _position, _model_context
from .matrix_learning_pair_review import IDENTITY, PHASES
from .matrix_learning_ancestry import record_ancestral_source_pilots
from .matrix_learning_absorption import prepare_foundational_absorption, LAYERS
from .matrix_ancestral_attributes import inherit_pair_attributes
from .matrix_return_continuation import run_matrix_return_continuation
from .nested_foundations import create_nested_graph
from .sandhi_fruit import _read_prior, record_sandhi_fruit
from .sandhi_relations import project_fruit_network
from .soul_foundational_order import describe_foundational_order

SCHEMA = "ccro.matrix.protected-birth@1.0.0"


def _index(facts):
    return {f["id"]: sha256(_raw(f)).hexdigest() for f in facts}


def _policy(facts):
    return {"schema": SCHEMA, "facts_sha256": _digest(facts),
            "scope": "DERIVED_DIGEST_INDEX_ONLY", "max_omissions": 1,
            "principles": ["P2.2", "P2.3"], "laws": ["L2.1", "L2.2"],
            "rules": ["R2.1", "R2.3"]}


def repair_index(facts, view, policy, *, expected_facts_sha256):
    """Only recover one omitted derived reference from a separately trusted raw snapshot."""
    _need(type(facts) is list and 0 < len(facts) <= 64, "BIRTH_FACT_BOUND")
    _need(_digest(facts) == expected_facts_sha256, "BIRTH_UNTRUSTED_SOURCE")
    _need(_digest(policy) == _digest(_policy(facts)), "BIRTH_POLICY_DRIFT")
    _need(type(view) is dict and len(view) <= len(facts) + 1 and
          all(type(k) is str and len(k) <= 256 and type(v) is str and len(v) == 64
              for k, v in view.items()), "BIRTH_INDEX_SHAPE")
    source = _index(facts)
    _need(len(source) == len(facts) and bool(source), "BIRTH_FACT_IDENTITY")
    missing = sorted(source.keys() - view.keys())
    conflict = sorted(k for k in view if source.get(k) != view[k])
    if conflict or len(missing) > 1:
        return {"status": "REVIEW_REQUIRED", "missing": missing,
                "conflicts": conflict, "input_sha256": _digest(view), "index": None}
    if not missing:
        return {"status": "UNCHANGED", "index": dict(view)}
    # Separate reconstruction and direct byte checks must agree on the repair.
    restored = reconstruct_facts(distill_four_layers(facts),
                                 expected_raw_snapshot_sha256=expected_facts_sha256)
    item = missing[0]
    repaired = {**view, item: sha256(restored[item]).hexdigest()}
    _need(repaired == source, "BIRTH_REPAIR_UNCONFIRMED")
    return {"status": "RECOVERED", "index": repaired, "restored_ref": item}


def _challenge(facts, policy):
    expected = _index(facts)
    anchor = _digest(facts)

    def apply(view, rule=policy):
        before = _digest(view)
        result = repair_index(facts, view, rule, expected_facts_sha256=anchor)
        _need(_digest(view) == before and _digest(facts) == anchor, "BIRTH_MUTATED_INPUT")
        return result

    _need(apply(expected) == {"status": "UNCHANGED", "index": expected}, "BIRTH_OVERREACH")
    recovered = []
    for key in expected:
        partial = dict(expected)
        del partial[key]
        fixed = apply(partial)
        _need(fixed == {"status": "RECOVERED", "index": expected, "restored_ref": key}
              and apply(fixed["index"])["status"] == "UNCHANGED", "BIRTH_REGRESSION")
        recovered.append(key)
    first, second = list(expected)[:2]
    ambiguous = {k:v for k,v in expected.items() if k not in (first, second)}
    wrong = {**expected, first: ("0" if expected[first][0] != "0" else "1") + expected[first][1:]}
    unknown = "__unknown__"
    while unknown in expected:
        unknown += "_"
    extra = {**expected, unknown: expected[first]}
    for view in (ambiguous, wrong, extra):
        result = apply(view)
        _need(result["status"] == "REVIEW_REQUIRED" and result["index"] is None,
              "BIRTH_UNSUPPORTED_REPAIR")
    try:
        apply(ambiguous, {**policy, "max_omissions": 2})
    except ValueError as exc:
        _need(str(exc) == "BIRTH_POLICY_DRIFT", "BIRTH_UNEXPECTED_REJECTION")
    else:
        raise ValueError("BIRTH_MUTANT_POLICY_ACCEPTED")
    return {"single_omissions_recovered": len(recovered), "rechecked": len(recovered),
            "tested_ids_sha256": _digest(recovered), "healthy_unchanged": True,
            "ambiguous_held": 3, "mutant_policy_rejected": True, "raw_repair": False}


def _discipline_sources():
    # Same source pilot as the constitutional review, independent of child identities.
    from .genealogy_graph import load_genealogy_graph
    anchor = next(r for r in load_genealogy_graph()["nodes"] if r["id"] == "DF-F04")
    seed = {"facts": [make_fact("ancestral-source-anchor", _canonical(anchor),
                                "HISTORICAL_SOURCE_RECORD")],
            "interpretations": [], "links": [],
            "cursor": {"position": 1, "step_id": "discipline-source-local", "offset": 0}}
    pilot = record_ancestral_source_pilots(seed)
    return prepare_foundational_absorption(seed, pilot["state"])


def _bindings(model, inherited, disciplines):
    identity, _, cycles, _, _ = _model_context()
    root = model["first_project_unit"]
    poles = [p["identity"] for p in root["poles"]]
    _need(root["rank"] == 1 and root["identity"] == inherited["observed_pair"]
          and poles == [s["identity"] for s in inherited["subjects"]], "BIRTH_ROOT_PAIR")
    operational = inherited["source_registration"]["proofs"]
    declarations = model["ancestral_declarations"]
    plan = disciplines["relation_plan"]
    _need(plan["root_pair"] == root["identity"] and plan["targets"] == poles
          and disciplines["data"]["order_sha256"] == model["order_sha256"], "BIRTH_PLAN_ORDER")
    sources = {r["identity"] for r in disciplines["data"]["source_context"]["source_fruits"]}
    _need([set(x["identities"]) for x in declarations] == [sources, set(operational)],
          "BIRTH_ANCESTRY")
    bindings = []
    references = {x["id"]: x for x in identity["cycles"][1]["fplr_refs"]}
    for kind, field in zip("FPLR", ("foundations", "principles", "laws", "rules")):
        rows = cycles["cycles"][1][field]
        _need(all(references[r["id"]]["record_sha256"] == _digest(r) for r in rows),
              "BIRTH_FPLR_SOURCE")
        relation = plan["relations"]["FPLR".index(kind)]
        _need(relation["layer"] == LAYERS["FPLR".index(kind)] and
              {x["identity"] for x in relation["dual_sources"]} == sources,
              "BIRTH_LAYER_MISSING")
        for phase, action in zip(PHASES, relation["phases"], strict=True):
            for i, source in enumerate(poles):
                edges = inherited["subjects"][i]["inherited"]
                _need({e["from"] for e in edges} == set(operational), "BIRTH_DONOR_LOST")
                bindings.append({"layer": kind, "phase": phase, "source": source, "target": poles[1-i],
                                 "cycle_refs": [r["id"] for r in rows],
                                 "action": action, "goal": relation["fruit_goal"],
                                 "discipline_refs": [r["ref"]["sha256"] for r in relation["dual_sources"]],
                                 "source_refs": [e["fplr_refs"][kind] for e in edges]})
    return bindings


def record_protected_cycle(state, *, n07_root, **verification):
    """Atomic copy-on-write. Do not release a local fruit before a successful guard trial."""
    before = snapshot_digest(state)
    previous = run_matrix_return_continuation(state, **verification)
    inherited = inherit_pair_attributes(state, n07_root=n07_root, **verification)
    order = describe_foundational_order()
    disciplines = _discipline_sources()
    bindings = _bindings(order, inherited, disciplines)
    relation = previous["return_relation"]
    previous_end = previous["position_receipts"][-1]
    _need(relation["projection_sha256"] == inherited["prior_projection_sha256"]
          and previous_end["position"] == 15 and len(bindings) == 24
          and len(previous_end["proof"]["defective_candidate_mismatch"]["mismatches"]) == 1,
          "BIRTH_EVIDENCE_REQUIRED")
    parent = _read_prior(state)[verification["prior_fruit_id"]]
    _need(parent["instance_id"] == IDENTITY, "BIRTH_MATRIX_PARENT")
    facts = state["facts"]
    policy = _policy(facts)
    # 16. Re-examine the exact omission exposed at 15 and retain the original.
    damaged = _index(facts)
    removed = facts[-2]["id"]
    del damaged[removed]
    _need(relation["source_factual_sha256"] == facts[-2]["sha256"], "BIRTH_RETURN_FACT")
    p16 = _position(16, "REOPEN_OMITTED_EVIDENCE", {
        "previous_receipt_sha256": previous_end["position_receipt_sha256"],
        "fundamentals": ["F2.E", "F2.M"], "observed_omission": removed,
        "damaged_projection_sha256": _digest(damaged), "source_snapshot_sha256": before,
        "raw_preserved": True, "order_sha256": order["order_sha256"]})
    # 17. Preservation and transformation jointly restrict the scope of recovery.
    reopened = json.loads(_canonical(policy))
    trial = _challenge(facts, reopened)
    p17 = _position(17, "TRANSMIT_BOUNDED_RECOVERY", {
        "previous_receipt_sha256": p16["position_receipt_sha256"], "policy": reopened,
        "trial": trial, "bindings_sha256": _digest(bindings), "binding_count": len(bindings),
        "discipline_plan_sha256": disciplines["data"]["relation_plan_sha256"],
        "discipline_sources": disciplines["data"]["source_context"]["source_fruits"], "operational_sources": inherited["source_registration"]["proofs"],
        "inheritance_sha256": inherited["inheritance_sha256"]})
    # 18. Exercise the new skill before committing the first byte of the successor.
    repair = repair_index(facts, damaged, reopened, expected_facts_sha256=_digest(facts))
    _need(repair.get("restored_ref") == removed and repair["index"] == _index(facts), "BIRTH_NOT_READY")
    p18 = _position(18, "REOPEN_WITH_VERIFIED_REFERENCE", {
        "previous_receipt_sha256": p17["position_receipt_sha256"],
        "original_missing": 1, "remaining_missing": len(_index(facts).keys() - repair["index"].keys()),
        "recovered_index_sha256": _digest(repair["index"]), "return_to_position": 10,
        "prior_review_sha256": previous["prior_cross_audit_receipt_sha256"],
        "feedback_targets": list(range(1, 19)), "feedback_scope": "STRUCTURAL_REVIEW_ONLY",
        "native_effect_verified": False})
    phases = []
    working = deepcopy(state)
    cycle = parent["next_cycle_id"]
    prior = None
    for phase, span, observation in zip(PHASES, ([10,11,12], [13,14,15], [16,17,18]),
                                        (previous["prior_cross_audit_receipt_sha256"],
                                         previous["continuation_receipt_sha256"], [p16, p17, p18])):
        payload = {"schema": SCHEMA, "cycle": cycle, "phase": phase, "positions": span,
                   "source_snapshot_sha256": before, "observation": observation}
        fact = make_fact("protected:" + _digest(payload), _canonical(payload), SCHEMA)
        working["facts"].append(fact)
        phases.append({"phase": phase, "outcome": "OBSERVED", "evidence_fact_id": fact["id"],
                       "evidence_sha256": fact["sha256"], "previous_evidence_fact_id": prior})
        prior = fact["id"]
    result = record_sandhi_fruit(create_nested_graph(IDENTITY, "macro", "CCRO"), working,
        instance_id=IDENTITY, cycle_id=cycle, next_cycle_id=_digest([IDENTITY, "NEXT_LOCAL_CYCLE_19_27", cycle]),
        prior_fruit_id=parent["fruit_id"], phases=phases,
        fruit_poles={"structuring": "PRESERVE_VERIFIED_SOURCE", "manifesting": "RESTORE_OMITTED_REFERENCE"})
    saved = json.loads(_canonical(result["state"]))
    child = result["receipt"]
    _need(result["appended"] and saved["facts"][:-4] == facts and snapshot_digest(state) == before
          and _read_prior(saved)[child["fruit_id"]] == child, "BIRTH_REOPEN")
    edges = project_fruit_network(saved)["edges"]
    views = [e for e in edges if child["fruit_id"] in (e["send"], e["receive"])]
    _need({e["temporal_view"] for e in views} == {"ANCESTOR", "DESCENDANT"}, "BIRTH_LINEAGE")
    summary = {"schema": SCHEMA, "pair_ref": order["pair_ref"], "parent": parent["fruit_id"],
               "fruit": child["fruit_id"], "record_sha256": child["record_sha256"],
               "source_snapshot_sha256": before, "snapshot_sha256": snapshot_digest(saved),
               "trial": trial, "bindings_sha256": _digest(bindings), "binding_count": len(bindings),
               "local_positions": list(range(1,19)), "open_positions": list(range(19,28)),
               "scope": "LOCAL_INDEX_RECOVERY", "cohort": "LACUNA", "herdada": False,
               "native_generation": False, "training_authorized": False, "durable_commit": False}
    return {"state": saved, "summary": summary, "bindings": bindings, "positions": [p16,p17,p18]}


def reopen_protected_cycle(saved, **inputs):
    """Rebuild from the original authenticated prefix. Never replay an external action."""
    snapshot_digest(saved)
    _need(len(saved["facts"]) > 4, "BIRTH_MISSING_PREFIX")
    prefix = {**saved, "facts": saved["facts"][:-4]}
    rebuilt = record_protected_cycle(prefix, **inputs)
    _need(_digest(rebuilt["state"]) == _digest(saved), "BIRTH_RECONSTRUCTION")
    return rebuilt


def apply_protected_cycle(saved, view, **inputs):
    """Exercise the inherited rule only on the source snapshot for which it was proved."""
    verified = reopen_protected_cycle(saved, **inputs)
    source = verified["state"]["facts"][:-4]
    policy = verified["positions"][1]["proof"]["policy"]
    return repair_index(source, view, policy, expected_facts_sha256=policy["facts_sha256"])
