"""Explicit fictional fixture doubles; no sibling code imports or execution."""
import copy
import importlib.util
import json
from pathlib import Path
import unittest
from unittest.mock import patch

DIR=Path(__file__).resolve().parents[1]
ROOT=DIR.parents[2]
spec=importlib.util.spec_from_file_location('p013_module',DIR/'module.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
def load(p):return json.loads(p.read_text(encoding='utf-8'))
F=load(DIR/'fixtures/fixture-ports.json')
for key in ('graph_fixture','graph_result_fixture'):
    assert m.sha256((ROOT/F[key]).read_bytes()).hexdigest()==F[key+'_sha256']
GQ=load(ROOT/F['graph_fixture'])['payload']
GR=load(ROOT/F['graph_result_fixture'])['data']
RECIPE=next(n['pin'] for n in GQ['nodes'] if n['id']==F['node'])
BASE={k:F[k] for k in ('scope','principal','role','identity_version','dossier_id')}
OLD,NEW,SUB=(F[k] for k in ('old_reference','new_reference','subject_reference'))

def request(op,**p):
    return m.envelope('dossiers',op,'fictional-'+op,{**BASE,**p})
def response(q,data):
    return {**{k:q[k] for k in ('operation','request_id','workstream')},'format':'orkestra.workstream-result/1.0',
            'simulation_only':True,'native_effect':False,'status':'ok','issues':[],'data':data}

class Fixture:
    def __init__(self):
        self.store={}; self.deny=False; self.denied_refs=set(); self.denied_events=set()
        self.stale=set();self.rights=True;self.admission=True;self.graph_admission=True
        self.lineage=True;self.fail_store=False;self.calls=[]
        self.ports={'fixture-policy':self.policy,'fixture-review':self.review,'fixture-graph':self.graph,
                    'fixture-store':self.storage,'P015':self.provenance,'P010':self.publication,'P003':self.graph_dep}
    def ack(self,q,**fields):return {**m.FIX,'query':q,**fields}
    def policy(self,q):
        self.calls.append(('policy',q))
        return self.ack(q,allowed=not self.deny and q['event_sha256'] not in self.denied_events,revoked=False)
    def review(self,q):
        self.calls.append(('review',q))
        ref=q['reference']
        return self.ack(q,allowed=ref['digest'] not in self.denied_refs,revoked=False,
                        rights='reference_only' if self.rights else 'unresolved',review_eligible=self.admission,
                        freshness='stale' if ref['digest'] in self.stale else 'current')
    def graph(self,q):
        p=copy.deepcopy(GQ);p['scope']=q['scope']
        return self.ack(q,allowed=True,revoked=False,review_eligible=self.graph_admission,graph_request=p)
    def graph_dep(self,q):
        data=copy.deepcopy(GR);data['scope']=q['payload']['scope']
        data['graph_sha256']=m.fp({k:v for k,v in data.items() if k!='graph_sha256'})
        return response(q,data)
    def provenance(self,q):
        p=q['payload']
        return response(q,dict(reference=p['reference'],evidence_level='pinned-catalogue-member-reference-only'))
    def publication(self,q):
        p=q['payload'];ref={k:p[k] for k in ('scope','owner','ref','version','digest')}
        data=dict(reference=ref,native_handoff_state='blocked',native_qualification='unresolved')
        if self.lineage and p['digest']==OLD['digest']:data['superseded_by']=m.pin(NEW)
        if self.lineage and p['digest']==NEW['digest']:data['supersedes']=m.pin(OLD)
        return response(q,data)
    def storage(self,q):
        self.calls.append(('store',q))
        key=(q['scope'],q['dossier_id']); rows=copy.deepcopy(self.store.get(key,[]))
        if q['action']=='compare_and_swap':
            if self.fail_store or q['expected_token']!=m.fp(rows):
                return self.ack(q,accepted=False,rows=rows,token=m.fp(rows))
            rows=copy.deepcopy(q['rows']);self.store[key]=rows
        return self.ack(q,accepted=True,rows=rows,token=m.fp(rows))
    def run(self,q):return m.run(q,self.ports)
    def create(self,**p):return self.run(request('create_candidate',recipe=RECIPE,reference=OLD,**p))
    def revise(self,prior,reason='correction',ref=NEW,**p):
        e=prior['data'].get('candidate',prior['data'].get('revision',prior['data'].get('link_proposal')))
        return self.run(request('revise_dossier',expected_revision=e['revision'],expected_digest=m.fp(e),reason=reason,reference=ref,**p))
    def link(self,prior,**p):
        e=prior['data']['candidate']
        return self.run(request('link_subject',expected_revision=e['revision'],expected_digest=m.fp(e),subject=SUB,**p))

class TestDossiers(unittest.TestCase):
    def setUp(self):self.f=Fixture()
    def ok(self,r):
        self.assertEqual(r['status'],'ok',r);self.assertIs(r['native_effect'],False)
        self.assertIs(r['data']['operational_case'],False);return r['data']
    def no(self,r,status=None,code=None):
        self.assertNotEqual(r['status'],'ok',r);self.assertEqual(r['data'],{})
        self.assertIs(r['native_effect'],False)
        if status:self.assertEqual(r['status'],status,r)
        if code:self.assertEqual(r['issues'][0]['code'],code,r)
    def test_create(self):
        d=self.ok(self.f.create());self.assertEqual(d['candidate']['review'],'pending')
        self.assertFalse(d['idempotent']);self.assertEqual(d['revision_sha256'],m.fp(d['candidate']))
    def test_replay(self):
        self.f.create();self.assertTrue(self.ok(self.f.create())['idempotent'])
        self.assertEqual(len(next(iter(self.f.store.values()))),1)
    def test_correction(self):
        a=self.f.create(); b=self.ok(self.f.revise(a))
        self.assertEqual(b['revision']['kind'],'correction');self.assertEqual(b['revision']['reference'],NEW)
        self.assertEqual(next(iter(self.f.store.values()))[0]['event'],a['data']['candidate'])
    def test_stale_distinct(self):
        a=self.f.create();self.f.stale.add(OLD['digest'])
        b=self.ok(self.f.revise(a,'stale',OLD))
        self.assertEqual(b['revision']['reference'],OLD);self.assertEqual(b['revision']['review'],'stale-review')
    def test_stale_without_evidence(self):
        a=self.f.create();self.no(self.f.revise(a,'stale',OLD),'blocked','source-stale')
    def test_stale_not_correction(self):
        a=self.f.create();self.f.stale.add(OLD['digest'])
        self.no(self.f.revise(a,'stale',NEW),'rejected')
    def test_link(self):
        a=self.f.create();b=self.ok(self.f.link(a))
        self.assertEqual(b['link_proposal']['subject'],SUB);self.assertEqual(b['link_proposal']['review'],'subject-review')
    def test_unauthorized_link(self):
        a=self.f.create();self.f.denied_refs.add(SUB['digest']);self.no(self.f.link(a),'blocked')
    def test_timeline(self):
        a=self.f.create();self.f.revise(a)
        t=self.ok(self.f.run(request('timeline')))['timeline']
        self.assertEqual([x['kind'] for x in t],['created','correction'])
        self.assertTrue(all('revision' not in x and 'command_sha256' not in x for x in t))
    def test_hidden_reference(self):
        a=self.f.create();self.f.revise(a);self.f.denied_refs.add(OLD['digest'])
        t=self.ok(self.f.run(request('timeline')))['timeline']
        self.assertEqual(len(t),1);self.assertNotIn(OLD['digest'],json.dumps(t))
    def test_denied_event(self):
        a=self.f.create();self.f.revise(a);self.f.denied_events.add(m.fp(a['data']['candidate']))
        self.assertEqual(len(self.ok(self.f.run(request('timeline')))['timeline']),1)
    def test_hidden_subject(self):
        a=self.f.create();self.f.link(a);self.f.denied_refs.add(SUB['digest'])
        t=self.ok(self.f.run(request('timeline')))['timeline']
        self.assertEqual(len(t),1);self.assertNotIn(SUB['ref'],json.dumps(t))
    def test_independent_scope(self):
        self.f.create();self.f.create(scope='fictional-other')
        self.assertEqual(len(self.f.store),2);self.assertEqual(self.ok(self.f.run(request('timeline',scope='fictional-other')))['timeline'][0]['scope'],'fictional-other')
    def test_absent_scope(self):
        self.f.create();self.assertEqual(self.ok(self.f.run(request('timeline',scope='fictional-other')))['timeline'],[])
    def test_policy_before_store(self):
        self.f.deny=True;self.no(self.f.create(),'blocked','scope-unavailable')
        self.assertEqual([x[0] for x in self.f.calls],['policy'])
    def test_rights(self):
        self.f.rights=False;self.no(self.f.create(),'blocked','rights-unresolved')
    def test_admission(self):
        self.f.admission=False;self.no(self.f.create(),'blocked','admission-unresolved')
    def test_graph_admission(self):
        self.f.graph_admission=False;self.no(self.f.create(),'blocked','admission-unresolved')
    def test_wrong_recipe(self):
        self.no(self.f.run(request('create_candidate',recipe={**RECIPE,'recipe_id':'fictional-absent'},reference=OLD)),'blocked')
    def test_wrong_base_digest(self):
        a=self.f.create();self.no(self.f.run(request('revise_dossier',expected_revision=1,expected_digest='0'*64,reason='correction',reference=NEW)),'rejected','revision-conflict')
    def test_wrong_base_version(self):
        a=self.f.create();self.no(self.f.run(request('revise_dossier',expected_revision=2,expected_digest=a['data']['revision_sha256'],reason='correction',reference=NEW)),'rejected')
    def test_lineage_missing(self):
        a=self.f.create();self.f.lineage=False;self.no(self.f.revise(a),'blocked','lineage-unresolved')
    def test_wrong_owner(self):
        self.no(self.f.run(request('create_candidate',recipe=RECIPE,reference={**OLD,'owner':'orgo.operational-work'})),'blocked','unsupported-owner')
    def test_known_policy_gap(self):
        self.no(self.f.run(request('create_candidate',recipe=RECIPE,reference={**OLD,'owner':'spek.editorial-recipes'})),'blocked','unsupported-owner')
    def test_missing_port(self):
        del self.f.ports['P010'];self.no(self.f.create(),'blocked')
    def test_missing_port_timeline(self):
        self.f.create();del self.f.ports['P015'];self.no(self.f.run(request('timeline')),'blocked')
    def test_wrong_result_version(self):
        old=self.f.ports['P010']
        def wrong(q):
            r=old(q);r['data']['reference']['version']='1.0.9';return r
        self.f.ports['P010']=wrong;self.no(self.f.create(),'blocked')
    def test_wrong_correlation(self):
        old=self.f.ports['P015']
        def wrong(q):
            r=old(q);r['request_id']='fictional-wrong';return r
        self.f.ports['P015']=wrong;self.no(self.f.create(),'blocked')
    def test_native_effect_forgery(self):
        old=self.f.ports['P003']
        def wrong(q):
            r=old(q);r['native_effect']=True;return r
        self.f.ports['P003']=wrong;self.no(self.f.create(),'blocked')
    def test_policy_wrong_echo(self):
        old=self.f.ports['fixture-policy']
        def wrong(q):
            r=old(q);r['query']={**q,'scope':'fictional-other'};return r
        self.f.ports['fixture-policy']=wrong;self.no(self.f.create(),'blocked')
    def test_unknown_input(self):
        self.no(self.f.run(request('create_candidate',recipe=RECIPE,reference=OLD,approved=True)),'rejected')
    def test_bad_digest(self):
        self.no(self.f.run(request('create_candidate',recipe=RECIPE,reference={**OLD,'digest':'bad'})),'rejected')
    def test_nonfictional_mode(self):
        q=request('timeline');q['simulation_only']=False;self.no(self.f.run(q),'rejected')
    def test_cas_failure(self):
        self.f.fail_store=True;self.no(self.f.create(),'blocked','store-conflict');self.assertEqual(self.f.store,{})
    def test_bad_store(self):
        self.f.create();next(iter(self.f.store.values()))[0]['event']['scope']='fictional-other'
        self.no(self.f.run(request('timeline')),'blocked','store-unavailable')
    def test_pin_change(self):
        with patch.object(m,'_verify_pins',side_effect=OSError):self.no(self.f.create(),'blocked','dependency-pin-unresolved')
    def test_stale_freshness_projection(self):
        self.f.create();self.f.stale.add(OLD['digest'])
        self.assertEqual(self.ok(self.f.run(request('timeline')))['timeline'][0]['reference_freshness'],'stale')
    def test_correction_hidden_old(self):
        a=self.f.create();self.f.denied_refs.add(OLD['digest'])
        self.no(self.f.revise(a),'blocked','reference-unavailable')
    def test_timeline_rights_revoked(self):
        self.f.create();self.f.rights=False
        self.assertEqual(self.ok(self.f.run(request('timeline')))['timeline'],[])
    def test_owner_content_rejected(self):
        self.no(self.f.run(request('create_candidate',recipe=RECIPE,reference={**OLD,'content':'fictional-owner-state'})),'rejected')
    def test_wrong_graph_digest(self):
        old=self.f.ports['P003']
        def wrong(q):
            r=old(q);r['data']['graph_sha256']='0'*64;return r
        self.f.ports['P003']=wrong;self.no(self.f.create(),'blocked')
    def test_stale_link_blocked(self):
        a=self.f.create();self.f.stale.add(OLD['digest'])
        self.no(self.f.link(a),'blocked','source-stale')
    def test_replay_disallowed_after_revocation(self):
        self.f.create();self.f.denied_refs.add(OLD['digest'])
        self.no(self.f.create(),'blocked','reference-unavailable')
    def test_fixture_pairs(self):
        cases=load(DIR/'fixtures/cases.json')
        for x in cases:
            with self.subTest(case=x['name']):
                f=Fixture()
                for name in x['seed']:self.assertEqual(f.run(load(DIR/'fixtures'/name))['status'],'ok')
                for k,v in x['settings'].items():setattr(f,k,set(v) if k in ('stale','denied_refs','denied_events') else v)
                q=load(DIR/'fixtures'/x['request']);self.assertEqual(f.run(q),load(DIR/'fixtures'/x['result']))
