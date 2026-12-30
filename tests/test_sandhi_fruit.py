import copy
import unittest

from ccro_cycle.matrix_cycles import make_fact, snapshot_digest
from ccro_cycle.nested_foundations import create_nested_graph
from ccro_cycle.sandhi_fruit import assess_sandhi_fruit, record_sandhi_fruit, capture_pause


class SandhiFruitTests(unittest.TestCase):
    def setUp(self):
        self.g = create_nested_graph('root','macro','CCRO')
        self.state = {'facts':[make_fact(f'ev-{i}',f'event {i}'.encode(),'case') for i in range(3)],
                      'interpretations':[], 'links':[], 'cursor':{'position':27,'step_id':'return','offset':0}}
        self.phase = [{'phase':p,'evidence_fact_id':f'ev-{i}','evidence_sha256':self.state['facts'][i]['sha256'],
                       'outcome':'OBSERVED','previous_evidence_fact_id':None if i==0 else f'ev-{i-1}'}
                      for i,p in enumerate(('BEGINNING','MIDDLE','END'))]
        self.kw = dict(instance_id='root',cycle_id='cycle-1',next_cycle_id='cycle-2',
                       prior_fruit_id=None,fruit_poles={'structuring':'new rule','manifesting':'verified mechanism'},
                       phases=self.phase)
    def record(self):
        return record_sandhi_fruit(self.g,self.state,**self.kw)
    def test_complete_record_preserves_raw_and_dual_identity(self):
        before=copy.deepcopy(self.state)
        out=self.record()
        self.assertEqual(self.state,before)
        self.assertEqual(out['state']['facts'][:-1],before['facts'])
        self.assertTrue(out['receipt']['local_record_complete'])
        self.assertFalse(out['receipt']['external_execution_verified'])
        self.assertEqual(len(out['receipt']['foundation_refs']),6)
        self.assertEqual(len(out['receipt']['fplr_refs']),33)
        self.assertEqual(out['receipt']['next_cycle_id'],'cycle-2')
        snapshot_digest(out['state'])
    def test_incomplete_and_failed_are_not_recorded_as_fruit(self):
        self.kw['phases']=self.phase[:2]
        out=assess_sandhi_fruit(self.g,self.state,**self.kw)
        self.assertFalse(out['local_record_complete'])
        self.assertEqual(out['state'],'PARTIAL')
        with self.assertRaises(ValueError): self.record()
        self.kw['phases']=self.phase
        self.phase[1]['outcome']='FAILED'
        self.assertEqual(assess_sandhi_fruit(self.g,self.state,**self.kw)['state'],'FAILED')
    def test_tamper_reordered_or_reused_evidence_refused(self):
        for phases in [self.phase[::-1], [self.phase[0],self.phase[0],self.phase[2]], copy.deepcopy(self.phase)]:
            if phases==self.phase: phases[1]['evidence_sha256']='0'*64
            self.kw['phases']=phases
            with self.assertRaises(ValueError): self.record()
    def test_repeat_idempotent_conflict_rejected(self):
        out=self.record()
        again=record_sandhi_fruit(self.g,out['state'],**self.kw)
        self.assertFalse(again['appended'])
        self.assertEqual(again['state'],out['state'])
        self.kw['fruit_poles']['manifesting']='different'
        with self.assertRaises(ValueError): record_sandhi_fruit(self.g,out['state'],**self.kw)
    def test_next_cycle_requires_prior_and_inherits(self):
        out=self.record()
        self.kw.update(cycle_id='cycle-2',next_cycle_id='cycle-3',prior_fruit_id=out['receipt']['fruit_id'])
        # New observations, do not reuse the old cycle's evidence.
        base=out['state']
        base['facts'].extend(make_fact(f'new-{i}',f'new {i}'.encode(),'case-2') for i in range(3))
        self.kw['phases']=[{'phase':p,'evidence_fact_id':f'new-{i}','evidence_sha256':base['facts'][-3+i]['sha256'],
                       'outcome':'OBSERVED','previous_evidence_fact_id':None if i==0 else f'new-{i-1}'}
                      for i,p in enumerate(('BEGINNING','MIDDLE','END'))]
        again=record_sandhi_fruit(self.g,base,**self.kw)
        self.assertEqual(again['receipt']['prior_fruit_id'],out['receipt']['fruit_id'])
        self.assertEqual(again['receipt']['foundation_refs'],out['receipt']['foundation_refs'])
        self.kw['prior_fruit_id']=None
        with self.assertRaises(ValueError): record_sandhi_fruit(self.g,base,**self.kw)
    def test_pause_is_compatibility_only(self):
        self.assertEqual(capture_pause(self.state,signature='case',fault_id='fault')['state'],'PAUSED')
        self.assertTrue(self.record()['receipt']['local_record_complete'])

if __name__=='__main__': unittest.main()
