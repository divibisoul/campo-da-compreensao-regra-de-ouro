from copy import deepcopy
import json
import pytest
from ccro_cycle.matrix_cycles import make_fact, snapshot_digest
from ccro_cycle.nested_foundations import create_nested_graph
from ccro_cycle.sandhi_fruit import record_sandhi_fruit
from ccro_cycle.sandhi_relations import project_fruit_network,record_contemporary_relation
from ccro_cycle.opposite_gate import assess_opposite_gate,load_fusion,validate_fusion,assess_causal_record,SCHEMA

@pytest.fixture(scope='module')
def fixture():
    g=create_nested_graph('root','macro','CCRO')
    st={'facts':[make_fact('initial',b'init','scope')],'interpretations':[],'links':[],'cursor':{'position':27,'step_id':'return','offset':0}}
    def add(c,n,prior=None):
        nonlocal st
        phases=[]
        for i,p in enumerate(('BEGINNING','MIDDLE','END')):
            f=make_fact(f'{c}-{i}',f'{c} fixture {i}'.encode(),c);st['facts'].append(f)
            phases.append(dict(phase=p,evidence_fact_id=f['id'],evidence_sha256=f['sha256'],outcome='OBSERVED',previous_evidence_fact_id=None if i==0 else f'{c}-{i-1}'))
        out=record_sandhi_fruit(g,st,instance_id='root',cycle_id=c,next_cycle_id=n,prior_fruit_id=prior,fruit_poles={'structuring':'rule','manifesting':'mechanism'},phases=phases);st=out['state'];return out['receipt']['fruit_id']
    a=add('a','b');b=add('b','c',a);c=add('c','d',b);x=add('x','y')
    ev=make_fact('cohort',b'explicit cohort','relation');st['facts'].append(ev)
    st=record_contemporary_relation(st,fruit_a=b,fruit_b=x,cohort_id='review',scope_id='fixture',evidence_fact_id='cohort',evidence_sha256=ev['sha256'],foundation_refs=['F1.E'])['state']
    facts={f['id']:f for f in st['facts']};ref=lambda k:{'fact_id':k,'sha256':facts[k]['sha256']}
    poles={}
    for role in ['preventive','generative']:
        data={'schema':'ccro.sandhi.rule-case@1.0.0','instance_id':'root','cycle_id':'b','rule_ref':'RG-00','role':role,'mechanism_id':'mechanism','criterion_id':role+'-criterion','result':'PASS','comparison':'controlled fixture','observed_before':'not available','observed_after':'observed in fixture'}
        f=make_fact(role,json.dumps(data).encode(),'case');st['facts'].append(f);facts[f['id']]=f
        poles[role]={'mechanism_id':'mechanism','criterion_id':role+'-criterion','case_fact_id':f['id'],'case_sha256':f['sha256'],'result':'PASS'}
    edges=project_fruit_network(st)['edges']; views={'ancestral':'ANCESTOR','lateral':'CONTEMPORARY','descendant':'DESCENDANT'}
    partner={k:[e['edge_id'] for e in edges if e['send']==b and e['temporal_view']==v] for k,v in views.items()};partner.update(complementary_rule_ref='RG-05',lacunas=[])
    r={'schema':SCHEMA,'instance_id':'root','pair_id':'root/PAIR/BRAHMA_SARASWATI','cycle_id':'b','rule_ref':'RG-00','factual_anchor':ref('b-0'),'comprehension':{'version':1,'meaning':'local case','previous_layer':None},'dual_par':{'kind':'ENVIA_RECEBE','left':{'identity_ref':'root/BRAHMA','role':'ENVIA'},'right':{'identity_ref':'root/SARASWATI','role':'RECEBE'},'reciprocal_edge_ids':['EDGE:root/BRAHMA->root/SARASWATI','EDGE:root/SARASWATI->root/BRAHMA'],'relation_ref':'REL:root/PAIR/BRAHMA_SARASWATI'},'stage':{'predominant':'B–S','simultaneous':['B–S','V–L','S–S'],'phase_anchor':'BEGINNING'},'fruto_dual':poles,'relacao_parceiro':partner,'infinito_finito':{'finite_instance_id':'root','cycle_position':1,'dimension':'HEIGHT','scope':'fixture','iterations_used':1,'max_iterations':3,'frontier':[],'infinite_execution':False},'epistemology':{'state':'REAL','claim_scope':'recorded fixture evidence','source_refs':[ref('b-1')],'mechanism_ref':'mechanism','reopen':{'trigger':'changed evidence','owner':'CCRO'}},'local_fruit_id':b,'requested_evolution_state':'CANDIDATA'}
    return g,st,r


def test_local_gate_rechecks_existing_fruit_and_preserves_state(fixture):
    g,s,r=deepcopy(fixture);before=snapshot_digest(s);out=assess_opposite_gate(g,s,r)
    assert out['status']=='LOCAL_RECORD_LINKAGE_VERIFIED' and out['eligible_for_owner_review']
    assert not out['inherited'] and not out['external_execution_verified'] and snapshot_digest(s)==before

@pytest.mark.parametrize('path,value',[(('requested_evolution_state',),'HERDADA'),(('dual_par','right','role'),'ENVIA'),(('dual_par','reciprocal_edge_ids'),['fake']), (('stage','simultaneous'),['B–S']),(('factual_anchor','sha256'),'0'*64),(('comprehension','version'),2),(('rule_ref',),'RG-135'),(('local_fruit_id',),'fake'),(('fruto_dual','generative','case_fact_id'),'preventive'),(('infinito_finito','infinite_execution'),True),(('infinito_finito','max_iterations'),999),(('relacao_parceiro','lateral'),[]),(('epistemology','state'),[]),(('epistemology','source_refs'),[])])
def test_gate_fails_closed(fixture,path,value):
    g,s,r=deepcopy(fixture);n=r
    for k in path[:-1]:n=n[k]
    n[path[-1]]=value;out=assess_opposite_gate(g,s,r)
    assert out['status']=='BLOCKED' and not out['eligible_for_owner_review'] and not out['inherited']

@pytest.mark.parametrize('state',['HIPÓTESE','ANALOGIA_ESTRUTURAL','PROJETADO','BLOQUEADO','LACUNA'])
def test_nonreal_claim_not_promoted(fixture,state):
    g,s,r=deepcopy(fixture);r['epistemology']['state']=state;out=assess_opposite_gate(g,s,r)
    assert out['status']=='LACUNA' and not out['eligible_for_owner_review']


def test_gap_and_immutable_predecessor(fixture):
    g,s,r=deepcopy(fixture);r['relacao_parceiro']['lateral']=[];r['relacao_parceiro']['lacunas']=[{'direction':'lateral','reason':'await review','reopen':'cohort evidence'}]
    assert assess_opposite_gate(g,s,r)['status']=='LACUNA'
    r=deepcopy(fixture[2]);prior=make_fact('prior-layer',json.dumps({'schema':'ccro.sandhi.comprehension-layer@1.0.0','version':1,'factual_anchor':r['factual_anchor']}).encode(),'layer');s['facts'].append(prior)
    r['comprehension']['version']=2;r['comprehension']['previous_layer']={'fact_id':prior['id'],'sha256':prior['sha256']}
    assert assess_opposite_gate(g,s,r)['eligible_for_owner_review']


def test_manifest_pinned_and_prior_corpus_unchanged():
    m=load_fusion();assert validate_fusion(m)['valid'];m['ancestry']['registered_count']=150;assert not validate_fusion(m)['valid']

@pytest.mark.parametrize('pattern,control',[('LINEAR',{'dependency':'declared'}),('POSITIVE_FEEDBACK',{'max_iterations':2,'stop_condition':'bound','budget':'finite'}),('NEGATIVE_FEEDBACK',{'target':'x','error_measure':'distance','tolerance':'0.1','max_iterations':3,'stop_condition':'bound'}),('DELAY_HYSTERESIS',{'lag_observation':'window','prior_state_ref':'REF','path_dependency':'recorded trajectory'}),('METASTABILITY_ATTRACTORS',{'regime':'r','transition_condition':'threshold','trajectory_ref':'REF'}),('RECURSION_EMERGENCE',{'base_case':'done','max_depth':3,'max_visits':5,'macro_micro_relation':'declared'})])
def test_causal_patterns_never_prove_causation(fixture,pattern,control):
    _,s,r=deepcopy(fixture);f={x['id']:x for x in s['facts']};a={'fact_id':'b-0','sha256':f['b-0']['sha256']};b={'fact_id':'b-1','sha256':f['b-1']['sha256']}
    c={k:a if v=='REF' else v for k,v in control.items()};claim={'pattern':pattern,'cause':a,'effect':b,'control':c,'epistemic_state':'HIPÓTESE','alternatives':['confounder not excluded'],'grade':'ORDER_ONLY'}
    out=assess_causal_record(s,claim);assert out['valid'] and not out['causal_verified'];claim['cause'],claim['effect']=b,a;assert not assess_causal_record(s,claim)['valid']


def test_exact_source_and_149_index_are_not_rewritten():
    from pathlib import Path
    from hashlib import sha256
    root=Path(__file__).resolve().parents[1];m=load_fusion()
    assert sha256((root/m['source']['raw_source_path']).read_bytes()).hexdigest()==m['source']['raw_sha256']
    idx=root/'data/rules.index.v1.json';assert sha256(idx.read_bytes()).hexdigest()==m['ancestry']['rules_index_sha256']
    corpus=json.loads(idx.read_text());assert len(corpus['rules'])==149 and corpus['cycle_executed_count']==0
    assert m['subsequent_evidence']['concurrent_owners']['reopened_fruits']==10 and not m['subsequent_evidence']['concurrent_owners']['n07_mac_independent_offline_verified']
