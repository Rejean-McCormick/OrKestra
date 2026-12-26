"""I003 versioned local integration slice. Never an owner or network adapter.

The only executable entrypoint is a repository-internal fictional rehearsal.
This is not an arbitrary request service; routes and fixture authority are fixed.
"""
from collections import Counter
from copy import deepcopy
import hashlib
import importlib.util
import json
from pathlib import Path
import stat
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from jsonschema import Draft202012Validator

PINS = json.loads((HERE / 'pins.json').read_text(encoding='utf-8'))
EXECUTABLE = frozenset(('P001', 'P003', 'P004', 'P005', 'P006', 'P008', 'P009', 'P010', 'P011', 'P015', 'P019'))
ROUTES = {
    'P001': {'P015'}, 'P003': {'P001', 'P015'},
    'P004': {'P001', 'P003', 'P005'},
    'P006': {'P004', 'P015', 'P019'},
    'P019': {'P001', 'P003', 'P015'},
    'P008': {'P015'}, 'P009': {'P008', 'P015'},
    'P010': {'P009','P015'}, 'P011': {'P008','P009','P010'},
}
SCOPE = 'fictional-rehearsal'
OTHER = 'fictional-rehearsal-alt'
SUBJECT = 'fictional-reader'
SUBJECTS = {SCOPE: SUBJECT, OTHER: 'fictional-reader-alt'}
CIVIC = {'scope':'fictional-org-a','subject':'fictional-reader','owner':'konnaxion.civic-context','role':'fictional-reviewer','identity_version':'0.1.0','source_version':'2026-12-23'}
TOPIC = 'fictional-notice'
PACK = 'role-w001'
VERSION = '0.1.0'
PARAMETERS = {
    SCOPE: {'organization': 'Fictional organization', 'territory': 'Fictional territory', 'language': 'en'},
    OTHER: {'organization': 'Independent fictional organization', 'territory': 'Independent fictional territory', 'language': 'en'},
}


def demand(condition, message):
    if not condition:
        raise ValueError(message)


def canonical(v):
    return json.dumps(v, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False).encode('utf-8')


def fingerprint(v):
    return hashlib.sha256(canonical(v)).hexdigest()


def safe_bytes(relative, expected):
    parts = relative.split('/')
    demand(all(x and x not in ('.', '..') and '\\' not in x and ':' not in x for x in parts), 'Unsafe reviewed path')
    p = ROOT
    for part in parts:
        p = p / part
        info = p.lstat()
        demand(not stat.S_ISLNK(info.st_mode) and not getattr(info, 'st_file_attributes', 0) & getattr(stat, 'FILE_ATTRIBUTE_REPARSE_POINT', 1024), 'Link refused')
    demand(p.is_file(), 'Expected reviewed regular file')
    data = p.read_bytes()
    demand(hashlib.sha256(data).hexdigest() == expected, 'Reviewed byte pin mismatch: ' + relative)
    return data


def verified_inventory():
    """Every candidate identified, but only reviewed slice routes can execute."""
    demand(PINS['native_effect'] is False and len(PINS['modules']) == 24, 'Invalid pin register')
    safe_bytes('workstreams/integration/platform-assembly/final-review-2026-12-24/platform-review.json', PINS['previous_review_sha256'])
    for rel, digest in PINS['files'].items():
        safe_bytes(rel, digest)
    for task, row in PINS['modules'].items():
        demand(row['namespace'].startswith('workstreams/platform/'), 'Unexpected namespace')
        for name in ('module.py', 'contract.json'):
            safe_bytes(row['namespace'] + '/' + name, row[name])
    return {'pinned_modules': sorted(PINS['modules']), 'routed_modules': sorted(EXECUTABLE), 'native_effect': False}


def reviewed_file(rel):
    return json.loads(safe_bytes(rel, PINS['files'][rel]))


def envelope(task, operation, payload, request_id):
    return {'format': 'orkestra.workstream-request/1.0', 'workstream': PINS['modules'][task]['namespace'].rsplit('/', 1)[1], 'operation': operation, 'request_id': request_id, 'simulation_only': True, 'payload': deepcopy(payload)}


def form_fixture(scope):
    # Independently defined fictional form projection; not a P001/P024 adapter.
    vals = PARAMETERS[scope]
    mapping = {'recipe_id': 'focused', 'form_id': 'fictional-form', 'version': VERSION,
               'fields': [{'field_id': k, 'label_key': 'field.' + k + '.label', 'type': 'text', 'required': True,
                           'sensitivity': 'normal', 'min_length': 1, 'max_length': 150} for k in sorted(vals)]}
    digest = fingerprint(mapping)
    projection = {'locale': 'en', 'version': VERSION, 'schema_digest': digest,
                  'labels': {k: {'label_key': 'field.' + k + '.label', 'text': k.title()} for k in sorted(vals)}}
    return {'mapping': mapping, 'digest': digest, 'projection': projection, 'translation_digest': fingerprint(projection)}


class LocalRehearsal:
    """Explicit actual-candidate dependency injection; state is per rehearsal."""
    def __init__(self):
        self.inventory = verified_inventory()
        self.modules = {}
        self.trace = []
        self.fixture_trace = Counter()
        self.denied = set()
        self.disabled_edges = set()
        self.revoke_after = set()
        self.contracts = {}
        self.validators = {k: Draft202012Validator(reviewed_file('schemas/workstream-' + k + '.schema.json')) for k in ('request', 'result')}
        self.base = reviewed_file('workstreams/platform/native-compiler/fixtures/request-compile_candidate.json')
        self.workflow = reviewed_file('workstreams/platform/workflow-bridge/fixtures/request-compile_rehearsal.json')
        self.replay_requests = [reviewed_file('workstreams/platform/workflow-bridge/fixtures/request-'+n+'.json') for n in ('replay_fixture','replay-completed')]
        self.trace_pins = {fingerprint({k:r['payload'][k] for k in ('completed','interrupt_before')}) for r in self.replay_requests}
        self.identity = reviewed_file('workstreams/platform/identity/fixtures/fictional-owner-bindings.json')
        self.policy = reviewed_file('workstreams/platform/access-policy/fixtures/fictional-policy-scenario.json')
        # Explicit additional fictional role mapping, never an owner admission or real role.
        civic = next(c for c in self.identity['contexts'] if c['scope']==CIVIC['scope'] and c['owner']==CIVIC['owner'])
        civic['allowed_roles'].append(CIVIC['role'])
        civic['affiliations'][0]['role_mappings'].append({'functional_role':CIVIC['role'],'native_role':'fictional-civic-reviewer','allowed':True})
        self.notice = reviewed_file('workstreams/platform/publications/fixtures/fictional-scenario.json')['rows']
        self.publication_store = {}
        self.preferences = {}
        self.withdrawn = set()
        self.pin = {k: self.workflow['payload']['selection'][k] for k in ('pack_id', 'version', 'pack_sha256', 'bindings_sha256')}
        demand((self.pin['pack_id'], self.pin['version']) == (PACK, VERSION), 'Unexpected fixture pack')
        packbase = 'library/packs/' + PACK + '/' + VERSION + '/'
        self.pack_text = safe_bytes(packbase + 'pack.json', self.pin['pack_sha256']).decode('utf-8')
        self.bindings_text = safe_bytes(packbase + 'bindings.json', self.pin['bindings_sha256']).decode('utf-8')
        self.store = self.load('P001').FixtureRegistryStore()

    def load(self, task):
        demand(task in EXECUTABLE, 'No reviewed route for this module')
        row = PINS['modules'][task]
        ns = row['namespace']
        raw = safe_bytes(ns + '/module.py', row['module.py'])
        self.contracts[task] = json.loads(safe_bytes(ns + '/contract.json', row['contract.json']))
        if task not in self.modules:
            # Compile exact byte buffer verified above; do not trust a cached pyc.
            p = ROOT / ns / 'module.py'
            spec = importlib.util.spec_from_loader('i003_' + task, loader=None, origin=str(p))
            module = importlib.util.module_from_spec(spec)
            module.__file__ = str(p)
            exec(compile(raw, str(p), 'exec'), module.__dict__)
            self.modules[task] = module
        return self.modules[task]

    def allowed(self, q, require_subject=False):
        scope = q.get('scope')
        return scope in SUBJECTS and scope not in self.denied and (not require_subject or q.get('subject') == SUBJECTS.get(scope))

    def fixture(self, task, port, q):
        self.fixture_trace[task + ':' + port] += 1
        allowed = self.allowed(q, task in ('P004', 'P005', 'P006', 'P019'))
        revoked = q.get('scope') in self.denied or (task in self.revoke_after and q.get('phase') == 'after')
        if task == 'P015':
            # Fixed independent policy fixture scopes, not a general provenance grant.
            allowed = (allowed or (q.get('scope') == self.policy['identity']['request']['scope'] and q.get('scope') not in self.denied))
            return {**q, 'allowed': allowed and not revoked}
        if task == 'P001':
            allowed = allowed and q.get('namespace') == PACK and q.get('revision') in (None, VERSION)
            return {**q, 'fixture_only': True, 'allowed': allowed and not revoked, 'revoked': revoked, 'visible_versions': [VERSION] if allowed and not revoked else []}
        if task in ('P003', 'P004', 'P006'):
            return {**q, 'fixture_only': True, 'allowed': allowed and not revoked, 'revoked': revoked}
        if task == 'P019':
            contexts = {'fixture-authority': 'fixture_policy', 'konductor-fixture': 'fixture_review_only', 'replay-evidence': 'fictional_trace_verified'}
            demand(port in contexts, 'No fictional port for this request')
            if port == 'replay-evidence':
                allowed = allowed and q['trace_sha256'] in self.trace_pins
            # The ABI response acknowledges only the already pinned local reference.
            return {'fixture_only': True, 'echo': deepcopy(q), 'allowed': allowed and not revoked,
                    'revoked': revoked, 'state': contexts[port], 'native_effect': False}
        if task == 'P008':
            # Exact identity fixture is independent of the policy request.
            c = next((row for row in self.identity['contexts'] if all(row[k] == q[k] for k in ('scope','subject','owner','version'))), None)
            ok = bool(c and c['subject'] == self.identity['principal'] and q['source_version'] == self.identity['source_version'] and q['scope'] not in self.denied and (q['operation'] == 'list_affiliations' or q['role'] in c['allowed_roles']))
            if port == 'fixture-clock':
                return {'fixture_only':True,'binding':deepcopy(q),'now':self.identity['now']}
            if port == 'fixture-policy':
                return {'fixture_only':True,'binding':deepcopy(q),'allowed':ok,'revoked':not ok,'ambiguous':False,'account_ref':c['account_ref'] if ok else None,'issued_at':self.identity['issued_at'],'expires_at':self.identity['expires_at'],'allowed_affiliations':deepcopy(c['allowed_affiliations']) if ok else []}
            if port == 'fixture-account':
                return {'fixture_only':True,'binding':deepcopy(q),'ambiguous':False,'revoked':not ok,'account_ref':c['account_ref'] if ok else None,'affiliations':deepcopy(c['affiliations']) if ok else []}
        if task == 'P009':
            fixed = self.policy['bindings'].get(q.get('operation')) == q
            # Explicit empty-projection grants for exactly the two fixture notice references.
            # The complete payload hash (including action intent) must match an allowlisted case.
            civic_allowed = False
            if all(q.get(k)==v for k,v in CIVIC.items()) and q.get('resource')==TOPIC and q.get('account_ref')=='fictional-konnaxion-a-account' and q.get('affiliation_ref')=='fictional-civic-team' and q.get('simulation_only') is True:
                row = next((r for r in self.notice if r['version']==q.get('version') and r['digest']==q.get('resource_digest')),None)
                if row:
                    pp = {**CIVIC,'resource':TOPIC,'version':row['version'],'resource_digest':row['digest'],'projection':{}}
                    candidates = [pp] if q['operation']=='authorize_read' else ([{**pp,'intent':x} for x in ('register-reference','revoke-projection')] if q['operation']=='authorize_action_intent' else [])
                    civic_allowed = any(q.get('payload_sha256')==fingerprint(x) for x in candidates)
            if not (fixed or civic_allowed) or q['scope'] in self.denied:
                return None
            if port == 'fixture-policy-state':
                r = {'fixture_only': True, 'binding':deepcopy(q), **deepcopy(self.policy['state'])}
                if task in self.revoke_after and self.fixture_trace[task+':'+port] % 2 == 0:
                    r['revoked'] = True
                return r
            if port == 'fixture-policy':
                return {'fixture_only':True,'binding':deepcopy(q),**deepcopy(self.policy['receipt']), 'allowed_fields':[] if civic_allowed or q['operation']=='authorize_action_intent' else ['title','state']}
        if task == 'P010':
            if port == 'fixture-publication':
                p=q['payload']; op=q['operation']; row=next((r for r in self.notice if r['version']==p.get('version') and r['digest']==p.get('digest')),None)
                allowed = bool(row and all(p.get(k)==v for k,v in CIVIC.items()) and p['ref']==TOPIC and p['scope'] not in self.denied and op in ('register_reference','get_revision','revoke_projection'))
                return {'fixture_only':True,'binding':deepcopy(q),'decision':'allow' if allowed else 'deny','state':('withdrawn' if p['version'] in self.withdrawn else 'available') if allowed else 'unavailable','epoch':1,'record':deepcopy(row) if allowed else None}
            if port == 'fixture-store':
                key=tuple(q['key'][k] for k in ('scope','owner','ref'))
                if key != (CIVIC['scope'],CIVIC['owner'],TOPIC): return None
                state=self.publication_store.get(key,{'records':[],'revoked':[]}); token=fingerprint(state)
                if q['action']=='snapshot': return {'fixture_only':True,'binding':deepcopy(q),'state':deepcopy(state),'token':token}
                committed=q['action']=='compare_and_swap' and q['expected']==token
                if committed: self.publication_store[key]=deepcopy(q['state'])
                return {'fixture_only':True,'binding':deepcopy(q),'committed':committed}
        if task == 'P011':
            b=q['binding']
            if any(b.get(k)!=CIVIC[k] for k in ('scope','subject','owner')) or b.get('topic')!=TOPIC or b.get('account_ref')!='fictional-konnaxion-a-account': return None
            key=fingerprint(b)
            if q['action']=='put-if-absent': self.preferences.setdefault(key,deepcopy(q['record']))
            return {'fixture_only':True,'request':deepcopy(q),'record':deepcopy(self.preferences.get(key))}
        if task == 'P005':
            f = form_fixture(q['scope']) if q.get('scope') in SUBJECTS else None
            allowed = bool(allowed and f and q['form_id'] == f['mapping']['form_id'] and
                           q['recipe_id'] == f['mapping']['recipe_id'] and q['version'] == VERSION and q['schema_digest'] == f['digest'])
            if port == 'P024':
                allowed = bool(allowed and q['locale'] == 'en' and q['translation_version'] == VERSION and q['translation_digest'] == f['translation_digest'] and
                               q['label_keys'] == {k:v['label_key'] for k,v in f['projection']['labels'].items()})
            r = {'query': deepcopy(q), 'fixture_only': True, 'simulation_only': True, 'native_effect': False, 'allowed': allowed and not revoked, 'revoked': revoked}
            if r['allowed']:
                if port == 'fixture-authority':
                    r.update(allowed_field_ids=sorted(PARAMETERS[q['scope']]), mapping_version=VERSION, mapping_digest=f['digest'])
                elif port == 'P001':
                    r.update(mapping=deepcopy(f['mapping']), mapping_digest=f['digest'])
                elif port == 'P024':
                    r.update(projection=deepcopy(f['projection']))
            return r
        raise ValueError('No reviewed fictional port')

    def ports(self, task):
        p = {}
        for provider in ROUTES.get(task, ()):
            if (task, provider) not in self.disabled_edges:
                p[provider] = lambda q, target=provider: self.call(target, q, parent=task)
        for name in {'P001': ('fixture-authority',), 'P015': ('fixture-authority',),
                     'P003': ('fixture-authority',), 'P004': ('fixture-authority',),
                     'P005': ('fixture-authority', 'P001', 'P024'), 'P006': ('policy-fixture',),
                     'P019': ('fixture-authority', 'konductor-fixture', 'replay-evidence'),
                     'P008': ('fixture-clock','fixture-policy','fixture-account'), 'P009': ('fixture-policy-state','fixture-policy'),
                     'P010': ('fixture-publication','fixture-store'), 'P011': ('fixture-preferences',)}[task]:
            p[name] = lambda q, name=name: self.fixture(task, name, q)
        if task == 'P001':
            p['registry-store'] = self.store
        return p

    def call(self, task, request, parent=None):
        demand(parent is None or task in ROUTES.get(parent, ()), 'Disallowed dependency route')
        module = self.load(task)
        self.validators['request'].validate(request)
        contract = self.contracts[task]
        op = request['operation']
        demand(request['workstream'] == PINS['modules'][task]['namespace'].rsplit('/', 1)[1] and op in contract['operations'], 'Unrecognized request for target')
        # Operations and boundary were reviewed at exact pins; no automatic routing by request fields.
        result = module.run(deepcopy(request), self.ports(task))
        self.validators['result'].validate(result)
        demand(all(result[k] == request[k] for k in ('workstream', 'operation', 'request_id')) and result['simulation_only'] is True and result['native_effect'] is False, 'Correlation/effect violation')
        demand((result['status'] == 'ok') == (not result['issues']), 'Inconsistent result status')
        if result['status'] == 'ok':
            spec = contract['operations'][op]
            shape = spec.get('result', spec.get('result_schema'))
            demand(isinstance(shape, dict), 'Unresolved result schema')
            Draft202012Validator(shape).validate(result['data'])
        self.trace.append({'consumer': parent or 'local-slice', 'provider': task, 'operation': op, 'status': result['status']})
        return result

    def admit(self, scope):
        p = {'scope': scope, 'namespace': PACK, 'version': VERSION, 'pack_json': self.pack_text, 'bindings_json': self.bindings_text,
             'pack_sha256': self.pin['pack_sha256'], 'bindings_sha256': self.pin['bindings_sha256']}
        return self.call('P001', envelope('P001', 'admit_candidate', p, 'i003-admit-' + scope))

    def composition(self, scopes=(SCOPE,)):
        assembly = deepcopy(self.base['payload']['composition']['assembly'])
        base = assembly['contexts'][0]
        contexts = []
        for scope in scopes:
            c = deepcopy(base)
            f = form_fixture(scope)
            c.update(scope=scope, subject=SUBJECTS[scope])
            c['forms']['recipe'].update(schema_digest=f['digest'], translation_digest=f['translation_digest'], values=deepcopy(PARAMETERS[scope]))
            contexts.append(c)
        assembly['contexts'] = contexts
        return envelope('P004', 'compose', {'assembly': assembly}, 'i003-compose')

    def prepare(self):
        admitted = self.admit(SCOPE)
        demand(admitted['status'] == 'ok', 'Local candidate admission failed')
        comp = self.composition()
        plan = self.call('P004', comp)
        demand(plan['status'] == 'ok', 'Local composition failed')
        rehearsal = self.call('P019', self.workflow)
        demand(rehearsal['status'] == 'ok', 'Local rehearsal compilation failed')
        p = deepcopy(self.base['payload'])
        demand(p['rehearsals'][0]['request'] == self.workflow['payload'], 'Rehearsal mismatch')
        p['composition'] = comp['payload']
        p['expected_plan_sha256'] = plan['data']['plan']['sha256']
        p['rehearsals'][0]['expected_plan_sha256'] = rehearsal['data']['plan_sha256']
        return p

    def policy_request(self, operation='authorize_read'):
        return envelope('P009', operation, self.policy['payloads'][operation], self.policy['bindings'][operation]['request_id'])

    def publication_request(self, op, index):
        row = self.notice[index]
        p={**CIVIC,'ref':TOPIC,'version':row['version'],'digest':row['digest']}
        if op=='register_reference': p['supersedes']=deepcopy(row['supersedes'])
        return envelope('P010',op,p,'i003-'+op+'-'+str(index))

    def watch_request(self, op):
        old=self.notice[0]
        return envelope('P011',op,{**CIVIC,'topic':TOPIC,'seen_version':old['version'],'seen_digest':old['digest']},'i003-'+op)

    def notice_rehearsal(self):
        old=self.call('P010',self.publication_request('register_reference',0))
        demand(old['status']=='ok','Initial local pointer failed')
        watch=self.call('P011',self.watch_request('follow_topic'))
        demand(watch['status']=='ok' and not watch['data']['suggestions'],'Local follow intent failed')
        rev=self.call('P010',self.publication_request('register_reference',1))
        demand(rev['status']=='ok','Successor local pointer failed')
        changed=self.call('P011',self.watch_request('resolve_follow'))
        demand(changed['status']=='ok' and changed['data']['suggestion_count']==1 and changed['data']['delivered'] is False,'Local change suggestion failed')
        delivery=self.call('P011',self.watch_request('propose_delivery'))
        demand(delivery['status']=='ok' and delivery['data']['delivery_state']=='unsupported-no-watch-profile' and delivery['data']['delivered'] is False,'Delivery must be unsupported')
        revoked=self.call('P010',self.publication_request('revoke_projection',1))
        demand(revoked['status']=='ok' and revoked['data']['revoked'] is True,'Local projection revoke failed')
        final=self.call('P011',self.watch_request('resolve_follow'))
        demand(final['status']=='ok' and final['data']['suggestion_count']==0,'Revoked revision must be hidden')
        return {'before_revision':watch['data']['suggestion_count'],'after_revision':changed['data']['suggestion_count'],'after_revocation':final['data']['suggestion_count'],'delivery_state':delivery['data']['delivery_state'],'delivered':False}

    def summary(self):
        edges = Counter((r['consumer'], r['provider']) for r in self.trace if r['consumer'] != 'local-slice' and r['status'] == 'ok')
        return {'routed_modules': sorted({r['provider'] for r in self.trace}),
                'successful_real_edges': [{'consumer': a, 'provider': b, 'call_count': n} for (a,b), n in sorted(edges.items())],
                'module_calls': len(self.trace), 'fixture_calls': dict(sorted(self.fixture_trace.items())), 'native_effect': False}


def exercise():
    run = LocalRehearsal()
    p = run.prepare()
    result = run.call('P006', envelope('P006', 'compile_candidate', p, 'i003-compile'))
    demand(result['status'] == 'ok', 'Candidate compilation failed')
    replay = [run.call('P019', q) for q in run.replay_requests]
    demand([r['data'].get('trace_state') for r in replay] == ['paused_fixture','completed_fixture'], 'Rehearsal trace did not pass')
    policy = run.call('P009', run.policy_request())
    demand(policy['status'] == 'ok' and policy['data']['view'] == {'title':'Fictional draft','state':'draft'} and policy['data']['native_action_approved'] is False, 'Scoped projection failed')
    notice=run.notice_rehearsal()
    preflight = run.call('P006', envelope('P006', 'native_preflight_report', p, 'i003-preflight'))
    demand(preflight['status'] == 'blocked' and preflight['issues'][0]['code'] == 'owner-native-contract-unresolved', 'Native gate must remain blocked')
    demand(result['data']['candidate']['native_importable'] is False and 'candidate' not in preflight['data'], 'Candidate must not be native importable')
    return {'format': 'orkestra.i003-local-slice-evidence/0.1', 'workflow': 'W001', 'scope': SCOPE,
            'reviewed_module_count': len(run.inventory['pinned_modules']), 'composition_sha256': p['expected_plan_sha256'],
            'rehearsal_sha256': p['rehearsals'][0]['expected_plan_sha256'], 'candidate_sha256': result['data']['sha256'],
            'compile_status': result['status'], 'rehearsal_trace_states':[r['data']['trace_state'] for r in replay], 'projection_fields':sorted(policy['data']['view']), 'notice_rehearsal':notice, 'native_preflight_status': preflight['status'], 'native_preflight_issue': preflight['issues'][0]['code'],
            'simulation_only': True, 'native_qualified': False, 'release_admission': 'blocked', **run.summary()}


if __name__ == '__main__':
    print(json.dumps(exercise(), sort_keys=True, indent=2))
