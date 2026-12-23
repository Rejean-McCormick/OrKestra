"""Executable tests for I005 staged fixture only, not an owner gate."""
import copy
import json
import unittest
from local_projection_fixture import FictionalSession, cases

class StagingProjectionTests(unittest.TestCase):
    def assert_safe(self,result):
        self.assertFalse(result['native_effect'])
        self.assertTrue(result['simulation_only'])
        self.assertFalse(result['owner_approval'])
        self.assertEqual(result['gate_status'],'blocked-prerequisites')
        self.assertNotIn('secret-',json.dumps(result))
        self.assertNotIn('private-school',json.dumps(result))
        self.assertIsNone(result['comparison']['truth_verdict'])
        self.assertFalse(result['view']['data']['route_executed'])
    def test_contrasting_claims_preserved_with_exact_versions(self):
        s=FictionalSession();r=s.run();self.assert_safe(r)
        self.assertEqual(r['comparison']['relation'],'direct-conflict-candidate')
        self.assertEqual(r['comparison']['left'],s.claims[s.keys[0]])
        self.assertEqual(r['comparison']['right'],s.claims[s.keys[1]])
        self.assertEqual([r['comparison'][i]['evidence']['version'] for i in ('left','right')],['1.0.0','2.0.0'])
        self.assertEqual([r['comparison'][i]['value'] for i in ('left','right')],['morning','evening'])
        destinations=r['view']['data']['groups'][0]['destinations']
        self.assertEqual([d['id'] for d in destinations],['notice-v1','notice-v2'])
        self.assertEqual([d['return_point'] for d in destinations],['notice-list','notice-list'])
        self.assertEqual(s.compare_dispatches,1)
    def test_revocation_rechecked_hides_all_denied_metadata(self):
        s=FictionalSession();s.run()
        s.grants[s.keys[1]]=False;r=s.run();self.assert_safe(r)
        self.assertNotIn('notice-v2',json.dumps(r));self.assertNotIn('evening',json.dumps(r))
        self.assertEqual(r['comparison'],{'status':'unavailable','relation':'NOT_ASSESSED','truth_verdict':None})
        self.assertEqual(s.compare_dispatches,1)
    def test_separate_claim_read_denial(self):
        s=FictionalSession();s.claim_grants[s.keys[1]]=False;r=s.run();self.assert_safe(r)
        self.assertIn('notice-v2',json.dumps(r)) # Route metadata separately authorized.
        self.assertNotIn('evening',json.dumps(r))
        self.assertNotIn(s.claims[s.keys[1]]['evidence']['digest'],json.dumps(r))
        self.assertEqual(s.compare_dispatches,0)
        self.assertEqual(r['comparison']['status'],'unavailable')
    def test_wrong_version_and_expiry(self):
        for attr in ('wrong_versions','expired'):
            with self.subTest(attr=attr):
                s=FictionalSession();getattr(s,attr).add(s.keys[1])
                r=s.run();self.assert_safe(r);self.assertNotIn('notice-v2',json.dumps(r))
                self.assertEqual(s.compare_dispatches,0)
    def test_unsupported_identity_not_assessed(self):
        s=FictionalSession(unsupported=True);r=s.run();self.assert_safe(r)
        self.assertEqual(r['comparison']['status'],'candidate')
        self.assertEqual(r['comparison']['relation'],'NOT_ASSESSED')
        self.assertNotEqual(r['comparison']['left']['subject']['namespace'],r['comparison']['right']['subject']['namespace'])
        self.assertEqual(s.compare_dispatches,1)
    def test_forged_route_cannot_unlock_claims(self):
        s=FictionalSession();s.view_request['payload']['destinations'][1]['owner_ref']='forged'
        r=s.run();self.assert_safe(r);self.assertNotIn('forged',json.dumps(r))
        self.assertEqual(s.compare_dispatches,0)
    def test_deterministic_fixture(self):
        self.assertEqual(cases(),cases())

if __name__=='__main__':unittest.main()
