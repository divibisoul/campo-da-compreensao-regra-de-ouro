import unittest
from copy import deepcopy
from ccro_cycle.matrix_cycles import snapshot_digest,make_fact
from ccro_cycle.matrix_causal_review import describe_matrix_causal_review,review_cycle_successor,V1_SHA256
from ccro_cycle.matrix_sandhi_identity import describe_matrix_sandhi_identity
from ccro_cycle.sandhi_relations import record_contemporary_relation,project_fruit_network
import test_sandhi_relations as fixtures

class MatrixCausalReviewTests(unittest.TestCase):
    def setUp(self):
        self.fixture=fixtures.FruitRelationsTests()
        self.fixture.setUp()
        self.a=self.fixture.a;self.b=self.fixture.b;self.x=self.fixture.x
        self.state=self.fixture.state

    def claim(self,parent,child):
        facts={f['id']:f for f in self.state['facts']}
        return dict(parent_fruit_id=parent,child_fruit_id=child,parent_fact_sha256=facts.get(parent,{}).get('sha256','0'*64),child_fact_sha256=facts.get(child,{}).get('sha256','0'*64))

    def test_model_origin_is_lacuna_and_prior_identity_unchanged(self):
        before=describe_matrix_sandhi_identity()
        result=describe_matrix_causal_review()
        self.assertEqual(result['identity'],before['identity'])
        self.assertEqual(result['previous_review_sha256'],V1_SHA256)
        self.assertEqual(result['matrix_origin']['state'],'LACUNA')
        self.assertIsNone(result['matrix_origin']['parent_identity'])
        self.assertIsNone(result['matrix_origin']['other_parent_identity'])
        self.assertFalse(result['declared_constitutional_dependency']['historical_generation_verified'])
        self.assertFalse(result['causal_verified'])
        self.assertEqual(result['local_fruit_projection']['causal_generation'],[])
        self.assertEqual(result['local_fruit_projection']['cycle_successor'],[])
        self.assertEqual(before,describe_matrix_sandhi_identity())

    def test_existing_order_only_not_empirical_causation(self):
        before=deepcopy(self.state)
        result=review_cycle_successor(self.state,**self.claim(self.a,self.b))
        self.assertEqual(result['state'],'LOCAL_RECORD_ORDER_VERIFIED_ONLY')
        self.assertEqual(result['kind'],'CYCLE_SUCCESSOR_ORDER')
        self.assertEqual((result['source'],result['target']),(self.a,self.b))
        self.assertTrue(result['existing_gate']['valid'])
        self.assertFalse(result['causal_verified'])
        self.assertFalse(result['physical_generation_verified'])
        self.assertEqual(self.state,before)

    def test_self_reverse_unrelated_and_missing_are_not_parents(self):
        for parent,child in ((self.a,self.a),(self.b,self.a),(self.x,self.b),('missing',self.b),(self.a,'missing')):
            with self.subTest(parent=parent,child=child),self.assertRaises(ValueError):
                review_cycle_successor(self.state,**self.claim(parent,child))
        altered=self.claim(self.a,self.b);altered['child_fact_sha256']='0'*64
        with self.assertRaises(ValueError):review_cycle_successor(self.state,**altered)

    def test_feedback_and_peer_communication_do_not_enter_causal_graph(self):
        state=record_contemporary_relation(self.state,**self.fixture.kw)['state']
        before=deepcopy(state);digest=snapshot_digest(state)
        legacy=project_fruit_network(state)
        self.assertEqual(sum(e['causal_lineage'] for e in legacy['edges']),2)
        r=describe_matrix_causal_review(state)['local_fruit_projection']
        self.assertEqual(r['source_snapshot_sha256'],digest)
        self.assertEqual(r['causal_generation'],[])
        self.assertEqual([(e['source'],e['target']) for e in r['cycle_successor']],[(self.a,self.b)])
        self.assertEqual([(e['source'],e['target']) for e in r['interpretive_feedback']],[(self.b,self.a)])
        self.assertEqual(len(r['relational_communication']),4)
        self.assertFalse(any(e['causal_verified'] for e in r['relational_communication']))
        self.assertEqual(state,before)

    def test_reordered_fact_history_fails_even_with_same_fact_hashes(self):
        state=deepcopy(self.state)
        by={f['id']:i for i,f in enumerate(state['facts'])}
        i,j=by['b-0'],by['b-1'];state['facts'][i],state['facts'][j]=state['facts'][j],state['facts'][i]
        with self.assertRaises(ValueError):describe_matrix_causal_review(state)

    def test_cyclic_reparenting_rejected_even_if_record_digest_rebuilt(self):
        import json,base64
        from ccro_cycle.matrix_cycles import _digest
        state=deepcopy(self.state)
        i=next(i for i,f in enumerate(state['facts']) if f['id']==self.a)
        old=state['facts'][i];r=json.loads(base64.b64decode(old['raw_b64']))
        r['prior_fruit_id']=self.b
        r['record_sha256']=_digest({k:v for k,v in r.items() if k!='record_sha256'})
        raw=json.dumps(r,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
        state['facts'][i]=make_fact(old['id'],raw,old['tension_signature'])
        with self.assertRaises(ValueError):describe_matrix_causal_review(state)

if __name__=='__main__':unittest.main()
