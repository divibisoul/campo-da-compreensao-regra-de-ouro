"""Public offline vectors. No configured Mesh key or outside connection."""
from copy import deepcopy
from pathlib import Path
import base64
import json
import tempfile
import unittest

import test_matrix_learning_pair_review as pair
from ccro_cycle.matrix_cycles import _digest
from ccro_cycle.matrix_learning_return import (
    prepare_review, register_return, reopen, withdraw, describe_observed_return_attributes, _verify, _proof, _consistent, _bytes,
)

KEY = b"matrix-context-key-distinct-xxxxxxxxxxxxxxxx"
NONCE = "01" * 16
VECTORS = Path(__file__).parent / "vectors"
REQUEST = json.loads((VECTORS / "matrix_n07_request.json").read_text())
REPLY = json.loads((VECTORS / "matrix_n07_owner_reply.json").read_text())
BODY = json.loads(base64.b64decode(REQUEST["packet"]["body_b64"]))


class ReturnTests(unittest.TestCase):
    def test_python_go_python_and_compensation(self):
        pair.MatrixLearningPairTests.setUpClass()
        case = pair.MatrixLearningPairTests()
        original = deepcopy(case.state)
        inputs = dict(fact_refs=case.refs, continuation_receipt=case.prior, prior_fruit_id=case.fruit_id,
                      expected_recorded_snapshot_sha256=case.snapshot, request=case.proposal(),
                      key=KEY, nonce=NONCE)
        self.assertEqual(prepare_review(original, **inputs), REQUEST)
        saved = register_return(case.state, outer=REPLY, **inputs)
        self.assertEqual(case.state, original)
        self.assertEqual(saved["facts"][:-2], original["facts"])
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "state.json"
            path.write_bytes(_bytes(saved))
            restored = json.loads(path.read_bytes())
        receipt = reopen(restored, **inputs)
        self.assertEqual(receipt["phases"], ["BEGINNING", "MIDDLE", "END"])
        self.assertFalse(receipt["training_authorized"] or receipt["herdada"])
        self.assertEqual(receipt["hash_factual_imutavel"], saved["facts"][-2]["sha256"])
        with self.assertRaises(ValueError):
            register_return(restored, outer=REPLY, **inputs)
        undone = withdraw(restored, reason="test withdrawal", **inputs)
        self.assertEqual(undone["facts"][:-1], restored["facts"])
        with self.assertRaises(ValueError):
            reopen(undone, **inputs)

    def test_wrong_key_correlation_and_replay_in_another_plan(self):
        for body, key in [(BODY, b"x"*32), ({**BODY, "correlationId": "other"}, KEY),
                          ({**BODY, "eventId": "other"}, KEY)]:
            with self.assertRaises(ValueError):
                _verify(body, REPLY, key)
        with self.assertRaises(ValueError):
            _verify(BODY, {**REPLY, "extra": 0}, KEY)

    def test_signed_contradiction_is_still_rejected(self):
        for field, value in (("training_authorized", 0), ("training_authorized", True),
                             ("native_effect", "APPLIED"), ("learning_steps_after", 99),
                             ("machine_after_sha256", "1"*64), ("causal_generation_verified", True)):
            r = json.loads(base64.b64decode(REPLY["receipt_b64"]))
            v = r["matrix_context_review"]
            v[field] = value
            del v["receipt_sha256"]
            v["receipt_sha256"] = _digest(v)
            b = base64.b64encode(_bytes(r)).decode()
            mac = _proof(KEY, BODY["correlationId"], b, "/receipt")
            with self.assertRaisesRegex(ValueError, "RETURN_EFFECT_OR_CONTEXT"):
                _verify(BODY, {"receipt_b64": b, "consumerProof": mac}, KEY)

    def test_phase_or_direction_cannot_change_rule_silently(self):
        sides = [{"fplr_refs": ["F", "P", "L", "R" + p]} for p in ("1", "2")]
        for group, key in (("phases", "actions"), ("directions", "fplr_by_side")):
            request = {"sides": sides, "phases": [], "directions": []}
            request[group].append({key: deepcopy(sides)})
            _consistent(request)
            request[group][0][key][0]["fplr_refs"][-1] = "R3"
            with self.assertRaisesRegex(ValueError, "PAIR_BINDING_DRIFT"):
                _consistent(request)

    def test_observed_attributes_are_redacted_versioned_projection_only(self):
        pair.MatrixLearningPairTests.setUpClass()
        case = pair.MatrixLearningPairTests()
        inputs = dict(fact_refs=case.refs, continuation_receipt=case.prior, prior_fruit_id=case.fruit_id,
                      expected_recorded_snapshot_sha256=case.snapshot, request=case.proposal(),
                      key=KEY, nonce=NONCE)
        saved = register_return(case.state, outer=REPLY, **inputs)
        before = deepcopy(saved)
        projection = describe_observed_return_attributes(saved, **inputs)
        self.assertEqual(saved, before)
        self.assertEqual(projection["source_record_id"], saved["facts"][-1]["id"])
        self.assertEqual(projection["source_record_sha256"], saved["facts"][-1]["sha256"])
        self.assertEqual(projection["pair_repair_plan_sha256"], BODY["data"]["pair_repair_plan_sha256"])
        self.assertEqual(projection["prior_local_fruit_id"], case.fruit_id)
        self.assertEqual(projection["projection_sha256"],
                         _digest({k:v for k,v in projection.items() if k!="projection_sha256"}))
        self.assertEqual(projection, describe_observed_return_attributes(saved, **inputs))
        self.assertEqual(len(projection["observed_attributes"]), 3)
        bindings = [{"identity":s["identity"], "fplr_refs":s["fplr_refs"]} for s in inputs["request"]["sides"]]
        for a in projection["observed_attributes"]:
            self.assertEqual(a["state"], "OBSERVED_LOCAL_REVIEW")
            self.assertEqual(a["return_factual_sha256"], saved["facts"][-2]["sha256"])
            self.assertEqual(a["fplr_by_side"], bindings)
            self.assertFalse(a["planned_actions_executed"])
            self.assertEqual(a["planned_phase_refs"], ["BEGINNING","MIDDLE","END"])
            self.assertEqual(len(a["planned_direction_refs"]), 2)
        self.assertEqual(len(projection["planned_phase_fplr_bindings"]), 3)
        self.assertEqual(len(projection["planned_direction_fplr_bindings"]), 2)
        machine = projection["observed_attributes"][1]
        self.assertEqual(machine["machine_before_sha256"], machine["machine_after_sha256"])
        self.assertEqual(machine["learning_steps_before"], machine["learning_steps_after"])
        self.assertFalse(projection["canonical_attributes_added"] or projection["individual_fplr_promotion"]
                         or projection["new_sandhi_registered"] or projection["training_authorized"])
        self.assertNotIn("consumerProof", json.dumps(projection))
        self.assertNotIn(REPLY["consumerProof"], json.dumps(projection))
        self.assertNotIn(KEY.decode(), json.dumps(projection))
        undone = withdraw(saved, reason="projection must not bypass compensation", **inputs)
        with self.assertRaises(ValueError):
            describe_observed_return_attributes(undone, **inputs)

    def test_second_matrix_continuation_uses_authenticated_return(self):
        from ccro_cycle.matrix_return_continuation import run_matrix_return_continuation
        pair.MatrixLearningPairTests.setUpClass()
        case = pair.MatrixLearningPairTests()
        inputs = dict(fact_refs=case.refs, continuation_receipt=case.prior, prior_fruit_id=case.fruit_id,
                      expected_recorded_snapshot_sha256=case.snapshot, request=case.proposal(),
                      key=KEY, nonce=NONCE)
        saved = register_return(case.state, outer=REPLY, **inputs)
        before = deepcopy(saved)
        result = run_matrix_return_continuation(saved, **inputs)
        self.assertEqual(result["executed_positions"], [13,14,15])
        self.assertEqual(result["cumulative_local_structural_positions"], list(range(1,16)))
        self.assertEqual(result["unexecuted_positions"], list(range(16,28)))
        p13,p14,p15 = result["position_receipts"]
        self.assertEqual(p13["proof"]["fact_count"], len(saved["facts"]))
        self.assertTrue(p14["proof"]["redistilled_missing_fact_rejected"])
        self.assertFalse(p14["proof"]["raw_pruned"])
        self.assertEqual(p15["proof"]["finite_read_comparison"]["matched"], len(saved["facts"])+1)
        self.assertEqual(len(p15["proof"]["defective_candidate_mismatch"]["mismatches"]), 1)
        self.assertEqual(saved,before)
        self.assertEqual(result["continuation_receipt_sha256"], _digest({k:v for k,v in result.items()
                                                                         if k!="continuation_receipt_sha256"}))
        self.assertFalse(result["new_sandhi_registered"] or result["native_manifestation_verified"])
        retired = withdraw(saved, reason="continuation after compensation forbidden", **inputs)
        with self.assertRaises(ValueError):
            run_matrix_return_continuation(retired, **inputs)
        print(json.dumps({"scope":"LOCAL_RETURN_BOUND_CONTINUATION_TEST_VECTOR",
                          "position_receipts":[p["position_receipt_sha256"] for p in (p13,p14,p15)],
                          "continuation_receipt_sha256":result["continuation_receipt_sha256"],
                          "facts":len(saved["facts"]),"equivalent_cases":p15["proof"]["finite_read_comparison"]["matched"],
                          "defective_mismatches":p15["proof"]["defective_candidate_mismatch"]["mismatches"],
                          "native_effect":"NOT_EXECUTED"},sort_keys=True))
