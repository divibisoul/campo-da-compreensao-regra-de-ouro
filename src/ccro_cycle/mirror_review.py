"""Versioned S1–S4 review overlay. No new executor or automatic authority.

The existing opposite gate and immutable ledger are used verbatim. The
hierarchy ranks declared domain options for review, not system permissions.
"""
from importlib.resources import files
from copy import deepcopy
import json
from . import load_relational_core_model
from .matrix_cycles import load_cycle_foundations, snapshot_digest, distill_four_layers, reconstruct_facts
from .sandhi_network import load_constitution
from .sandhi_relations import project_fruit_network
from .sandhi_fruit import _read_prior, assess_sandhi_fruit
from .opposite_gate import assess_opposite_gate, digest, _shape, _txt, _ref, _jsonfact

RESOURCE='ccro-expanded-fusion.v1.json'
EXPECTED='f6ccdc0e7634ffc2be037b11b5d413a8bafda774b460365f8665e2eb0f2bff77'
SCHEMA='ccro.sandhi.opposite-gate@1.1.0'
LEVELS=('FOUNDATION','PRINCIPLE','LAW','RULE','OPTIMIZATION','CLOSURE')
MCTR=('Recuperação','Acolhimento Triuno','Investigação Relacional','Aplicação da RO','Manifestação Triuna','Frutificação','Validação','Vacina Recursiva','Retroalimentação')
TRIUNE=('FIDELITY','COHERENCE','RESPONSIBILITY')


def load_expansion():
    return json.loads(files('ccro_cycle.data').joinpath(RESOURCE).read_text(encoding='utf-8'))


def validate_expansion(value):
    try: valid=isinstance(value,dict) and digest(value)==EXPECTED
    except (TypeError,ValueError):valid=False
    return {'valid':valid,'canonical_promotion':False,'scope':'PINNED_MODEL_INTERPRETATION_ONLY'}


def _registry():
    """Categories from existing exact resources, never caller-provided levels.

    F/P/L/R entries are declared domain records; not every entry is executable.
    S5/S6 are named candidate categories from this revision, not new RGs.
    """
    d={}
    def add(rows,level):
        for x in rows:
            ref=x['id']; data={'level':level,'record_sha256':digest(x),'principle_refs':[]}
            inherited=x.get('inherits',[])
            if ref in d:raise ValueError('duplicate authority record')
            data['principle_refs']=[i for i in inherited if isinstance(i,str) and (i.startswith('P') or ':P' in i)]
            if isinstance(x.get('principle_ref'),str):data['principle_refs'].append(x['principle_ref'])
            d[ref]=data
    for cycle in load_cycle_foundations()['cycles']:
        for i,k in enumerate(('foundations','principles','laws','rules'),1):add(cycle[k],i)
    for i,k in enumerate(('foundations','principles','laws','rules'),1):add(load_constitution()[k],i)
    model=load_relational_core_model()['domain_registry']
    for i,k in enumerate(('foundations','principles','laws','situated_rules'),1):add(model[k],i)
    for i,key in ((5,'optimization_candidate_ref'),(6,'closure_candidate_ref')):
        ref=load_expansion()['governance'][key];d[ref]={'level':i,'record_sha256':EXPECTED,'principle_refs':[]}
    return d


def assess_s4_conflict(raw_state, request):
    """Resolve ranking of *declared*, fact-linked policy options only.

    A higher-ranked ALLOW never grants action authority, and a DENY or review
    is never silenced. Conflicting equal ranks pause; no tie by ID or metric.
    """
    snapshot=snapshot_digest(raw_state); registry=_registry(); findings=[]; gaps=[]
    result={'scope':'DECLARED_POLICY_RANKING_NO_EXECUTION_AUTHORITY','source_snapshot_sha256':snapshot,'registry_sha256':digest(registry),
            'state_mutated':False,'action_authorized':False,'scope_coverage_verified':False,'canonical_promotion':False,'preferred_ref':None,
            'pause_affected_operation':True,'resume_requires_owner_review':True}
    if not _shape(request,('action_id','scope','options','checkpoint')) or not _txt(request.get('action_id')) or not _txt(request.get('scope')) or request.get('checkpoint')!=raw_state['cursor'] or not isinstance(request.get('options'),list) or not 1<=len(request['options'])<=32:
        return {**result,'status':'BLOCKED','findings':['S4_SHAPE_OR_CURSOR'],'gaps':[]}
    facts={f['id']:f for f in raw_state['facts']}; rows=[];seen=set()
    for x in request['options']:
        if not _shape(x,('policy_ref','evidence')) or not _txt(x.get('policy_ref')) or x['policy_ref'] not in registry or x['policy_ref'] in seen or not _ref(x['evidence'],facts):findings.append('S4_OPTION_UNRESOLVED');continue
        ref=x['policy_ref'];seen.add(ref);data=_jsonfact(facts[x['evidence']['fact_id']]);expected={'schema':'ccro.sandhi.s4-option@1.0.0','action_id':request['action_id'],'scope':request['scope'],'policy_ref':ref}
        if not data or any(data.get(k)!=v for k,v in expected.items()) or data.get('decision') not in ('ALLOW','DENY','REQUIRE_REVIEW') or not _txt(data.get('reason')) or 'priority' in data or 'level' in data:findings.append('S4_EVIDENCE_INVALID');continue
        # Observed rule decisions are data, not authority. Do not infer a
        # governing law link merely from a name or claimed level.
        level=registry[ref]['level'];rows.append({'policy_ref':ref,'level':level,'decision':data['decision'],'fact_id':x['evidence']['fact_id']})
    if findings:return {**result,'status':'BLOCKED','findings':findings,'gaps':gaps,'options':rows}
    if not all(any(r['level']==i for r in rows) for i in (1,2,3)):gaps.append('S1_NORMATIVE_COVERAGE_LACUNA')
    top=min(r['level'] for r in rows);highest=[r for r in rows if r['level']==top]; decisions={r['decision'] for r in rows}
    if len({r['decision'] for r in highest})>1:
        status='PAUSED_EQUAL_PRIORITY_CONFLICT';findings.append('S4_NO_ARBITRARY_TIEBREAK')
    elif 'DENY' in decisions or 'REQUIRE_REVIEW' in decisions or len(decisions)>1:
        status='PAUSED_CONFLICT_OR_REVIEW';findings.append('S4_UNRESOLVED_GOVERNING_CONSTRAINT')
        if len(highest)==1:result['preferred_ref']=highest[0]['policy_ref']
    elif gaps:status='LACUNA'
    else:
        status='NO_DECLARED_CONFLICT';result['pause_affected_operation']=False
    return {**result,'status':status,'findings':findings,'gaps':gaps,'options':rows,'checkpoint':raw_state['cursor'].copy()}


def assess_mirror_review(graph,raw_state,base_request,review):
    """Derive ten-field 1.1 view from v1; review evidence is never execution."""
    if not validate_expansion(load_expansion())['valid']:raise ValueError('invalid expansion registry')
    snapshot=snapshot_digest(raw_state);base=assess_opposite_gate(graph,raw_state,base_request);facts={f['id']:f for f in raw_state['facts']}
    findings=list(base['findings']);gaps=list(base['gaps']);s4=None
    def fail(x):findings.append(x)
    def gap(x):gaps.append(x)
    result={'schema':SCHEMA,'base_review_sha256':base['review_sha256'],'source_snapshot_sha256':snapshot,'inherited':False,'state_evolution':'CANDIDATA','canonical_promotion':False,'runtime_activation':False,'external_execution_verified':False,'state_mutated':False,'scope':'LOCAL_REVIEW_LINKAGE_ONLY'}
    def finish():
        body={**result,'status':'BLOCKED' if findings else 'LACUNA' if gaps else 'LOCAL_RECORD_LINKAGE_VERIFIED','findings':findings,'gaps':gaps,'eligible_for_owner_review':not findings and not gaps,'s4':s4}
        return {**body,'mirror_review_sha256':digest(body)}
    if not _shape(review,('schema','conexoes_rede','criterio_desempate_S4','evidencia_validacao_triuna','mctr_trace','principle_law')) or review['schema']!=SCHEMA or not isinstance(base_request,dict) or base['status']=='BLOCKED':
        fail('EXTENDED_REVIEW_SHAPE_OR_BASE_BLOCKED');return finish()
    net=project_fruit_network(raw_state);con=review['conexoes_rede'];partner=base_request.get('relacao_parceiro',{});subject=base_request.get('local_fruit_id')
    result['view_10']=deepcopy({'hash_factual_imutavel':base_request.get('factual_anchor'),'dual_par':base_request.get('dual_par'),'estagio_predominante':base_request.get('stage'),'fruto_dual':base_request.get('fruto_dual'),'relacao_parceiro':partner,'infinito_finito':base_request.get('infinito_finito'),'estado_epistemologico':base_request.get('epistemology'),'conexoes_rede':con,'criterio_desempate_S4':review['criterio_desempate_S4'],'evidencia_validacao_triuna':review['evidencia_validacao_triuna']})
    if not _shape(con,('ancestrais','contemporaneos','descendentes','internos','genealogia_versao')):fail('NETWORK_CONNECTIONS_SHAPE')
    else:
        for k,old in (('ancestrais','ancestral'),('contemporaneos','lateral'),('descendentes','descendant')):
            if con[k]!=partner.get(old):fail('NETWORK_CONNECTION_CONFLICT_'+k)
        internal=con['internos'];expected=base_request.get('dual_par',{}).get('reciprocal_edge_ids',[])
        if not _shape(internal,('pair_edges','nested_fruit_refs','nested_gap')) or internal['pair_edges']!=expected or not isinstance(internal['nested_fruit_refs'],list) or len(internal['nested_fruit_refs'])>64:
            fail('INTERNAL_CONNECTION_MISMATCH')
        elif internal['nested_fruit_refs']:
            children={x['child_id'] for x in graph['lineage'] if x['parent_id']==base_request.get('instance_id') and x['host_pair_id']==base_request.get('pair_id')}
            records=_read_prior(raw_state);refs=internal['nested_fruit_refs'];seen_children=set()
            for fid in refs:
                child=records.get(fid) if isinstance(fid,str) else None
                if child is None or child['instance_id'] not in children or fid==subject or fid in seen_children:
                    fail('INTERNAL_CHILD_FRUIT_UNRESOLVED');continue
                keys=('instance_id','cycle_id','next_cycle_id','prior_fruit_id','fruit_poles','phases')
                if assess_sandhi_fruit(graph,raw_state,**{k:child[k] for k in keys})!=child:fail('INTERNAL_CHILD_FRUIT_REASSESSMENT')
                seen_children.add(fid)
            if internal['nested_gap'] is not None:fail('INTERNAL_GAP_CONFLICT')
        elif not _txt(internal['nested_gap']):fail('INTERNAL_GAP_MISSING')
        else:gap('INTERNAL_CHILD_FRUIT_LACUNA')
        gv=con['genealogia_versao']
        if not _shape(gv,('version','subject_fruit_id','network_sha256','graph_sha256','review_snapshot_sha256','previous_version_ref')) or type(gv['version']) is not int or gv['version']<1 or gv['subject_fruit_id']!=subject or gv['network_sha256']!=net['network_sha256'] or gv['graph_sha256']!=digest(graph) or gv['review_snapshot_sha256']!=snapshot:
            fail('GENEALOGY_VERSION_OR_DIGEST')
        elif gv['version']==1 and gv['previous_version_ref'] is not None:fail('GENEALOGY_FIRST_PREDECESSOR')
        elif gv['version']>1:
            ref=gv['previous_version_ref'];prev=_jsonfact(facts[ref['fact_id']]) if _ref(ref,facts) else None
            if not prev or prev.get('schema')!='ccro.sandhi.genealogy-review@1.0.0' or prev.get('subject_fruit_id')!=subject or prev.get('version')!=gv['version']-1:fail('GENEALOGY_PREVIOUS_VERSION')
    s4=assess_s4_conflict(raw_state,review['criterio_desempate_S4'])
    if s4['findings']:fail('S4_AFFECTED_OPERATION_PAUSE')
    if s4['gaps']:gap('S4_NORMATIVE_COVERAGE')
    pl=review['principle_law'];reg=_registry()
    if not _shape(pl,('principle_ref','law_ref','proportion_evidence')) or not _txt(pl['principle_ref']) or not _txt(pl['law_ref']) or pl['principle_ref'] not in reg or pl['law_ref'] not in reg or reg[pl['principle_ref']]['level']!=2 or reg[pl['law_ref']]['level']!=3:
        fail('S2_PRINCIPLE_LAW_IDENTITY')
    else:
        if pl['principle_ref'] not in reg[pl['law_ref']]['principle_refs']:gap('S2_EXPLICIT_ANCESTRY_LACUNA')
        if not _ref(pl['proportion_evidence'],facts):gap('S2_PROPORTION_EVIDENCE_LACUNA')
        else:
            e=_jsonfact(facts[pl['proportion_evidence']['fact_id']]);ex={'schema':'ccro.sandhi.proportion-test@1.0.0','principle_ref':pl['principle_ref'],'law_ref':pl['law_ref'],'result':'PASS'}
            if not e or any(e.get(k)!=v for k,v in ex.items()) or not all(_txt(e.get(k)) for k in ('measure','bound','observed')):fail('S2_PROPORTION_CASE_INVALID')
    tri=review['evidencia_validacao_triuna'];seen=[]
    if not _shape(tri,(*TRIUNE,'reconstruction')):fail('S3_TRIUNE_SHAPE')
    else:
        for role in TRIUNE:
            ref=tri[role]
            if ref is None:gap('S3_'+role+'_LACUNA');continue
            if not _ref(ref,facts):fail('S3_'+role+'_EVIDENCE');continue
            e=_jsonfact(facts[ref['fact_id']]);ex={'schema':'ccro.sandhi.triune-validation@1.0.0','subject_fruit_id':subject,'role':role,'result':'PASS'}
            if not e or any(e.get(k)!=v for k,v in ex.items()) or not _txt(e.get('criterion')) or not _txt(e.get('observation')):fail('S3_'+role+'_CASE');continue
            seen.append(ref['fact_id'])
        if len(seen)!=len(set(seen)):fail('S3_EVIDENCE_REUSED')
        recon=tri['reconstruction']
        if not _shape(recon,('scope','expected_raw_snapshot_sha256','expected_fact_count')) or recon['scope']!='EXACT_RETAINED_RAW_BYTES_ONLY' or type(recon['expected_fact_count']) is not int or recon['expected_fact_count']!=len(facts):fail('S3_RECONSTRUCTION_SCOPE')
        else:
            distilled=distill_four_layers(raw_state['facts'])
            if recon['expected_raw_snapshot_sha256']!=distilled['raw_snapshot_sha256']:fail('S3_RECONSTRUCTION_DIGEST')
            else:
                restored=reconstruct_facts(distilled,expected_raw_snapshot_sha256=recon['expected_raw_snapshot_sha256'])
                if len(restored)!=len(facts):fail('S3_RECONSTRUCTION_COUNT')
                else:result['reconstruction']={'passed':len(restored),'total':len(facts),'scope':recon['scope'],'behavioral_equivalence_verified':False}
    trace=review['mctr_trace']
    if not isinstance(trace,list) or len(trace)!=len(MCTR) or not all(_shape(x,('stage','status','evidence','reopen')) for x in trace) or [x['stage'] for x in trace]!=list(MCTR):fail('MCTR_STAGE_SEQUENCE')
    else:
        used=set()
        for x in trace:
            if x['status']=='LACUNA':
                if x['evidence'] is not None or not _txt(x['reopen']):fail('MCTR_GAP_INVALID')
                else:gap('MCTR_'+x['stage']+'_LACUNA')
            elif x['status']=='LOCAL_RECORDED_OBSERVATION' and _ref(x['evidence'],facts):
                e=_jsonfact(facts[x['evidence']['fact_id']]);ex={'schema':'ccro.sandhi.mctr-stage@1.0.0','stage':x['stage'],'subject_fruit_id':subject,'status':'LOCAL_RECORDED_OBSERVATION'}
                if not e or any(e.get(k)!=v for k,v in ex.items()) or not _txt(e.get('observation')) or x['evidence']['fact_id'] in used:fail('MCTR_STAGE_EVIDENCE')
                used.add(x['evidence']['fact_id'])
            else:fail('MCTR_UNKNOWN_OR_UNVERIFIED_STATUS')
    if snapshot_digest(raw_state)!=snapshot:raise ValueError('raw state changed during review')
    return finish()
