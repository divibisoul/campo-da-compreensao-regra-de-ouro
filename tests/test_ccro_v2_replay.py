from dataclasses import replace
import unittest
from unittest.mock import patch
from ccro_cycle.learning_gate import Candidate, assess
from ccro_cycle.matrix_27 import matrix_sandhi, sandhi_s4, load_27_position_matrix
from ccro_cycle import genealogy_graph
from test_matrix_sandhi import sample


class MirrorReview(unittest.TestCase):
    def setUp(self):
        self.c = Candidate("result", ("proof",), frozenset({"U2","U3"}),
                           ("parent",), "revision", True, True, "observed")

    def test_false_text_is_not_authorization(self):
        self.assertEqual(assess(replace(self.c, authorized="false"))[0], "BLOCKED")

    def test_integer_is_not_test_evidence(self):
        self.assertEqual(assess(replace(self.c, tests_passed=1))[0], "BLOCKED")

    def test_no_own_parent(self):
        self.assertEqual(assess(replace(self.c, parent_refs=(" result ",)))[0], "BLOCKED")

    def test_text_is_not_evidence_list(self):
        self.assertEqual(assess(replace(self.c, source_refs="abc"))[0], "BLOCKED")

    def test_s4_stream_matches_sequence(self):
        votes = [("Lei", True), ("Lei", False)]
        self.assertEqual(sandhi_s4(iter(votes)), sandhi_s4(votes))

    def test_null_ancestor_rejected(self):
        with self.assertRaises(ValueError):
            matrix_sandhi(sample("two"), [None])

    def test_digest_once_per_replay(self):
        first = matrix_sandhi(sample("one"))
        second = matrix_sandhi(sample("two"), [first])
        real = genealogy_graph._impact_digest
        model = load_27_position_matrix()
        with patch.object(genealogy_graph, "_impact_digest", wraps=real) as spy:
            output = matrix_sandhi(sample("three"), [first, second])
        self.assertEqual(output["matrix_sha256"], real(model))
        self.assertEqual(sum(a.args[0] == model for a in spy.call_args_list), 1)
        self.assertEqual(output["fruto_dual"]["generativo"]["review_order"], ["threeB","threeA"])
        self.assertFalse(output["canonical_promotion"])
