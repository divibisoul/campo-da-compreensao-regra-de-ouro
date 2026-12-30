import copy
import unittest
from ccro_cycle.matrix_cycles import make_fact
from ccro_cycle.nested_foundations import create_nested_graph
from ccro_cycle.sandhi_fruit import record_sandhi_fruit
from ccro_cycle.sandhi_network import load_constitution, validate_constitution, make_domain_event, verify_domain_trace

class NetworkTest(unittest.TestCase):
    def setUp(self):
        graph=create_nested_graph('root','macro','CCRO')
        state={'facts':[make_fact(f'e{i}',f'event {i}'.encode(),'case') for i in range(3)],'interpretations':[], 'links':[], 'cursor':{'position':27,'step_id':'return','offset':0}}
        self.phases=[{'phase':p,'evidence_fact_id':f'e{i}','evidence_sha256':state['facts'][i]['sha256'],'outcome':'OBSERVED','previous_evidence_fact_id':None if i==0 else f'e{i-1}'} for i,p in enumerate(('BEGINNING','MIDDLE','END'))]
        self.result=record_sandhi_fruit(graph,state,instance_id='root',cycle_id='c1',next_cycle_id='c2',prior_fruit_id=None,fruit_poles={'structuring':'rule','manifesting':'mechanism'},phases=self.phases)
        self.graph=graph
        self.state=self.result['state']
        self.fruit=self.result['receipt']['fruit_id']
    def event(self, kind, i, direction='ANCESTRAL', **kw):
        return make_domain_event(event_type=kind,cycle_id='c1',instance_id='root',sequence=i,origin='origin',target='peer',direction=direction,scale='MACRO',evidence_fact_id=f'e{i}',evidence_sha256=self.phases[i]['evidence_sha256'],**kw)
    def test_constitution(self):
        c=load_constitution()
        self.assertEqual(validate_constitution(c)['new_count'],24)
        self.assertEqual(validate_constitution(c)['prior_count'],33)
        self.assertEqual(len(c['directions']),4)
        self.assertEqual(len(c['scales']),4)
        self.assertEqual(c['potential_positions'],list(range(1,28)))
    def test_no_silent_omission(self):
        c=load_constitution(); c['rules'].pop()
        self.assertFalse(validate_constitution(c)['valid'])
        c=load_constitution(); c['rules'][0]['inherits']=['fabricated']
        self.assertFalse(validate_constitution(c)['valid'])
    def test_pause_not_fruit(self):
        out=verify_domain_trace(self.graph,self.state,[self.event('SPANDA_PULSE',0)])
        self.assertFalse(out['local_record_complete'])
        self.assertFalse(out['durable_commit'])
    def test_complete(self):
        events=[self.event('SPANDA_PULSE',0), self.event('DHARMA_CHECK',1,checks={'fidelity':True,'coherence':True,'responsibility':True,'finite_cases_passed':3,'finite_cases_total':3}),self.event('SANDHI_COMMIT',2,fruit_id=self.fruit)]
        out=verify_domain_trace(self.graph,self.state,events)
        self.assertTrue(out['local_record_complete'])
        self.assertFalse(out['external_execution_verified'])
        self.assertFalse(out['canonical_promotion'])
        self.assertFalse(out['durable_commit'])
        self.assertEqual(self.state,self.result['state'])
    def test_tamper_and_unproved_commit(self):
        events=[self.event('SPANDA_PULSE',0), self.event('DHARMA_CHECK',1,checks={'fidelity':True,'coherence':True,'responsibility':True,'finite_cases_passed':2,'finite_cases_total':3}),self.event('SANDHI_COMMIT',2,fruit_id=self.fruit)]
        with self.assertRaises(ValueError): verify_domain_trace(self.graph,self.state,events)
        events[1]['evidence_sha256']='0'*64
        with self.assertRaises(ValueError): verify_domain_trace(self.graph,self.state,events)
        with self.assertRaises(ValueError): verify_domain_trace(self.graph,self.state,[events[-1]])
    def test_bounded_four_directions_and_scales(self):
        for d in ('ANCESTRAL','CONTEMPORARY','DESCENDANT','INTERNAL'):
            for scale in ('MICRO','MESO','MACRO','EXTERNAL'):
                e=make_domain_event(event_type='SPANDA_PULSE',cycle_id='c1',instance_id='root',sequence=0,origin='origin',target='peer',direction=d,scale=scale,evidence_fact_id='e0',evidence_sha256=self.phases[0]['evidence_sha256'])
                self.assertEqual(e['direction'],d)
                self.assertEqual(e['scale'],scale)
        with self.assertRaises(ValueError): self.event('SPANDA_PULSE',0,direction='UNBOUNDED')

    def test_source_file_exact_transcription_and_resources_identical(self):
        from pathlib import Path
        from hashlib import sha256
        root=Path(__file__).resolve().parents[1]
        source=load_constitution()['source']
        self.assertEqual(sha256((root/source['path']).read_bytes()).hexdigest(),source['sha256'])
        self.assertEqual((root/'data/ccro-sandhi-network.v1.json').read_bytes(),(root/'src/ccro_cycle/data/ccro-sandhi-network.v1.json').read_bytes())

    def test_mismatched_scale_and_reordered_or_duplicate_event(self):
        e=make_domain_event(event_type='SPANDA_PULSE',cycle_id='c1',instance_id='root',sequence=0,origin='origin',target='peer',direction='INTERNAL',scale='MICRO',evidence_fact_id='e0',evidence_sha256=self.phases[0]['evidence_sha256'])
        with self.assertRaises(ValueError): verify_domain_trace(self.graph,self.state,[e])
        e=self.event('SPANDA_PULSE',0)
        with self.assertRaises(ValueError): verify_domain_trace(self.graph,self.state,[e,e])

    def test_schema_examples(self):
        from pathlib import Path
        import json
        try:
            from jsonschema import Draft202012Validator
        except ImportError:
            self.skipTest('optional JSON Schema test environment not installed')
        root=Path(__file__).resolve().parents[1]
        for name,value in [('network',load_constitution()),('domain-event',self.event('SPANDA_PULSE',0))]:
            schema=json.loads((root/f'schemas/ccro-sandhi-{name}.v1.schema.json').read_text())
            Draft202012Validator.check_schema(schema)
            Draft202012Validator(schema).validate(value)
