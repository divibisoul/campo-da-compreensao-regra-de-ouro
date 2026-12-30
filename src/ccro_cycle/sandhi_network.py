"""Additive Sandhi network constitution and bounded local domain-event proof.

Transport, authentication, durability and external effects remain the
responsibility of the authorized runtime. Domain events do not themselves
create a fruit and do not replace existing CCRO or Mesh contracts.
"""
from hashlib import sha256
from importlib.resources import files
import json
import re
from copy import deepcopy
from .matrix_cycles import load_cycle_foundations, snapshot_digest
from .sandhi_fruit import assess_sandhi_fruit, _read_prior
from .nested_foundations import validate_nested_graph

DIRECTIONS = ('ANCESTRAL', 'CONTEMPORARY', 'DESCENDANT', 'INTERNAL')
SCALES = ('MICRO', 'MESO', 'MACRO', 'EXTERNAL')
EVENT_TYPES = ('SPANDA_PULSE', 'DHARMA_CHECK', 'SANDHI_COMMIT')
GROUPS = {'foundations': ('F', 5), 'principles': ('P', 6), 'laws': ('L', 6), 'rules': ('R', 7)}
SCHEMA = 'ccro.sandhi.domain-event@1.0.0'
HEX = re.compile(r'^[0-9a-f]{64}$')
ID = re.compile(r'^[A-Za-z0-9_.:-]{1,160}$')


def _digest(x):
    return sha256(json.dumps(x, sort_keys=True, ensure_ascii=False, separators=(',', ':'), allow_nan=False).encode()).hexdigest()


def load_constitution():
    return json.loads(files('ccro_cycle.data').joinpath('ccro-sandhi-network.v1.json').read_text(encoding='utf-8'))


def validate_constitution(model):
    """Validate namespace, completeness, ancestry, scopes and explicit non-promotion."""
    findings = []
    prior = {x['id'] for cycle in load_cycle_foundations()['cycles'] for k in GROUPS for x in cycle[k]}
    count = 0
    if not isinstance(model, dict):
        return {'valid': False, 'new_count': 0, 'prior_count': len(prior), 'findings': ['object_required']}
    for group, (prefix, n) in GROUPS.items():
        rows = model.get(group)
        expected = {f'SANDHI-NETWORK:{prefix}{i}' for i in range(1, n+1)}
        if not isinstance(rows, list) or not all(isinstance(x, dict) for x in rows):
            findings.append(group); continue
        actual = [r.get('id') for r in rows]
        if not all(isinstance(i, str) for i in actual) or set(actual) != expected or len(actual) != n:
            findings.append(group + ':identity')
        count += len(rows)
        for r in rows:
            refs = r.get('inherits')
            if (not isinstance(refs, list) or not refs or not all(isinstance(x,str) and x in prior for x in refs)
                or not all(isinstance(r.get(k), str) and r[k].strip() for k in ('title','definition'))
                or r.get('state') != 'PROJETADO'):
                findings.append(group + ':ancestry_or_state')
    source = model.get('source')
    if (not isinstance(source,dict) or source.get('message_id')!='Sentinel_8f38e6b44c30819188bd6db3b2c2b53b'
        or source.get('sha256')!='412e3e76266f4bed369903ed7a1fb1c1bfe2d646a7f22db7c897a261cee43094'):
        findings.append('source')
    if len(prior) != 33 or model.get('constitution_id') != 'CCRO-SANDHI-NETWORK/1' or model.get('canonical_promotion') is not False or model.get('state') != 'PROJETADO':
        findings.append('identity_or_promotion')
    for key, expected in [('directions',DIRECTIONS),('scales',SCALES)]:
        value = model.get(key)
        if not isinstance(value,dict) or set(value)!=set(expected) or not all(isinstance(x,str) and x.strip() for x in value.values()):
            findings.append(key)
    if model.get('potential_positions') != list(range(1,28)) or model.get('domain_events') != list(EVENT_TYPES):
        findings.append('positions_or_events')
    limits = model.get('limits')
    if not isinstance(limits,dict) or limits.get('max_trace_events') != 3 or not all(limits.get(k) is True for k in ('source_fact_immutable','no_destructive_pruning','no_automatic_fusion','no_global_truth','no_unbounded_execution')):
        findings.append('limits')
    return {'valid':not findings,'new_count':count,'prior_count':len(prior),'findings':findings,'scope':'STRUCTURAL_ONLY'}


def make_domain_event(*, event_type, cycle_id, instance_id, sequence, origin, target,
                      direction, scale, evidence_fact_id, evidence_sha256, checks=None, fruit_id=None):
    """Construct one evidence-bound, typed local event, not a sent message."""
    if event_type not in EVENT_TYPES or direction not in DIRECTIONS or scale not in SCALES:
        raise ValueError('Invalid domain type, direction or scale')
    if type(sequence) is not int or sequence != EVENT_TYPES.index(event_type):
        raise ValueError('Invalid phase sequence')
    if not all(isinstance(x,str) and ID.fullmatch(x) for x in (cycle_id,instance_id,origin,target,evidence_fact_id)) or origin == target:
        raise ValueError('Distinct typed identities required')
    if not isinstance(evidence_sha256,str) or not HEX.fullmatch(evidence_sha256):
        raise ValueError('Invalid evidence digest')
    if event_type == 'DHARMA_CHECK':
        keys={'fidelity','coherence','responsibility','finite_cases_passed','finite_cases_total'}
        if (not isinstance(checks,dict) or set(checks)!=keys or not all(type(checks[k]) is bool for k in ('fidelity','coherence','responsibility'))
            or not all(type(checks[k]) is int for k in ('finite_cases_passed','finite_cases_total'))
            or not 0 <= checks['finite_cases_passed'] <= checks['finite_cases_total'] <= 100000
            or checks['finite_cases_total'] == 0):
            raise ValueError('Explicit bounded triune test required')
    elif checks is not None:
        raise ValueError('Checks only belong to DHARMA_CHECK')
    if event_type == 'SANDHI_COMMIT':
        if not isinstance(fruit_id,str) or not re.fullmatch(r'SANDHI-FRUIT:[0-9a-f]{64}',fruit_id):
            raise ValueError('Explicit prior local fruit receipt required')
    elif fruit_id is not None:
        raise ValueError('Fruit only belongs to SANDHI_COMMIT')
    body= dict(schema=SCHEMA,event_type=event_type,cycle_id=cycle_id,instance_id=instance_id,sequence=sequence,origin=origin,target=target,
               direction=direction,scale=scale,evidence_fact_id=evidence_fact_id,evidence_sha256=evidence_sha256,checks=deepcopy(checks),fruit_id=fruit_id)
    return {**body,'event_sha256':_digest(body)}


def verify_domain_trace(graph, raw_state, events):
    """Reconstruct a bounded trace and independently reassess an existing fruit.

    A passing trace proves local evidence linkage only. Claims about the
    recorded checks, actual transport, runtime, distributed commit and
    physical universality are not established by this validator.
    """
    if not validate_constitution(load_constitution())['valid'] or not validate_nested_graph(graph)['valid']:
        raise ValueError('Invalid constitution or graph')
    snapshot_digest(raw_state)
    if not isinstance(events,list) or not 1 <= len(events) <= 3:
        raise ValueError('Trace length outside budget')
    facts={x['id']:x for x in raw_state['facts']}
    order={x['id']:i for i,x in enumerate(raw_state['facts'])}
    context = None
    previous = -1
    for index,e in enumerate(events):
        if not isinstance(e,dict) or e.get('schema')!=SCHEMA or e.get('sequence')!=index:
            raise ValueError('Invalid event or order')
        try:
            rebuilt=make_domain_event(**{k:v for k,v in e.items() if k not in ('schema','event_sha256')})
        except TypeError as exc:
            raise ValueError('Malformed event') from exc
        if rebuilt!=e:
            raise ValueError('Tampered event')
        key=tuple(e[k] for k in ('cycle_id','instance_id','origin','target','direction','scale'))
        if context is None: context=key
        if key!=context:
            raise ValueError('Trace identity changed')
        ref=e['evidence_fact_id']
        if ref not in facts or e['evidence_sha256']!=facts[ref]['sha256'] or order[ref]<=previous or ref.startswith('SANDHI-FRUIT:'):
            raise ValueError('Missing, reordered or altered raw evidence')
        previous=order[ref]
    instance = next((i for i in graph['instances'] if i['id']==context[1]), None)
    if instance is None or instance['scale'].upper()!=context[5]:
        raise ValueError('Unknown graph instance or scale mismatch')
    complete = len(events)==3
    if complete:
        checked=events[1]['checks']
        if not all(checked[k] for k in ('fidelity','coherence','responsibility')) or checked['finite_cases_passed'] != checked['finite_cases_total']:
            raise ValueError('Bounded recorded tests not passing')
        record = _read_prior(raw_state).get(events[2]['fruit_id'])
        if record is None or record['instance_id']!=context[1] or record['cycle_id']!=context[0]:
            raise ValueError('Unrecorded or mismatched fruit')
        if [p['evidence_fact_id'] for p in record['phases']] != [e['evidence_fact_id'] for e in events]:
            raise ValueError('Trace evidence does not match fruit evidence')
        keys=('instance_id','cycle_id','next_cycle_id','prior_fruit_id','fruit_poles','phases')
        if assess_sandhi_fruit(graph,raw_state,**{k:record[k] for k in keys}) != record:
            raise ValueError('Fruit reassessment failed')
    return {'state':'COMPLETE_LOCAL_RECORD' if complete else 'POTENTIAL_NOT_FRUIT','local_record_complete':complete,
            'events_verified':len(events),'external_execution_verified':False,'canonical_promotion':False,'runtime_activation':False,
            'durable_commit':False,'scope':'BOUNDED_LOCAL_EVIDENCE_LINKAGE','domain_trace_sha256':_digest(events)}
