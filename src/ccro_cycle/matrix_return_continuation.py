"""Bounded second-matrix continuation on the authenticated return.
No native crossed fruit, new ledger, deletion or learning authorization.
"""
from collections import Counter
from hashlib import sha256
import json

from .matrix_cycles import (snapshot_digest, _digest, _raw, distill_four_layers,
                            reconstruct_facts, compare_behavior)
from .matrix_initial_pilot import _model_context, _canonical, _need, _position
from .matrix_cross_audit_pilot import run_matrix_cross_audit
from .matrix_learning_return import describe_observed_return_attributes

SCHEMA = "ccro.matrix.return-continuation@1.0.0"
MAX_FACTS = 64
MAX_STATE_BYTES = 131072


def run_matrix_return_continuation(state, *, key, nonce, **inputs):
    """Reopen the prior signed owner response, then exercise positions 13–15."""
    before = snapshot_digest(state)
    _need(len(state["facts"]) <= MAX_FACTS and len(_canonical(state)) <= MAX_STATE_BYTES,
          "RETURN_CONTINUATION_BOUND")
    projection = describe_observed_return_attributes(state, key=key, nonce=nonce, **inputs)
    evidence, registration = state["facts"][-2:]
    owner = json.loads(_raw(evidence))["matrix_context_review"]
    context = owner["context"]
    prefix = {**state, "facts": state["facts"][:-2]}
    # Reuse the actual source pilot. Neither an unchecked cross receipt nor
    # a hash of a fabricated prior position advances the cursor.
    prior = run_matrix_cross_audit(prefix, fact_refs=inputs["fact_refs"],
                                  continuation_receipt=inputs["continuation_receipt"],
                                  prior_fruit_id=inputs["prior_fruit_id"],
                                  expected_recorded_snapshot_sha256=inputs["expected_recorded_snapshot_sha256"])
    earlier = prior["position_receipts"]
    _need([p["position"] for p in earlier] == [10,11,12] and
          earlier[-1]["position_receipt_sha256"] == context["matrix_position_receipt_sha256"] and
          prior["registered_predecessor"]["fruit_record_sha256"] == context["prior_record_sha256"] and
          snapshot_digest(prefix) == context["prior_snapshot_sha256"],
          "RETURN_CONTINUATION_PRIOR_BINDING")
    identity, _, cycle, _, _ = _model_context()
    refs = {r["id"]:r for r in identity["cycles"][1]["fplr_refs"]}
    actual = {r["id"]:r for field in ("foundations","principles","laws","rules")
              for r in cycle["cycles"][1][field]}
    def bind(ids):
        _need(all(k in refs and k in actual and refs[k]["record_sha256"] == _digest(actual[k])
                  for k in ids), "RETURN_CONTINUATION_FPLR")
        return [{k: refs[i][k] for k in ("id","kind","record_sha256")} for i in ids]
    relation = {"pair_ref":context["pair_ref"], "projection_sha256":projection["projection_sha256"],
                "source_observation_id":registration["id"], "source_observation_sha256":registration["sha256"],
                "source_factual_sha256":evidence["sha256"], "scope":"AUTHENTICATED_LOCAL_REVIEW_ONLY",
                "actual_cross_fruit_state":"LACUNA"}
    # 13: count exact signatures and identical raw hashes, not semantic
    # redundancy, debt or partner harm (no native crossed fruit was seen).
    facts = state["facts"]
    distilled = distill_four_layers(facts)
    raw_sha = _digest(facts)
    groups = distilled["layers"][1]["records"]
    raw_counts = Counter(f["sha256"] for f in facts)
    p13 = _position(13, "DIAGNOSTICO_DE_SATURACAO", {
        "previous_receipt_sha256":earlier[-1]["position_receipt_sha256"],
        "governing_refs":bind(("F2.M","P2.2","L2.1","R2.3")), "return_relation":relation,
        "fact_count":len(facts), "signature_group_count":len(groups),
        "signature_group_sizes":sorted(len(g["fact_ids"]) for g in groups),
        "duplicate_raw_hash_group_count":sum(n>1 for n in raw_counts.values()),
        "semantic_redundancy_state":"LACUNA", "external_neighbor_saturation_state":"LACUNA"})
    # 14: a disposable projection is reversible; even re-distilling a
    # missing return fact must fail against the original immutable snapshot.
    restored = reconstruct_facts(distilled, expected_raw_snapshot_sha256=raw_sha)
    _need(restored == {f["id"]:_raw(f) for f in facts}, "RETURN_CONTINUATION_RECONSTRUCTION")
    disposable = distill_four_layers([f for f in facts if f["id"] != evidence["id"]])
    try:
        reconstruct_facts(disposable, expected_raw_snapshot_sha256=raw_sha)
    except ValueError as ex:
        _need(str(ex) == "Distillation changed raw data, ancestral snapshot, lineage, grouping or status",
              "RETURN_CONTINUATION_UNEXPECTED_GUARD")
    else:
        raise ValueError("RETURN_CONTINUATION_DELETION_ACCEPTED")
    p14 = _position(14, "PODA_PRESERVADORA", {
        "previous_receipt_sha256":p13["position_receipt_sha256"],
        "governing_refs":bind(("F2.M","P2.3","L2.2","R2.1")),
        "raw_facts_sha256":raw_sha,"reconstructed_count":len(restored),
        "byte_identical":True,"hypothetical_removed_fact_id":evidence["id"],
        "redistilled_missing_fact_rejected":True,"raw_pruned":False,
        "actual_poda_state":"LACUNA_NO_DEMONSTRATED_REDUNDANT_COMPONENT"})
    # 15: a finite before/after read comparison, with one injected broken
    # view. Raw byte outputs do not leave this function.
    absent = "__return_continuation_absent__"
    while absent in restored:
        absent += "_"
    cases = [{"id":f"case-{i}","input":{"id":fid}}
             for i,fid in enumerate([f["id"] for f in facts]+[absent])]
    def observation(raw):
        return {"found":raw is not None,
                "sha256":sha256(raw).hexdigest() if raw is not None else None,
                "size":len(raw) if raw is not None else 0}
    def baseline(case):
        return observation(next((_raw(f) for f in facts if f["id"] == case["id"]),None))
    def candidate(case):
        return observation(restored.get(case["id"]))
    good = compare_behavior(cases, baseline, candidate)
    missing = dict(restored)
    missing.pop(evidence["id"])
    bad = compare_behavior(cases, baseline, lambda case: observation(missing.get(case["id"])))
    expected_case = next(c["id"] for c in cases if c["input"]["id"] == evidence["id"])
    _need(good["matched"] == len(cases) and good["finite_equivalence_observed"] and
          bad["mismatches"] == [expected_case] and not bad["finite_equivalence_observed"],
          "RETURN_CONTINUATION_REGRESSION")
    p15 = _position(15,"EVOLUCAO_CONSISTENTE_DISCERNIMENTO",{
        "previous_receipt_sha256":p14["position_receipt_sha256"],
        "governing_refs":bind(("F2.E","P2.3","L2.1","R2.2")),
        "finite_read_comparison":good, "defective_candidate_mismatch":bad,
        "verified_finite_corpus_only":True,"runtime_improvement_state":"LACUNA",
        "raw_pruned":False,"native_cross_fruit_state":"LACUNA"})
    _need(snapshot_digest(state)==before,"RETURN_CONTINUATION_RAW_MUTATION")
    result={"schema":SCHEMA,"matrix_identity":identity["identity"],"source_snapshot_sha256":before,
            "prior_cross_audit_receipt_sha256":prior["cross_audit_receipt_sha256"],
            "return_relation":relation,"position_receipts":[p13,p14,p15],
            "executed_positions":[13,14,15],"cumulative_local_structural_positions":list(range(1,16)),
            "unexecuted_positions":list(range(16,28)),"scope":"LOCAL_RETURN_BOUND_REGRESSION_ONLY",
            "new_sandhi_registered":False,"native_manifestation_verified":False,
            "canonical_promotion":False,"raw_state_mutated":False,"training_authorized":False}
    return {**result,"continuation_receipt_sha256":_digest(result)}
