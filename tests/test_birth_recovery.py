from copy import deepcopy
import unittest

from ccro_cycle.matrix_cycles import _digest, make_fact
from ccro_cycle.sandhi_birth import _index, _policy, repair_index, _challenge


class RecoveryTests(unittest.TestCase):
    def setUp(self):
        self.facts = [make_fact(k, k.encode(), "guard") for k in ("a", "b", "c")]
        self.anchor = _digest(self.facts)
        self.policy = _policy(self.facts)
        self.view = _index(self.facts)

    def apply(self):
        return repair_index(self.facts, self.view, self.policy, expected_facts_sha256=self.anchor)

    def test_one_loss_without_touching_inputs(self):
        good = self.view.copy()
        self.view.pop("b")
        prior = deepcopy(self.facts)
        fixed = self.apply()
        self.assertEqual(fixed["index"], good)
        self.assertNotIn("b", self.view)
        self.assertEqual(self.facts, prior)
        self.view = fixed["index"]
        self.assertEqual(self.apply()["status"], "UNCHANGED")

    def test_conflicts_and_unknowns_preserved_for_review(self):
        for view in ({"a":self.view["a"]}, {**self.view, "other":"f"*64},
                     {**self.view, "a":"a"*64}):
            self.view = view
            before = deepcopy(view)
            r = self.apply()
            self.assertEqual(view, before)
            self.assertEqual(r["status"], "REVIEW_REQUIRED")
            self.assertIsNone(r["index"])

    def test_cannot_repair_rewritten_source(self):
        self.facts[0] = make_fact("a", b"different", "guard")
        self.policy = _policy(self.facts)
        with self.assertRaisesRegex(ValueError, "UNTRUSTED_SOURCE"):
            self.apply()

    def test_guard_has_to_reject_its_own_expansion(self):
        self.assertTrue(_challenge(self.facts, self.policy)["mutant_policy_rejected"])
        for field, replacement in (("rules", []), ("principles", ["P2.2"]),
                                   ("max_omissions", True), ("laws", ["L2.1"])):
            self.policy = {**_policy(self.facts), field: replacement}
            with self.assertRaisesRegex(ValueError, "POLICY_DRIFT"):
                self.apply()
