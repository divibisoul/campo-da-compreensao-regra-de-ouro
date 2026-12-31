"""CCRO end of the existing N07 V3 read-only review. No dispatch or training."""
import base64
from copy import deepcopy
import hmac
import json
import re

from .matrix_cycles import _digest, _raw, make_fact, snapshot_digest
from .matrix_learning_pair_review import review_matrix_learning_repair
from .sandhi_relations import project_fruit_network

EVENT = "soul.event.deliver@1.0.0"
SCHEMA = "ccro.matrix.learning-return@1.0.0"
HEX = re.compile("[0-9a-f]{64}")


def _require(ok, reason):
    if not ok:
        raise ValueError(reason)


def _bytes(v):
    return json.dumps(v, sort_keys=True, ensure_ascii=False, allow_nan=False,
                      separators=(",", ":")).encode()


def _proof(key, corr, body, suffix=""):
    _require(isinstance(key, bytes) and len(key) >= 32, "PAIR_KEY")
    wire = "\n".join(("soul.circulation/3" + suffix, "CCRO", "N07", EVENT, corr, body))
    return hmac.digest(key, wire.encode(), "sha256").hex()


def _consistent(request):
    # No silent swap to a different, albeit correctly typed, rule at a boundary.
    sides = [s["fplr_refs"] for s in request["sides"]]
    for bindings in ([d["fplr_by_side"] for d in request["directions"]] +
                     [p["actions"] for p in request["phases"]]):
        _require([b["fplr_refs"] for b in bindings] == sides, "PAIR_BINDING_DRIFT")


def _packet(review, key, nonce):
    _require(isinstance(nonce, str) and re.fullmatch("[a-f0-9]{32}", nonce), "PAIR_NONCE")
    corr = "matrix-" + nonce
    body = {"origin": "CCRO", "target": "N07", "type": "soul.observation",
            "eventId": "review-" + review["pair_repair_plan_sha256"] + "-" + nonce,
            "correlationId": corr, "data": review["learning_context"]}
    encoded = base64.b64encode(_bytes(body)).decode()
    outer = {"origin": "CCRO", "target": "N07", "body_b64": encoded,
             "originProof": _proof(key, corr, encoded)}
    return body, outer


def prepare_review(state, *, key, nonce, **inputs):
    review = review_matrix_learning_repair(state, **inputs)
    _consistent(inputs["request"])
    body, packet = _packet(review, key, nonce)
    return {"packet": packet, "correlation": body["correlationId"], "capability": EVENT}


def _verify(body, outer, key):
    corr = body["correlationId"]
    _require(type(outer) is dict and set(outer) == {"receipt_b64", "consumerProof"}, "RETURN_SHAPE")
    b64, mac = outer["receipt_b64"], outer["consumerProof"]
    _require(type(b64) is str and b64.isascii() and 0 < len(b64) <= 10924 and
             type(mac) is str and HEX.fullmatch(mac) and
             hmac.compare_digest(mac, _proof(key, corr, b64, "/receipt")), "RETURN_AUTH")
    raw = base64.b64decode(b64, validate=True)
    _require(len(raw) <= 8192 and base64.b64encode(raw).decode() == b64, "RETURN_BOUND")
    receipt = json.loads(raw)
    _require(type(receipt) is dict and _bytes(receipt) == raw, "RETURN_CANONICAL")
    v = receipt.pop("matrix_context_review", None)
    expected = {"origin": "CCRO", "consumer": "N07", "state": "CONSUMED",
                "eventId": body["eventId"], "correlationId": corr,
                "scope": "PROCESS_LOCAL_OBSERVATION_SUBSCRIBER",
                "bodySha256": _digest(body), "dataSha256": _digest(body["data"])}
    _require(receipt == expected and type(v) is dict, "RETURN_BINDING")
    before, steps = v.get("machine_before_sha256"), v.get("learning_steps_before")
    _require(type(before) is str and HEX.fullmatch(before) and type(steps) is int
             and 0 <= steps < 2**53, "RETURN_READBACK")
    check = {"schema": "ccro.matrix.learning-context.review-receipt@1.0.0",
             "scope": "CCRO_AUTHENTICATED_CONTEXT_ATTESTATION_NOT_INDEPENDENT_FACT_VERIFICATION",
             "status": "SOURCE_ATTESTED_CONTEXT_REVIEWED", "origin": "CCRO", "target": "N07",
             "event_id": body["eventId"], "correlation_id": corr,
             "request_body_sha256": _digest(body), "context": body["data"],
             "machine_before_sha256": before, "machine_after_sha256": before,
             "learning_steps_before": steps, "learning_steps_after": steps,
             "readback_scope": "TWO_LOCAL_OBSERVATIONS_NOT_ATOMIC_GLOBAL_STATE",
             "native_effect": "NOT_EXECUTED", "training_authorized": False,
             "causal_generation_verified": False, "canonical_promotion": False}
    check["receipt_sha256"] = _digest(check)
    _require(_bytes(v) == _bytes(check), "RETURN_EFFECT_OR_CONTEXT")
    return raw, v


def register_return(state, *, key, nonce, outer, **inputs):
    """Rebuild the plan before accepting its response. Caller owns durable commit."""
    review = review_matrix_learning_repair(state, **inputs)
    request = inputs["request"]
    _consistent(request)
    body, _ = _packet(review, key, nonce)
    raw, readback = _verify(body, outer, key)
    predecessor = body["data"]["prior_local_fruit_id"]
    network = project_fruit_network(state)
    views = {axis: [e["edge_id"] for e in network["edges"]
                    if e["send"] == predecessor and e["temporal_view"] == axis]
             for axis in ("ANCESTOR", "CONTEMPORARY", "DESCENDANT")}
    identity = "PAIR-REVIEW:" + _digest(body)
    evidence = make_fact(identity + ":receipt", raw, SCHEMA)
    record = {"schema": SCHEMA, "consumerProof": outer["consumerProof"], "id": identity, "event": body["eventId"],
              "hash_factual_imutavel": evidence["sha256"], "source_snapshot": snapshot_digest(state),
              "dual_par": [s["identity"] for s in request["sides"]],
              "relacao_parceiro": "N07.learning.Machine", "estagio_predominante": "END",
              "fruto_dual": {"preventivo": "Reject cross-plan or changed-state receipt",
                             "generativo": "Reopen paired owner observation by factual hash"},
              "fplr": {"F": [predecessor, evidence["id"]], "P": "Reciprocal accountable observation",
                       "L": "No learning change or authorization during review",
                       "R": "Authenticate, bind both identities, compare readbacks, append once"},
              "context_fplr": [s["fplr_refs"] for s in request["sides"]],
              "phases": [p["phase"] for p in request["phases"]],
              "conexoes_rede": {"predecessor_views": views, "pair_genealogy": request["genealogy"]},
              "infinito_finito": "One observation per source snapshot and event",
              "criterio_desempate_S4": "Unresolved conflict blocks promotion",
              "evidencia_validacao_triuna": {"fidelity": _digest(body["data"]),
                  "coherence": readback["receipt_sha256"], "responsibility": "REVIEW_ONLY"},
              "estado_epistemologico": "REAL", "scope": "AUTHENTICATED_LOCAL_REVIEW_ONLY",
              "native_generation": False, "training_authorized": False, "herdada": False,
              "next_cycle": {"requires": [identity, evidence["sha256"]], "state": "LACUNA"}}
    result = deepcopy(state)
    result["facts"].extend([evidence, make_fact(identity, _bytes(record), SCHEMA)])
    snapshot_digest(result)
    return result


def reopen(state, *, key, nonce, **inputs):
    """Read from bytes after reload. Checks the entire prefix and both appended facts."""
    snapshot_digest(state)
    _require(len(state["facts"]) >= 2, "RETURN_MISSING")
    prefix = {**state, "facts": state["facts"][:-2]}
    evidence, record = state["facts"][-2:]
    b64 = base64.b64encode(_raw(evidence)).decode()
    # Preserve the original wire MAC. Re-signing a stored reply would trust a rewritten fact.
    _require(record["tension_signature"] == SCHEMA and evidence["id"] == record["id"] + ":receipt",
             "RETURN_MISSING_OR_WITHDRAWN")
    metadata = json.loads(_raw(record))
    _require(type(metadata) is dict and metadata.get("schema") == SCHEMA, "RETURN_RECORD")
    outer = {"receipt_b64": b64, "consumerProof": metadata.get("consumerProof")}
    rebuilt = register_return(prefix, key=key, nonce=nonce, outer=outer, **inputs)
    _require(rebuilt == state, "RETURN_RECONSTRUCTION")
    return metadata


def withdraw(state, *, reason, **verification):
    """Compensating observation. Old facts remain available in the original order."""
    _require(isinstance(reason, str) and 0 < len(reason.strip()) <= 256, "RETURN_REASON")
    record = reopen(state, **verification)
    result = deepcopy(state)
    withdrawal = {"withdraws": record["id"], "prior_snapshot": snapshot_digest(state),
                  "reason": reason, "eligible_for_reuse": False}
    result["facts"].append(make_fact(record["id"] + ":withdrawal", _bytes(withdrawal), SCHEMA))
    snapshot_digest(result)
    return result


def describe_observed_return_attributes(state, *, key, nonce, **inputs):
    """Read-only versioned projection of the observed dimension, not a new fruit.

    Reopen verifies the full history and original owner MAC; the projection
    deliberately excludes wire secrets, candidate attribute names and raw facts.
    """
    metadata = reopen(state, key=key, nonce=nonce, **inputs)
    evidence, record = state["facts"][-2:]
    observed = json.loads(_raw(evidence))["matrix_context_review"]
    request = inputs["request"]
    bindings = [{"identity": s["identity"], "fplr_refs": deepcopy(s["fplr_refs"])}
                for s in request["sides"]]
    phase_bindings = [{"phase": p["phase"],
                       "fplr_by_side": [{"identity": a["identity"], "fplr_refs": deepcopy(a["fplr_refs"])}
                                        for a in p["actions"]]} for p in request["phases"]]
    direction_bindings = [{"from": d["from"], "to": d["to"],
                           "investigator": d["investigator"], "mine": d["mine"],
                           "fplr_by_side": deepcopy(d["fplr_by_side"])}
                          for d in request["directions"]]
    common = {"state": "OBSERVED_LOCAL_REVIEW", "dimension": "LOCAL_STRUCTURAL",
              "return_factual_sha256": evidence["sha256"],
              "fplr_by_side": bindings, "planned_phase_refs": metadata["phases"],
              "planned_direction_refs": [[d["from"], d["to"]] for d in direction_bindings],
              "planned_actions_executed": False}
    attributes = [
        {**common, "name": "MATRIX_SOURCE_REVIEW_RECONSTRUCTIBLE",
         "subject": bindings[0]["identity"], "observed_stage_scope": "SOURCE_REOPEN",
         "prior_record_sha256": observed["context"]["prior_record_sha256"]},
        {**common, "name": "MACHINE_REVIEW_READBACK_STABLE",
         "subject": bindings[1]["identity"], "observed_stage_scope": "OWNER_LOCAL_READBACK",
         **{k: observed[k] for k in ("machine_before_sha256", "machine_after_sha256",
                                   "learning_steps_before", "learning_steps_after")}},
        {**common, "name": "PAIR_AUTHENTICATED_CONTEXT_BINDING",
         "subject": request["pair_ref"], "observed_stage_scope": "SIGNED_RETURN",
         "receipt_sha256": observed["receipt_sha256"]},
    ]
    projection = {"schema": "ccro.matrix.learning-return.attributes@1.0.0",
                  "source_record_id": record["id"], "source_record_sha256": record["sha256"],
                  "source_snapshot_sha256": metadata["source_snapshot"],
                  "prior_local_fruit_id": observed["context"]["prior_local_fruit_id"],
                  "pair_repair_plan_sha256": observed["context"]["pair_repair_plan_sha256"],
                  "observed_attributes": attributes,
                  "attribute_predecessors": [{"identity": s["identity"],
                                              "prior_record_sha256": s["attribute_delta"]["prior_record_sha256"]}
                                             for s in request["sides"]],
                  "planned_phase_fplr_bindings": phase_bindings,
                  "planned_direction_fplr_bindings": direction_bindings,
                  "genealogy": deepcopy(request["genealogy"]),
                  "canonical_attributes_added": False, "individual_fplr_promotion": False,
                  "new_sandhi_registered": False, "training_authorized": False,
                  "joint_native_effect": "NOT_EXECUTED"}
    return {**projection, "projection_sha256": _digest(projection)}
