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
    prepare_review, register_return, reopen, withdraw, _verify, _proof, _consistent, _bytes,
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
