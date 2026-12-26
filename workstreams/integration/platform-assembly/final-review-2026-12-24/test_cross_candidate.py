"""Reviewed local fixture integration, never an owner adapter."""
import json,copy,hashlib,importlib.util,unittest,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[3]
PINS=json.loads((HERE/'approved-test-pins.json').read_text())
def load(p):return json.loads(p.read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def module(slug):
    path=ROOT/'workstreams/platform'/slug
    for f in ('module.py','contract.json'):assert sha(path/f)==PINS[slug][f]
    spec=importlib.util.spec_from_file_location('reviewed_'+slug.replace('-','_'),path/'module.py')
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m
def fixture(slug):return load(ROOT/'workstreams/platform'/slug/'fixtures/registry.json')
def request(slug,name):return load(ROOT/'workstreams/platform'/slug/'fixtures'/('request-'+name+'.json'))
def observer(db,override=None):
    def factory(port):
        def call(q):
            d=next((copy.deepcopy(r['data']) for r in db['rows'] if r['port']==port and r['lookup']==q['lookup'] and q['binding']['subject']==db['subject']),{})
            if override:d=override(port,q,d)
            return {'request':copy.deepcopy(q),'fixture_only':True,'data':d}
        return call
    return factory
class CrossCandidate(unittest.TestCase):
    def setUp(self):
        self.a=module('semantic-alignment');self.b=module('reconciliation');self.view=module('personal-view')
    def compare(self,mode):
        a=fixture('semantic-alignment');b=fixture('reconciliation')
        req=request('semantic-alignment','resolve')
        left,right=req['payload']['left'],req['payload']['right']
        claim_records=[r for r in b['rows'] if r['port']=='fixture-claim' and r['lookup']['ref']['version']=='0.1.0']
        for rec,sub in zip(claim_records,[left,right]):
            rec['data']['subject_ref']=sub
            b['rows'].append({'port':'P015','lookup':{'ref':sub},'data':{'ref':sub,'available':True,'revoked':False,'native_verified':False}})
            for phase in ('before','after'):b['rows'].append({'port':'P009','lookup':{'ref':sub,'phase':phase},'data':{'allowed':True,'revoked':False,'native_authority':False}})
        def alter(n,q,d):
            if n=='fixture-mapping':d['state']='owner-confirmed-fixture' if mode=='confirmed' else 'ambiguous'
            if n=='P009' and mode=='denied':d['allowed']=False
            return d
        aports={n:observer(a,alter)(n) for n in self.a.C['ports']}
        bports={n:observer(b)(n) for n in self.b.C['ports']}
        used=[]
        def align(q):
            assert q['lookup']=={'left':left,'right':right}
            sub=copy.deepcopy(req)
            sub['request_id']='alignment-'+q['binding']['request_id']
            sub['payload']['left']=q['lookup']['left'];sub['payload']['right']=q['lookup']['right']
            result=self.a.run(sub,aports)
            assert not result['native_effect'];used.append(result)
            d=result['data']
            relation=d.get('resolution','undecided')
            if relation not in ('same-exact-reference','fixture-confirmed-reference'):relation='undecided'
            return {'request':copy.deepcopy(q),'fixture_only':True,'data':{'left':left,'right':right,'relation':relation,'native_confirmed':False}}
        bports['P016']=align
        result=self.b.run(request('reconciliation','compare'),bports)
        self.assertTrue(used);self.assertFalse(result['native_effect']);self.assertFalse(result['data']['truth_asserted'])
        return result
    def test_confirmed_fixture_mapping_conflict(self):
        d=self.compare('confirmed')['data'];self.assertEqual(d['relation'],'direct-conflict');self.assertEqual([c['value'] for c in d['claims']],[10,15])
        self.assertNotEqual(d['claims'][0]['subject_ref']['namespace'],d['claims'][1]['subject_ref']['namespace'])
    def test_ambiguous_mapping_not_assessed(self):
        d=self.compare('ambiguous')['data'];self.assertEqual(d['relation'],'NOT_ASSESSED');self.assertEqual(d['claims'],[])
    def test_denied_mapping_not_assessed(self):
        d=self.compare('denied')['data'];self.assertEqual(d['relation'],'NOT_ASSESSED');self.assertEqual(d['claims'],[])
    def test_view_scope_and_return(self):
        db=fixture('personal-view');p={n:observer(db)(n) for n in self.view.C['ports']}
        d=self.view.run(request('personal-view','filter'),p)['data'];self.assertFalse(d['route_executed'])
        self.assertEqual(len(d['groups']),1);self.assertEqual(d['groups'][0]['scope'],'fictional-beta')
        for row in d['groups'][0]['destinations']:
            self.assertEqual(row['return_scope'],'fictional-beta');self.assertIsNone(row['draft_ref'])
    def test_revoked_route_hidden(self):
        db=fixture('personal-view')
        def revoke(n,q,d):
            if n=='P009' and q['lookup']['phase']=='after':d['revoked']=True
            return d
        p={n:observer(db,revoke)(n) for n in self.view.C['ports']}
        d=self.view.run(request('personal-view','build'),p)['data'];self.assertEqual(d['groups'],[])
    def test_p009_exact_owner_fixture_not_route_authority(self):
        # Execute the installed candidate's independently fixed policy fixture.
        # Its exact authorized projection is title/state, not a destination/return-point grant.
        path=ROOT/'workstreams/platform/access-policy'
        m=module('access-policy')
        for f in ('tests/test_module.py','fixtures/fictional-policy-scenario.json'):self.assertEqual(sha(path/f),PINS['access-policy'][f])
        spec=importlib.util.spec_from_file_location('approved_policy_fixture',path/'tests/test_module.py')
        t=importlib.util.module_from_spec(spec);spec.loader.exec_module(t)
        result=m.run(t.request(),t.FictionalPorts().ports)
        self.assertEqual(result['status'],'ok');self.assertIs(result['data']['native_action_approved'],False)
        self.assertNotIn('route_key',result['data']['view']);self.assertNotIn('return_key',result['data']['view'])
        # A route facade cannot reinterpret this projection as route permission.
        db=fixture('personal-view')
        def restrict(n,q,d):
            if n=='P009':d['allowed']=False
            return d
        p={n:observer(db,restrict)(n) for n in self.view.C['ports']}
        self.assertEqual(self.view.run(request('personal-view','build'),p)['data']['groups'],[])
if __name__=='__main__':unittest.main(verbosity=2)
