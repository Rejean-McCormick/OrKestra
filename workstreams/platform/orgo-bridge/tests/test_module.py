from copy import deepcopy
from pathlib import Path
import importlib.util
import json
import unittest
from fixture_ports import World, request, digest

HERE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('p020_candidate', HERE / 'module.py')
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


class HandoffTests(unittest.TestCase):
    def setUp(self):
        self.w = World()
        self.ports = self.w.ports()

    def run_op(self, op='prepare_handoff', **kwargs):
        return m.run(request(op, **kwargs), self.ports)

    def assert_ok(self, r):
        self.assertEqual(r['status'], 'ok', r)
        self.assertFalse(r['native_effect'])
        self.assertTrue(r['simulation_only'])
        self.assertEqual(r['data']['native_handoff_state'], 'blocked')
        return r['data']

    def assert_block(self, r, code=None):
        self.assertEqual(r['status'], 'blocked', r)
        self.assertEqual(r['data'], {})
        if code:
            self.assertEqual(r['issues'][0]['code'], code)

    def prepare(self):
        return self.assert_ok(self.run_op())

    def mutate(self, port, fn):
        old = self.ports[port]
        self.ports[port] = lambda q: fn(q, old(q))

    def test_prepare_and_replay(self):
        a = self.prepare()
        b = self.assert_ok(self.run_op(rid='fictional-replay'))
        self.assertFalse(a['idempotent'])
        self.assertTrue(b['idempotent'])
        self.assertEqual(a['intent_key'], b['intent_key'])
        self.assertEqual(self.w.cas_writes, 1)
        self.assertFalse(a['executed'])

    def test_scope_independent(self):
        a = self.prepare()
        b = self.assert_ok(self.run_op(scope='fictional-org-b'))
        self.assertNotEqual(a['intent_key'], b['intent_key'])
        self.assertEqual(len(self.w.rows), 2)

    def test_changed_intent_conflict(self):
        self.prepare()
        q = request()
        d = q['payload']['delivery']
        d['data']['decision_revision'] = 'fictional-different'
        d['intent']['data_digest'] = digest(d['data'])
        self.assert_block(m.run(q, self.ports), 'intent-conflict')
        self.assertEqual(self.w.cas_writes, 1)

    def test_unknown_then_accepted_then_reconciled(self):
        self.prepare()
        for mode, state, effect in [('unknown','unknown','unknown'),('accepted','accepted','unknown'),
                                    ('recorded','succeeded','recorded'),('rejected','rejected','not-executed')]:
            self.w.mode = mode
            a = self.assert_ok(self.run_op('track_receipt'))
            self.assertEqual((a['state'],a['effect_state']), (state,effect))
            self.assertTrue(a['owner_reconciliation_required'])
            self.assertFalse(a['retry_allowed'])
        self.assertEqual(self.w.cas_writes, 1)
        self.assertNotIn('retry_intent',[c[1] for c in self.w.calls])

    def test_link_and_replay(self):
        self.prepare(); self.w.mode = 'recorded'
        a = self.assert_ok(self.run_op('link_task'))
        b = self.assert_ok(self.run_op('link_task', rid='fictional-repeat-link'))
        self.assertTrue(a['design_link_only'])
        self.assertFalse(a['idempotent'])
        self.assertTrue(b['idempotent'])
        self.assertEqual(a['task_ref'], b['task_ref'])
        self.assertEqual(self.w.cas_writes, 2)
        self.assertEqual(len(self.w.rows), 1)

    def test_unknown_link_blocked(self):
        self.prepare()
        for mode in ('unknown','accepted','rejected'):
            self.w.mode = mode
            self.assert_block(self.run_op('link_task'), 'receipt-unresolved')
        self.assertEqual(self.w.cas_writes, 1)

    def test_no_cached_link_after_revocation(self):
        self.prepare(); self.w.mode='recorded'
        self.assert_ok(self.run_op('link_task'))
        self.w.deny.add('fictional-task-001')
        self.assert_block(self.run_op('link_task'), 'dependency-rejected')
        self.w.deny.clear(); self.w.mode='unknown'
        self.assert_block(self.run_op('link_task'), 'receipt-unresolved')

    def test_conflicting_link(self):
        self.prepare(); self.w.mode='recorded'
        self.assert_ok(self.run_op('link_task'))
        def change(q,r):
            r['task_ref']['id']='fictional-other-task'
            return r
        self.mutate('fixture-owner-observation', change)
        self.assert_block(self.run_op('link_task'), 'link-conflict')

    def test_unknown_without_reservation(self):
        self.assert_block(self.run_op('track_receipt'), 'proposal-unavailable')

    def test_scope_denied_before_journal(self):
        self.w.deny.add('fictional-org-a')
        self.assert_block(self.run_op(), 'dependency-rejected')
        self.assertFalse(any(c[0]=='journal' for c in self.w.calls))

    def test_cross_scope(self):
        q=request(); q['payload']['rehearsal']['scope']='fictional-org-b'
        self.assert_block(m.run(q,self.ports),'scope-unavailable')
        self.assertEqual(self.w.calls, [])

    def test_wrong_source_version(self):
        q=request();q['payload']['delivery']['source_version']='2026-12-22'
        self.assert_block(m.run(q,self.ports),'source-version-unresolved')

    def test_wrong_version_profile(self):
        q=request();q['payload']['delivery']['profile']['version']='1.1.0'
        self.assert_block(m.run(q,self.ports),'profile-unresolved')

    def test_external_blocked(self):
        q=request();q['payload']['delivery']['profile']['external']=True
        self.assert_block(m.run(q,self.ports),'profile-unresolved')

    def test_missing_dependencies(self):
        for port in self.ports:
            if port=='fixture-owner-observation': continue
            subset={k:v for k,v in self.ports.items() if k!=port}
            self.assert_block(m.run(request(),subset))
        self.assertEqual(self.w.cas_writes,0)

    def test_wrong_plan_digest(self):
        q=request();q['payload']['plan_sha256']='a'*64
        self.assert_block(m.run(q,self.ports),'plan-pin-mismatch')

    def test_forged_native_result(self):
        self.mutate('P021',lambda q,r:{**r,'native_effect':True})
        self.assert_block(self.run_op(),'dependency-unavailable')
        self.assertEqual(self.w.cas_writes,0)

    def test_wrong_child_correlation(self):
        self.mutate('P019',lambda q,r:{**r,'request_id':'wrong'})
        self.assert_block(self.run_op(),'dependency-mismatch')

    def test_wrong_delivery_key(self):
        def alter(q,r):
            r['data']['candidate_envelope']['idempotency_key']='a'*64
            return r
        self.mutate('P021',alter)
        self.assert_block(self.run_op(),'dependency-mismatch')

    def test_policy_revoke_between_preflight_and_cas(self):
        def change(q,r):
            self.w.deny.add('fictional-org-a')
            return r
        self.mutate('fixture-journal', change)
        self.assert_block(self.run_op(),'dependency-rejected')
        self.assertEqual(self.w.cas_writes,0)

    def test_owner_observation_changes(self):
        self.prepare();self.w.mode='accepted'
        n=0
        def change(q,r):
            nonlocal n
            n+=1
            if n==2:r['epoch']+=1
            return r
        self.mutate('fixture-owner-observation',change)
        self.assert_block(self.run_op('track_receipt'),'owner-observation-changed')

    def test_missing_owner_observation(self):
        self.prepare();del self.ports['fixture-owner-observation']
        self.assert_block(self.run_op('track_receipt'),'owner-observation-unavailable')

    def test_owner_result_unavailable(self):
        self.prepare();self.w.mode='unavailable'
        self.assert_block(self.run_op('track_receipt'),'owner-observation-unavailable')

    def test_cross_scope_owner_pointer(self):
        self.prepare();self.w.mode='recorded'
        def change(q,r):
            r['task_ref']['scope']='fictional-org-b';return r
        self.mutate('fixture-owner-observation',change)
        self.assert_block(self.run_op('link_task'),'scope-unavailable')

    def test_wrong_receipt_ref(self):
        self.prepare();self.w.mode='accepted'
        def change(q,r):
            r['receipt_ref']['digest']='a'*64;return r
        self.mutate('fixture-owner-observation',change)
        self.assert_block(self.run_op('track_receipt'),'dependency-rejected')

    def test_owner_unknown_with_pointer_rejected(self):
        self.prepare()
        def change(q,r):
            r['receipt_ref']={'id':'fictional-spoof','digest':'a'*64};return r
        self.mutate('fixture-owner-observation',change)
        self.assert_block(self.run_op('track_receipt'),'receipt-mismatch')

    def test_cas_conflict(self):
        previous=self.ports['fixture-journal']
        def cas(q):
            if q['action']=='compare-and-set':
                return {**previous({'action':'snapshot','partition':q['partition'],'fixture_only':True}),'applied':False}
            return previous(q)
        self.ports['fixture-journal']=cas
        self.assert_block(self.run_op(),'journal-conflict')
        self.assertEqual(self.w.cas_writes,0)

    def test_payload_extra_native_data_rejected(self):
        q=request();q['payload']['receipt_ref']={'id':'fictional-forged'}
        self.assertEqual(m.run(q,self.ports)['status'],'rejected')
        q=request();q['simulation_only']=False
        self.assertEqual(m.run(q,self.ports)['status'],'rejected')
        q=request();q['payload']['delivery']['data']['effective_at']='2026-12-24T00:00:00Z'
        self.assertEqual(m.run(q,self.ports)['status'],'rejected')

    def test_malformed_cycle(self):
        q=request();q['payload']['cycle']=q
        self.assertEqual(m.run(q,self.ports)['status'],'rejected')

    def test_concurrent_reservation(self):
        from concurrent.futures import ThreadPoolExecutor
        from threading import Barrier
        barrier=Barrier(2)
        previous=self.ports['fixture-journal']
        def race(q):
            r=previous(q)
            if q['action']=='snapshot':
                barrier.wait(timeout=3)
            return r
        self.ports['fixture-journal']=race
        with ThreadPoolExecutor(max_workers=2) as pool:
            results=list(pool.map(lambda n:self.run_op(rid=f'fictional-concurrent-{n}'),range(2)))
        self.assertEqual(sorted(r['status'] for r in results),['blocked','ok'])
        self.assertEqual(self.w.cas_writes,1)
        self.assertEqual(len(self.w.rows),1)
        self.ports['fixture-journal']=previous
        self.assertTrue(self.assert_ok(self.run_op())['idempotent'])

    def test_authority_deny_before_journal(self):
        self.mutate('fixture-authority',lambda q,r:{**r,'allowed':False})
        self.assert_block(self.run_op(),'fixture-policy-unavailable')
        self.assertFalse(any(c[0]=='journal' for c in self.w.calls))

    def test_identity_role_mismatch(self):
        def change(q,r):
            r['data']['proposal']['functional_role']='reviewer'
            return r
        self.mutate('P008',change)
        self.assert_block(self.run_op(),'scope-unavailable')

    def test_correlated_fixture_pairs(self):
        cases=json.loads((HERE/'fixtures/fixture-cases.json').read_text())
        for c in cases:
            w=World(c['mode']);ports=w.ports()
            if c['prepare']:
                self.assert_ok(m.run(request(),ports))
            if c.get('link'):
                self.assert_ok(m.run(request('link_task'),ports))
            if c.get('deny'):
                w.deny.add('fictional-org-a')
            if c.get('remove'):
                del ports[c['remove']]
            q=json.loads((HERE/'fixtures'/c['request']).read_text())
            expected=json.loads((HERE/'fixtures'/c['result']).read_text())
            self.assertEqual(m.run(q,ports),expected,c['request'])


if __name__=='__main__':
    unittest.main()
