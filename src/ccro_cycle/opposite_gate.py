"""Read-only local review of the user's new Sandhi opposite gate.

Does not certify external effects, grant inheritance, create facts or alter
canonical RG identities. Raw facts and existing fruit ledger remain owners.
"""
from copy import deepcopy
from hashlib import sha256
from importlib.resources import files
import base64
import json
from .matrix_cycles import snapshot_digest, load_cycle_foundations
from .nested_foundations import validate_nested_graph
from .sandhi_network import load_constitution
from .sandhi_fruit import _read_prior, assess_sandhi_fruit
from .sandhi_relations import project_fruit_network

RESOURCE = 'ccro-fusao-relacional.v1.json'
SCHEMA = 'ccro.sandhi.opposite-gate@1.0.0'
EXPECTED = '3fd3b77c8ff64b7021b70abe417948eab1219abc2c617ba239e2f68952fd46c3'
STAGES = ('B–S','V–L','S–S')
PHASE = dict(zip(STAGES, ('BEGINNING','MIDDLE','END')))
DIRECTIONS = ('ancestral','lateral','descendant')
STATES = {'REAL','HIPÓTESE','ANALOGIA_ESTRUTURAL','PROJETADO','BLOQUEADO','LACUNA'}


def digest(value):
    return sha256(json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()).hexdigest()


def load_fusion():
    return json.loads(files('ccro_cycle.data').joinpath(RESOURCE).read_text(encoding='utf-8'))


def validate_fusion(model):
    """Exact versioned user interpretation, not certification of its premises."""
    try:
        valid = isinstance(model, dict) and digest(model) == EXPECTED
    except (ValueError, TypeError):
        valid = False
    return {'valid':valid,'scope':'PINNED_STRUCTURAL_INTERPRETATION_ONLY','canonical_promotion':False}


def _txt(x, limit=512):
    return isinstance(x,str) and 0 < len(x.strip()) <= limit and len(x)<=limit


def _shape(x, keys):
    return isinstance(x,dict) and set(x)==set(keys)


def _ref(x, facts):
    return (_shape(x,('fact_id','sha256')) and isinstance(x['fact_id'],str)
            and x['fact_id'] in facts and x['sha256']==facts[x['fact_id']]['sha256'])


def _jsonfact(fact):
    try:
        value=json.loads(base64.b64decode(fact['raw_b64'],validate=True))
        return value if isinstance(value,dict) else None
    except (ValueError,TypeError,KeyError):
        return None


def _rule_refs():
    # Canonical corpus is anchored by the manifest; do not invent missing RGs.
    m=load_fusion()['ancestry']; absent=set(m['unregistered'])
    ids={f'RG-{i:02}' for i in range(153)}-absent
    ids.update(r['id'] for cycle in load_cycle_foundations()['cycles'] for key in ('foundations','principles','laws','rules') for r in cycle[key])
    ids.update(r['id'] for key in ('foundations','principles','laws','rules') for r in load_constitution()[key])
    return ids,set(m['missing_formulations'])


def assess_opposite_gate(graph, raw_state, request):
    """Check seven conceptual groups against actual bounded graph/fact references.

    A positive result only verifies linkage of locally recorded observations;
    caller-supplied recorded cases do not establish external execution/causality.
    This function never grants HERDADA; the authorized owner must independently
    verify effects and authorization before promotion.
    """
    snapshot=snapshot_digest(raw_state)
    if not validate_nested_graph(graph)['valid'] or not validate_fusion(load_fusion())['valid']:
        raise ValueError('Invalid prior graph or constitution')
    facts={f['id']:f for f in raw_state['facts']}
    order={f['id']:i for i,f in enumerate(raw_state['facts'])}
    fruits=_read_prior(raw_state)
    rules,missing=_rule_refs()
    findings=[]; gaps=[]
    def fail(code): findings.append(code)
    def gap(code): gaps.append(code)
    def result():
        status='BLOCKED' if findings else 'LACUNA' if gaps else 'LOCAL_RECORD_LINKAGE_VERIFIED'
        body={'schema':SCHEMA,'status':status,'findings':findings,'gaps':gaps,'eligible_for_owner_review':not findings and not gaps,
              'state_evolution':'CANDIDATA','inherited':False,'canonical_promotion':False,'runtime_activation':False,
              'external_execution_verified':False,'state_mutated':False,'source_snapshot_sha256':snapshot,
              'scope':'BOUNDED_LOCAL_RECORDED_EVIDENCE_LINKAGE_ONLY'}
        return {**body,'review_sha256':digest(body)}
    keys=('schema','instance_id','pair_id','cycle_id','rule_ref','factual_anchor','comprehension','dual_par','stage','fruto_dual','relacao_parceiro','infinito_finito','epistemology','local_fruit_id','requested_evolution_state')
    if not _shape(request,keys) or request['schema']!=SCHEMA:
        fail('REQUEST_SHAPE');return result()
    r=request
    if r['requested_evolution_state']!='CANDIDATA':fail('OWNER_REVIEW_REQUIRED_NO_AUTO_HERDADA')
    if not _txt(r['rule_ref']) or r['rule_ref'] not in rules:fail('RULE_UNKNOWN')
    elif r['rule_ref'] in missing:gap('RULE_FORMULATION_LACUNA')
    instance=next((x for x in graph['instances'] if x['id']==r['instance_id']),None)
    pair=next((p for p in instance['pairs'] if p['id']==r['pair_id']),None) if instance else None
    if not pair or not _txt(r['cycle_id']):fail('INSTANCE_PAIR_CYCLE')
    anchor=r['factual_anchor']; comp=r['comprehension']
    if anchor is None:gap('FACTUAL_ANCHOR_MISSING')
    elif not _ref(anchor,facts):fail('FACTUAL_ANCHOR_MISMATCH')
    if not _shape(comp,('version','meaning','previous_layer')) or type(comp.get('version')) is not int or comp['version']<1 or not _txt(comp['meaning'],8192):fail('COMPREHENSION_SHAPE')
    elif comp['version']==1:
        if comp['previous_layer'] is not None:fail('COMPREHENSION_INITIAL_PREDECESSOR')
    elif not _ref(comp['previous_layer'],facts):fail('COMPREHENSION_PREDECESSOR_MISSING')
    else:
        prev=_jsonfact(facts[comp['previous_layer']['fact_id']]); prior=prev.get('factual_anchor') if prev else None
        if not prev or prev.get('schema')!='ccro.sandhi.comprehension-layer@1.0.0' or prev.get('version')!=comp['version']-1 or prior!=anchor or not _ref(anchor,facts) or order[comp['previous_layer']['fact_id']]<=order[anchor['fact_id']]:fail('COMPREHENSION_PREDECESSOR_CONFLICT')
    dual=r['dual_par']; stage=r['stage']
    if not pair or not _shape(dual,('kind','left','right','reciprocal_edge_ids','relation_ref')) or dual['kind'] not in ('ENVIA_RECEBE','LUZ_SOMBRA'):
        fail('DUAL_PAR_INCOMPLETE')
    else:
        poles=[p['id'] for p in pair['poles']]
        left,right=dual['left'],dual['right']; expected_roles=('ENVIA','RECEBE') if dual['kind']=='ENVIA_RECEBE' else ('LUZ','SOMBRA')
        if not all(_shape(x,('identity_ref','role')) for x in (left,right)) or [left['identity_ref'],right['identity_ref']]!=poles or [left['role'],right['role']]!=list(expected_roles):fail('DUAL_POLARITY')
        else:
            # Edges are the existing structural reciprocal pair, not transport proof.
            ids=dual['reciprocal_edge_ids']; edges={e['id']:e for e in graph['edges']}
            if not isinstance(ids,list) or len(ids)!=2 or not all(isinstance(i,str) and i in edges for i in ids):fail('DUAL_RECIPROCAL_EDGE')
            else:
                a,b=[edges[i] for i in ids]
                if (a['send'],a['receive'],b['send'],b['receive'])!=(poles[0],poles[1],poles[1],poles[0]) or a['reciprocal_id']!=b['id'] or b['reciprocal_id']!=a['id'] or dual['relation_ref']!=pair['relation']['id']:fail('DUAL_RECIPROCAL_EDGE')
    if not pair or not _shape(stage,('predominant','simultaneous','phase_anchor')) or stage['predominant'] not in STAGES or stage['simultaneous']!=list(STAGES) or stage['phase_anchor']!=PHASE[stage['predominant']] or pair['phase_anchor']!=stage['phase_anchor']:fail('TRIUNE_STAGE')
    finite=r['infinito_finito']
    if not instance or not _shape(finite,('finite_instance_id','cycle_position','dimension','scope','iterations_used','max_iterations','frontier','infinite_execution')) or finite['finite_instance_id']!=instance['id'] or type(finite['cycle_position']) is not int or not 1<=finite['cycle_position']<=27 or not _txt(finite['dimension']) or not _txt(finite['scope']) or type(finite['iterations_used']) is not int or type(finite['max_iterations']) is not int or not 0<=finite['iterations_used']<=finite['max_iterations']<=384 or finite['max_iterations']==0 or finite['infinite_execution'] is not False or not isinstance(finite['frontier'],list) or len(finite['frontier'])>64 or not all(_txt(i) for i in finite['frontier']):fail('FINITE_SCOPE')
    if isinstance(finite,dict) and type(finite.get('cycle_position')) is int and 1<=finite['cycle_position']<=27 and isinstance(stage,dict) and stage.get('predominant') in STAGES:
        if STAGES[(finite['cycle_position']-1)//9]!=stage['predominant']:fail('FINITE_POSITION_STAGE_CONFLICT')
    ep=r['epistemology']
    if not _shape(ep,('state','claim_scope','source_refs','mechanism_ref','reopen')) or not isinstance(ep['state'],str) or ep['state'] not in STATES or not _txt(ep['claim_scope']) or not isinstance(ep['source_refs'],list) or not ep['source_refs'] or len(ep['source_refs'])>64 or not all(_ref(x,facts) for x in ep['source_refs']) or not _txt(ep['mechanism_ref']) or not _shape(ep['reopen'],('trigger','owner')) or not all(_txt(v) for v in ep['reopen'].values()):fail('EPISTEMOLOGY_OR_PROVENANCE')
    elif ep['state']!='REAL':gap('CLAIM_NOT_REAL')
    partner=r['relacao_parceiro']
    if not _shape(partner,('complementary_rule_ref',*DIRECTIONS,'lacunas')) or not _txt(partner['complementary_rule_ref']) or partner['complementary_rule_ref'] not in rules or not isinstance(partner['lacunas'],list) or len(partner['lacunas'])>3 or not all(_shape(i,('direction','reason','reopen')) and i['direction'] in DIRECTIONS and _txt(i['reason']) and _txt(i['reopen']) for i in partner['lacunas']):fail('PARTNER_OR_GAPS')
    else:
        declared=[i['direction'] for i in partner['lacunas']]
        if len(set(declared))!=len(declared):fail('PARTNER_DUPLICATE_GAP')
        network=project_fruit_network(raw_state)
        views={'ancestral':'ANCESTOR','lateral':'CONTEMPORARY','descendant':'DESCENDANT'}
        for direction in DIRECTIONS:
            refs=partner[direction]
            observed={e['edge_id'] for e in network['edges'] if e['send']==r['local_fruit_id'] and e['temporal_view']==views[direction]}
            if not isinstance(refs,list) or len(refs)>64 or not all(isinstance(i,str) and i in observed for i in refs) or len(refs)!=len(set(refs)):fail('PARTNER_RELATION_'+direction)
            elif not refs and direction not in declared:fail('PARTNER_MISSING_LACUNA_'+direction)
            elif refs and direction in declared:fail('PARTNER_CONFLICT_'+direction)
            elif not refs:gap('PARTNER_'+direction.upper()+'_LACUNA')
    fid=r['local_fruit_id']; fruit=fruits.get(fid) if isinstance(fid,str) else None
    if fid is None:gap('LOCAL_FRUIT_MISSING')
    elif fruit is None or fruit['instance_id']!=r['instance_id'] or fruit['cycle_id']!=r['cycle_id']:fail('LOCAL_FRUIT_UNKNOWN_OR_MISMATCH')
    else:
        k=('instance_id','cycle_id','next_cycle_id','prior_fruit_id','fruit_poles','phases')
        if assess_sandhi_fruit(graph,raw_state,**{x:fruit[x] for x in k})!=fruit:fail('LOCAL_FRUIT_REASSESSMENT')
    poles=r['fruto_dual']; cases=[]
    if not _shape(poles,('preventive','generative')):fail('FRUIT_DUAL_INCOMPLETE')
    else:
        for role in ('preventive','generative'):
            item=poles[role]
            if item is None:gap('FRUIT_'+role.upper()+'_LACUNA');continue
            if not _shape(item,('mechanism_id','case_fact_id','case_sha256','criterion_id','result')) or not all(_txt(item[k]) for k in ('mechanism_id','case_fact_id','criterion_id')) or item['result']!='PASS' or not _ref({'fact_id':item['case_fact_id'],'sha256':item['case_sha256']},facts):fail('FRUIT_'+role.upper()+'_EVIDENCE');continue
            evidence=_jsonfact(facts[item['case_fact_id']]); expected={'schema':'ccro.sandhi.rule-case@1.0.0','instance_id':r['instance_id'],'cycle_id':r['cycle_id'],'rule_ref':r['rule_ref'],'role':role,'mechanism_id':item['mechanism_id'],'criterion_id':item['criterion_id'],'result':'PASS'}
            if not evidence or any(evidence.get(k)!=v for k,v in expected.items()) or not _txt(evidence.get('comparison')) or not _txt(evidence.get('observed_before')) or not _txt(evidence.get('observed_after')) or evidence['observed_before']==evidence['observed_after']:fail('FRUIT_'+role.upper()+'_CASE_BINDING')
            elif ep and isinstance(ep,dict) and item['mechanism_id']!=ep.get('mechanism_ref'):fail('FRUIT_MECHANISM_SCOPE')
            else:cases.append(item['case_fact_id'])
        if len(cases)!=len(set(cases)):fail('FRUIT_REUSED_CASE')
    if snapshot_digest(raw_state)!=snapshot:raise ValueError('Raw state changed during review')
    return result()


def assess_causal_record(raw_state, claim):
    """Validate a bounded time-unrolled relation proposal, never infer causation.

    Positive results establish fact linkage/ordering plus declared control fields,
    not intervention success, stability or empirical causal identification.
    """
    snapshot=snapshot_digest(raw_state)
    keys=('pattern','cause','effect','control','epistemic_state','alternatives','grade')
    findings=[]
    if not _shape(claim,keys):return {'valid':False,'findings':['CAUSAL_SHAPE'],'causal_verified':False}
    facts={f['id']:f for f in raw_state['facts']};order={f['id']:i for i,f in enumerate(raw_state['facts'])}
    if not _ref(claim['cause'],facts) or not _ref(claim['effect'],facts):findings.append('CAUSAL_EVIDENCE')
    elif order[claim['cause']['fact_id']]>=order[claim['effect']['fact_id']]:findings.append('FACTUAL_ORDER_REVERSED_OR_EQUAL')
    if not isinstance(claim['epistemic_state'],str) or claim['epistemic_state'] not in STATES or not isinstance(claim['alternatives'],list) or not 1<=len(claim['alternatives'])<=64 or not all(_txt(i) for i in claim['alternatives']) or claim['grade'] not in ('ORDER_ONLY','ASSOCIATION','CAUSAL_HYPOTHESIS','INTERVENTION_DOCUMENTED'):findings.append('CAUSAL_CLAIM_SCOPE')
    pattern=claim['pattern'];c=claim['control']
    def num_int(x,lower=1,upper=384):return type(x) is int and lower<=x<=upper
    controls={
        'LINEAR':('dependency',),
        'POSITIVE_FEEDBACK':('max_iterations','stop_condition','budget'),
        'NEGATIVE_FEEDBACK':('target','error_measure','tolerance','max_iterations','stop_condition'),
        'DELAY_HYSTERESIS':('lag_observation','prior_state_ref','path_dependency'),
        'METASTABILITY_ATTRACTORS':('regime','transition_condition','trajectory_ref'),
        'RECURSION_EMERGENCE':('base_case','max_depth','max_visits','macro_micro_relation'),
    }
    if not isinstance(pattern,str) or pattern not in controls or not _shape(c,controls.get(pattern,())):findings.append('CAUSAL_PATTERN_CONTROL')
    elif pattern=='LINEAR' and not _txt(c['dependency']):findings.append('LINEAR_CONTROL')
    elif pattern=='POSITIVE_FEEDBACK' and not (num_int(c['max_iterations']) and _txt(c['stop_condition']) and _txt(c['budget'])):findings.append('POSITIVE_BOUND')
    elif pattern=='NEGATIVE_FEEDBACK' and not (num_int(c['max_iterations']) and all(_txt(c[k]) for k in ('target','error_measure','tolerance','stop_condition'))):findings.append('NEGATIVE_BOUND')
    elif pattern=='DELAY_HYSTERESIS' and not (_txt(c['lag_observation']) and _ref(c['prior_state_ref'],facts) and _txt(c['path_dependency'])):findings.append('DELAY_PATH_EVIDENCE')
    elif pattern=='METASTABILITY_ATTRACTORS' and not (_txt(c['regime']) and _txt(c['transition_condition']) and _ref(c['trajectory_ref'],facts)):findings.append('REGIME_EVIDENCE')
    elif pattern=='RECURSION_EMERGENCE' and not (num_int(c['max_depth'],0,8) and num_int(c['max_visits']) and _txt(c['base_case']) and _txt(c['macro_micro_relation'])):findings.append('RECURSION_BOUND')
    # This interface does not attest intervention documents; that requires a
    # dedicated evidence/authority path. Never silently advance causal grade.
    if claim['grade']=='INTERVENTION_DOCUMENTED':findings.append('INTERVENTION_AUTHORITY_REQUIRED')
    return {'valid':not findings,'findings':findings,'causal_verified':False,'scope':'FINITE_LOGICAL_ORDER_AND_DECLARED_CONTROL_ONLY','source_snapshot_sha256':snapshot}
