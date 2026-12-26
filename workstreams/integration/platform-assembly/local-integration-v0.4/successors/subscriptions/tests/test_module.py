"""Fictional predecessor doubles; never import or execute sibling modules."""
from copy import deepcopy
import importlib.util
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('p011_candidate', HERE / 'module.py')
m = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(m)
OLD = {'version': '1.0.0', 'digest': 'a' * 64}
NEW = {'version': '1.0.1', 'digest': 'b' * 64}


def request(op='follow_topic', **changes):
    p = dict(scope='fictional-org-a', subject='fictional-reader', owner=m.SUPPORTED,
             topic='fictional-notice', role='fictional-reviewer', identity_version='0.1.0',
             source_version='2026-12-23', seen_version=OLD['version'], seen_digest=OLD['digest'])
    p.update(changes)
    return dict(format='orkestra.workstream-request/1.0', workstream='subscriptions',
                operation=op, request_id='fictional-p011-' + op, simulation_only=True, payload=p)


class World:
    """Synthetic caller-isolated preference CAS and scoped read models.

    Responses follow the exact installed operation payload/result shapes;
    booleans and identifiers are fixture observations, never credentials.
    """
    def __init__(self):
        self.records = {}
        self.denied = set()
        self.revoked = set()
        self.edge = True
        self.account_suffix = 'account'
        self.calls = []
        self.override = {}
        self.ports = {n: self.callback(n) for n in ('P008', 'P009', 'P010', 'fixture-preferences')}

    def callback(self, name):
        def fn(q):
            self.calls.append((name, deepcopy(q)))
            r = self.response(name, q)
            if name in self.override:
                return self.override[name](q, r)
            return r
        return fn

    def response(self, name, q):
        if name == 'fixture-preferences':
            key = m.local_digest(q['binding'])
            if q['action'] == 'put-if-absent':
                self.records.setdefault(key, deepcopy(q['record']))
            return dict(fixture_only=True, request=deepcopy(q), record=deepcopy(self.records.get(key)))
        p = q['payload']
        out = dict(format='orkestra.workstream-result/1.0', workstream=q['workstream'],
                   request_id=q['request_id'], operation=q['operation'], simulation_only=True,
                   native_effect=False, status='ok', data={}, issues=[])
        scope, subject, owner = (p[k] for k in ('scope', 'subject', 'owner'))
        denied = (scope, subject) in self.denied
        def block():
            out.update(status='blocked', data={}, issues=[dict(code='fixture-denied', message='Fictional denied or missing.')])
            return out
        if denied or scope not in ('fictional-org-a', 'fictional-org-b') or subject != 'fictional-reader':
            return block()
        base = dict(native_handoff_state='blocked', native_qualification='unresolved')
        if name == 'P008':
            out['data'] = dict(base, scope=scope, owner=owner, authority_granted=False,
                               account_ref=scope+'-'+self.account_suffix,
                               proposal=dict(affiliation_ref='fictional-affiliation',
                                             functional_role=p['role'], native_role_proposal='fictional-native-role'))
            return out
        pin = dict(version=p['version'], digest=p.get('digest', p.get('resource_digest')))
        if pin not in (OLD, NEW) or (scope, pin['version']) in self.revoked:
            return block()
        if name == 'P009':
            out['data'] = dict(base, view={}, fixture_allow=True, native_action_approved=False)
        else:
            out['data'] = dict(base, reference=dict(scope=scope, owner=owner, ref=p['ref'], **pin))
            if self.edge and pin == OLD and (scope, NEW['version']) not in self.revoked:
                out['data']['superseded_by'] = NEW.copy()
            if self.edge and pin == NEW and (scope, OLD['version']) not in self.revoked:
                out['data']['supersedes'] = OLD.copy()
        return out

    def run(self, operation='follow_topic', **changes):
        return m.run(request(operation, **changes), self.ports)


class Tests(unittest.TestCase):
    def setUp(self):
        self.w = World()

    def success(self, result, n=0):
        self.assertEqual(result['status'], 'ok', result)
        self.assertFalse(result['native_effect'])
        self.assertTrue(result['simulation_only'])
        d = result['data']
        self.assertEqual(len(d['suggestions']), n)
        self.assertEqual(d['suggestion_count'], n)
        for k in ('access_granted', 'native_subscription', 'delivered'):
            self.assertIs(d[k], False)
        self.assertEqual(d['native_handoff_state'], 'blocked')
        return d

    def blocked(self, r, status='blocked'):
        self.assertEqual(r['status'], status, r)
        self.assertEqual(r['data'], {})
        self.assertFalse(r['native_effect'])
        self.assertTrue(r['simulation_only'])

    def follow(self):
        self.success(self.w.run())

    def test_follow_creates_one_local_intent(self):
        self.follow()
        self.assertEqual(len(self.w.records), 1)
        self.assertEqual([q['action'] for n,q in self.w.calls if n=='fixture-preferences'],
                         ['get', 'put-if-absent'])

    def test_repeat_follow_idempotent(self):
        a = self.w.run()
        b = self.w.run()
        self.assertEqual(a,b)
        self.assertEqual(len(self.w.records),1)

    def test_resolve_one_exact_change(self):
        self.follow()
        d = self.success(self.w.run('resolve_follow'),1)
        self.assertEqual(d['suggestions'][0]['previous'], OLD)
        self.assertEqual(d['suggestions'][0]['current'], NEW)

    def test_repeat_proposal_same_key_and_no_delivery(self):
        self.follow()
        a = self.w.run('propose_delivery')
        b = self.w.run('propose_delivery')
        self.assertEqual(a,b)
        d = self.success(a,1)
        self.assertEqual(d['delivery_state'],'unsupported-no-watch-profile')
        self.assertNotIn('P021',[n for n,q in self.w.calls])

    def test_resolve_without_follow(self):
        self.blocked(self.w.run('resolve_follow'))

    def test_follow_never_grants_access(self):
        self.follow()
        self.w.denied.add(('fictional-org-a','fictional-reader'))
        self.blocked(self.w.run('resolve_follow'))
        self.blocked(self.w.run('propose_delivery'))

    def test_denied_follow_no_store(self):
        self.w.denied.add(('fictional-org-a','fictional-reader'))
        self.blocked(self.w.run())
        self.assertEqual(self.w.records,{})
        self.assertNotIn('fixture-preferences',[n for n,q in self.w.calls])

    def test_revoked_successor_disappears(self):
        self.follow()
        self.success(self.w.run('resolve_follow'),1)
        self.w.revoked.add(('fictional-org-a',NEW['version']))
        a = self.success(self.w.run('resolve_follow'))
        self.assertNotIn(NEW['digest'],json.dumps(a))
        self.w.edge = False
        self.assertEqual(a,self.success(self.w.run('resolve_follow')))

    def test_revoked_anchor_disappears(self):
        self.follow()
        self.w.revoked.add(('fictional-org-a',OLD['version']))
        self.blocked(self.w.run('resolve_follow'))

    def test_independent_scopes(self):
        self.follow()
        self.blocked(self.w.run('resolve_follow',scope='fictional-org-b'))
        self.success(self.w.run(scope='fictional-org-b'))
        self.w.revoked.add(('fictional-org-a',NEW['version']))
        self.success(self.w.run('resolve_follow'))
        self.success(self.w.run('resolve_follow',scope='fictional-org-b'),1)
        self.assertEqual(len(self.w.records),2)

    def test_wrong_subject(self):
        self.follow()
        self.blocked(self.w.run('resolve_follow',subject='fictional-other'))

    def test_wrong_digest(self):
        self.blocked(self.w.run(seen_digest='c'*64))

    def test_wrong_version(self):
        self.blocked(self.w.run(seen_version='1.0.9'))

    def test_wrong_source_version(self):
        self.blocked(self.w.run(source_version='2026-12-22'))

    def test_wrong_identity_version(self):
        self.blocked(self.w.run(identity_version='0.2.0'))

    def test_unsupported_owner(self):
        self.blocked(self.w.run(owner='kor.mobile-projection'))
        self.assertFalse(self.w.calls)

    def test_conflicting_preference(self):
        self.follow()
        self.blocked(self.w.run(seen_version=NEW['version'],seen_digest=NEW['digest']))
        self.assertEqual(len(self.w.records),1)

    def test_account_remap_does_not_inherit_watch(self):
        self.follow()
        self.w.account_suffix='replacement'
        self.blocked(self.w.run('resolve_follow'))

    def test_no_successor(self):
        self.w.edge=False
        self.follow()
        self.success(self.w.run('resolve_follow'))

    def test_missing_port(self):
        for n in self.w.ports:
            with self.subTest(n=n):
                w=World()
                del w.ports[n]
                self.blocked(w.run())

    def test_malformed_input(self):
        for changes in ({'scope':'real-scope'},{'scope':1},{'seen_digest':'not-a-digest'},
                        {'permission':True},{'destination':'another-tenant'},{'topic':None}):
            with self.subTest(changes=changes):
                self.blocked(self.w.run(**changes),'rejected')
        self.assertFalse(self.w.calls)

    def test_native_mode_rejected(self):
        q=request()
        q['simulation_only']=False
        self.blocked(m.run(q,self.w.ports),'rejected')

    def test_oversized_input(self):
        self.blocked(self.w.run(topic='x'*5000),'rejected')

    def test_mismatched_correlation(self):
        self.w.override['P008']=lambda q,r:dict(r,request_id='wrong')
        self.blocked(self.w.run())

    def test_forged_native_effect(self):
        self.w.override['P009']=lambda q,r:dict(r,native_effect=True)
        self.blocked(self.w.run())

    def test_policy_unexpected_projection(self):
        def leak(q,r):
            r['data']['view']={'title':'FICTIONAL-HIDDEN'}
            return r
        self.w.override['P009']=leak
        self.blocked(self.w.run())

    def test_cross_scope_pointer(self):
        def tamper(q,r):
            r['data']['reference']['scope']='fictional-org-b'
            return r
        self.w.override['P010']=tamper
        self.blocked(self.w.run())

    def test_wrong_reference_pin(self):
        def tamper(q,r):
            r['data']['reference']['digest']='c'*64
            return r
        self.w.override['P010']=tamper
        self.blocked(self.w.run())

    def test_nonreciprocal_edge(self):
        self.follow()
        def tamper(q,r):
            if q['payload']['version']==NEW['version']:
                r['data'].pop('supersedes',None)
            return r
        self.w.override['P010']=tamper
        self.blocked(self.w.run('resolve_follow'))

    def test_same_version_changed_digest_not_successor(self):
        self.follow()
        def tamper(q,r):
            r['data']['superseded_by']={'version':OLD['version'],'digest':'c'*64}
            return r
        self.w.override['P010']=tamper
        self.blocked(self.w.run('resolve_follow'))

    def test_identity_drift_during_resolution(self):
        self.follow()
        count=0
        def drift(q,r):
            nonlocal count
            count+=1
            if count==2:r['data']['account_ref']='fictional-remapped'
            return r
        self.w.override['P008']=drift
        self.blocked(self.w.run('resolve_follow'))

    def test_revocation_during_resolution(self):
        self.follow()
        count=0
        def drift(q,r):
            nonlocal count
            if q['payload']['version']==NEW['version']:
                count+=1
                if count==1:self.w.revoked.add(('fictional-org-a',NEW['version']))
            return r
        self.w.override['P010']=drift
        self.blocked(self.w.run('resolve_follow'))

    def test_store_wrong_binding(self):
        self.w.override['fixture-preferences']=lambda q,r:dict(r,request={})
        self.blocked(self.w.run())

    def test_store_forged_record(self):
        self.follow()
        def tamper(q,r):
            r['record']['intent']['scope']='fictional-org-b'
            return r
        self.w.override['fixture-preferences']=tamper
        self.blocked(self.w.run('resolve_follow'))

    def test_exception_not_leaked(self):
        def error(q,r):
            raise RuntimeError('FICTIONAL-PRIVATE-SECRET')
        self.w.override['P009']=error
        r=self.w.run()
        self.blocked(r)
        self.assertNotIn('SECRET',json.dumps(r))

    def test_rejected_unknown_operation_preserves_correlation(self):
        q=request('unknown')
        r=m.run(q,self.w.ports)
        self.blocked(r,'rejected')
        self.assertEqual(r['operation'],q['operation'])
        self.assertEqual(r['request_id'],q['request_id'])

    def test_predecessor_pin_drift(self):
        # Patch only local in-memory expectations, never sibling files.
        pin=m.CONTRACT['predecessor_pins']['P010']
        original=pin['module_sha256']
        try:
            pin['module_sha256']='0'*64
            self.blocked(self.w.run())
        finally:pin['module_sha256']=original

    def test_newline_identifier_alias_rejected(self):
        self.blocked(self.w.run(topic='fictional-notice\n'),'rejected')
        self.assertFalse(self.w.calls)

    def test_no_delivery_even_when_untrusted_transport_is_injected(self):
        self.follow()
        def forbidden(q):
            self.fail('P021 must not be dispatched for watches')
        self.w.ports['P021']=forbidden
        self.success(self.w.run('propose_delivery'),1)

    def test_store_write_then_revocation_has_no_visible_result(self):
        def revoke(q,r):
            if q['action']=='put-if-absent':
                self.w.revoked.add(('fictional-org-a',OLD['version']))
            return r
        self.w.override['fixture-preferences']=revoke
        self.blocked(self.w.run())
        # A stale inert preference may remain, but cannot grant access.
        self.blocked(self.w.run('resolve_follow'))

    def test_policy_denied_successor_does_not_leak_hint(self):
        self.follow()
        def deny(q,r):
            if q['payload']['version']==NEW['version']:
                r.update(status='blocked',data={},issues=[dict(code='fixture-denied',message='Fictional denial')])
            return r
        self.w.override['P009']=deny
        data=self.success(self.w.run('resolve_follow'))
        self.assertNotIn(NEW['digest'],json.dumps(data))

    def test_suggestion_ids_differ_by_scope(self):
        self.follow()
        self.success(self.w.run(scope='fictional-org-b'))
        a=self.success(self.w.run('resolve_follow'),1)['suggestions'][0]
        b=self.success(self.w.run('resolve_follow',scope='fictional-org-b'),1)['suggestions'][0]
        self.assertNotEqual(a['suggestion_id'],b['suggestion_id'])

    def test_fixtures(self):
        for f in sorted((HERE/'fixtures').glob('request-*.json')):
            scenario=f.stem.removeprefix('request-')
            with self.subTest(scenario=scenario):
                world=World()
                if scenario in ('resolve_follow','propose_delivery','revoked-successor','revoked-anchor','no-change','denied-after-follow','cross-scope'):
                    self.assertEqual(world.run()['status'],'ok')
                if scenario=='revoked-successor':world.revoked.add(('fictional-org-a',NEW['version']))
                if scenario=='revoked-anchor':world.revoked.add(('fictional-org-a',OLD['version']))
                if scenario=='no-change':world.edge=False
                if scenario=='denied-after-follow':world.denied.add(('fictional-org-a','fictional-reader'))
                if scenario=='blocked':del world.ports['P010']
                if scenario=='repeated-follow':world.run()
                q=json.loads(f.read_text(encoding='utf-8'))
                exp=json.loads(f.with_name(f.name.replace('request-','result-')).read_text(encoding='utf-8'))
                self.assertEqual(m.run(q,world.ports),exp)


if __name__=='__main__':
    unittest.main()
