import unittest
from dataclasses import replace
from ccro_cycle.learning_gate import Candidate, assess

class GateTests(unittest.TestCase):
    def setUp(self):
        self.c = Candidate('candidate', ('source',), frozenset({'U1','U2'}), ('parent',), 'new evidence')
    def test_no_promotion(self): self.assertEqual(assess(self.c)[0], 'PROJECTED')
    def test_conflict(self): self.assertEqual(assess(replace(self.c, conflict=True))[0], 'BLOCKED')
    def test_provenance(self): self.assertEqual(assess(replace(self.c, source_refs=()))[0], 'BLOCKED')
    def test_universes(self): self.assertEqual(assess(replace(self.c, universes=frozenset({'U1'})))[0], 'BLOCKED')
    def test_reopen(self): self.assertEqual(assess(replace(self.c, reopen_trigger=''))[0], 'BLOCKED')
    def test_genealogy(self): self.assertEqual(assess(replace(self.c, parent_refs=()))[0], 'BLOCKED')
    def test_authorization(self): self.assertEqual(assess(replace(self.c, tests_passed=True, observed_fruit='test evidence'))[0], 'PROJECTED')
    def test_review_only(self): self.assertEqual(assess(replace(self.c, tests_passed=True, authorized=True, observed_fruit='test evidence'))[0], 'REVIEW_ELIGIBLE')
    def test_invalid_universe(self): self.assertEqual(assess(replace(self.c, universes=frozenset({'U1','fake'})))[0], 'BLOCKED')
if __name__ == '__main__': unittest.main()
