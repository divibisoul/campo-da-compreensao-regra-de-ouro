import copy,hashlib,json
from pathlib import Path
import pytest
from ccro_cycle.regenerative_contract import describe_regenerative_contract,evaluate_regenerative_contract

ACTION=b'{"operation":"fixture","value":1}'
def fixture():
    policy=describe_regenerative_contract()
    context=dict(expected_owner='N02',expected_operation='soul.vagus.regulate@1.0.0',expected_correlation_id='corr-1',
                 expected_trace_id='trace-1',observed_action_bytes=ACTION,expected_source_commit='a'*40,
                 expected_artifact_sha256='b'*64)
    request={'schema':'ccro.sandhi.regenerative-contract@1.0.0','owner':'N02','operation':context['expected_operation'],
             'correlation_id':'corr-1','trace_id':'trace-1','action_sha256':hashlib.sha256(ACTION).hexdigest(),
             'source_commit':'a'*40,'artifact_sha256':'b'*64,'contract_sha256':policy['contract_sha256'],
             'matrix_sha256':policy['matrix_sha256'],'degree':2,'positions':[1,24,27],
             'data_refs':[{'position':1,'kind':'RAW_FACT','ref_id':'fact-1','sha256':'c'*64}],
             'eng_refs':[{'position':24,'kind':'NEGATIVE_TEST','ref_id':'proof-1','sha256':'d'*64}]}
    return request,context

def test_policy_exact_phase_sequence_not_dispatch_and_three_identities():
    p=describe_regenerative_contract()
    assert p['phase_order']==['ingestion','audit','regeneration','identity','ethics','strategy','execution','validation','persistence','snapshot','monitoring','governance']
    assert p['matrix_projection'][2]['phases']==['regeneration','snapshot','monitoring','governance']
    assert not p['dispatch_order_changed']
    assert p['matrix_sha256']=='df35fbb77422eed73919850893af4d6abf0d017f8f63c8fe3c622c0ac5efdce0'
    assert len(p['candidate_identities'])==3
    for x in p['candidate_identities']:
        assert len(x['poles'])==2 and len(x['stages'])==3 and len(x['fplr'])==4
    p['phase_order'][0]='forgery'
    assert describe_regenerative_contract()['phase_order'][0]=='ingestion'

def test_structural_output_and_all_gaps_immutable():
    req,c=fixture();before=copy.deepcopy((req,c))
    a=evaluate_regenerative_contract(req,**c);b=evaluate_regenerative_contract(req,**c)
    assert a==b and (req,c)==before
    assert a['state']=='STRUCTURAL_CHECKED_ONLY' and a['decision']=='NOT_AUTHORIZED'
    assert len(a['positions'])==27 and all(x['state']=='LACUNA' for x in a['positions'])
    assert a['positions'][23]['gap']=='NO_VERIFIED_ANTI_REPETITION'
    assert all(x['state']=='LACUNA' for x in a['evidence_scale'].values())
    assert not a['authentication_verified'] and not a['runtime_activation'] and not a['canonical_promotion']
    assert not a['action_authorized'] and not a['state_mutated']
    a['positions'][0]['data_refs'].clear()
    assert evaluate_regenerative_contract(req,**c)==b

@pytest.mark.parametrize('key,val',[
 ('owner','N03'),('operation','other'),('correlation_id','other'),('trace_id','other'),
 ('action_sha256','0'*64),('source_commit','0'*40),('artifact_sha256','0'*64),
 ('contract_sha256','0'*64),('matrix_sha256','0'*64),('degree',True),('degree',65),
 ('positions',[True,24,27]),('positions',[24,1]),('positions',[1,1]),('positions',[28]),
 ('score',100),('permit',True),('E2',True)])
def test_request_rejects_mismatch_or_promotional_field(key,val):
    req,c=fixture();req[key]=val
    with pytest.raises(ValueError):evaluate_regenerative_contract(req,**c)

@pytest.mark.parametrize('field,val',[
 ('observed_action_bytes',b'changed'),('observed_action_bytes',b''),
 ('expected_owner','UNKNOWN'),('expected_artifact_sha256','C'*64),
 ('expected_trace_id','different')])
def test_context_mismatch(field,val):
    req,c=fixture();c[field]=val
    with pytest.raises(ValueError):evaluate_regenerative_contract(req,**c)

def test_reference_type_duplicate_position_and_bounds():
    req,c=fixture()
    for mode in ('wrong_kind','position','bool','cross_duplicate','extra','bound'):
        r=copy.deepcopy(req)
        if mode=='wrong_kind':r['data_refs'][0]['kind']='ADMISSION'
        elif mode=='position':r['data_refs'][0]['position']=2
        elif mode=='bool':r['data_refs'][0]['position']=True
        elif mode=='cross_duplicate':r['eng_refs'][0]['ref_id']='fact-1'
        elif mode=='extra':r['eng_refs'][0]['verified']=True
        else:r['eng_refs']=[{'position':24,'kind':'BOUND','ref_id':f'bound-{i}','sha256':'a'*64} for i in range(65)]
        with pytest.raises(ValueError):evaluate_regenerative_contract(r,**c)

def test_schema_exact_request_and_output():
    from jsonschema import Draft202012Validator
    req,c=fixture();a=evaluate_regenerative_contract(req,**c)
    root=Path(__file__).resolve().parents[1]
    for name,value in [('request',req),('receipt',a)]:
        schema=json.loads((root/f'schemas/ccro-regenerative-contract-{name}.v1.schema.json').read_text())
        Draft202012Validator.check_schema(schema)
        Draft202012Validator(schema).validate(value)
