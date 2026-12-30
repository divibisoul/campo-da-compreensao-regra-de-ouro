from copy import deepcopy
import json
from pathlib import Path
from hashlib import sha256
import pytest
from ccro_cycle.matrix_cycles import make_fact,snapshot_digest,distill_four_layers
from ccro_cycle.nested_foundations import add_nested_scale
from ccro_cycle.sandhi_fruit import record_sandhi_fruit
from ccro_cycle.sandhi_relations import project_fruit_network
from ccro_cycle.opposite_gate import digest,assess_opposite_gate
from ccro_cycle.mirror_review import assess_mirror_review,assess_s4_conflict,load_expansion,validate_expansion,SCHEMA,MCTR,TRIUNE
from test_opposite_gate import fixture


def add_record(s,id,value):
    f=make_fact(id,json.dumps(value,ensure_ascii=False).encode(),'review-fixture');s['facts'].append(f);return {'fact_id':id,'sha256':f['sha256']}


def s4_input(s,decisions):
    out=[]
    for i,(policy,decision) in enumerate(decisions):
        ref=add_record(s,'s4-'+str(i),{'schema':'ccro.sandhi.s4-option@1.0.0','action_id':'candidate-op','scope':'bounded-fixture','policy_ref':policy,'decision':decision,'reason':'declared fixture condition'})
        out.append({'policy_ref':policy,'evidence':ref})
    return {'action_id':'candidate-op','scope':'bounded-fixture','options':out,'checkpoint':deepcopy(s['cursor'])}


def test_priority_never_grants_execution_or_overrides_normative_deny(fixture):
    _,s,_=deepcopy(fixture)
    q=s4_input(s,[('F1.E','DENY'),('P1.1','ALLOW'),('L1.1','ALLOW'),('R1.1','ALLOW'),('EXPANSION:S5:OPTIMIZATION','ALLOW'),('EXPANSION:S6:CLOSURE','ALLOW')])
    r=assess_s4_conflict(s,q);assert r['status']=='PAUSED_CONFLICT_OR_REVIEW';assert r['preferred_ref']=='F1.E' and r['pause_affected_operation'] and not r['action_authorized']
    assert [x['level'] for x in r['options']]==[1,2,3,4,5,6]


def test_equal_priority_no_alphabetical_tie_and_no_cursor_shift(fixture):
    _,s,_=deepcopy(fixture);q=s4_input(s,[('F1.E','ALLOW'),('F1.M','DENY'),('P1.1','ALLOW'),('L1.1','ALLOW')]);r=assess_s4_conflict(s,q)
    assert r['status']=='PAUSED_EQUAL_PRIORITY_CONFLICT' and r['preferred_ref'] is None and r['checkpoint']==s['cursor']
    q['checkpoint']['offset']=1;assert assess_s4_conflict(s,q)['status']=='BLOCKED'


def test_lower_deny_not_removed_by_high_rank_allow(fixture):
    _,s,_=deepcopy(fixture);q=s4_input(s,[('F1.E','ALLOW'),('P1.1','ALLOW'),('L1.1','ALLOW'),('R1.1','DENY')]);assert assess_s4_conflict(s,q)['pause_affected_operation']


def test_missing_normative_unknown_priority_and_exact_fact_checks(fixture):
    _,s,_=deepcopy(fixture);q=s4_input(s,[('EXPANSION:S5:OPTIMIZATION','ALLOW')]);assert assess_s4_conflict(s,q)['status']=='LACUNA'
    q['options'][0]['level']=1;assert assess_s4_conflict(s,q)['status']=='BLOCKED';q['options'][0].pop('level');q['options'][0]['evidence']['sha256']='0'*64;assert assess_s4_conflict(s,q)['status']=='BLOCKED'


def full_review(fixture,with_child=True):
    g,s,b=deepcopy(fixture);fid=b['local_fruit_id'];q=s4_input(s,[('F1.E','ALLOW'),('P1.1','ALLOW'),('L1.1','ALLOW')])
    cf=[]
    if with_child:
        g=add_nested_scale(g,parent_id='root',host_identity='BRAHMA',instance_id='child',scale='micro',owner='CCRO')
        phases=[]
        for i,v in enumerate(('BEGINNING','MIDDLE','END')):
            f=make_fact('child-'+str(i),v.encode(),'fixture');s['facts'].append(f);phases.append({'phase':v,'evidence_fact_id':f['id'],'evidence_sha256':f['sha256'],'outcome':'OBSERVED','previous_evidence_fact_id':None if i==0 else 'child-'+str(i-1)})
        out=record_sandhi_fruit(g,s,instance_id='child',cycle_id='c1',next_cycle_id='c2',prior_fruit_id=None,fruit_poles={'structuring':'fixture structure','manifesting':'fixture observation'},phases=phases);s=out['state'];cf=[out['receipt']['fruit_id']]
    prop=add_record(s,'proportion',{'schema':'ccro.sandhi.proportion-test@1.0.0','principle_ref':'P3.3','law_ref':'SANDHI-NETWORK:L1','result':'PASS','measure':'fixture count','bound':'finite','observed':'one'})
    tri={role:add_record(s,'tri-'+role,{'schema':'ccro.sandhi.triune-validation@1.0.0','subject_fruit_id':fid,'role':role,'result':'PASS','criterion':'typed fixture criterion','observation':'recorded fixture'}) for role in TRIUNE}
    trace=[]
    for i,stage in enumerate(MCTR):
        ref=add_record(s,'mctr-'+str(i),{'schema':'ccro.sandhi.mctr-stage@1.0.0','stage':stage,'subject_fruit_id':fid,'status':'LOCAL_RECORDED_OBSERVATION','observation':'bounded fixture'})
        trace.append({'stage':stage,'status':'LOCAL_RECORDED_OBSERVATION','evidence':ref,'reopen':None})
    distilled=distill_four_layers(s['facts']);tri['reconstruction']={'scope':'EXACT_RETAINED_RAW_BYTES_ONLY','expected_raw_snapshot_sha256':distilled['raw_snapshot_sha256'],'expected_fact_count':len(s['facts'])}
    partner=b['relacao_parceiro'];con={'ancestrais':partner['ancestral'],'contemporaneos':partner['lateral'],'descendentes':partner['descendant'],'internos':{'pair_edges':b['dual_par']['reciprocal_edge_ids'],'nested_fruit_refs':cf,'nested_gap':None if cf else 'no child proof'},'genealogia_versao':{'version':1,'subject_fruit_id':fid,'network_sha256':project_fruit_network(s)['network_sha256'],'graph_sha256':digest(g),'review_snapshot_sha256':snapshot_digest(s),'previous_version_ref':None}}
    return g,s,b,{'schema':SCHEMA,'conexoes_rede':con,'criterio_desempate_S4':q,'evidencia_validacao_triuna':tri,'mctr_trace':trace,'principle_law':{'principle_ref':'P3.3','law_ref':'SANDHI-NETWORK:L1','proportion_evidence':prop}}


def test_mirror_typed_fixture_all_ten_fields_no_external_claim(fixture):
    g,s,b,r=full_review(fixture);before=snapshot_digest(s);out=assess_mirror_review(g,s,b,r)
    assert out['status']=='LOCAL_RECORD_LINKAGE_VERIFIED' and out['eligible_for_owner_review'],out
    assert len(out['view_10'])==10 and not out['inherited'] and not out['external_execution_verified'] and not out['runtime_activation']
    assert out['reconstruction']['passed']==out['reconstruction']['total'] and not out['reconstruction']['behavioral_equivalence_verified']
    assert snapshot_digest(s)==before


def test_internal_lacuna_not_fake_nested(fixture):
    g,s,b,r=full_review(fixture,False);out=assess_mirror_review(g,s,b,r);assert out['status']=='LACUNA' and 'INTERNAL_CHILD_FRUIT_LACUNA' in out['gaps']
    r['conexoes_rede']['internos']['nested_fruit_refs']=['fake'];r['conexoes_rede']['internos']['nested_gap']=None;assert assess_mirror_review(g,s,b,r)['status']=='BLOCKED'

@pytest.mark.parametrize('path,value',[(('conexoes_rede','ancestrais'),[]),(('conexoes_rede','genealogia_versao','version'),2),(('conexoes_rede','genealogia_versao','graph_sha256'),'0'*64),(('evidencia_validacao_triuna','FIDELITY','sha256'),'0'*64),(('evidencia_validacao_triuna','reconstruction','expected_fact_count'),0),(('mctr_trace',1,'stage'),'invented'),(('mctr_trace',2,'status'),'HERDADA')])
def test_mirror_rejects_invalid_fields(fixture,path,value):
    g,s,b,r=full_review(fixture);n=r
    for k in path[:-1]:n=n[k]
    n[path[-1]]=value;assert assess_mirror_review(g,s,b,r)['status']=='BLOCKED'


def test_manifest_and_prior_index_are_immutable():
    m=load_expansion();assert validate_expansion(m)['valid'];root=Path(__file__).resolve().parents[1];assert sha256((root/m['source']['excerpt_path']).read_bytes()).hexdigest()==m['source']['excerpt_sha256'];assert len(json.loads((root/'data/rules.index.v1.json').read_text())['rules'])==149
    m['governance']['priority'].reverse();assert not validate_expansion(m)['valid']


def test_mirror_result_does_not_alias_caller_review(fixture):
    g,s,b,r=full_review(fixture);out=assess_mirror_review(g,s,b,r);before=deepcopy(out)
    r['conexoes_rede']['ancestrais'].append('later-mutation');b['dual_par']['left']['role']='later-mutation'
    assert out==before
