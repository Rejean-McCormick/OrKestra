"""P020: fixture-only local proposal journal; never dispatches an owner intent."""
from collections.abc import Callable, Mapping
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import json
import re
from jsonschema import Draft202012Validator

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
C = json.loads((HERE / 'contract.json').read_text(encoding='utf-8'))
SCHEMAS = {k: json.loads((ROOT / 'schemas' / f'workstream-{k}.schema.json').read_text(encoding='utf-8'))
           for k in ('request', 'result')}
PORTS = C['ports']
OWNER = 'orgo.operational-work'
FLAGS = {'native_handoff_state': 'blocked', 'native_qualification': 'unresolved', 'simulation_only': True}


class Stop(Exception):
    def __init__(self, code, status='blocked'):
        self.code, self.status = code, status


def need(ok, code, status='blocked'):
    if not ok:
        raise Stop(code, status)


def encode(v):
    return json.dumps(v, sort_keys=True, ensure_ascii=False, separators=(',', ':'), allow_nan=False).encode('utf-8')


def fp(v):
    return sha256(encode(v)).hexdigest()


def same(a, b):
    return encode(a) == encode(b)


def bounded(v):
    """Reject non-JSON Python values, cycles, excessive nesting and oversized input."""
    pending = [(v, 0)]
    count = 0
    while pending:
        x, depth = pending.pop()
        count += 1
        if count > 20000 or depth > 20:
            return False
        if type(x) is dict:
            if len(x) > 256 or any(type(k) is not str or len(k) > 256 for k in x):
                return False
            pending.extend((t, depth + 1) for t in x.values())
        elif type(x) is list:
            if len(x) > 512:
                return False
            pending.extend((t, depth + 1) for t in x)
        elif type(x) is str:
            if len(x) > 4096:
                return False
        elif type(x) is int:
            if abs(x) > 2**53 - 1:
                return False
        elif type(x) not in (bool, type(None)):
            return False
    return len(encode(v)) <= 262144


def valid(schema, value):
    return bounded(value) and Draft202012Validator(schema).is_valid(value)


def fictional(value):
    return type(value) is str and re.fullmatch(r'fictional-[a-z0-9][a-z0-9-]{0,53}', value) is not None


def source_pins():
    for path, digest in C['frozen_pins'].items():
        need(sha256((ROOT / path).read_bytes()).hexdigest() == digest, 'source-version-unresolved')
    for d in C['dependency_pins'].values():
        directory = HERE.parent / d['workstream']
        for name in ('contract', 'module'):
            path = directory / (name + ('.json' if name == 'contract' else '.py'))
            need(path.is_file() and sha256(path.read_bytes()).hexdigest() == d[name + '_sha256'],
                 'dependency-mismatch')


def call(ports, name, q, schema, code):
    need(isinstance(ports, Mapping) and callable(ports.get(name)), code)
    try:
        r = ports[name](deepcopy(q))
        need(valid(schema, r), code)
        return deepcopy(r)
    except Stop:
        raise
    except Exception:
        raise Stop(code) from None


def dep(ports, p, op, payload, parent_id):
    d = PORTS[p]
    spec = d['operations'][op]
    need(valid(spec['request_schema'], payload), 'dependency-mismatch')
    q = {'format': 'orkestra.workstream-request/1.0', 'workstream': d['workstream'],
         'operation': op, 'request_id': 'p020-' + fp([parent_id, p, op, payload]), 'simulation_only': True,
         'payload': payload}
    r = call(ports, p, q, SCHEMAS['result'], 'dependency-unavailable')
    need(all(r[k] == q[k] for k in ('workstream', 'operation', 'request_id')), 'dependency-mismatch')
    need(r['status'] == 'ok', 'dependency-rejected')
    need(r['issues'] == [] and valid(spec['result_schema'], r['data']), 'dependency-mismatch')
    return r['data']


def fixture_call(ports, name, q, code, action=None):
    spec = PORTS[name] if action is None else PORTS[name]['operations'][action]
    need(valid(spec['request_schema'], q), code)
    return call(ports, name, q, spec['response_schema'], code)


def preflight(p):
    d, r = p['delivery'], p['rehearsal']
    i = d['intent']
    need(d['scope'] == i['scope'] == r['scope'] and i['subject'] == r['subject'], 'scope-unavailable')
    need(d['source_version'] == C['source_version'] and d['identity_version'] == i['version'] == '0.1.0',
         'source-version-unresolved')
    need(same(d['profile'], C['supported_fixture_profile']), 'profile-unresolved')
    need(fp(d['data']) == i['data_digest'], 'invalid-payload', 'rejected')
    need('execution_scope' not in d['data'] or d['data']['execution_scope'] == {'scope': d['scope']}, 'scope-unavailable')
    need(r['abi'] == {'version': '2.0', 'sha256': '7faddf8aa566f85d552637b48ad2ef500cdc88a1f8cf843344181d987e4bd06b'},
         'source-version-unresolved')
    pairs = r['mapping']
    need(bool(pairs) and len({m['decision_id'] for m in pairs}) == len(pairs) ==
         len({m['step_id'] for m in pairs}), 'invalid-payload', 'rejected')
    return d, i, r


def identity(ports, d, i, rid):
    q = {'scope': d['scope'], 'subject': i['subject'], 'owner': OWNER,
         'version': d['identity_version'], 'source_version': d['source_version'], 'role': i['role']}
    a = dep(ports, 'P008', 'resolve_context', q, rid)
    need(a['scope'] == d['scope'] and a['owner'] == OWNER and a['proposal']['functional_role'] == i['role']
         and fictional(a['account_ref']) and fictional(a['proposal']['affiliation_ref'])
         and fictional(a['proposal']['native_role_proposal']), 'scope-unavailable')
    return fp(a)


def policy(ports, d, i, rid, resource, digest, action=None):
    q = {'scope': d['scope'], 'subject': i['subject'], 'owner': OWNER, 'resource': resource,
         'version': i['version'], 'resource_digest': digest, 'identity_version': d['identity_version'],
         'source_version': d['source_version'], 'role': i['role'], 'projection': {}}
    if action is not None:
        q['intent'] = action
    a = dep(ports, 'P009', 'authorize_action_intent' if action else 'authorize_read', q, rid)
    need(a['view'] == {}, 'dependency-mismatch')


def expected_delivery(d, i):
    pd = fp({k: d[k] for k in ('scope', 'profile', 'intent', 'source_version', 'identity_version')})
    key = fp({'namespace': 'p021-local-intent/1', 'scope': d['scope'], 'profile': d['profile'],
              'intent_id': i['id'], 'subject': i['subject']})
    return {'candidate_envelope': {'kind': 'local-non-dispatchable-profile-proposal',
            'profile': d['profile'], 'route': {'sender': 'konnaxion', 'receiver': 'orgo',
            'mode': 'direct-owner-exchange-reference', 'relay': None, 'external_connector_active': False},
            'intent_id': i['id'], 'scope': d['scope'], 'proposal_digest': pd, 'idempotency_key': key,
            'interaction_id': 'fictional-ik-' + key[:40], 'correlation_id': i['correlation_id'],
            'payload_schema_valid': True, 'tandem_lock_observed': True, 'authority_required': True,
            'required_artifact_keys': ['decision_record'], 'native_handoff_state': 'blocked',
            'qualification': 'unresolved', 'sent': False}, 'sent': False}


def rehearsal(ports, r, digest, rid):
    a = dep(ports, 'P019', 'compile_rehearsal', r, rid)
    plan = a['plan']
    need(a['plan_sha256'] == fp(plan) == digest, 'plan-pin-mismatch')
    need(all(same(plan[k], r[k]) for k in ('scope', 'subject', 'selection', 'workflow', 'frame', 'abi'))
         and a['abi_state'] == 'fixture-review-only' and plan['graph_state'] == 'blocked',
         'dependency-mismatch')
    mapping = {m['decision_id']: m['step_id'] for m in r['mapping']}
    decisions = plan['decisions']
    need(len(decisions) == len(mapping) and len({x['id'] for x in decisions}) == len(mapping)
         and all(mapping.get(x['id']) == x['local_step_id'] for x in decisions), 'dependency-mismatch')
    # Do not execute guards or reconstruct the owner workflow.


def authority(ports, b):
    q = {'binding': b, 'fixture_only': True}
    r = fixture_call(ports, 'fixture-authority', q, 'fixture-policy-unavailable')
    need(same(r['binding'], b) and r['allowed'] is True, 'fixture-policy-unavailable')
    return r


def observation(ports, b):
    r = fixture_call(ports, 'fixture-owner-observation', {'binding': b, 'fixture_only': True},
                     'owner-observation-unavailable')
    need(same(r['binding'], b) and r['allowed'] is True and r['state'] != 'unavailable',
         'owner-observation-unavailable')
    if r['state'] == 'unknown':
        need(all(r[k] is None for k in ('receipt_ref', 'case_ref', 'task_ref')), 'receipt-mismatch')
    else:
        need(r['receipt_ref'] is not None, 'receipt-mismatch')
        need((r['case_ref'] is None) == (r['task_ref'] is None), 'receipt-mismatch')
        for k in ('case_ref', 'task_ref'):
            need(r[k] is None or r[k]['scope'] == b['scope'], 'scope-unavailable')
        need(r['case_ref'] is None or r['case_ref']['id'] != r['task_ref']['id'], 'receipt-mismatch')
    return r


def journal(ports, part, action, **kwargs):
    q = {'action': action, 'partition': part, 'fixture_only': True, **kwargs}
    r = fixture_call(ports, 'fixture-journal', q, 'journal-unavailable', action)
    need(same(r['partition'], part) and r['token'] == fp({'partition': part, 'record': r['record']}),
         'journal-unavailable')
    if action == 'compare-and-set':
        need(r['applied'] is True and same(r['record'], kwargs['record']), 'journal-conflict')
    return r


def verify_receipt(ports, d, obs, rid):
    if obs['state'] == 'unknown':
        return 'unknown', 'unknown'
    a = dep(ports, 'P021', 'verify_receipt', {**d, 'receipt_ref': obs['receipt_ref']}, rid)
    state, effect = a['state'], a['effect_state']
    need(effect == 'unknown' or (effect == 'not-executed' and state in ('rejected', 'blocked')) or
         (effect == 'recorded' and state == 'succeeded'), 'receipt-mismatch')
    need(effect == 'recorded' or obs['task_ref'] is None, 'receipt-mismatch')
    return state, effect


def execute(q, ports):
    p, op, rid = q['payload'], q['operation'], q['request_id']
    d, i, r = preflight(p)
    source_pins()
    ip = identity(ports, d, i, rid)
    intent_key = fp({'namespace': 'p020-local-proposal/1', 'scope': d['scope'], 'intent_id': i['id']})
    proposal = fp({'payload': p, 'identity_digest': ip})
    expected = expected_delivery(d, i)
    ev = expected['candidate_envelope']
    b = {'scope': d['scope'], 'subject': i['subject'], 'operation': op, 'request_id': rid,
         'payload_digest': fp(p), 'identity_digest': ip, 'proposal_digest': proposal,
         'intent_key': intent_key, 'p021_key': ev['idempotency_key'],
         'p021_proposal_digest': ev['proposal_digest'], 'plan_sha256': p['plan_sha256'],
         'source_version': d['source_version']}
    action = 'p020-prepare-handoff' if op == 'prepare_handoff' else None
    policy(ports, d, i, rid, i['id'], proposal, action)
    a = authority(ports, b)
    rehearsal(ports, r, p['plan_sha256'], rid)
    need(same(dep(ports, 'P021', 'prepare_envelope', d, rid), expected), 'dependency-mismatch')
    part = {'scope': d['scope'], 'intent_id': i['id']}
    desired = {k:b[k] for k in ('intent_key', 'proposal_digest', 'p021_key', 'p021_proposal_digest', 'plan_sha256')}
    j = journal(ports, part, 'snapshot')
    record = j['record']
    if record is not None:
        need(same({k:record[k] for k in desired}, desired), 'intent-conflict')
        if record['link'] is not None:
            need(all(record['link'][k]['scope'] == d['scope'] for k in ('case_ref', 'task_ref')), 'journal-unavailable')
    def recheck(obs=None, receipt=None):
        need(identity(ports, d, i, rid) == ip, 'fixture-policy-changed')
        policy(ports, d, i, rid, i['id'], proposal, action)
        if obs is not None:
            need(same(observation(ports, b), obs), 'owner-observation-changed')
            need(verify_receipt(ports, d, obs, rid) == receipt, 'owner-observation-changed')
            if op == 'link_task':
                for k in ('case_ref', 'task_ref'):
                    pointer = obs[k]
                    policy(ports, d, i, rid, pointer['id'], pointer['digest'])
        need(same(authority(ports, b), a), 'fixture-policy-changed')
    if op == 'prepare_handoff':
        recheck()
        if record is None:
            journal(ports, part, 'compare-and-set', expected_token=j['token'], record={**desired, 'link': None})
        return {'intent_key': intent_key, 'proposal_digest': proposal, 'p021_proposal_digest': ev['proposal_digest'],
                'plan_sha256': p['plan_sha256'], 'idempotent': record is not None, 'executed': False, **FLAGS}
    need(record is not None, 'proposal-unavailable')
    obs = observation(ports, b)
    receipt = verify_receipt(ports, d, obs, rid)
    state, effect = receipt
    if op == 'track_receipt':
        recheck(obs, receipt)
        return {'state': state, 'effect_state': effect, 'owner_reconciliation_required': True,
                'retry_allowed': False, 'receipt_verified_native': False, **FLAGS}
    need((state, effect) == ('succeeded', 'recorded') and obs['task_ref'] is not None, 'receipt-unresolved')
    for k in ('case_ref', 'task_ref'):
        pointer = obs[k]
        policy(ports, d, i, rid, pointer['id'], pointer['digest'])
    link = {k:obs[k] for k in ('case_ref', 'task_ref', 'receipt_ref')}
    need(record['link'] is None or same(record['link'], link), 'link-conflict')
    recheck(obs, receipt)
    if record['link'] is None:
        journal(ports, part, 'compare-and-set', expected_token=j['token'], record={**desired, 'link': link})
    return {'case_ref': link['case_ref'], 'task_ref': link['task_ref'], 'design_link_only': True,
            'idempotent': record['link'] is not None, **FLAGS}


def run(request: dict, ports: Mapping[str, Callable[[dict], dict]]) -> dict:
    r = request if type(request) is dict else {}
    op, rid = r.get('operation'), r.get('request_id')
    result = {'format': 'orkestra.workstream-result/1.0', 'workstream': C['workstream'],
              'operation': op if type(op) is str and re.fullmatch(r'[a-z][a-z0-9_]{0,63}', op) else 'invalid',
              'request_id': rid if type(rid) is str and 0 < len(rid) <= 128 else 'invalid',
              'simulation_only': True, 'native_effect': False, 'status': 'ok', 'data': {}, 'issues': []}
    try:
        need(valid(SCHEMAS['request'], r) and r['workstream'] == C['workstream'] and op in C['operations'],
             'invalid-envelope', 'rejected')
        need(valid(C['operations'][op]['request_schema'], r['payload']), 'invalid-payload', 'rejected')
        data = execute(deepcopy(r), ports)
        need(valid(C['operations'][op]['result_schema'], data), 'controlled-error', 'error')
        result['data'] = data
    except Stop as e:
        result.update(status=e.status, issues=[{'code': e.code, 'message': 'Local fixture operation did not proceed; see contract prerequisites.'}])
    except OSError:
        result.update(status='blocked', issues=[{'code': 'source-version-unresolved', 'message': 'Required local source unavailable.'}])
    except (ValueError, TypeError, OverflowError, RecursionError):
        result.update(status='rejected', issues=[{'code': 'invalid-payload', 'message': 'Malformed or unsupported local fixture.'}])
    except Exception:
        result.update(status='error', issues=[{'code': 'controlled-error', 'message': 'Local fixture operation failed without disclosing details.'}])
    return result
