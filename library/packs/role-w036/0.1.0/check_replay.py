"""Read-only source-specific fictional assertions; no owner APIs or effects."""
import copy
import hashlib
import json
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).parent
P = json.loads((ROOT/'pack.json').read_text())
R = json.loads((ROOT/'replay.json').read_text())
STEPS = [f'step-{i:02}' for i in range(1,7)]
MODELS = {s['id']:s for s in P['models'][0]['scenarios']}
GUARDS = {x['local_step']: x['source_guard'] for x in R['decision_mapping']}
CHECKS = 0

def test(condition):
    global CHECKS
    if not condition:
        raise AssertionError('R036 fixture assertion failed')
    CHECKS += 1

def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def at(value):
    dt = datetime.fromisoformat(value)
    assert dt.tzinfo is not None
    return dt

def valid_entry(x, case):
    return (x['fictional'] is True and x['scope']==case['scope'] and
            x['ticket_number']==case['ticket_number'] and x['return_ref']==case['return_ref'] and
            x['sha256']==hashlib.sha256(x['content'].encode()).hexdigest() and
            at(x['first_submitted_at'])<=at(x['version_received_at']) and bool(x['content']))

def readable_sketch(x, case):
    # Deliberately limited to the fixture text, not a real image inspector.
    return valid_entry(x,case) and 'ROOM OUTLINE: rectangle' in x['content'] and 'SEAT LABELS: S1, S2, S3' in x['content']

def manifest(entries):
    return [{k:x[k] for k in ('slot','attachment_id','revision','sha256','first_submitted_at')} for x in entries]

def valid_receipt(receipt, case, entries, missing):
    return (receipt['fictional'] is True and receipt['scope']==case['scope'] and
            all(receipt[k]==case[k] for k in ('ticket_number','return_ref','receipt_ref')) and
            receipt['recipient']==case['group_label'] and receipt['received']==manifest(entries) and
            receipt['missing']==missing and receipt['booking_decision']=='undecided' and
            receipt['actual_delivery_authorized'] is False)

def instructions_clear(receipt, case):
    return (receipt['return_channel']=='fixture-north-return' and
            'North intake return port' in receipt['instructions'] and
            case['return_ref'] in receipt['instructions'] and
            case['checklist'][2] in receipt['instructions'])

def visit_measure(log, first, scope):
    if log['scope']!=scope or not log['complete_for_fixture'] or log['actual_visits_recorded']:
        return None
    seen = {}
    for v in log['visits']:
        if v['scope']!=scope or not at(log['from'])<=at(v['at'])<=at(log['through']):
            return None
        if v['visit_id'] in seen and seen[v['visit_id']]!=v:
            return None
        seen[v['visit_id']]=v
    attributable = [v for v in seen.values() if v['kind']=='repeat-counter-visit'
                    and v['cause']=='unclear-first-receipt-instructions']
    if any(v['first_receipt_revision']!=1 or v.get('first_receipt_sha256')!=digest(first)
           or at(v['at'])<=at(first['issued_at']) for v in attributable):
        return None
    if attributable and first['return_channel']=='fixture-north-return':
        return None
    return len(attributable)

def check_fixture(f, recovered=False):
    """Evaluate only this finite evidence worksheet; not a workflow engine."""
    s=MODELS[f['scenario']]; case=f['initial']['case']; scope=f['scope']; slots=case['checklist']
    es=f['evidence']; recovery=f['interruption']['recovery_evidence']; kind=recovery['kind']
    completed=[]; metric=None
    entries=f['initial']['entries']; first=es['step-02']['body']['first_receipt']
    incoming=es['step-03']['body']['submission']; active=es['step-03']['body']['active_partial_receipt']
    final=es['step-04']['body']['checklist']; q=es['step-05']['body']['queue']
    current=es['step-06']['body']['updated_receipt']; ack=es['step-06']['body']['acknowledgement']
    for i,st in enumerate(s['steps']):
        sid=st['id']; e=es[sid]; body=e['body']
        if (e['scope']!=scope or e['actor']!=st['role'] or e['step']!=sid or e['fictional'] is not True
            or not set(st['needs'])<=set(completed) or (GUARDS[sid] and body.get('guard_reviewed') is not True)):
            break
        if sid==f['interruption']['before']:
            if not recovered or not (recovery['fictional'] is True and recovery['scope']==scope and
                recovery['actual_effect'] is False and recovery['reviewed_by']=='public-service-counter-clerk' and
                recovery['retained_entries']==entries and recovery['old_receipt']==first):
                break
            if kind=='blank':
                if not (recovery['old_submission']==incoming and not incoming['content'] and
                    incoming['sha256']==hashlib.sha256(b'').hexdigest() and
                    incoming['ticket_number']==case['ticket_number'] and incoming['return_ref']==case['return_ref'] and
                    recovery['replacement']==final[2] and recovery['requested_through']==case['return_ref'] and
                    recovery['original_submission_date_retained'] and recovery['reviewed_room_outline'] and recovery['reviewed_seat_labels'] and
                    final[2]['attachment_id']==incoming['attachment_id'] and final[2]['revision']==incoming['revision']+1 and
                    final[2]['first_submitted_at']==incoming['first_submitted_at'] and
                    at(final[2]['version_received_at'])>at(incoming['version_received_at']) and readable_sketch(final[2],case)):
                    break
            elif kind=='instruction':
                if not (not instructions_clear(first,case) and recovery['clarified_receipt']==active and
                        valid_receipt(active,case,entries,[slots[2]]) and active['revision']==2 and
                        instructions_clear(active,case) and recovery['acknowledged_by']==case['group_label'] and
                        recovery['retained_receipt_ref']==case['receipt_ref'] and
                        at(first['issued_at'])<at(active['issued_at'])<at(incoming['first_submitted_at'])):
                    break
            elif kind=='wrong-ticket':
                if not (recovery['refused_submission']==incoming and
                    incoming['ticket_number']!=case['ticket_number'] and incoming['return_ref']!=case['return_ref'] and
                    recovery['wrong_ticket_payload_read'] is False and recovery['wrong_ticket_case_mutated'] is False and
                    recovery['replacement']==final[2] and recovery['requested_through']==case['return_ref'] and
                    final[2]['revision']==2 and at(final[2]['first_submitted_at'])>at(incoming['first_submitted_at']) and
                    readable_sketch(final[2],case)):
                    break
            else:
                break
        if i==0:
            ok=(body['case']==case and body['entries']==entries and case['fictional'] and case['scope']==scope
                and case['booking_decision']=='undecided' and f['initial']['booking_authorized'] is False
                and len(slots)==len(set(slots))==3 and [v['slot'] for v in entries]==slots[:2]
                and all(valid_entry(v,case) for v in entries)
                and len({v['sha256'] for v in entries})==2 and len({v['attachment_id'] for v in entries})==2)
        elif i==1:
            ok=(valid_receipt(first,case,entries,[slots[2]]) and first['revision']==1 and first['tracking_number'] is None and
                first['review_status']=='incomplete' and case['return_ref'] in first['instructions'] and
                slots[2].split('-')[-1] in first['instructions'] and
                at(first['issued_at'])>=max(at(x['version_received_at']) for x in entries))
        elif i==2:
            ia=body['submission_ack']
            ok=(valid_receipt(active,case,entries,[slots[2]]) and instructions_clear(active,case) and
                incoming['fictional'] is True and incoming['scope']==scope and
                incoming['slot']==slots[2] and ia['scope']==scope and
                all(ia[k]==incoming[k] for k in ('ticket_number','return_ref','attachment_id','revision')) and
                ia['received_only'] is True and ia['readability_verified'] is False and
                ia['submission_at']==incoming['first_submitted_at'] and at(ia['submission_at'])>at(active['issued_at']) and
                (kind=='wrong-ticket' or (incoming['ticket_number']==case['ticket_number'] and incoming['return_ref']==case['return_ref'])))
        elif i==3:
            ok=(len(final)==3 and final[:2]==entries and [x['slot'] for x in final]==slots and
                len({x['attachment_id'] for x in final})==3 and len({x['sha256'] for x in final})==3 and
                all(valid_entry(x,case) for x in final) and readable_sketch(final[2],case) and
                (kind!='instruction' or final[2]==incoming) and
                body['match_ref']==case['return_ref'] and body['all_readable'] is True)
        elif i==4:
            ok=(q['fictional'] is True and q['scope']==scope and q['ticket_number']==case['ticket_number'] and
                q['accepted_by']=='booking-clerk' and q['booking_decision']=='undecided' and
                q['status']=='queued-for-review' and q['actual_queue_write'] is False and
                bool(q['tracking_number']) and body['complete_evidence_sha256']==digest(final) and
                at(q['accepted_at'])>=max(at(x['version_received_at']) for x in final))
        else:
            metric=visit_measure(body['visit_log'],first,scope)
            ok=(valid_receipt(current,case,final,[]) and current['revision']==active['revision']+1 and
                current['review_status']==q['status'] and current['tracking_number']==q['tracking_number'] and
                ack['fictional'] is True and ack['scope']==scope and ack['recipient']==case['group_label'] and
                ack['ticket_number']==case['ticket_number'] and ack['receipt_ref']==case['receipt_ref'] and
                ack['receipt_revision']==current['revision'] and ack['receipt_sha256']==digest(current) and
                ack['found_slots']==slots and ack['found_review_status']==q['status'] and
                ack['found_tracking_number']==q['tracking_number'] and ack['actual_delivery'] is False and
                at(q['accepted_at'])<=at(current['issued_at'])<=at(ack['acknowledged_at']) and metric is not None)
        if not ok:break
        completed.append(sid)
    return {'completed':completed,'blocked':[x for x in STEPS if x not in completed],
            'eligible_attachment_count':3 if 'step-04' in completed else 2,
            'queue_eligible':'step-04' in completed,'metric_count':metric if 'step-06' in completed else None,
            'booking_authorized':False,'native_effect':False}

def public_candidate(payload, expected):
    return set(payload)=={'ticket_number','status'} and payload==expected

def private_candidate(req, receipt, scope):
    return (req['scope']==scope==receipt['scope'] and req['recipient']==receipt['recipient'] and
            req['receipt_ref']==receipt['receipt_ref'] and req['receipt_revision']==receipt['revision'] and
            req['receipt_sha256']==digest(receipt) and req['actual_read_authorized'] is False)

def negative(f, step, change):
    q=copy.deepcopy(f)
    change(q)
    test(step in check_fixture(q,True)['blocked'])

def main():
    source=[('D01','M09',False),('D02','M26',False),('D03','M25',False),('D04','M23',True),('D05','M26',False),('D06','M53',True)]
    test([(x['native_decision'],x['pattern'],x['source_guard']) for x in R['decision_mapping']]==source)
    test(R['source_exception']['pattern']=='M32' and R['source_exception']['native_before']=='D04')
    test(R['success_measure']=='Count repeat visits caused by unclear instructions on the first receipt.')
    test({x['scenario'] for x in R['scenarios']}==set(MODELS))
    test(len({x['scope'] for x in R['scenarios']})==3)
    for f in R['scenarios']:
        s=MODELS[f['scenario']]; before=check_fixture(f); after=check_fixture(f,True); eb=f['expected_before_recovery']; ea=f['expected_after_recovery']
        for k in ('completed','blocked','eligible_attachment_count','queue_eligible','metric_count','booking_authorized'):
            test(before[k]==eb[k])
        for k in ('completed','eligible_attachment_count','metric_count','native_effect'):
            test(after[k]==ea[k])
        test(after['blocked']==[] and after['queue_eligible'] and not ea['actual_booking'])
        test(set(before['completed'])<=set(after['completed']))
        test([x['scope'] for x in s['steps']]==[f['scope']]*6)
        test([(x['id'],x['pattern_ref'],x['needs']) for x in s['steps']]==[(x['local_step'],'pattern:'+x['pattern'],x['needs']) for x in R['decision_mapping']])
        e=f['evidence']; receipt=e['step-06']['body']['updated_receipt']; queue=e['step-05']['body']['queue']
        test((receipt['receipt_ref'],receipt['revision'])==(ea['receipt_ref'],ea['receipt_revision']))
        test(public_candidate({'ticket_number':queue['ticket_number'],'status':queue['status']},ea['queue_candidate']))
        negative(f,'step-04',lambda q:q['evidence']['step-04']['body'].update(guard_reviewed=False))
        negative(f,'step-06',lambda q:q['evidence']['step-06']['body'].update(guard_reviewed=False))
        negative(f,'step-04',lambda q:q['evidence']['step-04']['body']['checklist'][0].update(revision=9))
        negative(f,'step-04',lambda q:q['evidence']['step-04']['body']['checklist'][2].update(sha256=q['evidence']['step-04']['body']['checklist'][0]['sha256']))
        negative(f,'step-04',lambda q:q['evidence']['step-04']['body']['checklist'][2].update(attachment_id=q['evidence']['step-04']['body']['checklist'][0]['attachment_id']))
        def copy_existing_content(q):
            items=q['evidence']['step-04']['body']['checklist']
            items[2].update(content=items[0]['content'],sha256=items[0]['sha256'])
        negative(f,'step-04',copy_existing_content)
        negative(f,'step-03',lambda q:q['evidence']['step-03'].update(scope='unrelated'))
        negative(f,'step-05',lambda q:q['evidence']['step-05']['body']['queue'].update(booking_decision='booked'))
        negative(f,'step-06',lambda q:q['evidence']['step-06']['body']['updated_receipt'].update(receipt_ref='other'))
        negative(f,'step-06',lambda q:q['evidence']['step-06']['body']['acknowledgement'].update(recipient='other'))
        negative(f,'step-06',lambda q:q['evidence']['step-06']['body']['acknowledgement'].update(receipt_revision=1))
        negative(f,'step-06',lambda q:q['evidence']['step-06']['body']['visit_log'].update(complete_for_fixture=False))
        test(visit_measure(e['step-06']['body']['visit_log'],e['step-02']['body']['first_receipt'],f['scope'])==ea['metric_count'])
        q=copy.deepcopy(e['step-06']['body']['visit_log']); q['visits'].append(copy.deepcopy(q['visits'][-1]))
        test(visit_measure(q,e['step-02']['body']['first_receipt'],f['scope'])==ea['metric_count'])
        q['visits'][-1]['cause']='conflicting-cause'
        test(visit_measure(q,e['step-02']['body']['first_receipt'],f['scope']) is None)
        test(visit_measure({**q,'scope':'wrong-scope'},e['step-02']['body']['first_receipt'],f['scope']) is None)
    original,transfer,correction=R['scenarios']
    negative(original,'step-04',lambda q:q['interruption']['recovery_evidence'].update(original_submission_date_retained=False))
    def shifted(q):
        q['interruption']['recovery_evidence']['replacement']['first_submitted_at']='2031-02-04T10:20:00+00:00'
        q['evidence']['step-04']['body']['checklist'][2]['first_submitted_at']='2031-02-04T10:20:00+00:00'
    negative(original,'step-04',shifted)
    negative(original,'step-04',lambda q:q['interruption']['recovery_evidence'].update(reviewed_room_outline=False))
    negative(transfer,'step-03',lambda q:q['interruption']['recovery_evidence']['clarified_receipt'].update(return_channel='unspecified-return-desk'))
    negative(correction,'step-04',lambda q:q['interruption']['recovery_evidence'].update(wrong_ticket_payload_read=True))
    negative(correction,'step-04',lambda q:q['interruption']['recovery_evidence'].update(wrong_ticket_case_mutated=True))
    pr=R['projection_review']; expected=original['expected_after_recovery']['queue_candidate']; receipt=pr['private_receipt']; req=pr['reader_request']
    test(not public_candidate(pr['initial_candidate'],expected))
    test(public_candidate(pr['revised_candidate'],expected))
    test(set(R['projection']['allowed_candidate_fields'])==set(expected))
    test(not (set(R['projection']['private_fields'])&set(expected)))
    test(private_candidate(req,receipt,pr['scope']))
    for changes in ({'scope':'fiction-library'}, {'recipient':'other'}, {'receipt_revision':1}, {'receipt_sha256':'0'*64},{'actual_read_authorized':True}):
        test(not private_candidate({**req,**changes},receipt,pr['scope']))
    test(not pr['native_effect'] and not pr['public_release_authorized'] and not R['initial']['booking_authorized'])
    print(json.dumps({'assignment':'R036','fixture_checks':CHECKS,'main_scenarios':3,'projection_review_scenarios':1,'status':'pass','native_effect':False}))
if __name__=='__main__':
    main()
