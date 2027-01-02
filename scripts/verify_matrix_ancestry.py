"""Run with PYTHONPATH=src:tests python scripts/verify_matrix_ancestry.py /path/to/n07."""
from copy import deepcopy
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

from test_matrix_learning_pair_review import MatrixLearningPairTests as Pair
from test_matrix_learning_return import REPLY, KEY, NONCE
from ccro_cycle.matrix_cycles import _digest
from ccro_cycle.matrix_learning_return import register_return, withdraw
from ccro_cycle.matrix_ancestral_attributes import (
    IDENTITY, MACHINE, inherit_pair_attributes, verify_pair_attributes, verify_donor_files,
)


class AncestryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        Pair.setUpClass()
        case = Pair()
        cls.inputs = dict(fact_refs=case.refs, continuation_receipt=case.prior,
                          prior_fruit_id=case.fruit_id, expected_recorded_snapshot_sha256=case.snapshot,
                          request=case.proposal(), key=KEY, nonce=NONCE)
        cls.state = register_return(case.state, outer=REPLY, **cls.inputs)
        cls.before = deepcopy(cls.state)
        cls.result = inherit_pair_attributes(cls.state, n07_root=ROOT, **cls.inputs)

    def test_two_donors_two_distinct_subjects(self):
        r = self.result
        self.assertEqual(self.before, self.state)
        self.assertEqual([x["identity"] for x in r["subjects"]], [IDENTITY, MACHINE])
        self.assertEqual(len(r["phases"]), 3)
        self.assertEqual(len(r["directions"]), 2)
        self.assertEqual(set(r["donors"]), {"neural.Network", "SOUL.SuperAGIFabric"})
        proofs = r["source_registration"]["proofs"]
        self.assertEqual(len({p["fruit_id"] for p in proofs.values()}), 2)
        for child in r["subjects"]:
            self.assertEqual(child["identity"], child["existing_context"]["identity"])
            self.assertEqual([x["from"] for x in child["inherited"]], list(r["donors"]))
            for edge in child["inherited"]:
                self.assertEqual(child["identity"], edge["to"])
                self.assertEqual(edge["fruit_id"], proofs[edge["from"]]["fruit_id"])
                self.assertEqual(edge["record_sha256"], proofs[edge["from"]]["record_sha256"])
                self.assertEqual(set(edge["fplr_refs"]), set("FPLR"))
                for kind, ref in edge["fplr_refs"].items():
                    self.assertEqual(ref, r["donors"][edge["from"]]["fplr"][kind]["attribute_sha256"])
        self.assertFalse(r["training_authorized"] or r["canonical_promotion"] or r["herdada"])
        self.assertEqual(verify_pair_attributes(self.state, json.loads(json.dumps(r)),
                                                n07_root=ROOT, **self.inputs), r)

    def test_synthetic_attribute_rejected_even_after_rehash(self):
        bad = deepcopy(self.result)
        bad["subjects"][1]["inherited"][0]["fplr_refs"]["R"] = "0"*64
        del bad["inheritance_sha256"]
        bad["inheritance_sha256"] = _digest(bad)
        with self.assertRaisesRegex(ValueError, "ANCESTOR_RECONSTRUCTION"):
            verify_pair_attributes(self.state, bad, n07_root=ROOT, **self.inputs)

    def test_no_inheritance_from_a_withdrawn_review(self):
        state = withdraw(self.state, reason="test withdrawal", **self.inputs)
        with self.assertRaisesRegex(ValueError, "WITHDRAWN"):
            inherit_pair_attributes(state, n07_root=ROOT, **self.inputs)

    def test_each_source_is_required(self):
        paths = ["neural/parameters.go", "orchestrator/superagi_fabric.go"]
        with TemporaryDirectory() as root:
            for name in paths:
                p = Path(root) / name
                p.parent.mkdir(exist_ok=True)
                p.write_bytes(b"changed")
                with self.assertRaisesRegex(ValueError, "ANCESTOR_SOURCE_DRIFT"):
                    verify_donor_files(root)
                p.write_bytes((ROOT / name).read_bytes())
            self.assertEqual(verify_donor_files(root), self.result["donors_sha256"])


if __name__ == "__main__":
    ROOT = Path(sys.argv.pop(1))
    unittest.main(defaultTest="AncestryTests", verbosity=2)
