"""Finite fictional municipal composition evidence checks; no native service or decision engine."""
from pathlib import Path
from copy import deepcopy
import hashlib,json
ROOT=Path(__file__).parent
MODELS=['council-workflow','general-coordination','dossier-oversight','decision-communication']
C,G,D,P=MODELS
SCOPE={'decision_ref','project_ref','decision_version','approved_sites','decision_state'}
COORD=SCOPE|{'target_day','plan_version','observed_sites','pending_sites','implementation_state'}
DOSSIER={'decision_ref','decision_version','interface_state'}
PUBLIC={'decision_ref','approved_sites','target_day','observed_sites','pending_sites','implementation_state'}
DAGS={
 C:{'scope':[],'minutes':['scope'],'disclosure':['scope'],'accept':['minutes','disclosure']},
 G:{'receive':[],'compare-dates':['receive'],'observe':['receive'],'agree-plan':['compare-dates'],'status':['observe','agree-plan']},
 D:{'receive':[],'extract':['receive'],'inventory':['receive'],'review':['extract','inventory'],'accept':['review']},
 P:{'receive':[],'draft':['receive'],'review':['draft'],'readback':['review']}}
def pin(o):return hashlib.sha256(json.dumps(o,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def rec(o,f,model,actor):
    return isinstance(o,dict) and o.get('fictional') is True and o.get('scope')==f['scope']+'/'+model and o.get('organization')==f['organization'] and o.get('actor')==actor and o.get('native_effect') is False and isinstance(o.get('day'),int) and o['day']>=1
def base(f):
    return {'decision_ref':f['decision_ref'],'project_ref':f['project_ref'],'decision_version':'r2','approved_sites':f['sites'],'decision_state':'scope-approved-in-fiction'}
def resolve(h,f,source,target,publisher,receiver,artifact,payload,fields):
    """A local candidate reference acceptance, not an owner contract. Deny with no payload."""
    if not isinstance(h,dict) or set(h)!={'receipt','acceptance'}:return None
    r,a=h['receipt'],h['acceptance']
    if not (rec(r,f,source,publisher) and rec(a,f,target,receiver) and r['target_scope']==f['scope']+'/'+target and a['source_scope']==f['scope']+'/'+source and r['revision']==a['expected_revision']=='r2' and r['receipt_id']==f"F-{f['scope']}-{source}-to-{target}" and r['proposed_receipt'] is True and r['actual_authorized'] is False and r['artifact_sha256']==pin(artifact) and set(r['payload'])==fields and r['payload']==payload and a['receipt_sha256']==pin(r) and a['synthetic_policy']=='allow-fixture-fields-only' and a['synthetic_accepted'] is True and a['actual_permission'] is False and a['day']>=r['day']>=artifact['day']):return None
    return deepcopy(r['payload'])
def statuses(f,obs):
    """Observations only; zero is pending, one partial, all complete in fixture; conflict/unknown refuses."""
    unique=set();observed=[]
    for o in obs:
        if not (rec(o,f,G,'w035') and o['decision_ref']==f['decision_ref'] and o['project_ref']==f['project_ref'] and o['site'] in f['sites'] and o['observation_id'] not in unique and o['site'] not in observed and o['observation']=='installation-observed' and o['reviewed'] is True and o['day']>=f['council']['after']['day'] and isinstance(o['evidence'],str) and o['evidence']):return None
        unique.add(o['observation_id']);observed.append(o['site'])
    actual=[s for s in f['sites'] if s in observed];pending=[s for s in f['sites'] if s not in observed]
    return {'observed_sites':actual,'pending_sites':pending,'implementation_state':'pending' if not actual else ('partial-observed' if pending else 'all-observed')}
def project(notice,review,f,expected,receipts,refused):
    """Exact fixture wording/field and version check, return no data on refusal."""
    if not (rec(notice,f,P,'w036') and rec(review,f,P,'w034') and notice['version']==review['version']=='r2' and set(notice['payload'])==PUBLIC and notice['payload']==expected and notice['receipt_sha256']==receipts and notice['actual_publish'] is False and review['notice_sha256']==pin(notice) and review['refused_version_sha256']==pin(refused) and review['synthetic_review'] is True and review['actual_publication_authorized'] is False and review['day']>=notice['day']):return None
    return deepcopy(expected)
def evaluate(f,phase):
    assert 0<=phase<=4
    c,g=f['council'],f['coordination'];h=f['handoffs'];ref=f['decision_ref'];project_ref=f['project_ref'];sites=f['sites']
    result={m:{'completed':[],'blocked':list(DAGS[m])} for m in MODELS if f['full'] or m in (C,G)}
    def step(model,key,test):
        if test and all(n in result[model]['completed'] for n in DAGS[model][key]):
            result[model]['completed'].append(key);result[model]['blocked'].remove(key)
    def ok(model,key):return key in result[model]['completed']
    brief=c['brief'];source=c['after'] if phase>=1 else c['before'];disclosure=c['disclosure'];ack=c['ack']
    step(C,'scope',rec(brief,f,C,'w033') and len(sites)==len(set(sites))==2 and brief['decision_ref']==ref and brief['project_ref']==project_ref and brief['sites']==sites and brief['decision_only'] is True and brief['selected_source_sha256']==pin(c['after']))
    step(C,'minutes',rec(source,f,C,'council-clerk') and source==c['after'] and c['history']==[c['before'],c['after']] and c['before']['version']=='r1' and c['before']['record_status']=='historical-draft' and source['decision_ref']==ref and source['project_ref']==project_ref and source['version']=='r2' and source['record_status']=='fictional-adopted-scope' and source['adopted_on'] is not None and source['sites']==sites and pin(source)==brief['selected_source_sha256'])
    step(C,'disclosure',rec(disclosure,f,C,'w034') and disclosure['decision_ref']==ref and disclosure['sites']==sites and disclosure['reviewed'] is True and bool(disclosure['declared_connection']))
    step(C,'accept',rec(ack,f,C,'w033') and ack['decision_ref']==ref and ack['minutes_sha256']==pin(source) and ack['disclosure_sha256']==pin(disclosure) and ack['scope_only'] is True and ack['reviewed'] is True and ack['actual_approval'] is False and ack['day']>=max(source['day'],disclosure['day']))
    scope_payload=base(f)
    q=resolve(h['council-to-coordination'],f,C,G,'w033','w035',ack,scope_payload,SCOPE) if ok(C,'accept') else None
    step(G,'receive',q==scope_payload)
    old=g['reports_before'];new=g['reports_after'];agreement=g['agreement'];obs=g['observations'];status=g['status']
    def reports_valid(arr,version):
        return (len(arr)==2 and {a['department'] for a in arr}=={'F-WORKS','F-FACILITIES'} and all(rec(x,f,G,'w059') and x['decision_ref']==ref and x['project_ref']==project_ref and x['sites']==sites and x['milestone']=='installation-target' and x['version']==version and isinstance(x['target_day'],int) and x['target_day']>=x['day'] and x['department_reviewed'] is True for x in arr))
    step(G,'compare-dates',reports_valid(old,'r2') and len({x['target_day'] for x in old})==2)
    observed=statuses(f,obs)
    step(G,'observe',observed is not None)
    agreed=agreement['target_day']
    step(G,'agree-plan',phase>=2 and reports_valid(new,'r3') and all(x['target_day']==agreed for x in new) and rec(agreement,f,G,'w059') and agreement['decision_ref']==ref and agreement['project_ref']==project_ref and agreement['version']=='r3' and agreement['sites']==sites and agreement['report_sha256']==[pin(x) for x in new] and agreement['superseded_sha256']==[pin(x) for x in old] and agreement['both_department_reviews'] is True and agreement['actual_approval'] is False and agreement['day']>=max(x['day'] for x in new))
    step(G,'status',observed is not None and rec(status,f,G,'w035') and status['decision_ref']==ref and status['plan_sha256']==pin(agreement) and status['observation_sha256']==[pin(x) for x in obs] and all(status[k]==v for k,v in observed.items()) and status['reviewed'] is True and status['day']>=max([agreement['day']]+[o['day'] for o in obs]))
    coordination_payload={**scope_payload,'target_day':agreed,'plan_version':'r3',**observed} if observed is not None else None
    candidate=None
    if f['full']:
        d,p=f['dossier'],f['communication']
        q=resolve(h['coordination-to-dossier'],f,G,D,'w035','w035',status,coordination_payload,COORD) if ok(G,'status') else None
        step(D,'receive',q is not None and q==coordination_payload)
        selected=d['after'] if phase>=3 else d['before'];inv=d['inventory'];review=d['review'];oversight=d['oversight']
        step(D,'extract',rec(selected,f,D,'w054') and selected==d['after'] and d['history']==[d['before'],d['after']] and d['before']['version']=='r1' and selected['version']=='r2' and selected['decision_ref']==ref and selected['sites']==sites and selected['unit']=='fictional planning units' and selected['actual_spending_authorized'] is False and [x['site'] for x in selected['entries']]==sites and all(isinstance(x['estimate'],int) and x['estimate']>=0 for x in selected['entries']))
        step(D,'inventory',rec(inv,f,D,'w035') and inv['decision_ref']==ref and inv['sites']==sites and inv['coordination_receipt_sha256']==pin(h['coordination-to-dossier']['receipt']))
        total=sum(x['estimate'] for x in selected['entries']);ceiling=selected['ceiling']
        step(D,'review',rec(review,f,D,'w054') and review['decision_ref']==ref and review['extract_sha256']==pin(selected) and review['inventory_sha256']==pin(inv) and review['total_estimate']==total and review['ceiling']==ceiling and isinstance(ceiling,int) and ceiling>=total and review['variance']==ceiling-total and review['reviewed'] is True and review['actual_spending_authorized'] is False and review['day']>=max(inv['day'],selected['day']))
        step(D,'accept',rec(oversight,f,D,'w035') and oversight['decision_ref']==ref and oversight['finance_review_sha256']==pin(review) and oversight['interface_state']=='estimate-reviewed-not-authorized' and oversight['actual_spending_authorized'] is False and oversight['day']>=review['day'])
        dp={'decision_ref':ref,'decision_version':'r2','interface_state':'estimate-reviewed-not-authorized'}
        sc=resolve(h['council-to-communication'],f,C,P,'w033','w036',ack,scope_payload,SCOPE) if ok(C,'accept') else None
        gc=resolve(h['coordination-to-communication'],f,G,P,'w035','w036',status,coordination_payload,COORD) if ok(G,'status') else None
        dc=resolve(h['dossier-to-communication'],f,D,P,'w035','w036',oversight,dp,DOSSIER) if ok(D,'accept') else None
        step(P,'receive',sc==scope_payload and gc is not None and gc==coordination_payload and dc==dp)
        notice=p['after'] if phase>=4 else p['before'];approval=p['review'];readback=p['readback']
        links=[pin(h[x]['receipt']) for x in ['council-to-communication','coordination-to-communication','dossier-to-communication']]
        step(P,'draft',rec(notice,f,P,'w036') and notice['receipt_sha256']==links and notice['actual_publish'] is False)
        expected={'decision_ref':ref,'approved_sites':sites,'target_day':agreed,**observed} if observed is not None else None
        checked=project(notice,approval,f,expected,links,p['before']) if ok(P,'draft') and expected else None
        step(P,'review',checked is not None and p['before']['version']=='r1' and p['before']['payload']!=expected)
        step(P,'readback',rec(readback,f,P,'w036') and readback['notice_sha256']==pin(notice) and readback['review_sha256']==pin(approval) and readback['payload']==checked and readback['actual_publish'] is False and readback['day']>=approval['day'])
        if ok(P,'readback'):candidate=checked
    out={'models':result,'approved_sites':sites if ok(C,'accept') else None,'agreed_target_day':agreed if ok(G,'agree-plan') else None,'observed_count':len(observed['observed_sites']) if ok(G,'status') else None,'pending_count':len(observed['pending_sites']) if ok(G,'status') else None,'implementation_state':observed['implementation_state'] if ok(G,'status') else 'pending-unverified','public_candidate':candidate,'native_effect':False}
    return out

def main():
    p=json.loads((ROOT/'pack.json').read_text());r=json.loads((ROOT/'rehearsal.json').read_text())
    assert r['assignment']=='E006' and r['classification']=='fictional_simulation' and set(r['privacy']['public_fields'])==PUBLIC and not set(r['privacy']['restricted_fields'])&PUBLIC
    count=1
    for m in p['models']:
        s=m['scenarios'][0];assert {x['id']:x['needs'] for x in s['steps']}==DAGS[m['id']] and s['interruption']['before'] in DAGS[m['id']]
        assert all(x['scope']=='case-alpha/'+m['id'] and x['pattern_ref'].startswith('pattern:M') for x in s['steps']);count+=2
    alpha,beta=r['contexts'];assert alpha['scope']!=beta['scope'] and alpha['sites']!=beta['sites'] and not beta['full'] and 'dossier' not in beta and 'communication' not in beta;count+=1
    prev=None
    for i in range(5):
        out=evaluate(alpha,i)
        # Explicit checkpoints by phase; independent branch work is retained across recoveries.
        expected=[
         {C:['scope','disclosure'],G:[],D:[],P:[]},
         {C:list(DAGS[C]),G:['receive','compare-dates','observe'],D:[],P:[]},
         {C:list(DAGS[C]),G:list(DAGS[G]),D:['receive','inventory'],P:[]},
         {C:list(DAGS[C]),G:list(DAGS[G]),D:list(DAGS[D]),P:['receive','draft']},
         {m:list(DAGS[m]) for m in MODELS}][i]
        assert {m:v['completed'] for m,v in out['models'].items()}==expected,(i,out,expected)
        phase_expected=r['expected_phases'][i]
        assert phase_expected['phase']==r['phases'][i] and phase_expected['completed']==expected and out['implementation_state']==phase_expected['implementation_state'] and out['public_candidate']==phase_expected['public_candidate']
        count+=1
        if prev:assert all(set(prev['models'][m]['completed'])<=set(out['models'][m]['completed']) for m in MODELS)
        if i<4:assert out['public_candidate'] is None
        if i<2:assert out['implementation_state']=='pending-unverified'
        if i>=2:assert out['implementation_state']=='partial-observed' and out['pending_count']==1
        prev=out;count+=1
    for f in (alpha,beta):
        out=evaluate(f,4)
        assert all(out[k]==v for k,v in f['expected'].items()),out
        assert all(not x['blocked'] for x in out['models'].values())
        count+=2
        # No evidence does not prove work; later observation updates only observation diagnostic,
        # existing pinned receipt stays unchanged until independent review/reissue.
        assert statuses(f,[])['implementation_state']=='pending'
        assert statuses(f,f['coordination']['observations']+[f['coordination']['later_observation']])['implementation_state']=='all-observed'
        assert statuses(f,f['coordination']['observations']*2) is None
        assert statuses(f,[dict(f['coordination']['observations'][0],site='F-FOREIGN')]) is None
        count+=4
        def probe(path,value,model,blocked,keep=()):
            nonlocal count
            g=deepcopy(f);x=g
            for k in path[:-1]:x=x[k]
            x[path[-1]]=value
            res=evaluate(g,4)['models'][model]
            assert blocked in res['blocked'] and set(keep)<=set(res['completed']),(path,res)
            count+=1
        probe(['council','after','record_status'],'draft',C,'minutes',())
        probe(['council','disclosure','reviewed'],False,C,'accept',['scope','minutes'])
        probe(['council','ack','actual_approval'],True,C,'accept',['minutes','disclosure'])
        probe(['handoffs','council-to-coordination','acceptance','synthetic_accepted'],False,G,'receive')
        probe(['handoffs','council-to-coordination','acceptance','synthetic_policy'],'deny',G,'receive')
        probe(['handoffs','council-to-coordination','acceptance','actual_permission'],True,G,'receive')
        probe(['handoffs','council-to-coordination','receipt','revision'],'r1',G,'receive')
        probe(['handoffs','council-to-coordination','receipt','target_scope'],'foreign/general-coordination',G,'receive')
        probe(['handoffs','council-to-coordination','receipt','artifact_sha256'],'wrong',G,'receive')
        probe(['handoffs','council-to-coordination','receipt','payload','private_minutes'],'FICTIONAL PRIVATE',G,'receive')
        probe(['coordination','reports_after',0,'target_day'],999,G,'agree-plan',['receive','compare-dates','observe'])
        probe(['coordination','reports_after',1,'department_reviewed'],False,G,'agree-plan',['receive','compare-dates','observe'])
        probe(['coordination','agreement','both_department_reviews'],False,G,'agree-plan',['observe'])
        probe(['coordination','observations'],[],G,'status',['receive','agree-plan','observe'])
        probe(['coordination','observations',0,'reviewed'],False,G,'observe',['receive','agree-plan'])
        probe(['coordination','observations',0,'site'],'F-FOREIGN',G,'observe',['receive','agree-plan'])
        probe(['coordination','status','implementation_state'],'all-observed',G,'status',['observe','agree-plan'])
        assert resolve(alpha['handoffs']['council-to-coordination'],beta,C,G,'w033','w035',beta['council']['ack'],base(beta),SCOPE) is None;count+=1
        # Even a rehashed synthetic acceptance cannot admit extra fields, wrong scope/version or denied policy.
        for path,value in [('payload',dict(base(f),private_minutes='FICTIONAL PRIVATE')),('target_scope','foreign/'+G),('revision','r1'),('artifact_sha256','wrong')]:
            hh=deepcopy(f['handoffs']['council-to-coordination']);hh['receipt'][path]=value
            hh['acceptance']['receipt_sha256']=pin(hh['receipt'])
            assert resolve(hh,f,C,G,'w033','w035',f['council']['ack'],base(f),SCOPE) is None
            count+=1
        if f['full']:
            probe(['handoffs','coordination-to-dossier','acceptance','synthetic_policy'],'deny',D,'receive')
            probe(['dossier','after','version'],'r1',D,'extract',['receive','inventory'])
            probe(['dossier','review','ceiling'],1,D,'review',['extract','inventory'])
            probe(['dossier','review','actual_spending_authorized'],True,D,'review',['extract','inventory'])
            probe(['dossier','oversight','actual_spending_authorized'],True,D,'accept',['review'])
            probe(['handoffs','dossier-to-communication','receipt','payload','total_estimate'],10,P,'receive')
            probe(['handoffs','coordination-to-communication','acceptance','scope'],'case-beta/'+P,P,'receive')
            probe(['communication','after','payload','implementation_state'],'all-observed',P,'review',['receive','draft'])
            probe(['communication','after','payload','private_note'],'FICTIONAL PRIVATE',P,'review',['receive','draft'])
            probe(['communication','review','synthetic_review'],False,P,'review',['receive','draft'])
            probe(['communication','review','actual_publication_authorized'],True,P,'review',['receive','draft'])
            probe(['communication','readback','actual_publish'],True,P,'readback',['review'])
            probe(['communication','readback','payload','observed_sites'],[],P,'readback',['review'])
    # Public candidates remain separate research metadata, never operational evidence.
    notes=json.loads((ROOT/'source-notes.json').read_text());assert len(notes['records'])==len(p['source_records'])==4
    assert all(x['rights']=='reference_only' and x['review']=='candidate_not_verified_by_orkestra' for x in p['source_records']);count+=2
    print(json.dumps({'assignment':'E006','fixture_checks':count,'contexts':len(r['contexts']),'phases':5,'models':len(p['models']),'status':'pass','native_effect':False}))
if __name__=='__main__':main()
