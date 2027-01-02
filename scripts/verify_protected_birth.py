"""Run after checking out the pinned N07 donor files. Uses a public offline test key."""
from copy import deepcopy
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

from ccro_cycle import sandhi_birth as birth
from ccro_cycle.matrix_learning_return import register_return, withdraw
from ccro_cycle.sandhi_fruit import _read_prior
from test_matrix_learning_pair_review import MatrixLearningPairTests as Pair
from test_matrix_learning_return import REPLY, KEY, NONCE


class BirthTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        Pair.setUpClass()
        case = Pair()
        cls.inputs = dict(fact_refs=case.refs, continuation_receipt=case.prior,
                          prior_fruit_id=case.fruit_id, expected_recorded_snapshot_sha256=case.snapshot,
                          request=case.proposal(), key=KEY, nonce=NONCE)
        cls.raw = register_return(case.state, outer=REPLY, **cls.inputs)
        cls.before = deepcopy(cls.raw)
        cls.out = birth.record_protected_cycle(cls.raw, n07_root=ROOT, **cls.inputs)

    def test_protected_successor(self):
        r = self.out
        self.assertEqual(self.raw, self.before)
        self.assertEqual(r["state"]["facts"][:-4], self.before["facts"])
        child = _read_prior(r["state"])[r["summary"]["fruit"]]
        self.assertEqual(child["prior_fruit_id"], self.inputs["prior_fruit_id"])
        self.assertEqual(len(child["phases"]), 3)
        self.assertEqual(len({(b["layer"],b["phase"],b["source"]) for b in r["bindings"]}), 24)
        self.assertEqual(r["summary"]["trial"]["single_omissions_recovered"], len(self.raw["facts"]))
        self.assertFalse(r["summary"]["herdada"] or r["summary"]["native_generation"])
        print(json.dumps(r["summary"], sort_keys=True))

    def test_reopen(self):
        restored = json.loads(json.dumps(self.out["state"]))
        good = birth._index(self.raw["facts"])
        partial = dict(good)
        del partial[self.raw["facts"][-2]["id"]]
        verified = birth.apply_protected_cycle(restored, partial, n07_root=ROOT, **self.inputs)
        self.assertEqual(verified["index"], good)
        self.assertEqual(verified["status"], "RECOVERED")
        self.assertEqual(restored, self.out["state"])

    def test_protection_failure_stops_birth(self):
        with patch.object(birth, "repair_index", return_value={"status": "UNCHANGED", "index": {}}):
            with self.assertRaisesRegex(ValueError, "BIRTH_OVERREACH"):
                birth.record_protected_cycle(self.raw, n07_root=ROOT, **self.inputs)
        self.assertEqual(self.raw, self.before)

    def test_withdrawal(self):
        retired = withdraw(self.raw, reason="negative control", **self.inputs)
        with self.assertRaisesRegex(ValueError, "WITHDRAWN"):
            birth.record_protected_cycle(retired, n07_root=ROOT, **self.inputs)


if __name__ == "__main__":
    ROOT = Path(sys.argv.pop(1))
    unittest.main(defaultTest="BirthTests", verbosity=2)
