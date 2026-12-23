"""I005 staging rehearsal only: exact route and claim authorization plus P017 candidate comparison.

No real reader, UI, connector, owner permission, semantic adjudication or native effect.
"""
import copy
import hashlib
import json
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PLATFORM=HERE.parent/'platform-assembly'
sys.path[:0]=[str(ROOT),str(PLATFORM)]
from facade import dispatch
from scoped_view import project
from orkestra.core import schema

def read(path):
    return json.loads(Path(path).read_text())
def fingerprint(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode()).hexdigest()
def reviewed():
    manifest=read(PLATFORM/'reviewed-module-manifest.json')
    approved={r['task_id']:{n:r['files'][n] for n in ('module.py','contract.json')} for r in manifest['workstreams'] if r['task_id'] in ('P009','P012','P017') and r['status']=='reviewed-local-candidate'}
    if set(approved)!={'P009','P012','P017'}:
        raise ValueError('Reviewed local fixture prerequisites missing')
    return approved

class FictionalSession:
    def __init__(self, *, unsupported=False):
        self.approved=reviewed()
        self.comparison=read(ROOT/'workstreams/platform/reconciliation/fixtures/request-compare.json')
        # P009's local fixture contract accepts semantic-version identifiers only.
        # Declare new exact synthetic versions for this staged adaptation of the
        # P017 example; do not normalize or equate arbitrary native versions.
        self.comparison['payload']['left']['evidence']['version']='1.0.0'
        self.comparison['payload']['right']['evidence']['version']='2.0.0'
        if unsupported:
            self.comparison['payload']['right']['subject']['namespace']='fictional-other-namespace'
        self.scope=self.comparison['payload']['scope']
        self.keys=((self.scope,'notice-v1'),(self.scope,'notice-v2'))
        self.private_key=('private-school','secret-draft-only')
        routes=[
            {'scope':self.scope,'id':self.keys[0][1],'label':'Fictional published notice v1','owner_ref':'fictional-custody','return_point':'notice-list'},
            {'scope':self.scope,'id':self.keys[1][1],'label':'Fictional published notice v2','owner_ref':'fictional-custody','return_point':'notice-list'},
            {'scope':self.private_key[0],'id':self.private_key[1],'label':'secret-private-label','owner_ref':'secret-private-owner','return_point':'secret-private-return'}
        ]
        self.claims={k:copy.deepcopy(self.comparison['payload'][side]) for k,side in zip(self.keys,('left','right'))}
        self.inventory={self.keys[0]:{'version':self.claims[self.keys[0]]['evidence']['version'],'route':routes[0]},self.keys[1]:{'version':self.claims[self.keys[1]]['evidence']['version'],'route':routes[1]},self.private_key:{'version':'3.0.0','route':routes[2]}}
        self.view_request=read(ROOT/'workstreams/platform/personal-view/fixtures/request-build_view.json')
        self.view_request['payload'].update(scopes=[self.scope,self.private_key[0]],destinations=copy.deepcopy(routes))
        self.grants={k:k!=self.private_key for k in self.inventory}
        self.claim_grants={k:True for k in self.keys}
        self.wrong_versions=set()
        self.expired=set()
        self.compare_dispatches=0
        self.now=100
        self.subject='reader'

    @staticmethod
    def claim_projection(claim):
        # P009 fixture supports scalar projections. Exact scalar fields carry
        # native subject namespace/revision and evidence identity/version/hash.
        # This fixture's claims are scalar only; complex graphs are unsupported.
        if type(claim['value']) not in (str,int,bool):
            raise ValueError('Unsupported fixture value')
        return {
            'subject_namespace':claim['subject']['namespace'],'subject_id':claim['subject']['id'],'subject_revision':claim['subject']['revision'],
            'scope':claim['scope'],'predicate':claim['predicate'],'value':claim['value'],'kind':claim['kind'],'valid_on':claim['valid_on'],
            'evidence_id':claim['evidence']['id'],'evidence_owner':claim['evidence']['owner'],'evidence_version':claim['evidence']['version'],'evidence_scope':claim['evidence']['scope'],'evidence_digest':claim['evidence']['digest']
        }

    def receipt(self,q):
        key=(q.get('scope'),q.get('resource'))
        entry=self.inventory.get(key)
        allowed=bool(entry is not None and self.grants.get(key) and q.get('subject')==self.subject
                     and q.get('operation')=='authorize_read' and q.get('version')==entry['version'])
        fields=list(entry['route']) if entry else []
        if key in self.claims and self.claim_grants.get(key):
            fields+=list(self.claim_projection(self.claims[key]))
        return {'fixture_only':True,**q,'allowed':allowed,'revoked':not allowed,'expires':100 if key in self.expired else 200,'version':'wrong' if key in self.wrong_versions else q.get('version'),'allowed_fields':fields}

    def claim_authorized(self,key):
        c=self.claims[key]; entry=self.inventory[key]
        projection=self.claim_projection(c)
        # Route visibility is NOT permission to disclose a claim.
        # Recheck all claim fields against the exact pinned evidence version.
        req={'format':'orkestra.workstream-request/1.0','workstream':'access-policy','operation':'authorize_read','request_id':'fictional-claim-projection','simulation_only':True,'payload':{'scope':key[0],'subject':self.subject,'resource':key[1],'version':entry['version'],'now':self.now,'projection':projection}}
        if c['scope']!=key[0] or c['evidence']['scope']!=key[0] or c['evidence']['version']!=entry['version']:
            return False
        r=dispatch('P009',req,{'P015':self.receipt},self.approved)
        schema('workstream-result',r)
        data=r.get('data',{})
        return r.get('status')=='ok' and data.get('fixture_allow') is True and data.get('native_action_approved') is False and data.get('view')==projection

    def run(self):
        visible=project(self.view_request,approved=self.approved,inventory=self.inventory,receipt_port=self.receipt,now=self.now,subject=self.subject)
        schema('workstream-result',visible)
        keys={(g['scope'],d['id']) for g in visible.get('data',{}).get('groups',[]) for d in g['destinations']}
        result={'format':'orkestra.local-staging-rehearsal/1.0','gate':'I005','gate_status':'blocked-prerequisites','simulation_only':True,'native_effect':False,'owner_approval':False,'view':visible,'comparison':{'status':'unavailable','relation':'NOT_ASSESSED','truth_verdict':None}}
        # Do not dispatch the comparison or echo private claims if either
        # route or full evidence-specific projection was withheld.
        if not all(k in keys for k in self.keys):
            return result
        if not all(self.claim_authorized(k) for k in self.keys):
            return result
        request=copy.deepcopy(self.comparison)
        request['payload']['left']=copy.deepcopy(self.claims[self.keys[0]])
        request['payload']['right']=copy.deepcopy(self.claims[self.keys[1]])
        pin=fingerprint(request['payload'])
        # Explicit injected test ports only. Their contract shapes differ
        # from P009/P015/P016 owner/native authority; no native bridge.
        def dependency(q):
            allowed=q.get('payload_digest')==pin and q.get('scope')==self.scope and q.get('operation')=='compare' and q.get('version')=='0.1.0' and q.get('simulation_only') is True
            return {'scope':q.get('scope'),'version':'0.1.0','simulation_only':True,'allowed':allowed,'payload_digest':pin}
        self.compare_dispatches+=1
        compared=dispatch('P017',request,{n:dependency for n in ('fixture-authority','P009','P015','P016')},self.approved)
        schema('workstream-result',compared)
        if compared['status']=='ok':
            result['comparison']={'status':'candidate','relation':compared['data']['relation'],'left':compared['data']['left'],'right':compared['data']['right'],'truth_verdict':compared['data']['truth_verdict']}
        return result

def cases():
    observed={}
    normal=FictionalSession()
    observed['contrast']=normal.run()
    normal.grants[normal.keys[1]]=False
    observed['revoked']=normal.run()
    unsupported=FictionalSession(unsupported=True)
    observed['unsupported']=unsupported.run()
    hidden=FictionalSession();hidden.claim_grants[hidden.keys[1]]=False
    observed['claim_denied']=hidden.run()
    wrong=FictionalSession();wrong.wrong_versions.add(wrong.keys[1])
    observed['wrong_version']=wrong.run()
    expired=FictionalSession();expired.expired.add(expired.keys[1])
    observed['expired']=expired.run()
    return observed

if __name__=='__main__':
    print(json.dumps(cases(),indent=2))
