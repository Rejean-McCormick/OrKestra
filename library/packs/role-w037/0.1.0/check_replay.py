"""Finite W037 fixture assertions, no native workflow, translation or print runtime."""
import copy
import hashlib
import json
from datetime import datetime
from pathlib import Path

ROOT=Path(__file__).parent
P=json.loads((ROOT/'pack.json').read_text())
R=json.loads((ROOT/'replay.json').read_text())
STEPS=[f'step-{i:02}' for i in range(1,7)]
MODELS={s['id']:s for s in P['models'][0]['scenarios']}
GUARDS={x['local_step']:x['source_guard'] for x in R['decision_mapping']}
FIELDS=set(R['projection']['allowed_recipient_copy_fields'])
CHECKS=0

def test(condition):
    global CHECKS
    if not condition: raise AssertionError('R037 fixture assertion failed')
    CHECKS+=1

def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest()

def at(value):
    dt=datetime.fromisoformat(value)
    assert dt.tzinfo is not None
    return dt

def current_directory(row,req,when):
    return (row['fictional'] is True and row['scope']==req['scope'] and
            row['event_reference']==req['event_reference'] and bool(row['correction_contact']) and
            row['source_kind']=='fictional-directory-row' and row['verified_by']=='desk-clerk' and
            row['native_read'] is False and at(row['effective_from'])<=at(row['verified_at'])<=at(when)<at(row['valid_until']))

def expected_lines(payload):
    return ['Copie fictive — '+payload['copy_ref'],'Événement : '+payload['event_reference'],
            'Déclaration de la personne : '+payload['visitor_account'],'Observation du comptoir : '+payload['desk_observation'],
            'Contact pour les corrections : '+payload['correction_contact']]

def matches_sources(payload,req,acc,row,*,review_only=False):
    # Review-only case may expose a bad private draft to the reviewing officer;
    # eligibility always requires the exact minimized projection below.
    core={k:v for k,v in payload.items() if k!='internal_shift_notes'}
    if review_only:
        core={**core,'lines':core['lines'][:5]}
    return (set(core)==FIELDS and core['fictional'] is True and
            core['language']==req['requested_language']=='fr' and core['format']==req['requested_format'] and
            core['event_reference']==req['event_reference']==row['event_reference'] and
            core['correction_contact']==row['correction_contact'] and
            core['visitor_account']==acc['visitor_claim']['reviewed_french'] and
            core['desk_observation']==acc['desk_observation']['reviewed_french'] and
            core['lines']==expected_lines(core) and core['revision']>=1)

def eligible_copy(payload,req,acc,row):
    private=(acc['internal_shift_notes'],acc['unrelated_visitor_details'],req['recipient_ref'])
    return (set(payload)==FIELDS and matches_sources(payload,req,acc,row) and
            all(x not in json.dumps(payload,ensure_ascii=False) for x in private))

def output_complete(out,review,req):
    p=review['copy']
    return (out['fictional'] is True and out['scope']==req['scope'] and
            out['layout']==('full-page' if req['requested_format']=='printed' else 'plain-text') and
            out['rendered_lines']==p['lines'] and out['source_copy_sha256']==review['copy_sha256']==digest(p) and
            out['actual_print_or_send'] is False and at(out['rendered_at'])>=at(review['reviewed_at']))

def mismatch_fields(payload,req,row):
    return {k for k,v in {'language':req['requested_language'],'event_reference':req['event_reference'],
                           'correction_contact':row['correction_contact']}.items() if payload.get(k)!=v}

def reissue_measure(log,req,row,clean,history,ack):
    """Count distinct fictional replacement issues, not draft attempts or bad fields."""
    if (log['scope']!=req['scope'] or not log['fictional'] or not log['complete_for_fixture'] or
        log['reprints_are_issues'] or log['actual_delivery_authorized']):
        return None
    issues={}
    for item in log['issues']:
        if (item['scope']!=req['scope'] or item['recipient_ref']!=req['recipient_ref'] or
            item['record_ref']!=req['record_ref'] or item['synthetic_issued'] is not True or item['actual_issued'] is not False or
            item['copy_sha256']!=digest(item['copy']) or at(item['issued_at'])<at(req['original_requested_at']) or
            at(item['issued_at'])>at(ack['acknowledged_at'])):return None
        iid=item['issue_id']
        if iid in issues and issues[iid]!=item:return None
        issues[iid]=item
    if not issues:return None
    ordered=sorted(issues.values(),key=lambda i:at(i['issued_at']))
    prior=[x for x in ordered if x['historical_mismatch']]
    if prior!=history or any(not mismatch_fields(x['copy'],req,row) or at(x['issued_at'])>=at(req['requested_at']) for x in prior):return None
    current=[x for x in ordered if not x['historical_mismatch']]
    if len(current)!=1 or current[0]['copy']!=clean or at(current[0]['issued_at'])<at(req['requested_at']):return None
    count=0
    seen=set()
    for item in ordered:
        previous=item['reissues']
        if previous is None:
            if item['reason_fields']:return None
        else:
            if previous not in seen:return None
            old=issues[previous]
            mismatches=mismatch_fields(old['copy'],req,row)
            if (not mismatches or set(item['reason_fields'])!=mismatches or
                mismatch_fields(item['copy'],req,row) or item['copy']['copy_ref']!=old['copy']['copy_ref'] or
                item['copy']['revision']<=old['copy']['revision']):return None
            count+=1
        seen.add(item['issue_id'])
    if bool(history)!=bool(current[0]['reissues']):return None
    return count

def check_fixture(f,recovered=False):
    s=MODELS[f['scenario']]; scope=f['scope']; es=f['evidence']; rec=f['interruption']['recovery_evidence'];kind=rec['kind']
    req=f['initial']['request']; acc=f['initial']['account']; row=es['step-03']['body']['directory'];draft=es['step-04']['body']['draft']
    review=es['step-05']['body']['reviewed'];clean=review['copy'];out=es['step-06']['body']['output'];ack=es['step-06']['body']['acknowledgement']
    completed=[];metric=None
    # Exact native topological order; independent D02 and D03 can survive a sibling failure.
    for i,st in enumerate(s['steps']):
        sid=st['id'];e=es[sid];body=e['body']
        if (e['scope']!=scope or e['actor']!=st['role'] or e['step']!=sid or e['fictional'] is not True or
            not set(st['needs'])<=set(completed) or (GUARDS[sid] and body.get('guard_reviewed') is not True)):
            continue
        if sid==f['interruption']['before']:
            if not recovered or not (rec['fictional'] is True and rec['scope']==scope and rec['actual_effect'] is False and
                rec['retained_request_sha256']==digest(req) and rec['retained_account_sha256']==digest(acc)):
                continue
            if kind=='crop':
                old=f['initial']['initial_output']
                if not (rec['reviewed_by']=='desk-clerk' and rec['cropped_output']==old and old['scope']==scope and
                    old['layout']=='cropped-page' and old['rendered_lines']==clean['lines'][:-1] and
                    old['source_copy_sha256']==digest(clean) and not old['actual_print_or_send'] and
                    rec['corrected_output']==out and out['output_id']!=old['output_id'] and rec['full_page'] and rec['paper_compared'] and
                    rec['retained_reviewed_copy_sha256']==digest(clean) and rec['complete_contact_line']==clean['lines'][-1] and
                    at(review['reviewed_at'])<=at(old['rendered_at'])<at(out['rendered_at'])<=at(rec['reviewed_at']) and output_complete(out,review,req)):
                    continue
            elif kind=='directory':
                old=f['initial']['directory']
                if not (rec['reviewed_by']=='desk-clerk' and rec['unavailable_row']==old and old['scope']==scope and
                        old['status']=='unavailable' and old['correction_contact'] is None and old['native_read'] is False and
                        rec['corrected_row']==row and row['directory_ref']==old['directory_ref'] and row['revision']>old['revision'] and
                        rec['other_context_payload_read'] is False and rec['source_owner_confirmed_fixture'] and
                        current_directory(row,req,rec['reviewed_at'])):
                    continue
            elif kind=='privacy':
                history=f['initial']['historical_issues']
                if not (rec['reviewed_by']=='police-officer' and rec['rejected_draft']==draft and not eligible_copy(draft,req,acc,row) and
                        draft.get('internal_shift_notes')==acc['internal_shift_notes'] and rec['clean_draft']==clean and
                        clean['copy_ref']==draft['copy_ref'] and clean['revision']>draft['revision'] and
                        rec['language_reviewer_corrected'] and rec['retained_directory_sha256']==digest(row) and
                        len(history)==1 and rec['prior_issue_sha256']==digest(history[0]) and rec['actual_release_authorized'] is False and
                        eligible_copy(clean,req,acc,row)):
                    continue
            else:continue
        if i==0:
            ok=(body['request']==req and req['fictional'] is True and req['scope']==scope and req['requested_language']=='fr' and
                req['requested_format'] in ('printed','plain-text') and bool(req['event_reference']) and
                req['actual_release_authorized'] is False and at(req['original_requested_at'])<=at(req['requested_at']) and
                f['initial']['actual_handover_authorized'] is False)
        elif i==1:
            ok=(body['account']==acc and acc['scope']==scope and acc['record_ref']==req['record_ref'] and acc['fictional'] is True and
                at(acc['observed_at'])>=at(req['requested_at']) and acc['claim_is_verified_fact'] is False and
                acc['visitor_claim']['attributed_to']=='visitor' and acc['desk_observation']['attributed_to']=='desk' and
                acc['visitor_claim']['source_text']!=acc['desk_observation']['source_text'] and
                acc['visitor_claim']['reviewed_french']!=acc['desk_observation']['reviewed_french'])
        elif i==2:
            ok=(current_directory(row,req,row['verified_at']) and at(row['verified_at'])>=at(req['requested_at']) and
                (kind=='directory' or row==f['initial']['directory']))
        elif i==3:
            ok=(body['draft_sha256']==digest(draft) and body['source_account_sha256']==digest(acc) and body['source_directory_sha256']==digest(row) and
                body['language_reviewed_by']=='language-reviewer' and body['release_authorized'] is False and
                matches_sources(draft,req,acc,row,review_only=kind=='privacy'))
        elif i==4:
            ok=(review['fictional'] and review['scope']==scope and review['record_ref']==req['record_ref'] and
                review['recipient_ref']==req['recipient_ref'] and review['copy_sha256']==digest(clean) and
                review['source_account_sha256']==digest(acc) and review['source_directory_sha256']==digest(row) and
                review['reviewed_by']=='police-officer' and review['candidate_only'] is True and review['actual_release_authorized'] is False and
                current_directory(row,req,review['reviewed_at']) and at(review['reviewed_at'])>=at(acc['observed_at']) and
                body['compared_sources'] and body['private_fields_absent'] and eligible_copy(clean,req,acc,row) and
                (kind=='privacy' or clean==draft))
        else:
            metric=reissue_measure(body['issue_log'],req,row,clean,f['initial']['historical_issues'],ack)
            ok=(output_complete(out,review,req) and body['compared_with_reviewed_copy'] and body['actual_handover_authorized'] is False and
                ack['fictional'] is True and ack['scope']==scope and ack['recipient_ref']==req['recipient_ref'] and
                ack['copy_ref']==clean['copy_ref'] and ack['copy_revision']==clean['revision'] and ack['copy_sha256']==review['copy_sha256'] and
                ack['output_id']==out['output_id'] and ack['confirmed_language']==clean['language'] and
                ack['identified_event_reference']==clean['event_reference'] and ack['identified_correction_contact']==clean['correction_contact'] and
                ack['event_line_index']==1 and ack['contact_line_index']==4 and
                ack['identified_event_reference'] in out['rendered_lines'][1] and ack['identified_correction_contact'] in out['rendered_lines'][4] and
                at(out['rendered_at'])<=at(ack['acknowledged_at']) and current_directory(row,req,ack['acknowledged_at']) and
                ack['actual_handover'] is False and metric is not None and
                all(at(item['issued_at'])>=at(out['rendered_at']) for item in body['issue_log']['issues'] if not item['historical_mismatch']))
        if ok:completed.append(sid)
    return {'completed':completed,'blocked':[x for x in STEPS if x not in completed],'handover_eligible':'step-06' in completed,
            'metric_count':metric if 'step-06' in completed else None,'actual_effect':False,'public_release_authorized':False}

def recipient_candidate(req,candidate,review):
    return (set(candidate)==FIELDS and candidate==review['copy'] and
            req['scope']==review['scope'] and req['recipient_ref']==review['recipient_ref'] and
            req['copy_ref']==candidate['copy_ref'] and req['copy_revision']==candidate['revision'] and
            req['copy_sha256']==review['copy_sha256']==digest(candidate) and
            req['actual_read_authorized'] is False and review['actual_release_authorized'] is False)

def negative(f,step,change):
    q=copy.deepcopy(f);change(q);test(step in check_fixture(q,True)['blocked'])

def main():
    native=[('D01','M01',False),('D02','M22',False),('D03','M38',False),('D04','M24',True),('D05','M32',True),('D06','M53',True)]
    test([(x['native_decision'],x['pattern'],x['source_guard']) for x in R['decision_mapping']]==native)
    test(R['source_exception']['native_before']=='D06' and R['source_exception']['pattern']=='M42')
    test(R['success_measure']=='Count copies reissued because the language, event reference or correction contact differs from the visitor’s request.')
    test({x['scenario'] for x in R['scenarios']}==set(MODELS))
    test(len({x['scope'] for x in R['scenarios']})==3)
    test(R['projection']['allowed_public_fields']==[])
    for f in R['scenarios']:
        s=MODELS[f['scenario']];before=check_fixture(f);after=check_fixture(f,True);eb=f['expected_before_recovery'];ea=f['expected_after_recovery']
        for k in ('completed','blocked','handover_eligible','metric_count','actual_effect'):test(before[k]==eb[k])
        for k in ('completed','metric_count','actual_effect','public_release_authorized'):test(after[k]==ea[k])
        test(after['blocked']==[] and after['handover_eligible']==ea['visitor_confirmation'])
        test(set(before['completed'])<=set(after['completed']))
        test([x['scope'] for x in s['steps']]==[f['scope']]*6)
        test([(x['id'],x['pattern_ref'],x['needs']) for x in s['steps']]==[(x['local_step'],'pattern:'+x['pattern'],x['needs']) for x in R['decision_mapping']])
        e=f['evidence'];review=e['step-05']['body']['reviewed'];payload=review['copy']
        test((payload['copy_ref'],payload['revision'])==(ea['copy_ref'],ea['copy_revision']))
        test(set(payload)==FIELDS and not (set(payload)&set(R['projection']['private_fields'])))
        for st in ('step-04','step-05','step-06'):negative(f,st,lambda q,st=st:q['evidence'][st]['body'].update(guard_reviewed=False))
        negative(f,'step-02',lambda q:q['evidence']['step-02'].update(scope='other'))
        q=copy.deepcopy(f);q['evidence']['step-02']['scope']='other'
        test('step-03' in check_fixture(q,True)['completed'])
        negative(f,'step-03',lambda q:q['evidence']['step-03']['body']['directory'].update(event_reference='OTHER'))
        negative(f,'step-03',lambda q:q['evidence']['step-03']['body']['directory'].update(valid_until=q['evidence']['step-03']['body']['directory']['verified_at']))
        negative(f,'step-04',lambda q:q['evidence']['step-04']['body']['draft'].update(language='en'))
        negative(f,'step-05',lambda q:q['evidence']['step-05']['body']['reviewed']['copy'].update(visitor_account=q['initial']['account']['desk_observation']['reviewed_french']))
        negative(f,'step-05',lambda q:q['evidence']['step-05']['body']['reviewed']['copy'].update(unrelated_visitor_details='PRIVATE'))
        def wrong_contact_with_digest(q):
            x=q['evidence']['step-05']['body']['reviewed'];x['copy']['correction_contact']='WRONG-CONTACT'
            x['copy']['lines']=expected_lines(x['copy']);x['copy_sha256']=digest(x['copy'])
        negative(f,'step-05',wrong_contact_with_digest)
        def hidden_private_line(q):
            x=q['evidence']['step-05']['body']['reviewed'];x['copy']['lines'].append(q['initial']['account']['internal_shift_notes'])
            x['copy_sha256']=digest(x['copy'])
        negative(f,'step-05',hidden_private_line)
        negative(f,'step-06',lambda q:q['evidence']['step-06']['body']['output'].update(rendered_lines=payload['lines'][:-1]))
        negative(f,'step-06',lambda q:q['evidence']['step-06']['body']['acknowledgement'].update(identified_correction_contact='OTHER'))
        negative(f,'step-06',lambda q:q['evidence']['step-06']['body']['acknowledgement'].update(recipient_ref='OTHER'))
        negative(f,'step-06',lambda q:q['evidence']['step-06']['body']['acknowledgement'].update(copy_revision=0))
        negative(f,'step-06',lambda q:q['evidence']['step-06']['body']['issue_log'].update(complete_for_fixture=False))
        negative(f,'step-06',lambda q:q['evidence']['step-06']['body']['issue_log'].update(reprints_are_issues=True))
        negative(f,'step-06',lambda q:q['evidence']['step-06']['body']['issue_log']['issues'][-1].update(issued_at=q['initial']['request']['requested_at']))
        log=copy.deepcopy(e['step-06']['body']['issue_log']);req=f['initial']['request'];row=e['step-03']['body']['directory'];ack=e['step-06']['body']['acknowledgement'];history=f['initial']['historical_issues']
        test(reissue_measure(log,req,row,payload,history,ack)==ea['metric_count'])
        log['issues'].append(copy.deepcopy(log['issues'][-1]))
        test(reissue_measure(log,req,row,payload,history,ack)==ea['metric_count'])
        log['issues'][-1]['actual_issued']=True
        test(reissue_measure(log,req,row,payload,history,ack) is None)
    original,transfer,correction=R['scenarios']
    negative(original,'step-06',lambda q:q['interruption']['recovery_evidence'].update(paper_compared=False))
    negative(original,'step-06',lambda q:q['interruption']['recovery_evidence'].update(full_page=False))
    negative(transfer,'step-03',lambda q:q['interruption']['recovery_evidence'].update(other_context_payload_read=True))
    negative(correction,'step-05',lambda q:q['interruption']['recovery_evidence'].update(language_reviewer_corrected=False))
    negative(correction,'step-06',lambda q:q['evidence']['step-06']['body']['issue_log']['issues'][-1].update(reason_fields=['language']))
    negative(correction,'step-06',lambda q:q['evidence']['step-06']['body']['issue_log']['issues'][-1].update(reissues=None))
    pr=R['projection_review'];req=pr['reader_request'];review=pr['reviewed_copy'];clean=pr['revised_candidate']
    test(not recipient_candidate(req,pr['initial_candidate'],review));test(recipient_candidate(req,clean,review))
    for change in ({'scope':'fiction-event'},{'recipient_ref':'OTHER'},{'copy_revision':99},{'copy_sha256':'0'*64},{'actual_read_authorized':True}):
        test(not recipient_candidate({**req,**change},clean,review))
    test(pr['public_candidate']=={} and not pr['public_release_authorized'] and not pr['native_effect'])
    print(json.dumps({'assignment':'R037','fixture_checks':CHECKS,'main_scenarios':3,'projection_review_scenarios':1,'status':'pass','native_effect':False}))
if __name__=='__main__':main()
