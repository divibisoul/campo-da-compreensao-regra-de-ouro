import copy
import json
import pytest
from ccro_cycle.matrix_cycles import make_fact, snapshot_digest
from ccro_cycle.nested_foundations import create_nested_graph
from ccro_cycle.sandhi_fruit import record_sandhi_fruit, _digest
from ccro_cycle.sandhi_identity import register_identity
from ccro_cycle.fplr_inheritance import assess_inheritance, verify_inheritance, fixture_source_fact

def fixture():
    owner='N02'; graph=create_nested_graph('n02','MESO',owner)
    pair=graph['instances'][0]['pairs'][0]
    state={'facts':[],'interpretations':[],'links':[],'cursor':{'position':27,'step_id':'return','offset':0}}
    sources={}
    for kind in 'FPLR':
        for i,pole in enumerate(pair['poles']):
            fact=fixture_source_fact(pole_id=pole['id'],kind=kind,element_id=f'fixture-{kind}-{i}',version=1,definition=f'example {kind} {i}',prior=None)
            state['facts'].append(fact)
            sources[kind,i]={'fact_id':fact['id'],'sha256':fact['sha256']}
    phases=[]
    for i,p in enumerate(['BEGINNING','MIDDLE','END']):
        fact=make_fact(f'ev-{i}',f'event {i}'.encode(),'test')
        state['facts'].append(fact)
        phases.append({'phase':p,'evidence_fact_id':fact['id'],'evidence_sha256':fact['sha256'],'outcome':'OBSERVED','previous_evidence_fact_id':None if not i else f'ev-{i-1}'})
    out=record_sandhi_fruit(graph,state,instance_id='n02',cycle_id='a',next_cycle_id='b',prior_fruit_id=None,fruit_poles={'structuring':'contract','manifesting':'effect'},phases=phases)
    state,receipt=out['state'],out['receipt']
    reg=register_identity(state,receipt,owner=owner)
    proposal={'scope':'ISOLATED_FIXTURE','pair_id':pair['id'],'rows':[
        {'kind':k,'definition':f'candidate {k}', 'justification':f'examine both {k} roles',
         'inputs':[sources[k,0],sources[k,1]]} for k in 'FPLR']}
    return graph,state,receipt,reg,proposal

def test_fixture_and_immutability():
    g,s,r,v,p=fixture()
    before=copy.deepcopy((g,s,r,v,p))
    x=assess_inheritance(g,s,r,v,owner='N02',proposal=p)
    assert x['state']=='LOCAL_FIXTURE_LINKAGE_VERIFIED'
    assert all(len(row['inputs'])==2 for row in x['rows'])
    assert not x['herdada'] and not x['canonical_promotion'] and not x['semantic_truth_verified']
    assert verify_inheritance(g,s,r,v,x,owner='N02',proposal=p)==x
    assert (g,s,r,v,p)==before
    assert x['certificate_sha256']==_digest({k:z for k,z in x.items() if k!='certificate_sha256'})

def test_real_review_has_no_manufactured_pole_proof():
    g,s,r,v,p=fixture()
    p['scope']='ARCHIVED_IDENTITY_REVIEW'
    for row in p['rows']: row['inputs']=[None,None]
    x=assess_inheritance(g,s,r,v,owner='N02',proposal=p)
    assert x['state']=='LACUNA' and len(x['gaps'])==8
    assert not x['semantic_truth_verified']

@pytest.mark.parametrize('mode',['wrong_kind','orphan','digest','duplicate','wrong_pole','promotion','fixture_outside_scope','row_duplicate'])
def test_rejections(mode):
    g,s,r,v,p=fixture()
    if mode=='wrong_kind': p['rows'][0]['inputs'][0]=p['rows'][1]['inputs'][0]
    elif mode=='orphan': p['rows'][0]['inputs'][0]['fact_id']='missing'
    elif mode=='digest': p['rows'][0]['inputs'][0]['sha256']='0'*64
    elif mode=='duplicate': p['rows'][0]['inputs'][1]=p['rows'][0]['inputs'][0]
    elif mode=='wrong_pole':p['rows'][0]['inputs'].reverse()
    elif mode=='promotion':p['herdada']=True
    elif mode=='fixture_outside_scope':p['scope']='ARCHIVED_IDENTITY_REVIEW'
    else:p['rows'][1]=p['rows'][0]
    with pytest.raises(ValueError):assess_inheritance(g,s,r,v,owner='N02',proposal=p)

def test_missing_evidence_gap_and_certificate_conflict():
    g,s,r,v,p=fixture();p['rows'][0]['inputs'][0]=None
    x=assess_inheritance(g,s,r,v,owner='N02',proposal=p)
    assert x['state']=='LACUNA'
    x['rows'][0]['definition']='false replacement'
    with pytest.raises(ValueError):verify_inheritance(g,s,r,v,x,owner='N02',proposal=p)

def test_forward_cycle_rejected():
    g,s,r,v,p=fixture()
    p['rows'][0]['inputs'][0]={'fact_id':r['fruit_id'],'sha256':s['facts'][-1]['sha256']}
    with pytest.raises(ValueError):assess_inheritance(g,s,r,v,owner='N02',proposal=p)

def test_version_chain_and_bounded_frontier():
    g,s,r,v,p=fixture()
    source=p['rows'][0]['inputs'][0]
    body=json.loads(__import__('base64').b64decode(s['facts'][0]['raw_b64']))
    # Source interpretations appended before the phase evidence in a fresh fixture.
    original=s['facts'][-4:]
    s['facts']=s['facts'][:-4]
    for version in range(2,70):
        new=fixture_source_fact(pole_id=body['pole_id'],kind=body['kind'],element_id=body['element_id'],version=version,
                                definition=f'fixture refinement {version}',prior=source)
        s['facts'].append(new);source={'fact_id':new['id'],'sha256':new['sha256']}
    s['facts'].extend(original)
    v=register_identity(s,r,owner='N02')
    p['rows'][0]['inputs'][0]=source
    x=assess_inheritance(g,s,r,v,owner='N02',proposal=p)
    assert x['state']=='LACUNA' and len(x['traversal']['visits'])==64
    assert x['traversal']['frontier'] and not x['traversal']['global_complete']

def test_version_mismatch_without_causal_cycle():
    g,s,r,v,p=fixture()
    source=p['rows'][0]['inputs'][0]
    b=json.loads(__import__('base64').b64decode(s['facts'][0]['raw_b64']))
    new=fixture_source_fact(pole_id=b['pole_id'],kind=b['kind'],element_id=b['element_id'],version=3,
                            definition='skipped version',prior=source)
    s['facts'].insert(8,new);v=register_identity(s,r,owner='N02')
    p['rows'][0]['inputs'][0]={'fact_id':new['id'],'sha256':new['sha256']}
    with pytest.raises(ValueError,match='VERSION_CONFLICT'):
        assess_inheritance(g,s,r,v,owner='N02',proposal=p)

def test_certificate_schema():
    from pathlib import Path
    from jsonschema import Draft202012Validator
    g,s,r,v,p=fixture();x=assess_inheritance(g,s,r,v,owner='N02',proposal=p)
    schema=json.loads((Path(__file__).resolve().parents[1]/'schemas/ccro-sandhi-fplr-inheritance-review.v1.schema.json').read_text())
    Draft202012Validator.check_schema(schema);Draft202012Validator(schema).validate(x)
    x['herdada']=True
    assert not Draft202012Validator(schema).is_valid(x)

def test_archived_real_identity_no_native_pole_inference():
    import os
    from pathlib import Path
    from zipfile import ZipFile
    from ccro_cycle.sandhi_identity_review import load_review_catalog,review_identity
    if not os.getenv('IDENTITY_REVIEW_BUNDLE'):pytest.skip('Exact archive required, no effect replay')
    root=Path(os.environ['IDENTITY_REVIEW_BUNDLE']);c=load_review_catalog()
    with ZipFile(root/'ten-run.zip') as z:versions=json.loads(z.read(c['archive']['memory_path']))
    raw={'facts':[make_fact('SANDHI-ROOT-ANCHOR',json.dumps({'ccro_commit':'58ed7210cd38af28a7a309a84342eaf651636bd3','scope':'constitution reference'},sort_keys=True,separators=(',',':')).encode(),'constitution-anchor')],'interpretations':[],'links':[],'cursor':{'position':27,'step_id':'return','offset':0}}
    for v in versions:raw['facts'].extend(v['state']['facts'])
    s=next(v['state'] for v in versions if v['state']['owner']=='N02')
    receipt=s['receipt'];registration=s['identity_registration'];g=create_nested_graph(receipt['instance_id'],'MESO','N02')
    v2=review_identity(raw,receipt,registration,owner='N02',evidence_dir=root)
    assert v2['evidence_scale']['E2']['state']=='REAL_LOCAL_RECORD'
    before=copy.deepcopy((raw,receipt,registration,v2))
    proposal={'scope':'ARCHIVED_IDENTITY_REVIEW','pair_id':receipt['phase_bindings'][0]['pair_id'],
              'rows':[{'kind':k,'definition':f'pending {k} definition','justification':'Individual pole evidence unavailable','inputs':[None,None]} for k in 'FPLR']}
    x=assess_inheritance(g,raw,receipt,registration,owner='N02',proposal=proposal,prior_identity_review=v2,evidence_dir=root)
    assert x['state']=='LACUNA' and len(x['gaps'])==8
    assert x['prior_identity_review_sha256']==v2['review_sha256']
    assert (raw,receipt,registration,v2)==before

def test_valid_two_version_chain_and_later_unrelated_fact():
    g,s,r,v,p=fixture()
    source=p['rows'][0]['inputs'][0]
    b=json.loads(__import__('base64').b64decode(s['facts'][0]['raw_b64']))
    new=fixture_source_fact(pole_id=b['pole_id'],kind=b['kind'],element_id=b['element_id'],version=2,
                            definition='explicit refinement',prior=source)
    s['facts'].insert(8,new);v=register_identity(s,r,owner='N02')
    p['rows'][0]['inputs'][0]={'fact_id':new['id'],'sha256':new['sha256']}
    x=assess_inheritance(g,s,r,v,owner='N02',proposal=p)
    assert x['state']=='LOCAL_FIXTURE_LINKAGE_VERIFIED'
    assert len(x['traversal']['visits'])==9 and x['rows'][0]['inputs'][0]['source']['version']==2
    s['facts'].append(make_fact('later','unrelated'.encode(),'fixture'))
    assert assess_inheritance(g,s,r,v,owner='N02',proposal=p)['raw_snapshot_sha256']!=x['raw_snapshot_sha256']
    with pytest.raises(ValueError):verify_inheritance(g,s,r,v,x,owner='N02',proposal=p)
