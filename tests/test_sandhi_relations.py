import unittest
from copy import deepcopy
from ccro_cycle.matrix_cycles import make_fact
from ccro_cycle.nested_foundations import create_nested_graph
from ccro_cycle.sandhi_fruit import record_sandhi_fruit
from ccro_cycle.sandhi_relations import record_contemporary_relation, project_fruit_network, trace_fruit_network

class FruitRelationsTests(unittest.TestCase):
    def setUp(self):
        self.graph=create_nested_graph('root','macro','CCRO')
        self.state={'facts':[make_fact('initial',b'initial','scope')],'interpretations':[],'links':[],
                    'cursor':{'position':27,'step_id':'return','offset':0}}
        self.a=self.add('a','b',None)
        self.b=self.add('b','c',self.a)
        self.x=self.add('x','y',None)
        self.state['facts'].append(make_fact('cohort-evidence',b'explicit shared review scope','cohort'))
        self.kw=dict(fruit_a=self.b,fruit_b=self.x,cohort_id='same-review',
                     scope_id='fixture',evidence_fact_id='cohort-evidence',
                     evidence_sha256=self.state['facts'][-1]['sha256'],foundation_refs=['F1.E'])
    def add(self,cycle,next_id,prior):
        phases=[]
        for i,p in enumerate(['BEGINNING','MIDDLE','END']):
            f=make_fact(f'{cycle}-{i}',f'{cycle} evidence {i}'.encode(),cycle)
            self.state['facts'].append(f)
            phases.append(dict(phase=p,evidence_fact_id=f['id'],evidence_sha256=f['sha256'],
                               outcome='OBSERVED',previous_evidence_fact_id=None if i==0 else f'{cycle}-{i-1}'))
        out=record_sandhi_fruit(self.graph,self.state,instance_id='root',cycle_id=cycle,next_cycle_id=next_id,
                    prior_fruit_id=prior,fruit_poles={'structuring':'rule','manifesting':'mechanism'},phases=phases)
        self.state=out['state'];return out['receipt']['fruit_id']
    def test_ancestor_and_independent_cohort_reciprocity(self):
        base=deepcopy(self.state)
        self.assertEqual(len(project_fruit_network(self.state)['edges']),2)
        out=record_contemporary_relation(self.state,**self.kw)
        self.assertEqual(self.state,base)
        self.assertEqual(out['state']['facts'][:-1],base['facts'])
        network=project_fruit_network(out['state'])
        self.assertEqual(len(network['edges']),4)
        self.assertTrue(all(any(x['send']==e['receive'] and x['receive']==e['send'] for x in network['edges']) for e in network['edges']))
        self.assertEqual({e['temporal_view'] for e in network['edges']},{'ANCESTOR','DESCENDANT','CONTEMPORARY'})
        self.assertFalse(network['physical_runtime_observed'])
        review=trace_fruit_network(out['state'],seed_fruit_id=self.x,foundation_refs=['F1.E'],max_visits=3)
        self.assertEqual(set(review['visits']),{self.a,self.b,self.x})
        self.assertTrue(review['complete'])
        self.assertEqual(len(review['visits']),len(set(review['visits'])))
        partial=trace_fruit_network(out['state'],seed_fruit_id=self.x,foundation_refs=['F1.E'],max_visits=1)
        self.assertFalse(partial['complete']);self.assertTrue(partial['pending_frontier'])
    def test_exact_retry_and_reversed_order_idempotent(self):
        out=record_contemporary_relation(self.state,**self.kw)
        self.kw['fruit_a'],self.kw['fruit_b']=self.kw['fruit_b'],self.kw['fruit_a']
        again=record_contemporary_relation(out['state'],**self.kw)
        self.assertFalse(again['appended'])
        self.assertEqual(again['state'],out['state'])
        self.kw['scope_id']='different'
        with self.assertRaises(ValueError): record_contemporary_relation(out['state'],**self.kw)
    def test_no_inferred_cohort_or_causal_ancestor_as_peer(self):
        self.kw['fruit_a']=self.a;self.kw['fruit_b']=self.b
        with self.assertRaises(ValueError): record_contemporary_relation(self.state,**self.kw)
        self.kw['fruit_b']=self.x;self.kw['evidence_sha256']='0'*64
        with self.assertRaises(ValueError): record_contemporary_relation(self.state,**self.kw)
        self.kw['evidence_sha256']=self.state['facts'][-1]['sha256']; self.kw['foundation_refs']=['F99']
        with self.assertRaises(ValueError): record_contemporary_relation(self.state,**self.kw)
    def test_seed_discovers_typed_alternatives_without_inventing_fruit(self):
        from ccro_cycle.sandhi_relations import discover_relation_opportunities
        before=deepcopy(self.state)
        request={'target_fruit_id':self.x,'source_ref':'F1.E','target_ref':'P1.1','reason':'prior rule may support continuity',
                 'required_evidence':'cross-cycle integration test','evidence_fact_id':'cohort-evidence',
                 'evidence_sha256':self.state['facts'][-1]['sha256']}
        result=discover_relation_opportunities(self.state,seed_fruit_id=self.b,opportunities=[request])
        self.assertEqual(result['candidates'][0]['state'],'HIPÓTESE')
        self.assertEqual(result['candidates'][0]['typed_support'][0]['relation'],'ORIENTS')
        self.assertFalse(result['candidates'][0]['new_fruit_manifested'])
        self.assertFalse(result['candidates'][0]['causal_generation_verified'])
        self.assertEqual(before,self.state)
    def test_shared_identifier_is_not_sufficient_and_invalid_ref_rejected(self):
        from ccro_cycle.sandhi_relations import discover_relation_opportunities
        request={'target_fruit_id':self.x,'source_ref':'F1.E','target_ref':'F1.E','reason':'',
                 'required_evidence':'cross-cycle integration test','evidence_fact_id':'cohort-evidence',
                 'evidence_sha256':self.state['facts'][-1]['sha256']}
        with self.assertRaises(ValueError): discover_relation_opportunities(self.state,seed_fruit_id=self.b,opportunities=[request])
        request['reason']='compare effects';request['target_ref']='invented'
        with self.assertRaises(ValueError): discover_relation_opportunities(self.state,seed_fruit_id=self.b,opportunities=[request])
        request['target_ref']='F1.E'
        result=discover_relation_opportunities(self.state,seed_fruit_id=self.b,opportunities=[request,request],max_candidates=2)
        self.assertEqual(len(result['candidates']),1)
        self.assertEqual(result['candidates'][0]['matching_mode'],'SHARED_REF_WITH_DECLARED_REASON')
        self.assertFalse(result['candidates'][0]['canonical_promotion'])

if __name__=='__main__':unittest.main()
