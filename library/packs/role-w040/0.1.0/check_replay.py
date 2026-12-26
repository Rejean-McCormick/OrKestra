"""Finite fictional calendar evidence checker; not a scheduling or authorization engine."""
from pathlib import Path
from datetime import datetime
from copy import deepcopy
import hashlib
import json

ROOT = Path(__file__).parent
PUBLIC = {'reference', 'time', 'room'}
STEPS = [f'step-{i:02d}' for i in range(1,8)]
NEEDS = [[],[0],[0],[1],[2,3],[2,3],[4,5]]
ACTORS = ['judge','calendar-clerk','registry-clerk','judge','registry-clerk','calendar-clerk','judge']
PATTERNS = ['M04','M10','M09','M35','M47','M48','M32']
GUARDS = [False,False,False,True,False,True,True]

def digest(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def time(x):
    return datetime.fromisoformat(x)

def record(x,scope,actor):
    return x.get('fictional') is True and x.get('actual_effect') is False and x.get('scope')==scope and x.get('actor')==actor and time(x['at']).tzinfo is not None

def public_row(row):
    return set(row)==PUBLIC and all(isinstance(x,str) and x and ' | ' not in x and '\n' not in x for x in row.values())

def project(request,scope,row):
    if request.get('intended_scope')!=scope or set(request.get('fields',[]))!=PUBLIC or len(request['fields'])!=3 or not public_row(row) or request.get('actual_publish',False):
        return None
    return {k:row[k] for k in sorted(PUBLIC)}

def same_calendar(rows,initial,old,new):
    # Exactly one target entry, matching full calendar multiset otherwise.
    if not all(public_row(x) for x in rows):return False
    if [x for x in rows if x['reference']==old['reference']]!=[new]:return False
    return sorted(map(digest,[x for x in rows if x['reference']!=old['reference']]))==sorted(map(digest,[x for x in initial if x['reference']!=old['reference']]))

def valid_print(p,scope,initial,old,new,screen,change,stale):
    v=p['view']
    if not (record(p,scope,'calendar-clerk') and record(v,scope,'calendar-clerk') and p['repeat_search'] is True and p['change_sha256']==digest(change) and p['screen_sha256']==digest(screen) and p['active_links']==[v['link']] and stale['link'] in p['removed_links'] and stale['link'] not in p['active_links'] and v['link']!=stale['link'] and v['version']==change['version'] and time(p['at'])>=max(time(screen['at']),time(v['at']),time(change['at'])) and time(v['at'])>=time(change['at'])):return False
    text='FICTIONAL CALENDAR\n'+''.join(' | '.join(row[k] for k in ('reference','time','room'))+'\n' for row in v['rows'])
    return same_calendar(v['rows'],initial,old,new) and v['rows']==screen['rows'] and v['content']==text and v['content_sha256']==hashlib.sha256(text.encode()).hexdigest()

def valid_receipt(receipt,scope,change,register):
    if not (record(receipt,scope,'registry-clerk') and receipt['version']==change['version'] and receipt['reference']==change['reference'] and receipt['change_sha256']==digest(change) and receipt['recipient_register_sha256']==digest(register)):return False
    recipients=[x['recipient_ref'] for x in register['recipients']]
    ns,rs=receipt['notices'],receipt['replies']
    if len(ns)!=len(recipients) or len(rs)!=len(recipients) or sorted(x['recipient_ref'] for x in ns)!=sorted(recipients) or sorted(x['recipient_ref'] for x in rs)!=sorted(recipients):return False
    for n in ns:
        q=next(x for x in rs if x['recipient_ref']==n['recipient_ref'])
        for obj in (n,q):
            if not (record(obj,scope,'registry-clerk') and obj['reference']==change['reference'] and obj['version']==change['version'] and obj['revised']==change['revised'] and obj['change_sha256']==digest(change)):return False
        if not (q['reply']=='acknowledged' and q['notice_sha256']==digest(n) and time(change['at'])<=time(n['at'])<=time(q['at'])<=time(receipt['at'])):return False
    return True

def evaluate(f, recovered=False):
    scope,ref,old,new=f['scope'],f['reference'],f['old'],f['proposed']
    initial=f['initial']['calendar']; ev=f['evidence']
    i,h,g,c,receipt,screen,close=(ev[s] for s in STEPS)
    req=f['corrected_projection_request'] if recovered else f['projection_request']
    pr=f['print_after'] if recovered else f['print_before']
    if recovered: receipt=f['private_receipt_after']
    summary=f['summary_after']
    valid=[False]*7
    valid[0]=(record(i,scope,ACTORS[0]) and old['reference']==ref==new['reference'] and old!=new and i['reference']==ref and i['old']==old and i['calendar_sha256']==digest(initial) and [x for x in initial if x['reference']==ref]==[old] and all(public_row(x) for x in initial))
    valid[1]=(record(h,scope,ACTORS[1]) and h['reference']==ref and h['old']==old and h['proposed']==new and h['held'] is True and h['availability_checked'] is True and h['bookings']==[x for x in initial if x['reference']!=ref] and not any((x['time'],x['room'])==(new['time'],new['room']) for x in h['bookings']) and time(h['at'])>=time(i['at']))
    valid[2]=(record(g,scope,ACTORS[2]) and g['reference']==ref and g['old_calendar_sha256']==digest(initial) and g['matched_entry_refs']==[ref] and bool(g['recipients']) and len({a['recipient_ref'] for a in g['recipients']})==len(g['recipients']) and time(g['at'])>=time(i['at']))
    valid[3]=(record(c,scope,ACTORS[3]) and c['reference']==ref and c['old']==old and c['revised']==new and c['version']=='fixture-v2' and c['hold_sha256']==digest(h) and c['guard_reviewed'] is True and time(c['at'])>=time(h['at']))
    valid[4]=valid_receipt(receipt,scope,c,g)
    valid[5]=(record(screen,scope,ACTORS[5]) and screen['version']==c['version'] and screen['change_sha256']==digest(c) and screen['guard_reviewed'] is True and record(req,scope,ACTORS[5]) and req['reference']==ref and req['version']==c['version'] and req['change_sha256']==digest(c) and time(c['at'])<=time(req['at'])<=time(screen['at']) and project(req,scope,new)==new and same_calendar(screen['rows'],initial,old,new))
    print_ok=valid_print(pr,scope,initial,old,new,screen,c,f['initial']['print'])
    summary_ok=(record(summary,scope,'registry-clerk') and set(summary)=={'fictional','scope','actor','at','actual_effect','reference','version','change_sha256','expected_count','acknowledged_count','complete','receipt_sha256'} and summary['reference']==ref and summary['version']==c['version'] and summary['change_sha256']==digest(c) and summary['receipt_sha256']==digest(receipt) and summary['expected_count']==summary['acknowledged_count']==len(g['recipients']) and summary['complete'] is True and time(summary['at'])>=time(receipt['at']))
    valid[6]=(record(close,scope,ACTORS[6]) and close['reference']==ref and close['version']==c['version'] and close['guard_reviewed'] is True and close['change_sha256']==digest(c) and close['summary_sha256']==digest(summary) and close['screen_sha256']==digest(screen) and close['print_sha256']==digest(pr) and print_ok and summary_ok and time(close['at'])>=max(time(pr['at']),time(summary['at'])))
    completed=set()
    for _ in STEPS:
        for j,step in enumerate(STEPS):
            if valid[j] and all(STEPS[k] in completed for k in NEEDS[j]):completed.add(step)
    elapsed=None
    if STEPS[3] in completed and STEPS[5] in completed and print_ok:
        elapsed=int((max(time(pr['at']),time(screen['at']))-time(c['at'])).total_seconds()/60)
    return {'completed':sorted(completed),'blocked':sorted(set(STEPS)-completed),'elapsed_minutes':elapsed,'public_entry':new if elapsed is not None else None,'native_effect':False}

def main():
    p=json.loads((ROOT/'pack.json').read_text());r=json.loads((ROOT/'replay.json').read_text())
    assert r['workflow_ref']=='workflow:W040' and r['success_measure']=='Minutes between confirmation of the revised schedule and verification of a single correct public entry.'
    assert r['source_exception']['native_before']=='D07' and r['source_exception']['pattern']=='M42'
    assert len(p['models'])==2 and r['initial']['native_effect'] is False
    count=3
    cases={s['id']:s for s in p['models'][0]['scenarios']}
    assert set(cases)=={f['scenario'] for f in r['scenarios']}
    assert len({f['scope'] for f in r['scenarios']})==3
    count+=2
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
        # Individual negative probes. Keep every otherwise-valid branch intact.
        def probe(path,value,blocked,keep=(),metric_none=False):
            nonlocal count
            g=deepcopy(f); x=g
            for k in path[:-1]:x=x[k]
            x[path[-1]]=value
            out=evaluate(g,True)
            assert set(blocked)<=set(out['blocked']),(f['scenario'],path,out)
            assert set(keep)<=set(out['completed']),(f['scenario'],path,out)
            if metric_none:assert out['elapsed_minutes'] is None
            count+=1
        probe(['evidence','step-01','scope'],'fiction-other',STEPS)
        probe(['evidence','step-02','held'],False,['step-02','step-04','step-05','step-06','step-07'],['step-03'],True)
        probe(['evidence','step-02','availability_checked'],False,['step-02','step-04'],['step-03'])
        probe(['evidence','step-03','matched_entry_refs'],[],['step-03','step-05','step-06','step-07'],['step-04'],True)
        probe(['evidence','step-04','guard_reviewed'],False,['step-04','step-05','step-06','step-07'],['step-02','step-03'],True)
        probe(['private_receipt_after','replies',0,'version'],'fixture-v1',['step-05','step-07'],['step-06'])
        probe(['private_receipt_after','replies',0,'recipient_ref'],'wrong',['step-05','step-07'],['step-06'])
        probe(['private_receipt_after','replies',0,'notice_sha256'],'wrong',['step-05','step-07'],['step-06'])
        probe(['private_receipt_after','replies'],[],['step-05','step-07'],['step-06'])
        probe(['corrected_projection_request','intended_scope'],'fiction-other',['step-06','step-07'],['step-05'],True)
        probe(['corrected_projection_request','fields'],['reference','time','room','recipient_name'],['step-06','step-07'],['step-05'],True)
        probe(['corrected_projection_request','actual_publish'],True,['step-06','step-07'],['step-05'],True)
        probe(['evidence','step-06','guard_reviewed'],False,['step-06','step-07'],['step-05'],True)
        probe(['evidence','step-06','rows'],f['evidence']['step-06']['rows']+[f['old']],['step-06','step-07'],['step-05'],True)
        probe(['evidence','step-06','rows'],[f['proposed']],['step-06','step-07'],['step-05'],True)
        probe(['evidence','step-06','rows'],[dict(f['proposed'],recipient_name='FICTIONAL PRIVATE')]+f['initial']['calendar'][1:],['step-06','step-07'],['step-05'],True)
        probe(['print_after','active_links'],[f['initial']['print']['link']],['step-07'],['step-05','step-06'],True)
        probe(['print_after','removed_links'],[],['step-07'],['step-05','step-06'],True)
        probe(['print_after','view'],f['initial']['print'],['step-07'],['step-06'],True)
        probe(['print_after','view','content_sha256'],'wrong',['step-07'],['step-06'],True)
        probe(['print_after','view','content'],'FICTIONAL PRIVATE DATA',['step-07'],['step-06'],True)
        probe(['print_after','repeat_search'],False,['step-07'],['step-06'],True)
        probe(['summary_after','acknowledged_count'],0,['step-07'],['step-05','step-06'])
        probe(['summary_after','recipient_name'],'FICTIONAL PRIVATE',['step-07'],['step-05','step-06'])
        probe(['evidence','step-07','guard_reviewed'],False,['step-07'],['step-05','step-06'])
    f=r['review_fixture']
    def review_result(request):
        allowed=project(request,f['scope'],f['row']) is not None
        return {'completed':['inspect','repeat'] if allowed else [],'blocked':[] if allowed else ['inspect','repeat'],'native_effect':False}
    for req,expected in [('invalid_request','expected_before'),('valid_request','expected_after')]:
        result=review_result(f[req])
        assert all(result[k]==v for k,v in f[expected].items())
        count+=1
    assert project(f['invalid_request'],f['scope'],f['row']) is None
    assert project(f['valid_request'],f['scope'],f['row'])==f['row']
    assert project(f['valid_request'],f['scope'],dict(f['row'],recipient_name='FICTIONAL PRIVATE')) is None
    assert project(dict(f['valid_request'],intended_scope='fiction-court'),f['scope'],f['row']) is None
    assert project(dict(f['valid_request'],fields=['reference','time']),f['scope'],f['row']) is None
    count+=5
    assert set(r['projection']['allowed_fields'])==PUBLIC and not set(r['projection']['private_fields'])&PUBLIC and r['projection']['public_release_authorized'] is False
    count+=1
    print(json.dumps({'assignment':'R040','fixture_checks':count,'scenarios':4,'status':'pass','native_effect':False}))
if __name__=='__main__':main()
