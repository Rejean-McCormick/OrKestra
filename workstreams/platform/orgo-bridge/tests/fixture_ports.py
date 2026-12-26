"""Explicit isolated fixture adapters. These do not import any predecessor module."""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import json
from threading import Lock

SCENARIO = json.loads((Path(__file__).resolve().parents[1] / 'fixtures/fictional-scenario.json').read_text(encoding='utf-8'))

def digest(v):
    return sha256(json.dumps(v, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def request(operation='prepare_handoff', scope='fictional-org-a', rid=None):
    d = deepcopy(SCENARIO['delivery_template'])
    d['scope'] = scope
    d['intent'].update(scope=scope, subject='fictional-reader', role='editor')
    r = deepcopy(SCENARIO['rehearsal_request_template'])
    r.update(scope=scope, subject='fictional-reader')
    plan = deepcopy(SCENARIO['rehearsal_plan_template'])
    plan.update(scope=scope, subject='fictional-reader')
    return {'format': 'orkestra.workstream-request/1.0', 'workstream': 'orgo-bridge',
            'operation': operation, 'request_id': rid or 'fictional-p020-' + operation,
            'simulation_only': True, 'payload': {'delivery': d, 'rehearsal': r, 'plan_sha256': digest(plan)}}


class World:
    """In-memory scoped CAS, explicit scenario reads, guarded dependency doubles."""
    def __init__(self, mode='unknown'):
        self.mode = mode
        self.rows = {}
        self.lock = Lock()
        self.calls = []
        self.cas_writes = 0
        self.deny = set()
        self.epoch = 1

    def ports(self):
        return {**{name: (lambda q, name=name: self.dep(name, q)) for name in ('P008', 'P009', 'P019', 'P021')},
                'fixture-authority': self.authority, 'fixture-owner-observation': self.observe,
                'fixture-journal': self.journal}

    def admitted(self, scope, subject):
        return SCENARIO['scope_subjects'].get(scope) == subject and scope not in self.deny

    def response(self, q, data, allowed=True):
        return {'format': 'orkestra.workstream-result/1.0', 'workstream': q['workstream'],
                'operation': q['operation'], 'request_id': q['request_id'],
                'simulation_only': True, 'native_effect': False, 'status': 'ok' if allowed else 'blocked',
                'data': data if allowed else {}, 'issues': [] if allowed else
                    [{'code': 'fixture-denied', 'message': 'Fictional scenario does not admit the request.'}]}

    def dep(self, name, q):
        p, op = q['payload'], q['operation']
        self.calls.append((name, op, deepcopy(p)))
        i = p.get('intent', {})
        subject = i.get('subject') if isinstance(i, dict) else None
        subject = subject or p.get('subject')
        scope = p['scope']
        allowed = self.admitted(scope, subject)
        if name == 'P008':
            a = deepcopy(SCENARIO['identity_template'])
            a['scope'] = scope
            a['account_ref'] = scope + '-account'
            a['proposal']['affiliation_ref'] = scope + '-team'
            allowed &= p['role'] == 'editor' and p['owner'] == 'orgo.operational-work'
        elif name == 'P009':
            a = deepcopy(SCENARIO['policy_template'])
            allowed &= p['role'] == 'editor' and p['owner'] == 'orgo.operational-work' and p['projection'] == {}
            allowed &= p['resource'] not in self.deny
        elif name == 'P019':
            expected = deepcopy(SCENARIO['rehearsal_request_template'])
            expected.update(scope=scope, subject=subject)
            allowed &= p == expected
            plan = deepcopy(SCENARIO['rehearsal_plan_template'])
            plan.update(scope=scope, subject=subject)
            a = {'plan': plan, 'plan_sha256': digest(plan), 'abi_state': 'fixture-review-only',
                 'native_qualification': 'blocked', 'native_run': False}
        elif name == 'P021' and op == 'prepare_envelope':
            allowed &= p['profile'] == SCENARIO['delivery_template']['profile'] and i['role'] == 'editor'
            a = deepcopy(SCENARIO['delivery_result_template'])
            k = a['candidate_envelope']
            key = digest(dict(namespace='p021-local-intent/1', scope=scope, profile=p['profile'],
                              intent_id=i['id'], subject=subject))
            k.update(intent_id=i['id'], scope=scope, proposal_digest=digest({f:p[f] for f in
                     ('scope', 'profile', 'intent', 'source_version', 'identity_version')}),
                     idempotency_key=key, interaction_id='fictional-ik-' + key[:40], correlation_id=i['correlation_id'])
        elif name == 'P021' and op == 'verify_receipt':
            s = SCENARIO['receipt_scenarios'][self.mode]
            expected = self.receipt_ref(scope,i['id'])
            allowed &= s['presence'] == 'found' and expected == p['receipt_ref']
            a = {'state': s['receipt_state'], 'effect_state': s['effect_state'], 'native_verified': False,
                 'native_handoff_state': 'blocked', 'qualification': 'unresolved', 'reconcile_with_owner': True}
        else:
            raise AssertionError('Unexpected fixture operation; no retry/dispatch adapter exists')
        return self.response(q, a, allowed)

    def authority(self, q):
        b = q['binding']
        self.calls.append(('authority', b['operation'], deepcopy(b)))
        return {**q, 'allowed': self.admitted(b['scope'], b['subject']), 'epoch': self.epoch}

    def receipt_ref(self, scope, intent_id):
        return {'id': 'fictional-receipt-' + self.mode,
                'digest': digest(['fictional-observation', scope, intent_id, self.mode])}

    def observe(self, q):
        b = q['binding']; scope = b['scope']; s = SCENARIO['receipt_scenarios'][self.mode]
        self.calls.append(('observation', b['operation'], deepcopy(b)))
        # Use the explicit local journal reservation to correlate an observation.
        with self.lock:
            matches = [(k,r) for k,r in self.rows.items() if k[0] == scope and r['intent_key'] == b['intent_key']
                       and r['proposal_digest'] == b['proposal_digest'] and r['p021_key'] == b['p021_key']]
        allowed = self.admitted(scope, b['subject']) and len(matches) == 1
        result = {**q, 'allowed': allowed, 'epoch': self.epoch, 'state': s['presence'],
                  'receipt_ref': None, 'case_ref': None, 'task_ref': None}
        if allowed and s['presence'] == 'found':
            intent_id = matches[0][0][1]
            result['receipt_ref'] = self.receipt_ref(scope, intent_id)
            if self.mode == 'recorded' and b['operation'] == 'link_task':
                for kind in ('case', 'task'):
                    result[kind + '_ref'] = {'id': 'fictional-' + kind + '-001', 'scope': scope,
                        'owner': 'orgo.operational-work', 'version': '0.1.0',
                        'digest': digest(['fictional-pointer', scope, intent_id, kind])}
        return result

    def journal(self, q):
        part = q['partition']; key = (part['scope'],part['intent_id'])
        with self.lock:
            self.calls.append(('journal', q['action'], deepcopy(part)))
            record = self.rows.get(key)
            token = digest({'partition':part,'record':record})
            response = {'partition': deepcopy(part), 'record': deepcopy(record), 'token': token, 'fixture_only': True}
            if q['action'] == 'compare-and-set':
                applied = q['expected_token'] == token
                if applied:
                    self.rows[key] = deepcopy(q['record'])
                    self.cas_writes += 1
                    response.update(record=deepcopy(q['record']),token=digest({'partition':part,'record':q['record']}))
                response['applied'] = applied
            return response
