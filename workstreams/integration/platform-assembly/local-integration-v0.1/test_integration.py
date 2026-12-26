"""Executable acceptance and isolation checks for the local two-slice integration."""
from copy import deepcopy
import json
from pathlib import Path
import unittest
from unittest.mock import patch
import integration as i

HERE = Path(__file__).resolve().parent

class SliceTests(unittest.TestCase):
    def test_exact_regression_and_real_edges(self):
        actual = i.exercise()
        expected = json.loads((HERE/'expected-evidence.json').read_text(encoding='utf-8'))
        self.assertEqual(actual, expected)
        self.assertEqual(len(actual['routed_modules']), 11)
        self.assertEqual({(r['consumer'],r['provider']) for r in actual['successful_real_edges']}, {(a,b) for a,providers in i.ROUTES.items() for b in providers})
        self.assertTrue(all(r['call_count']>0 for r in actual['successful_real_edges']))
        self.assertFalse(actual['native_qualified'])
        self.assertEqual(actual['notice_rehearsal']['after_revocation'], 0)

    def test_registry_idempotent_and_spatial_isolation(self):
        r=i.LocalRehearsal()
        initial=r.admit(i.SCOPE); again=r.admit(i.SCOPE)
        self.assertEqual(initial['status'],'ok'); self.assertFalse(initial['data']['idempotent']);self.assertTrue(again['data']['idempotent'])
        self.assertFalse(initial['data']['owner_admitted'])
        p={'scope':i.OTHER,**r.pin}
        q=i.envelope('P001','resolve_revision',p,'scope-check')
        missing=r.call('P001',q)
        self.assertNotEqual(missing['status'],'ok');self.assertEqual(missing['data'],{})
        self.assertEqual(r.admit(i.OTHER)['status'],'ok')
        self.assertEqual(r.call('P001',q)['data']['scope'],i.OTHER)
        # New session does not inherit the first store.
        self.assertEqual(i.LocalRehearsal().call('P001',q)['data'],{})

    def test_two_contexts_remain_independent(self):
        r=i.LocalRehearsal(); r.admit(i.SCOPE); r.admit(i.OTHER)
        q=r.composition((i.SCOPE,i.OTHER)); result=r.call('P004',q)
        self.assertEqual(result['status'],'ok',result)
        contexts=result['data']['plan']['contexts']; self.assertEqual(len(contexts),2)
        self.assertFalse(result['data']['plan']['cross_scope_data_access'])
        self.assertNotEqual(contexts[0]['model_preview']['worlds'][0]['candidate_world_key'],contexts[1]['model_preview']['worlds'][0]['candidate_world_key'])
        self.assertNotEqual(contexts[0]['model_preview']['parameters'],contexts[1]['model_preview']['parameters'])
        q['payload']['assembly']['contexts'].reverse()
        self.assertEqual(r.call('P004',q)['data'],result['data'])
        r.denied.add(i.OTHER)
        denied=r.call('P004',q)
        self.assertNotEqual(denied['status'],'ok'); self.assertEqual(denied['data'],{})

    def test_missing_real_edge_does_not_fall_back(self):
        r=i.LocalRehearsal();r.disabled_edges.add(('P001','P015'))
        result=r.admit(i.SCOPE)
        self.assertNotEqual(result['status'],'ok');self.assertEqual(result['data'],{})
        self.assertFalse(any(e['provider']=='P015' for e in r.trace))
        r.disabled_edges.clear();self.assertEqual(r.admit(i.SCOPE)['status'],'ok')
        r.disabled_edges.add(('P004','P003'))
        broken=r.call('P004',r.composition())
        self.assertNotEqual(broken['status'],'ok'); self.assertEqual(broken['data'],{})

    def test_wrong_form_pin_blocks_actual_parameters(self):
        r=i.LocalRehearsal();r.admit(i.SCOPE);q=r.composition()
        q['payload']['assembly']['contexts'][0]['forms']['recipe']['schema_digest']='0'*64
        result=r.call('P004',q)
        self.assertNotEqual(result['status'],'ok');self.assertEqual(result['data'],{})
        self.assertTrue(any(e['provider']=='P005' and e['status']!='ok' for e in r.trace))

    def test_compiler_rejects_stale_composition_and_rehearsal_pins(self):
        r=i.LocalRehearsal();p=r.prepare()
        for mode in ('plan','rehearsal'):
            q=deepcopy(p)
            if mode=='plan': q['expected_plan_sha256']='0'*64
            else: q['rehearsals'][0]['expected_plan_sha256']='0'*64
            a=r.call('P006',i.envelope('P006','compile_candidate',q,'stale-'+mode))
            self.assertNotEqual(a['status'],'ok');self.assertEqual(a['data'],{})

    def test_replay_evidence_drift_and_scope_revocation(self):
        r=i.LocalRehearsal();r.admit(i.SCOPE)
        q=deepcopy(r.replay_requests[0]); q['payload']['completed'][0]['evidence_sha256']='0'*64
        a=r.call('P019',q);self.assertNotEqual(a['status'],'ok');self.assertEqual(a['data'],{})
        r.revoke_after.add('P019')
        b=r.call('P019',r.replay_requests[0]);self.assertEqual(b['status'],'blocked');self.assertEqual(b['data'],{})

    def test_identity_policy_actual_revocation_and_projection(self):
        r=i.LocalRehearsal();q=r.policy_request()
        self.assertEqual(r.call('P009',q)['data']['view'],{'title':'Fictional draft','state':'draft'})
        r.revoke_after.add('P009'); a=r.call('P009',q)
        self.assertEqual(a['status'],'blocked');self.assertEqual(a['data'],{})
        self.assertNotIn('PRIVATE-SECRET',json.dumps(a))
        r.revoke_after.clear();r.denied.add(i.CIVIC['scope'])
        b=r.call('P009',q);self.assertEqual(b['status'],'blocked');self.assertEqual(b['data'],{})

    def test_publication_revocation_does_not_leak_new_pointer(self):
        r=i.LocalRehearsal(); r.notice_rehearsal()
        a=r.call('P010',r.publication_request('get_revision',0));self.assertEqual(a['status'],'ok')
        self.assertNotIn('superseded_by',a['data'])
        b=r.call('P010',r.publication_request('get_revision',1));self.assertEqual(b['status'],'blocked');self.assertEqual(b['data'],{})
        self.assertEqual(len(r.preferences),1)
        r.denied.add(i.CIVIC['scope']);c=r.call('P011',r.watch_request('resolve_follow'));self.assertEqual(c['status'],'blocked');self.assertEqual(c['data'],{})

    def test_no_unreviewed_routing_and_live_requests_rejected(self):
        r=i.LocalRehearsal()
        with self.assertRaises(ValueError):r.load('P024')
        with self.assertRaises(ValueError):r.call('P003',i.envelope('P003','resolve_graph',{},'unavailable'),parent='P015')
        from jsonschema import ValidationError
        q=r.composition(); q['simulation_only']=False
        with self.assertRaises(ValidationError):r.call('P004',q)

    def test_module_pin_mismatch_refused_before_execution(self):
        original=i.PINS['modules']['P006']['module.py']
        with patch.dict(i.PINS['modules']['P006'],{'module.py':'0'*64}):
            with self.assertRaises(ValueError): i.LocalRehearsal()
        self.assertEqual(i.PINS['modules']['P006']['module.py'],original)

if __name__=='__main__': unittest.main(verbosity=2)
