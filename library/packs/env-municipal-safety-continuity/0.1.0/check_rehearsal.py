"""E012 finite, offline fixture verifier. Not an alert, archive or workflow engine."""
import copy
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MODELS = ['continuity-planning', 'public-information', 'records-and-review', 'resident-feedback']
NOTICE_FIELDS = {'notice_id', 'revision', 'language', 'label', 'text', 'correction_channel'}
checks = 0

def expect(condition, message):
    global checks
    if not condition:
        raise AssertionError(message)
    checks += 1

def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode()).hexdigest()

def scoped(r, c, model, actor=None):
    return (isinstance(r, dict) and r.get('fictional') is True
            and r.get('native_effect') is False and r.get('scope') == c['scope']+'/'+model
            and r.get('organization') == c['organization']
            and (actor is None or r.get('actor') == actor))

def notice_valid(n, exact, rev):
    return (type(n) is dict and set(n) == NOTICE_FIELDS and n == exact
            and n['revision'] == rev and n['label'] == 'FICTIONAL INFORMATION ONLY'
            and n['language'] == 'en' and all(type(v) is str for v in n.values())
            and 'PRIVATE' not in json.dumps(n) and 'RESTRICTED' not in json.dumps(n))

def transfer(c, h, source, target, sender, receiver, artifact, expected):
    if not isinstance(h,dict) or set(h) != {'receipt','acceptance'}:
        return False
    r, a = h['receipt'], h['acceptance']
    return (scoped(r,c,source,sender) and scoped(a,c,target,receiver)
            and set(r) == {'fictional','scope','organization','actor','native_effect','target_scope','revision','artifact_sha256','payload','proposal_only','actual_permission'}
            and set(a) == {'fictional','scope','organization','actor','native_effect','source_scope','receipt_sha256','revision','fictional_policy','accepted','actual_permission'}
            and r['target_scope'] == c['scope']+'/'+target and a['source_scope'] == c['scope']+'/'+source
            and r['revision'] == a['revision'] == 'r2'
            and r['artifact_sha256'] == digest(artifact) and a['receipt_sha256'] == digest(r)
            and r['payload'] == expected and r['proposal_only'] is True
            and a['fictional_policy'] == 'allow-fixture-fields-only' and a['accepted'] is True
            and r['actual_permission'] is False and a['actual_permission'] is False)

def source_ok(c, source):
    v = c['continuity']['verified']
    s1, s2 = c['continuity']['sources']
    return (scoped(source,c,MODELS[0],'w037') and scoped(v,c,MODELS[0],'w037')
            and source == s2 and source['revision'] == 'r2'
            and source['status'] == 'fictional-current-source' and source['supersedes'] == 'r1'
            and source['notice']['notice_id'] == s1['notice']['notice_id'] == v['notice_id']
            and v['version'] == 'r2' and v['supersedes'] == 'r1'
            and v['source_sha256'] == digest(source) and v['reviewed'] is True)

def approval_ok(c, n, approval):
    p = c['public_information']; exact = p['new_notice']
    return (notice_valid(n,exact,'r2') and scoped(approval,c,MODELS[1],'w039')
            and approval.get('notice_id') == exact['notice_id'] and approval.get('revision') == 'r2'
            and approval.get('notice_sha256') == digest(n)
            and approval.get('supersession_sha256') == digest(p['supersession'])
            and approval.get('fictional_approved') is True and approval.get('actual_permission') is False)

def withdrawal_ok(c, w):
    p = c['public_information']; old, new = p['old_notice'], p['new_notice']
    return (scoped(w,c,MODELS[1],'w038') and w.get('notice_id') == new['notice_id'] == old['notice_id']
            and w.get('revision') == 'r2' and w.get('withdrawn_revision') == 'r1'
            and w.get('withdrawn_sha256') == digest(old)
            and w.get('supersession_receipt_sha256') == digest(c['handoffs']['plan-to-notice']['receipt'])
            and w.get('withdrawn_in_fixture') is True and w.get('actual_permission') is False)

def local_view(c, candidate, approval, withdrawal, *, known_superseded, fresh, accepted, observed_readback):
    """Finite projection check for these fixture bytes. Never send, execute or authorize."""
    p = c['public_information']
    withdrawn = ['r1'] if known_superseded and withdrawal_ok(c,withdrawal) and accepted else []
    # Known supersession or uncertain freshness never falls back to r1.
    if not fresh or not accepted:
        return {'current':[], 'withdrawn':withdrawn}
    if known_superseded:
        if not withdrawn or not approval_ok(c,candidate,approval):
            return {'current':[], 'withdrawn':withdrawn}
        rb = observed_readback
        if (not scoped(rb,c,MODELS[1],'w036') or rb.get('notice_id') != candidate['notice_id']
                or rb.get('revision') != 'r2' or rb.get('notice_sha256') != digest(candidate)
                or rb.get('approval_sha256') != digest(approval) or rb.get('withdrawal_sha256') != digest(withdrawal)
                or rb.get('current_only') is not True or rb.get('actual_publication') is not False):
            return {'current':[], 'withdrawn':withdrawn}
        return {'current':[candidate], 'withdrawn':withdrawn}
    old = p['old_notice']
    if (notice_valid(candidate,old,'r1') and scoped(approval,c,MODELS[1],'w039')
            and approval.get('notice_id') == old['notice_id'] and approval.get('revision') == 'r1'
            and approval.get('notice_sha256') == digest(old) and approval.get('fictional_approved') is True
            and approval.get('actual_permission') is False):
        return {'current':[candidate], 'withdrawn':[]}
    return {'current':[], 'withdrawn':[]}

def status(result):
    return {'current':[n['revision'] for n in result['current']], 'withdrawn':result['withdrawn']}

def verify_case(c, other):
    ct, pi, rr, fb = MODELS
    x,p,h = c['continuity'],c['public_information'],c['handoffs']
    old,new = p['old_notice'],p['new_notice']; s1,s2=x['sources']; approval=p['approval']; w=p['supersession']; rb=p['readback']
    full=c['recipe']=='full-environment'
    expect(c['selected_models']==(MODELS if full else MODELS[:2]),'recipe selection')
    expect(set(c) == {'scope','organization','recipe','topic','selected_models','continuity','public_information','handoffs','expected'} | ({'records','feedback'} if full else set()),'physical lean boundary')
    expect(scoped(x['brief'],c,ct,'w037') and x['brief']['notice_id']==new['notice_id'],'brief')
    expect(scoped(x['observation'],c,ct,'w038') and x['observation']['observed']==['r1','r2'],'observed mismatch')
    expect(scoped(x['inventory'],c,ct,'w036') and x['inventory']['source_sha256']==[digest(s1),digest(s2)] and x['inventory']['versions']==['r1','r2'],'independent inventory')
    expect(x['stale_source_sha256']==digest(s1) and not source_ok(c,s1),'stale source held')
    expect(source_ok(c,s2) and s2['notice']==new and s1['notice']==old,'exact current source')
    expect(not source_ok(c,other['continuity']['sources'][1]),'foreign source rejected')
    v=x['verified']; q={'notice_id':new['notice_id'],'revision':'r2','supersedes':'r1','notice_sha256':digest(new)}
    accept=lambda hh: transfer(c,hh,ct,pi,'w036','w036',v,q)
    expect(accept(h['plan-to-notice']),'scoped plan acceptance')
    expect(not accept(other['handoffs']['plan-to-notice']),'foreign receipt')
    for field,value in [('target_scope',other['scope']+'/'+pi),('revision','r1'),('artifact_sha256','0'*64),('actual_permission',True),('payload',{**q,'private_note':'FICTIONAL PRIVATE'})]:
        bad=copy.deepcopy(h['plan-to-notice']);bad['receipt'][field]=value;bad['acceptance']['receipt_sha256']=digest(bad['receipt'])
        expect(not accept(bad),'bad/rehash receipt '+field)
    for field,value in [('accepted',False),('actual_permission',True),('fictional_policy','unavailable'),('revision','r1')]:
        bad=copy.deepcopy(h['plan-to-notice']);bad['acceptance'][field]=value
        expect(not accept(bad),'bad recipient '+field)
    expect(withdrawal_ok(c,w),'exact withdrawal')
    expect(approval_ok(c,new,approval),'exact approval')
    expect(not approval_ok(c,p['rejected_draft'],approval),'contamination refused')
    expect(not approval_ok(c,new,p['old_approval']),'stale approval refused')
    expect(not approval_ok(c,new,other['public_information']['approval']),'foreign approval refused')
    for key,val in [('fictional_approved',False),('actual_permission',True),('notice_sha256','0'*64),('supersession_sha256','0'*64)]:
        b=copy.deepcopy(approval);b[key]=val
        expect(not approval_ok(c,new,b),'bad approval '+key)
    def view(n=new,ap=approval,wd=w,known=True,fresh=True,accepted=True,readback=rb):
        return local_view(c,n,ap,wd,known_superseded=known,fresh=fresh,accepted=accepted,observed_readback=readback)
    phase={
      'initial':view(old,p['old_approval'],known=False),
      'superseded-held':view(p['rejected_draft'],p['old_approval']),
      'corrected':view(),
      'offline-stale':view(fresh=False),
      # An out-of-order historical message is ignored; current snapshot remains the exact reviewed r2.
      'late-old':view() if not approval_ok(c,old,p['old_approval']) else view(old,p['old_approval'])
    }
    for name,res in phase.items():
        expect(status(res)==c['expected'][name],name)
        expect(all(set(n)==NOTICE_FIELDS and 'PRIVATE' not in json.dumps(n) and 'RESTRICTED' not in json.dumps(n) for n in res['current']),name+' closed public fields')
    expect(view(old,p['old_approval'])['current']==[],'no old fallback after supersession')
    expect(view(accepted=False)['current']==[],'denied recipient')
    expect(view(wd=other['public_information']['supersession'])['current']==[],'wrong scope withdrawal')
    expect(view(wd={**w,'withdrawn_revision':'r2'})['current']==[],'wrong revision withdrawal')
    expect(view(readback={**rb,'notice_sha256':digest(old)})['current']==[],'stale readback')
    expect(view(readback={**rb,'actual_publication':True})['current']==[],'actual effect flag rejected')
    expect(view(readback=other['public_information']['readback'])['current']==[],'foreign readback')
    # Rehashing an altered candidate does not make it the approved exact source text.
    changed={**new,'text':'FICTIONAL different text'}
    expect(view(changed,{**approval,'notice_sha256':digest(changed)})['current']==[],'altered content with recomputed hash')
    expect(view()['current']==[new],'one exact corrected notice')
    expect(digest(s1)==x['inventory']['source_sha256'][0] and digest(s2)==x['inventory']['source_sha256'][1],'independent history retained')
    if not full:
        expect(set(h)=={'plan-to-notice'},'lean contains no full-only receipts')
        return
    ar=c['records']['archive']; vc=c['records']['view_check']
    payload={'notice_id':new['notice_id'],'revision':'r2','notice_sha256':digest(new),'withdrawn_revision':'r1','withdrawal_sha256':digest(w),'approval_sha256':digest(approval)}
    expect(transfer(c,h['notice-to-records'],pi,rr,'w036','w097',rb,payload),'records recipient')
    expect(c['records']['earlier_approval_sha256']==digest(p['old_approval']) != digest(approval),'stale approval distinct')
    expect(scoped(ar,c,rr,'w097') and ar['historical_sha256']==digest(old) and ar['rejected_draft_sha256']==digest(p['rejected_draft']) and ar['restricted_history'] is True,'history preserved')
    expect(ar['current_sha256']==digest(new) and ar['approval_sha256']==digest(approval) and ar['withdrawal_sha256']==digest(w),'archive exact review')
    index=[{'notice_id':new['notice_id'],'revision':'r2','notice_sha256':digest(new)}]
    expect(ar['reader_index']==index and scoped(vc,c,rr,'w040') and vc['reader_index_sha256']==digest(index) and vc['historical_hidden'] is True,'independent minimal reader check')
    expect(transfer(c,h['notice-to-feedback'],pi,fb,'w036','w036',rb,{'notice_id':new['notice_id'],'revision':'r2','notice_sha256':digest(new)}),'feedback current public reference')
    expect(transfer(c,h['records-to-feedback'],rr,fb,'w097','w097',ar,{'notice_id':new['notice_id'],'revision':'r2','index_sha256':digest(index)}),'feedback index only')
    f=c['feedback']; tickets=f['tickets']; receipts=f['receipts']
    expect(len(tickets)==len(receipts)==3 and len({t['ticket_id'] for t in tickets})==3,'three distinct tickets')
    for t,rec in zip(tickets,receipts):
        expect(scoped(t,c,fb,'w036') and scoped(rec,c,fb,'w036') and rec['ticket_id']==t['ticket_id'] and rec['ticket_sha256']==digest(t) and rec['acknowledged'] is True and rec['actual_permission'] is False,'exact independent receipt')
    expect(sum(t['cited_revision']=='r1' for t in tickets)==1,'one superseded question reference')
    agg={'question_count':len(tickets),'answered_count':sum(t['status']=='answered' for t in tickets),'pending_count':sum(t['status']=='pending' for t in tickets),'unit':'question tickets','distinct_residents':None,'notice_revision':'r2'}
    expect(agg['answered_count']==2 and agg['pending_count']==1 and agg['question_count']==3,'exact measure')
    expect(f['rejected_aggregate']!=agg and f['rejected_aggregate']['distinct_residents']==3,'unknown resident count not inferred')
    rev=f['review']
    expect(f['aggregate']==agg and scoped(rev,c,fb,'w081') and rev['aggregate']==agg and rev['aggregate_sha256']==digest(agg) and rev['reviewed'] is True and rev['actual_publication'] is False,'aggregate reviewed')
    expect(rev['ticket_receipt_sha256']==[digest(r) for r in receipts],'original receipts retained')
    expect('ticket_id' not in json.dumps(agg) and 'private' not in json.dumps(agg).lower(),'no private feedback fields')

def main():
    fixture=json.loads((ROOT/'rehearsal.json').read_text())
    pack=json.loads((ROOT/'pack.json').read_text()); bind=json.loads((ROOT/'bindings.json').read_text())
    expect(fixture['native_effect'] is False and fixture['classification']=='fictional_simulation','fixture classification')
    expect(bind['pack_sha256']==hashlib.sha256((ROOT/'pack.json').read_bytes()).hexdigest(),'pack pin')
    expect([m['id'] for m in pack['models']]==MODELS,'model mapping')
    refs=set(pack['source_refs'])
    for m in pack['models']:
        s=m['scenarios'][0]; todo={x['id']:x for x in s['steps']}; done=set()
        roles={r['id'] for r in m['roles']}
        expect(len(roles)>=2 and s['interruption']['owner'] in roles and s['interruption']['before'] in todo,'material roles and interruption')
        while todo:
            ready=[i for i,x in todo.items() if set(x['needs'])<=done]
            expect(bool(ready),'DAG no cycles or missing references')
            for i in ready:
                x=todo.pop(i);expect(x['role'] in roles and x['pattern_ref'] in refs and x['scope']=='case-alpha/'+m['id'] and x['proof'],'step trace')
                done.add(i)
        expect(any(not x['needs'] for x in s['steps']) and len(done)>=4,'scenario coverage')
    expect(len(pack['source_records'])==4 and all(s['rights']=='reference_only' and s['review']=='candidate_not_verified_by_orkestra' for s in pack['source_records']),'reference-only public candidates')
    a,b=fixture['contexts']
    expect(a['scope']!=b['scope'] and a['organization']!=b['organization'],'independent contexts')
    verify_case(a,b);verify_case(b,a)
    print(json.dumps({'assignment':'E012','fixture_checks':checks,'contexts':2,'phases':5,'status':'pass','native_effect':False}))

if __name__=='__main__':
    main()
