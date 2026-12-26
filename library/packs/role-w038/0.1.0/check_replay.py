"""Finite W038 worksheet checks: ordinary fictional event labels, no navigation or safety engine."""
import copy
import hashlib
import json
from datetime import datetime
from pathlib import Path

ROOT=Path(__file__).parent
P=json.loads((ROOT/'pack.json').read_text())
R=json.loads((ROOT/'replay.json').read_text())
STEPS=[f'step-{i:02}' for i in range(1,7)]
MODELS={x['id']:x for x in P['models'][0]['scenarios']}
GUARDS={x['local_step']:x['source_guard'] for x in R['decision_mapping']}
FIELDS=set(R['projection']['allowed_candidate_fields'])
CHECKS=0

def test(condition):
    global CHECKS
    if not condition:raise AssertionError('R038 fixture assertion failed')
    CHECKS+=1

def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def at(value):
    dt=datetime.fromisoformat(value)
    assert dt.tzinfo is not None
    return dt

def verified_booking(b,visit,when):
    return (b['fictional'] is True and b['scope']==visit['scope'] and b['event_ref']==visit['event_ref'] and
            b['room_ref']==visit['room_ref'] and b['room_number']==visit['room_number'] and b['room_label']==visit['door_label'] and
            b['status']=='current' and b['verified_by']=='centre-manager' and b['actual_read'] is False and
            at(visit['observed_at'])<=at(b['verified_at'])<=at(when)<at(b['valid_until']))

def projection(payload,old,b,visit):
    return (set(payload)==FIELDS and payload['fictional'] is True and payload['status']=='public-candidate' and
            all(payload[k]==old[k] for k in ('listing_ref','event_ref','event_title','venue_label')) and payload['revision']==old['revision']+1 and
            payload['room_label']==b['room_label']==visit['door_label'] and visit['internal_visit_note'] not in json.dumps(payload))

def reader(req,review):
    payload=review['listing_candidate']
    return (req['fictional'] is True and req['scope']==review['scope'] and req['event_ref']==payload['event_ref'] and
            req['audience']=='visitor-team-candidate' and req['listing_ref']==payload['listing_ref'] and
            req['listing_revision']==payload['revision'] and req['listing_sha256']==review['listing_sha256']==digest(payload) and
            req['actual_read_authorized'] is False and req['actual_send'] is False)

def full_cycle(cycle,listing,scope):
    """Confirm an entire finite loop, including wrap-around, not one current-looking slide."""
    f=cycle['feed'];obs=cycle['observations'];slides=f['slides']
    if not (cycle['fictional'] is True and cycle['scope']==scope and cycle['observed_by']=='centre-manager' and
        cycle['complete_cycle_observed'] is True and cycle['actual_display_observed'] is False and
        f['fictional'] is True and f['scope']==scope and f['event_ref']==listing['event_ref'] and
        f['link_ref']==listing['listing_ref'] and f['link_revision']==listing['revision'] and f['link_sha256']==digest(listing)
        and f['actual_feed_write'] is False and f['sha256']==digest({k:v for k,v in f.items() if k!='sha256'})):
        return False
    if not (len(slides)==3 and [s['slot'] for s in slides]==['welcome','workshop','reminder'] and
            [s['kind'] for s in slides]==['neutral','event','neutral'] and
            all(type(s['duration_seconds']) is int and s['duration_seconds']>0 for s in slides)):
        return False
    event=slides[1]
    if not (all(set(slides[i])=={'slot','kind','duration_seconds'} for i in (0,2)) and
            set(event)=={'slot','kind','duration_seconds','event_ref','room_label','listing_revision','listing_sha256'}):
        return False
    if not (event['event_ref']==listing['event_ref'] and event['room_label']==listing['room_label'] and
            event['listing_revision']==listing['revision'] and event['listing_sha256']==digest(listing)):
        return False
    expected=slides+[slides[0]]
    if not (len(obs)==len(expected) and len({x['observation_id'] for x in obs})==len(expected)):
        return False
    if not all(x['scope']==scope and x['feed_sha256']==f['sha256'] and x['slide']==s for x,s in zip(obs,expected)):
        return False
    elapsed=[(at(n['observed_at'])-at(o['observed_at'])).total_seconds() for o,n in zip(obs,obs[1:])]
    return elapsed==[s['duration_seconds'] for s in slides] and sum(elapsed)>0

def surface_valid(surface,listing,scope):
    if surface['mode']=='display':
        return full_cycle(surface['cycle'],listing,scope)
    if surface['mode']=='bulletin':
        b=surface['bulletin']
        return (b['fictional'] is True and b['scope']==scope and b['listing_candidate']==listing and
                b['listing_sha256']==digest(listing) and b['reviewed_by']=='centre-manager' and b['actual_posting'] is False)
    return False

def surface_time(surface):
    if surface['mode']=='display':return at(surface['cycle']['observations'][-1]['observed_at'])
    return at(surface['bulletin']['observed_at'])

def surface_start(surface):
    if surface['mode']=='display':return at(surface['cycle']['observations'][0]['observed_at'])
    return surface_time(surface)

def walk_measure(w,listing,booking,scope,surface):
    """Count each distinct wrong room stop occurrence on this complete finite fixture trace."""
    if not (w['fictional'] is True and w['scope']==scope and w['actor']=='volunteer' and w['event_ref']==listing['event_ref'] and
        w['listing_ref']==listing['listing_ref'] and w['listing_revision']==listing['revision'] and w['listing_sha256']==digest(listing) and
        w['followed_revised_listing'] is True and w['complete_for_fixture'] is True and w['actual_walk'] is False):
        return None
    stops=w['stops']
    if not (len(stops)>=2 and len({x['stop_id'] for x in stops})==len(stops) and stops[0]['kind']=='reception' and
            'room_ref' not in stops[0] and all(x['scope']==scope for x in stops) and
            all(x['kind']=='room-stop' and x.get('room_ref') and x.get('observed_label') for x in stops[1:]) and
            all(at(x['observed_at'])<at(y['observed_at']) for x,y in zip(stops,stops[1:])) and
            at(stops[0]['observed_at'])>=surface_time(surface)):
        return None
    target=booking['room_ref'];goal=stops[-1]
    if (goal['room_ref']!=target or goal['observed_label']!=listing['room_label'] or
        any(x['room_ref']==target for x in stops[1:-1])):
        return None
    return sum(x['room_ref']!=target for x in stops[1:])

def check_fixture(f,recovered=False):
    s=MODELS[f['scenario']];scope=f['scope'];es=f['evidence'];rec=f['interruption']['recovery_evidence'];kind=rec['kind']
    initial=f['initial'];old=initial['old_listing'];visit=initial['visit'];booking=es['step-02']['body']['booking']
    issue=es['step-03']['body']['follow_up'];review=es['step-04']['body']['reviewed_listing'];listing=review['listing_candidate']
    req=es['step-04']['body']['visitor_request'];surface=es['step-05']['body']['surface'];walk=es['step-05']['body']['walkthrough']
    close=es['step-06']['body']['closure'];host=close['host_confirmation'];completed=[];metric=None
    for i,st in enumerate(s['steps']):
        sid=st['id'];e=es[sid];body=e['body']
        if (e['scope']!=scope or e['actor']!=st['role'] or e['step']!=sid or e['fictional'] is not True or
            not set(st['needs'])<=set(completed) or (GUARDS[sid] and body.get('guard_reviewed') is not True)):
            continue
        if sid==f['interruption']['before']:
            if not recovered or not (rec['fictional'] is True and rec['scope']==scope and rec['reviewed_by']=='centre-manager' and
                rec['actual_effect'] is False and rec['retained_visit_sha256']==digest(visit)):
                continue
            if kind=='feed':
                previous=initial['old_display'];new=surface['cycle']
                if not (rec['old_display']==previous and full_cycle(previous,old,scope) and
                    old['room_label']!=listing['room_label'] and rec['replacement_surface']==surface and
                    previous['feed']['feed_ref']==new['feed']['feed_ref'] and new['feed']['revision']>previous['feed']['revision'] and
                    rec['old_link_sha256']==previous['feed']['link_sha256']==digest(old) and
                    rec['new_link_sha256']==new['feed']['link_sha256']==digest(listing) and
                    rec['retained_booking_sha256']==digest(booking) and rec['retained_issue_sha256']==digest(issue) and
                    rec['retained_listing_sha256']==digest(listing) and rec['full_cycle_watched'] and
                    surface_valid(surface,listing,scope) and at(previous['observations'][-1]['observed_at'])<at(new['observations'][0]['observed_at']) and
                    surface_time(surface)<=at(rec['reviewed_at'])<=at(walk['stops'][0]['observed_at'])):
                    continue
            elif kind=='scope':
                wrong=initial['preview_request']
                if not (rec['rejected_request']==wrong and wrong['scope']!=scope and wrong['event_ref']!=listing['event_ref'] and
                    rec['corrected_request']==req and reader(req,review) and rec['wrong_scope_payload_returned'] is False and
                    rec['retained_booking_sha256']==digest(booking) and rec['retained_issue_sha256']==digest(issue) and
                    rec['bulletin']==surface and surface['mode']=='bulletin' and surface_valid(surface,listing,scope)):
                    continue
            elif kind=='booking':
                refused=initial['booking']
                if not (rec['refused_booking']==refused and refused['scope']==scope and refused['event_ref']==visit['event_ref'] and
                    refused['status']=='superseded' and refused['room_ref']!=visit['room_ref'] and refused['actual_read'] is False and
                    rec['corrected_booking']==booking and booking['booking_ref']==refused['booking_ref'] and
                    booking['revision']>refused['revision'] and at(refused['valid_until'])<at(booking['verified_at']) and
                    rec['retained_observation_sha256']==digest(visit) and rec['old_record_retained_as_superseded'] and
                    verified_booking(booking,visit,rec['reviewed_at'])):
                    continue
            else:continue
        if i==0:
            ok=(body['visit']==visit and visit['fictional'] is True and visit['scope']==scope and visit['purpose']=='ordinary-event-directions' and
                visit['actual_visit'] is False and initial['actual_publication_authorized'] is False and
                old['fictional'] is True and set(old)==FIELDS and old['status']=='public-candidate' and
                old['listing_ref']==visit['listing_ref'] and old['event_ref']==visit['event_ref'] and old['venue_label']==f['organization'] and
                old['revision']==visit['listing_revision']==1 and digest(old)==visit['listing_sha256'] and
                visit['calendar_label']==old['room_label'] and visit['calendar_label']!=visit['door_label'] and
                bool(visit['room_ref']) and bool(visit['room_number']))
        elif i==1:
            ok=(verified_booking(booking,visit,booking['verified_at']) and (kind=='booking' or booking==initial['booking']))
        elif i==2:
            ag=issue['host_agreement']
            ok=(issue['fictional'] is True and issue['scope']==scope and issue['issue_type']=='calendar-label-mismatch' and
                issue['event_ref']==visit['event_ref'] and issue['listing_ref']==old['listing_ref'] and issue['old_listing_revision']==old['revision'] and
                issue['old_listing_sha256']==digest(old) and issue['visit_sha256']==digest(visit) and issue['booking_sha256']==digest(booking) and
                issue['assigned_to']=='centre-manager' and issue['proposed_by']=='firefighter' and issue['actual_assignment'] is False and
                issue['safety_assessment'] is False and ag['fictional'] is True and ag['role']=='workshop-host' and ag['scope']==scope and
                at(booking['verified_at'])<=at(ag['agreed_at'])<=at(issue['recorded_at'])<at(ag['review_at']))
        elif i==3:
            ok=(review['fictional'] is True and review['scope']==scope and review['reviewed_by']=='centre-manager' and
                review['synthetic_visible_candidate'] is True and review['public_release_authorized'] is False and body['actual_publication'] is False and
                review['listing_sha256']==digest(listing) and review['booking_sha256']==digest(booking) and review['follow_up_sha256']==digest(issue) and
                projection(listing,old,booking,visit) and reader(req,review) and at(issue['recorded_at'])<=at(review['reviewed_at'])<=at(req['requested_at']) and
                verified_booking(booking,visit,review['reviewed_at']))
        elif i==4:
            if not surface_valid(surface,listing,scope):continue
            metric=walk_measure(walk,listing,booking,scope,surface)
            ok=(metric is not None and body['actual_walk'] is False and surface_start(surface)>=at(review['reviewed_at']) and
                verified_booking(booking,visit,walk['stops'][-1]['observed_at']))
        else:
            ok=(close['fictional'] is True and close['scope']==scope and close['issue_ref']==issue['issue_ref'] and
                close['reviewed_by']=='firefighter' and close['walkthrough_sha256']==digest(walk) and close['booking_sha256']==digest(booking) and
                close['listing_sha256']==digest(listing) and close['compared_final_door'] is True and close['calendar_issue_candidate_closed'] is True and
                close['actual_state_write'] is False and close['safety_certification'] is False and host['fictional'] is True and host['scope']==scope and
                host['actor']=='workshop-host' and host['event_ref']==listing['event_ref'] and host['issue_ref']==issue['issue_ref'] and
                host['calendar_label']==listing['room_label']==host['door_label']==visit['door_label']==walk['stops'][-1]['observed_label'] and
                host['listing_sha256']==digest(listing) and host['walkthrough_sha256']==digest(walk) and
                host['calendar_label_fix_confirmed'] is True and host['residual_wrong_room_stops']==metric and
                (bool(host['residual_followup']) if metric else host['residual_followup'] is None) and
                host['actual_acceptance'] is False and host['safety_certification'] is False and
                at(walk['stops'][-1]['observed_at'])<=at(host['confirmed_at'])<=at(close['reviewed_at'])<=at(issue['host_agreement']['review_at']))
        if ok:completed.append(sid)
    return {'completed':completed,'blocked':[x for x in STEPS if x not in completed],'walkthrough_eligible':'step-05' in completed,
            'metric_count':metric if 'step-05' in completed else None,'calendar_issue_closed':'step-06' in completed,
            'actual_effect':False,'public_release_authorized':False}

def public_candidate(payload,req,review):
    return (set(payload)==FIELDS and payload==review['listing_candidate'] and reader(req,review) and
            review['public_release_authorized'] is False and payload['status']=='public-candidate')

def negative(f,step,change):
    q=copy.deepcopy(f);change(q);test(step in check_fixture(q,True)['blocked'])

def main():
    native=[('D01','M17',False),('D02','M38',False),('D03','M22',False),('D04','M42',True),('D05','M19',False),('D06','M59',True)]
    test([(x['native_decision'],x['pattern'],x['source_guard']) for x in R['decision_mapping']]==native)
    test(R['source_exception']['native_before']=='D05' and R['source_exception']['pattern']=='M50')
    test(R['success_measure']=='Count wrong-room stops when a volunteer follows the revised event listing from reception.')
    test({x['scenario'] for x in R['scenarios']}==set(MODELS))
    test(len({x['scope'] for x in R['scenarios']})==3)
    for f in R['scenarios']:
        s=MODELS[f['scenario']];before=check_fixture(f);after=check_fixture(f,True);eb=f['expected_before_recovery'];ea=f['expected_after_recovery']
        for k in ('completed','blocked','walkthrough_eligible','metric_count','calendar_issue_closed','actual_effect'):test(before[k]==eb[k])
        for k in ('completed','metric_count','calendar_issue_closed','actual_effect','public_release_authorized'):test(after[k]==ea[k])
        test(after['blocked']==[] and after['walkthrough_eligible'])
        test(set(before['completed'])<=set(after['completed']))
        test([x['scope'] for x in s['steps']]==[f['scope']]*6)
        test([(x['id'],x['pattern_ref'],x['needs']) for x in s['steps']]==[(x['local_step'],'pattern:'+x['pattern'],x['needs']) for x in R['decision_mapping']])
        e=f['evidence'];review=e['step-04']['body']['reviewed_listing'];listing=review['listing_candidate'];booking=e['step-02']['body']['booking'];surface=e['step-05']['body']['surface'];walk=e['step-05']['body']['walkthrough']
        test((listing['listing_ref'],listing['revision'])==(ea['listing_ref'],ea['listing_revision']))
        test(set(listing)==FIELDS and not (set(listing)&set(R['projection']['private_fields'])))
        test(public_candidate(listing,e['step-04']['body']['visitor_request'],review))
        for st in ('step-04','step-06'):negative(f,st,lambda q,st=st:q['evidence'][st]['body'].update(guard_reviewed=False))
        negative(f,'step-02',lambda q:q['evidence']['step-02']['body']['booking'].update(room_ref='OTHER'))
        negative(f,'step-02',lambda q:q['evidence']['step-02']['body']['booking'].update(status='superseded'))
        negative(f,'step-02',lambda q:q['evidence']['step-02']['body']['booking'].update(valid_until=q['evidence']['step-02']['body']['booking']['verified_at']))
        negative(f,'step-03',lambda q:q['evidence']['step-03']['body']['follow_up'].update(assigned_to='firefighter'))
        negative(f,'step-04',lambda q:q['evidence']['step-04']['body']['visitor_request'].update(scope='wrong-scope'))
        def wrong_label(q):
            r=q['evidence']['step-04']['body']['reviewed_listing'];r['listing_candidate']['room_label']='WRONG';r['listing_sha256']=digest(r['listing_candidate'])
            q['evidence']['step-04']['body']['visitor_request']['listing_sha256']=r['listing_sha256']
        negative(f,'step-04',wrong_label)
        negative(f,'step-04',lambda q:q['evidence']['step-04']['body']['reviewed_listing']['listing_candidate'].update(internal_visit_note='PRIVATE'))
        negative(f,'step-05',lambda q:q['evidence']['step-05']['body']['walkthrough'].update(listing_revision=1))
        negative(f,'step-05',lambda q:q['evidence']['step-05']['body']['walkthrough']['stops'][0].update(kind='room-stop'))
        negative(f,'step-05',lambda q:q['evidence']['step-05']['body']['walkthrough']['stops'][-1].update(room_ref='WRONG'))
        negative(f,'step-05',lambda q:q['evidence']['step-05']['body']['walkthrough']['stops'][-1].update(observed_label='WRONG'))
        negative(f,'step-05',lambda q:q['evidence']['step-05']['body']['walkthrough'].update(complete_for_fixture=False))
        negative(f,'step-05',lambda q:q['evidence']['step-05']['body']['walkthrough']['stops'][-1].update(stop_id=q['evidence']['step-05']['body']['walkthrough']['stops'][0]['stop_id']))
        negative(f,'step-06',lambda q:q['evidence']['step-06']['body']['closure']['host_confirmation'].update(calendar_label_fix_confirmed=False))
        negative(f,'step-06',lambda q:q['evidence']['step-06']['body']['closure']['host_confirmation'].update(residual_wrong_room_stops=99))
        q=copy.deepcopy(f);q['evidence']['step-06']['body']['closure']['host_confirmation']['calendar_label_fix_confirmed']=False
        a=check_fixture(q,True);test(a['metric_count']==ea['metric_count'] and not a['calendar_issue_closed'] and 'step-05' in a['completed'])
        test(walk_measure(walk,listing,booking,f['scope'],surface)==ea['metric_count'])
        if surface['mode']=='display':
            cycle=surface['cycle']
            test(full_cycle(cycle,listing,f['scope']))
            q=copy.deepcopy(cycle);q['observations']=q['observations'][:2];test(not full_cycle(q,listing,f['scope']))
            q=copy.deepcopy(cycle);q['observations'][-1]['observed_at']=q['observations'][-2]['observed_at'];test(not full_cycle(q,listing,f['scope']))
            q=copy.deepcopy(cycle);q['observations'][1]['slide']['room_label']='WRONG';test(not full_cycle(q,listing,f['scope']))
            q=copy.deepcopy(cycle);q['feed']['link_revision']=1;q['feed']['sha256']=digest({k:v for k,v in q['feed'].items() if k!='sha256'});test(not full_cycle(q,listing,f['scope']))
            q=copy.deepcopy(cycle);q['feed']['slides'][0]['internal_visit_note']='PRIVATE'
            q['feed']['sha256']=digest({k:v for k,v in q['feed'].items() if k!='sha256'})
            for x in q['observations']:
                x['feed_sha256']=q['feed']['sha256']
                if x['slide']['slot']=='welcome':x['slide']=q['feed']['slides'][0]
            test(not full_cycle(q,listing,f['scope']))
        else:
            q=copy.deepcopy(surface);q['bulletin']['actual_posting']=True;test(not surface_valid(q,listing,f['scope']))
    original,transfer,correction=R['scenarios']
    negative(original,'step-05',lambda q:q['interruption']['recovery_evidence'].update(full_cycle_watched=False))
    negative(original,'step-05',lambda q:q['interruption']['recovery_evidence'].update(new_link_sha256=q['interruption']['recovery_evidence']['old_link_sha256']))
    negative(transfer,'step-04',lambda q:q['interruption']['recovery_evidence'].update(wrong_scope_payload_returned=True))
    negative(transfer,'step-06',lambda q:q['evidence']['step-06']['body']['closure']['host_confirmation'].update(residual_followup=None))
    e=transfer['evidence'];w=copy.deepcopy(e['step-05']['body']['walkthrough'])
    repeated=copy.deepcopy(w['stops'][1]);repeated['stop_id']='F-DISTINCT-REPEAT-WRONG-STOP';repeated['observed_at']=repeated['observed_at'].replace('09:33','09:34')
    w['stops'].insert(2,repeated)
    test(walk_measure(w,e['step-04']['body']['reviewed_listing']['listing_candidate'],e['step-02']['body']['booking'],transfer['scope'],e['step-05']['body']['surface'])==2)
    negative(correction,'step-02',lambda q:q['interruption']['recovery_evidence'].update(old_record_retained_as_superseded=False))
    pr=R['projection_review'];payload=pr['revised_candidate'];req=pr['reader_request'];review=pr['reviewed_listing']
    test(not public_candidate(pr['initial_candidate'],req,review));test(public_candidate(payload,req,review))
    for change in ({'scope':'fiction-library'},{'event_ref':'OTHER'},{'listing_revision':1},{'listing_sha256':'0'*64},{'actual_read_authorized':True}):
        test(not public_candidate(payload,{**req,**change},review))
    test(not pr['public_release_authorized'] and not pr['native_effect'])
    print(json.dumps({'assignment':'R038','fixture_checks':CHECKS,'main_scenarios':3,'projection_review_scenarios':1,'status':'pass','native_effect':False}))
if __name__=='__main__':main()
