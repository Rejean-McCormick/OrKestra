"""Finite fictional receipt, scope and date evidence checker; no native work or authorization."""
import json,hashlib
from copy import deepcopy
from datetime import datetime,date,timedelta
from pathlib import Path
ROOT=Path(__file__).parent
STATUS={'receipt_reference','missed_update_date'}
HEADER={'desk_code','submission_date'}
UPDATE={'receipt_reference','contact_alias','next_update_date','enquiry_state'}
STEPS=[f'step-{i:02d}' for i in range(1,7)]
NEEDS=[[],[0],[1],[2],[3],[4]]
MEMBER='member-of-the-national-assembly'
ACTORS=[MEMBER,'constituent',MEMBER,'service-liaison',MEMBER,'constituent']
PATTERNS=['M01','M07','M44','M26','M52','M26']
GUARDS=[False,True,False,False,False,True]
def pin(o):return hashlib.sha256(json.dumps(o,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def at(o):return datetime.fromisoformat(o['at'])
def record(o,scope,actor):
    return isinstance(o,dict) and o.get('fictional') is True and o.get('scope')==scope and o.get('actor')==actor and o.get('actual_effect') is False and at(o).utcoffset()==timedelta(0)
def closed(o,fields):return isinstance(o,dict) and set(o)==fields
def exact_list(values,fields):return isinstance(values,list) and len(values)==len(fields) and set(values)==fields
def date_only(x):
    try:return date.fromisoformat(x)
    except (TypeError,ValueError):return None
def working_days(permission,commitment,calendar):
    if calendar['timezone']!='UTC' or calendar['weekdays']!=[0,1,2,3,4] or calendar['convention']!='exclude permission date; include commitment date if working':return None
    exclusions=calendar['excluded_fictional_dates']
    if len(exclusions)!=len(set(exclusions)) or not all(date_only(d) for d in exclusions):return None
    if at(commitment)<at(permission):return None
    cur=at(permission).date();end=at(commitment).date();n=0
    while cur<end:
        cur+=timedelta(days=1)
        if cur.weekday() in calendar['weekdays'] and cur.isoformat() not in exclusions:n+=1
    return n
def status_payload(consent,req,scope,contact,channel,payload):
    """Return only exact status-only candidate, no payload on refusal."""
    if not (record(consent,scope,'constituent') and record(req,scope,MEMBER) and consent['purpose']=='status-only' and consent['guard_reviewed'] is True and consent['synthetic_permission'] is True and consent['actual_authorized'] is False and consent['revoked'] is False and consent['designated_contact']==contact==req['to'] and consent['channel_ref']==channel==req['channel_ref'] and req['purpose']=='status-only' and req['consent_sha256']==pin(consent) and exact_list(consent['allowed_fields'],STATUS) and closed(consent['authorized_payload'],STATUS) and closed(req['payload'],STATUS) and consent['authorized_payload']==payload==req['payload'] and req['actual_send'] is False and req['request_reply_owner_and_date'] is True and at(req)>=at(consent)):
        return None
    return deepcopy(payload)
def private_projection(req,scope,person,channel,row):
    if not (req.get('scope')==scope and req.get('recipient')==person and req.get('channel_ref')==channel and req.get('audience')=='private' and req.get('actual_send') is False and exact_list(req.get('requested_fields'),UPDATE) and closed(row,UPDATE) and row['enquiry_state']=='open' and date_only(row['next_update_date']) and row['receipt_reference'] and row['contact_alias']):return None
    return deepcopy(row)
def valid_commitment(ack,scope,ticket,receipt,contact,request,lookup,missed):
    if not (record(ack,scope,'service-liaison') and ack['ticket_ref']==ticket and ack['receipt_reference']==receipt['receipt_reference'] and ack['desk_code']==receipt['desk_code'] and ack['submission_date']==receipt['submission_date'] and ack['designated_contact']==contact==ack['reply_owner_alias'] and isinstance(ack['commitment_ref'],str) and ack['commitment_ref'] and ack['enquiry_state']=='open' and ack['actual_service_decision'] is False and ack['request_sha256']==pin(request) and ack['lookup_sha256']==pin(lookup) and at(ack)>=max(at(request),at(lookup))):return False
    due=date_only(ack['next_update_date'])
    return bool(due and due>=at(ack).date() and due>date_only(missed))
def choose_commitment(history,scope,ticket,receipt,contact,request,lookup,missed):
    """Select earliest complete valid response, refuse duplicate/conflicting earliest identities."""
    valid=[x for x in history if valid_commitment(x,scope,ticket,receipt,contact,request,lookup,missed)]
    if not valid or len({a['commitment_ref'] for a in valid})!=len(valid):return None
    valid.sort(key=at)
    if len(valid)>1 and at(valid[0])==at(valid[1]):return None
    return valid[0]

def evaluate(f,recovered=False):
    scope,ticket,person,contact,channel=[f[k] for k in ['scope','ticket_ref','constituent_ref','designated_contact','channel_ref']]
    start=f['initial'];orig=start['original'];receipt=orig['receipt'];index=start['desk_index']
    missed=orig['missed_update_date'];payload={'receipt_reference':receipt['receipt_reference'],'missed_update_date':missed}
    ev=f['evidence'];intake,consent,req,look,relay,confirm=[ev[s] for s in STEPS]
    if recovered:consent=f['consent_after']
    lookup=f['lookup_after'] if recovered else look['lookup']
    history=f['commitment_history_after'] if recovered else look['history']
    vals=[False]*6
    vals[0]=(orig['fictional'] is True and orig['scope']==scope and orig['designated_liaison']==contact and orig['constituent_ref']==person and orig['service_decision']=='not_observed' and orig['enquiry_state']=='open' and closed(receipt,{'receipt_reference','submission_date','desk_code'}) and date_only(receipt['submission_date']) and date_only(missed) and date_only(receipt['submission_date'])<=date_only(missed)<at(intake).date() and record(intake,scope,MEMBER) and intake['ticket_ref']==ticket and intake['constituent_ref']==person and intake['original_receipt']==receipt and intake['original_sha256']==pin(orig) and intake['missed_update_date']==missed and bool(intake['internal_question']) and intake['underlying_enquiry_state']=='open')
    vals[1]=(record(consent,scope,'constituent') and consent['ticket_ref']==ticket and consent['constituent_ref']==person and consent['intake_sha256']==pin(intake) and consent['designated_contact']==contact and consent['channel_ref']==channel and consent['purpose']=='status-only' and exact_list(consent['allowed_fields'],STATUS) and consent['authorized_payload']==payload and consent['guard_reviewed'] is True and consent['synthetic_permission'] is True and consent['actual_authorized'] is False and consent['revoked'] is False and at(consent)>=at(intake))
    vals[2]=(req['ticket_ref']==ticket and status_payload(consent,req,scope,contact,channel,payload)==payload)
    q=lookup['query']
    base_matches=[x for x in index if x['receipt_reference']==receipt['receipt_reference']]
    expected_header={'desk_code':receipt['desk_code'],'submission_date':receipt['submission_date']}
    if set(q)=={'receipt_reference'}:
        matches=base_matches
        header_ok=q=={'receipt_reference':receipt['receipt_reference']}
    elif set(q)==STATUS|HEADER:
        hp,hr=f['header_permission'],f['header_recovery']
        header_ok=(q=={**payload,**expected_header} and record(hp,scope,'constituent') and record(hr,scope,MEMBER) and hp['ticket_ref']==ticket==hr['ticket_ref'] and hp['constituent_ref']==person and hp['designated_contact']==contact==hr['to'] and hp['channel_ref']==channel==hr['channel_ref'] and hp['base_consent_sha256']==pin(consent) and hp['purpose']=='receipt-header-disambiguation-only' and exact_list(hp['allowed_fields'],HEADER) and hp['authorized_payload']==expected_header==hr['payload'] and hp['synthetic_permission'] is True and hp['actual_authorized'] is False and hp['revoked'] is False and hr['actual_send'] is False and hr['header_permission_sha256']==pin(hp) and lookup['header_exchange_sha256']==pin(hr) and len(base_matches)>1 and at(req)<=at(hp)<=at(hr)<=at(lookup))
        matches=[x for x in base_matches if x['desk_code']==q['desk_code'] and x['submission_date']==q['submission_date']]
    else:matches=[];header_ok=False
    lookup_ok=(record(lookup,scope,'service-liaison') and lookup['ticket_ref']==ticket and lookup['request_sha256']==pin(req) and lookup['source_index_sha256']==pin(index) and header_ok and lookup['matches']==matches and len(matches)==1 and matches[0]=={'receipt_reference':receipt['receipt_reference'],'desk_code':receipt['desk_code'],'submission_date':receipt['submission_date'],'enquiry_state':'open','designated_contact':contact} and at(lookup)>=at(req))
    first=choose_commitment(history,scope,ticket,receipt,contact,req,lookup,missed) if lookup_ok else None
    metric=working_days(consent,first,start['calendar']) if first else None
    vals[3]=(lookup_ok and first is not None and look['selected_first_sha256']==pin(first) and metric is not None)
    expected={'receipt_reference':receipt['receipt_reference'],'contact_alias':contact,'next_update_date':first['next_update_date'] if first else None,'enquiry_state':'open'}
    proj={'scope':relay['scope'],'recipient':relay['to'],'channel_ref':relay['channel_ref'],'audience':'private','requested_fields':list(relay['payload']),'actual_send':relay['actual_send']}
    vals[4]=(first is not None and record(relay,scope,MEMBER) and relay['ticket_ref']==ticket and relay['first_commitment_sha256']==pin(first) and private_projection(proj,scope,person,channel,relay['payload'])==expected and relay['reminder']=={'ticket_ref':ticket,'due_date':first['next_update_date'],'purpose':'check-for-reply','actual_scheduled':False} and at(relay)>=at(first))
    vals[5]=(record(confirm,scope,'constituent') and confirm['ticket_ref']==ticket and confirm['constituent_ref']==person and confirm['channel_ref']==channel and confirm['relay_sha256']==pin(relay) and confirm['received_payload']==expected and confirm['guard_reviewed'] is True and confirm['underlying_enquiry_state']=='open' and confirm['actual_service_decision'] is False and at(confirm)>=at(relay))
    completed=set()
    for j,step in enumerate(STEPS):
        if vals[j] and all(STEPS[k] in completed for k in NEEDS[j]):completed.add(step)
    return {'completed':sorted(completed),'blocked':sorted(set(STEPS)-completed),'working_days':metric if STEPS[3] in completed else None,'first_commitment_ref':first['commitment_ref'] if STEPS[3] in completed else None,'underlying_enquiry_state':'open','native_effect':False}

def main():
    p=json.loads((ROOT/'pack.json').read_text());r=json.loads((ROOT/'replay.json').read_text())
    assert r['workflow_ref']=='workflow:W032' and r['success_measure']=='Working days from permission to follow up to the desk’s first dated commitment.'
    assert r['source_exception']['native_before']=='D04' and r['source_exception']['pattern']=='M04' and not r['initial']['native_effect']
    count=2
    cases={s['id']:s for s in p['models'][0]['scenarios']}
    assert len(p['models'])==2 and set(cases)=={f['scenario'] for f in r['scenarios']} and len({f['scope'] for f in r['scenarios']})==3
    count+=1
    for j,m in enumerate(r['decision_mapping']):
        assert (m['native_decision'],m['local_step'],m['pattern'],m['source_guard'],m['needs'])==(f'D{j+1:02d}',STEPS[j],PATTERNS[j],GUARDS[j],[STEPS[k] for k in NEEDS[j]])
        count+=1
    for f in r['scenarios']:
        s=cases[f['scenario']]
        for j,step in enumerate(s['steps']):
            assert (step['id'],step['role'],step['pattern_ref'],step['needs'],step['scope'])==(STEPS[j],ACTORS[j],'pattern:'+PATTERNS[j],[STEPS[k] for k in NEEDS[j]],f['scope'])
            count+=1
        before,after=evaluate(f),evaluate(f,True)
        for key,val in f['expected_before'].items():assert before[key]==val,(f['scenario'],key,before,val)
        for key,val in f['expected_after'].items():assert after[key]==val,(f['scenario'],key,after,val)
        assert set(before['completed'])<=set(after['completed']) and s['interruption']['before']==f['interruption']['before']
        count+=3
        # Order independent selection and explicit half-open calendar convention; later response is not first.
        g=deepcopy(f);g['commitment_history_after'].reverse();assert evaluate(g,True)==after;count+=1
        g=deepcopy(f);g['evidence']['step-04']['selected_first_sha256']=pin(g['commitment_history_after'][-1]);assert 'step-04' in evaluate(g,True)['blocked'];count+=1
        # Scope refusal must actually return no candidate payload.
        req=f['evidence']['step-03'];consent=f['consent_after'];scope=f['scope'];person=f['constituent_ref'];contact=f['designated_contact'];channel=f['channel_ref']
        actual=req['payload']
        assert status_payload(consent,req,scope,contact,channel,actual)==actual
        assert status_payload(consent,dict(req,to='F-OTHER'),scope,contact,channel,actual) is None
        assert status_payload(consent,dict(req,payload={**actual,'internal_question':'FICTIONAL PRIVATE'}),scope,contact,channel,actual) is None
        count+=3
        def probe(path,value,blocked,keep=(),metric_none=False):
            nonlocal count
            g=deepcopy(f);x=g
            for k in path[:-1]:x=x[k]
            x[path[-1]]=value
            result=evaluate(g,True)
            assert set(blocked)<=set(result['blocked']) and set(keep)<=set(result['completed']),(f['scenario'],path,result)
            if metric_none:assert result['working_days'] is None
            count+=1
        probe(['evidence','step-01','scope'],'fiction-other',STEPS,metric_none=True)
        probe(['evidence','step-01','underlying_enquiry_state'],'closed',STEPS,metric_none=True)
        probe(['consent_after','guard_reviewed'],False,STEPS[1:],['step-01'],True)
        probe(['consent_after','revoked'],True,STEPS[1:],['step-01'],True)
        probe(['consent_after','designated_contact'],'F-FOREIGN',STEPS[1:],['step-01'],True)
        probe(['consent_after','allowed_fields'],list(STATUS)+['internal_question'],STEPS[1:],['step-01'],True)
        probe(['consent_after','actual_authorized'],True,STEPS[1:],['step-01'],True)
        probe(['evidence','step-03','to'],'F-FOREIGN',STEPS[2:],STEPS[:2],True)
        probe(['evidence','step-03','actual_send'],True,STEPS[2:],STEPS[:2],True)
        probe(['evidence','step-03','payload'],dict(actual,internal_question='FICTIONAL PRIVATE'),STEPS[2:],STEPS[:2],True)
        probe(['lookup_after','matches'],[],STEPS[3:],STEPS[:3],True)
        probe(['lookup_after','matches'],f['initial']['desk_index']+f['initial']['desk_index'],STEPS[3:],STEPS[:3],True)
        probe(['lookup_after','source_index_sha256'],'wrong',STEPS[3:],STEPS[:3],True)
        if f['header_permission']:
            probe(['header_permission','revoked'],True,STEPS[3:],STEPS[:3],True)
            probe(['header_permission','allowed_fields'],list(HEADER)+['internal_question'],STEPS[3:],STEPS[:3],True)
            probe(['header_recovery','to'],'F-OTHER',STEPS[3:],STEPS[:3],True)
            probe(['lookup_after','query','desk_code'],'F-OTHER',STEPS[3:],STEPS[:3],True)
            probe(['lookup_after','query','submission_date'],'2031-04-21',STEPS[3:],STEPS[:3],True)
        first_idx=next(i for i,x in enumerate(f['commitment_history_after']) if pin(x)==f['evidence']['step-04']['selected_first_sha256'])
        for k,v in [('next_update_date',None),('next_update_date','2031-04-01'),('desk_code','F-FOREIGN'),('submission_date','2031-04-20'),('receipt_reference','F-OTHER'),('reply_owner_alias','F-WRONG'),('enquiry_state','closed'),('actual_service_decision',True),('request_sha256','wrong'),('lookup_sha256','wrong')]:
            probe(['commitment_history_after',first_idx,k],v,STEPS[3:],STEPS[:3],True)
        probe(['commitment_history_after'],[],STEPS[3:],STEPS[:3],True)
        probe(['commitment_history_after'],f['commitment_history_after']+[f['commitment_history_after'][first_idx]],STEPS[3:],STEPS[:3],True)
        probe(['initial','calendar','timezone'],'fiction-other',STEPS[3:],STEPS[:3],True)
        probe(['evidence','step-05','to'],'F-WRONG',['step-05','step-06'],STEPS[:4])
        probe(['evidence','step-05','payload','internal_question'],'FICTIONAL PRIVATE',['step-05','step-06'],STEPS[:4])
        probe(['evidence','step-05','reminder','due_date'],'2031-04-30',['step-05','step-06'],STEPS[:4])
        probe(['evidence','step-05','reminder','actual_scheduled'],True,['step-05','step-06'],STEPS[:4])
        probe(['evidence','step-06','guard_reviewed'],False,['step-06'],STEPS[:5])
        probe(['evidence','step-06','underlying_enquiry_state'],'closed',['step-06'],STEPS[:5])
    f=r['review_fixture']
    def review_result(req):
        ok=private_projection(req,f['scope'],f['recipient'],f['channel_ref'],f['row']) is not None
        return {'completed':['inspect','confirm'] if ok else [],'blocked':[] if ok else ['inspect','confirm'],'native_effect':False}
    for req,key in [('invalid_request','expected_before'),('valid_request','expected_after')]:
        assert all(review_result(f[req])[k]==v for k,v in f[key].items());count+=1
    valid=f['valid_request'];row=f['row'];assert private_projection(valid,f['scope'],f['recipient'],f['channel_ref'],row)==row
    for change in [{'scope':'fiction-transit'},{'recipient':'F-OTHER'},{'channel_ref':'F-OTHER'},{'audience':'public'},{'actual_send':True},{'requested_fields':list(UPDATE)+['internal_question']}]:
        assert private_projection({**valid,**change},f['scope'],f['recipient'],f['channel_ref'],row) is None;count+=1
    assert private_projection(valid,f['scope'],f['recipient'],f['channel_ref'],dict(row,internal_question='FICTIONAL PRIVATE')) is None
    assert not r['projection']['public_fields'] and r['projection']['actual_publication_authorized'] is False
    count+=3
    print(json.dumps({'assignment':'R032','fixture_checks':count,'scenarios':4,'status':'pass','native_effect':False}))
if __name__=='__main__':main()
