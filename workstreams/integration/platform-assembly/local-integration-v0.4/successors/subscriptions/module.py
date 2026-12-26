"""P011: scoped, fictional reference preferences; no transport or native effects."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import re
from typing import Callable, Mapping

from jsonschema import Draft202012Validator

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
CONTRACT = json.loads((HERE / 'contract.json').read_text(encoding='utf-8'))
OPS = CONTRACT['operations']
REQUEST = json.loads((ROOT / 'schemas/workstream-request.schema.json').read_text(encoding='utf-8'))
RESULT = json.loads((ROOT / 'schemas/workstream-result.schema.json').read_text(encoding='utf-8'))
SUPPORTED = 'konnaxion.civic-context'


class Stop(Exception):
    def __init__(self, code, status='blocked'):
        self.code, self.status = code, status


def check(ok, code='reference-unavailable', status='blocked'):
    if not ok:
        raise Stop(code, status)


def bounded(value):
    """Bound plain JSON before serializing, including callback-controlled data."""
    nodes = 0
    def visit(v, depth):
        nonlocal nodes
        nodes += 1
        if nodes > 2048 or depth > 12:
            raise ValueError('bounds')
        if type(v) is dict:
            if len(v) > 128 or any(type(k) is not str or len(k) > 128 for k in v):
                raise ValueError('object')
            for item in v.values():
                visit(item, depth + 1)
        elif type(v) is list:
            if len(v) > 128:
                raise ValueError('array')
            for item in v:
                visit(item, depth + 1)
        elif type(v) is str:
            if len(v) > 4096:
                raise ValueError('string')
        elif type(v) is int:
            if abs(v) > 2**53 - 1:
                raise ValueError('integer')
        elif type(v) not in (bool, type(None)):
            raise ValueError('not plain JSON')
    visit(value, 0)
    raw = json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False).encode('utf-8')
    if len(raw) > 32768:
        raise ValueError('size')
    return raw


def valid(schema, value):
    return Draft202012Validator(schema).is_valid(value)


def local_digest(value):
    return sha256(bounded(value)).hexdigest()


def pins():
    """Read documentary contracts only; never import or execute predecessors."""
    out = {}
    try:
        for name, expected in {**CONTRACT['frozen_pins'], **CONTRACT['lineage_pins']}.items():
            check(sha256((ROOT / name).read_bytes()).hexdigest() == expected, 'source-unresolved')
        for name, pin in CONTRACT['predecessor_pins'].items():
            base = ROOT / pin['namespace']
            raw = (base / 'contract.json').read_bytes()
            check(sha256(raw).hexdigest() == pin['contract_sha256'], 'dependency-pin-mismatch')
            check(sha256((base / 'module.py').read_bytes()).hexdigest() == pin['module_sha256'], 'dependency-pin-mismatch')
            out[name] = json.loads(raw)
            check(out[name]['version'] == pin['version'], 'dependency-pin-mismatch')
    except (OSError, KeyError, ValueError):
        raise Stop('dependency-unavailable') from None
    return out


class Watch:
    def __init__(self, request, ports, contracts):
        self.q, self.p = request, request['payload']
        self.ports, self.contracts = ports, contracts
        self.seq = 0

    def call(self, name, request):
        fn = self.ports.get(name)
        check(callable(fn), 'dependency-unavailable')
        try:
            response = fn(deepcopy(request))
            bounded(response)
            check(type(response) is dict, 'dependency-unavailable')
            return deepcopy(response)
        except Exception:
            raise Stop('dependency-unavailable') from None

    def correlation(self, name, payload):
        self.seq += 1
        return 'p011-' + local_digest([self.q['request_id'], name, self.seq, payload])

    def predecessor(self, name, op, payload):
        c = self.contracts[name]
        spec = c['operations'][op]
        check(valid(spec['request'], payload), 'unsupported-interface')
        req = dict(format='orkestra.workstream-request/1.0', workstream=c['slug'],
                   request_id=self.correlation(name, payload), operation=op,
                   simulation_only=True, payload=payload)
        res = self.call(name, req)
        check(valid(RESULT, res) and all(res[k] == req[k] for k in ('workstream', 'operation', 'request_id')),
              'dependency-unavailable')
        # A predecessor denial and an unknown reference are indistinguishable.
        if res['status'] != 'ok':
            check(res['data'] == {}, 'dependency-unavailable')
            raise Stop('reference-unavailable')
        check(res['issues'] == [] and valid(spec['result'], res['data']), 'dependency-unavailable')
        return res['data']

    def context(self):
        return {k: self.p[k] for k in ('scope', 'subject', 'owner', 'role', 'source_version')}

    def identity(self):
        data = self.predecessor('P008', 'resolve_context',
                                dict(self.context(), version=self.p['identity_version']))
        check(data['scope'] == self.p['scope'] and data['owner'] == self.p['owner']
              and data['proposal']['functional_role'] == self.p['role']
              and re.fullmatch(r'fictional-[a-z0-9][a-z0-9-]{0,53}', data['account_ref']) is not None)
        return data

    def policy(self, pin):
        data = self.predecessor('P009', 'authorize_read',
                                dict(self.context(), resource=self.p['topic'], version=pin['version'],
                                     resource_digest=pin['digest'], identity_version=self.p['identity_version'],
                                     projection={}))
        check(data['view'] == {})  # Never accept or return arbitrary projection metadata.

    def reference(self, pin):
        self.policy(pin)
        data = self.predecessor('P010', 'get_revision',
                                dict(self.context(), ref=self.p['topic'], identity_version=self.p['identity_version'],
                                     **pin))
        expected = dict(scope=self.p['scope'], owner=self.p['owner'], ref=self.p['topic'], **pin)
        check(data['reference'] == expected)
        return data

    def store(self, action, account, record=None):
        binding = {k: self.p[k] for k in ('scope', 'subject', 'owner', 'topic')}
        binding['account_ref'] = account
        req = dict(fictional=True, action=action, binding=binding,
                   request_id=self.correlation('fixture-preferences', [action, binding]))
        if record is not None:
            req['record'] = record
        res = self.call('fixture-preferences', req)
        check(set(res) == {'fixture_only', 'request', 'record'} and res['fixture_only'] is True
              and res['request'] == req, 'dependency-unavailable')
        rec = res['record']
        if rec is not None:
            check(type(rec) is dict and set(rec) == {'intent', 'account_ref'} and rec['account_ref'] == account
                  and valid(OPS['follow_topic']['request'], rec['intent'])
                  and all(rec['intent'][k] == binding[k] for k in ('scope', 'subject', 'owner', 'topic')),
                  'reference-unavailable')
        return rec

    def candidate(self, anchor, before):
        after = anchor.get('superseded_by')
        if after is None:
            return None
        # P010 owns lineage; reject self loops, same-version drift and non-reciprocal edges.
        def v(pin):
            return tuple(map(int, pin['version'].split('.')))
        check(re.fullmatch(r'[0-9]{1,6}\.[0-9]{1,6}\.[0-9]{1,6}', after['version']) is not None
              and re.fullmatch(r'[0-9a-f]{64}', after['digest']) is not None
              and v(after) > v(before), 'reference-unavailable')
        try:
            next_ref = self.reference(after)
        except Stop as e:
            if e.code == 'reference-unavailable':
                return None  # No hint, count or distinguishing denial detail.
            raise
        check(next_ref.get('supersedes') == before, 'reference-unavailable')
        return after

    def execute(self):
        p = self.p
        check(p['source_version'] == CONTRACT['source_date'] and p['identity_version'] == '0.1.0',
              'source-unresolved')
        check(p['owner'] == SUPPORTED, 'unsupported-interface')
        # P021 is deferred; local pull does not depend on any transport.
        identity = self.identity()
        account = identity['account_ref']
        before = dict(version=p['seen_version'], digest=p['seen_digest'])
        anchor = self.reference(before)
        expected = dict(intent=p, account_ref=account)
        record = self.store('get', account)
        op = self.q['operation']
        if op == 'follow_topic':
            check(record is None or record == expected)
            check(self.identity() == identity and self.reference(before) == anchor)
            if record is None:
                check(self.store('put-if-absent', account, expected) == expected)
            # Store may have taken time; a saved local intent grants nothing.
            check(self.identity() == identity and self.reference(before) == anchor)
            after = None
        else:
            check(record == expected)
            after = self.candidate(anchor, before)
            # Re-read all visible edges and identity at output boundary. Drift fails closed.
            check(self.store('get', account) == expected)
            check(self.identity() == identity)
            latest = self.reference(before)
            check(latest == anchor)
            check(self.candidate(latest, before) == after)
            check(self.identity() == identity)
        suggestions = []
        if after is not None:
            suggestion = dict(scope=p['scope'], owner=p['owner'], topic=p['topic'],
                              previous=before, current=after, kind='permitted-reference-change')
            suggestion['suggestion_id'] = local_digest([p['subject'], account, p['identity_version'], p['source_version'], suggestion])
            suggestions.append(suggestion)
        return dict(intent=deepcopy(p), suggestions=suggestions, suggestion_count=len(suggestions),
                    reference_status='fixture-readable', saved_intent=True, native_subscription=False,
                    access_granted=False, delivered=False, native_handoff_state='blocked',
                    native_qualification='unresolved',
                    delivery_state='unsupported-no-watch-profile' if op == 'propose_delivery' else 'not-requested')


def run(request: dict, ports: Mapping[str, Callable[[dict], dict]]) -> dict:
    q = request if type(request) is dict else {}
    op, rid = q.get('operation'), q.get('request_id')
    response = dict(format='orkestra.workstream-result/1.0', workstream='subscriptions',
                    operation=op if type(op) is str and re.fullmatch(r'[a-z][a-z0-9_]{0,63}', op) else 'invalid',
                    request_id=rid if type(rid) is str and 1 <= len(rid) <= 128 else 'invalid',
                    simulation_only=True, native_effect=False, status='ok', issues=[], data={})
    try:
        bounded(q)
        check(valid(REQUEST, q) and q['workstream'] == 'subscriptions' and op in OPS,
              'invalid-request', 'rejected')
        check(valid(OPS[op]['request'], q['payload']), 'invalid-payload', 'rejected')
        # JSON Schema's dollar anchor accepts a final newline in Python regexes.
        # Exact identity/version pins must not admit even that alias.
        payload = q['payload']
        check(all(re.fullmatch(r'fictional-[a-z0-9][a-z0-9-]{0,53}', payload[k])
                  for k in ('scope', 'subject', 'topic', 'role'))
              and all(re.fullmatch(r'[0-9]{1,6}\.[0-9]{1,6}\.[0-9]{1,6}', payload[k])
                      for k in ('identity_version', 'seen_version'))
              and re.fullmatch(r'[0-9a-f]{64}', payload['seen_digest']) is not None,
              'invalid-payload', 'rejected')
        result = Watch(q, ports, pins()).execute()
        check(valid(OPS[op]['result'], result), 'invalid-local-result', 'error')
        response['data'] = result
    except Stop as e:
        response.update(status=e.status, data={}, issues=[dict(code=e.code, message='Local prerequisite or input validation did not pass.')])
    except (ValueError, TypeError, RecursionError):
        response.update(status='rejected', data={}, issues=[dict(code='invalid-input', message='Input validation failed.')])
    except Exception:
        response.update(status='error', data={}, issues=[dict(code='local-error', message='Local operation did not complete.')])
    return response
