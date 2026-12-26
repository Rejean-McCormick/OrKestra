"""Finite fictional correspondence-control worksheet; no legal advice, owner API or dispatch."""
import copy
import hashlib
import json
from datetime import datetime
from pathlib import Path

ROOT=Path(__file__).parent
P=json.loads((ROOT/'pack.json').read_text())
R=json.loads((ROOT/'replay.json').read_text())
STEPS=[f'step-{i:02}' for i in range(1,8)]
MODELS={x['id']:x for x in P['models'][0]['scenarios']}
GUARDS={x['local_step']:x['source_guard'] for x in R['decision_mapping']}
PACKAGE_FIELDS=set(R['projection']['allowed_recipient_package_fields'])
LETTER_FIELDS=set(R['projection']['allowed_letter_fields'])
ATTACH_FIELDS=set(R['projection']['allowed_attachment_fields'])
CHECKS=0

def test(condition):
    global CHECKS
    if not condition:raise AssertionError('R039 fixture assertion failed')
    CHECKS+=1

def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def at(value):
    dt=datetime.fromisoformat(value)
    assert dt.tzinfo is not None
    return dt

def manifest(items):
    return [{k:x[k] for k in ('document_ref','version_id','label','sha256')} for x in items]

def valid_documents(items):
    return (bool(items) and len({x['document_ref'] for x in items})==len(items) and
            all(set(x)==ATTACH_FIELDS and x['fictional'] is True and bool(x['version_id']) and
                x['sha256']==hashlib.sha256(x['content'].encode()).hexdigest() for x in items))

def expected_lines(letter):
    return [f"FICTIONAL letter {letter['letter_ref']} / {letter['version']}",f"Return route: {letter['return_address_token']}",letter['wording']]+[
        f"Enclosure: {x['label']} | {x['document_ref']} | {x['version_id']}" for x in letter['enclosures']]

def valid_package(p):
    if set(p)!=PACKAGE_FIELDS or p['fictional'] is not True:return False
    l=p['letter'];docs=p['attachments']
    return (set(l)==LETTER_FIELDS and l['fictional'] is True and l['version'] in ('A','B','C') and
            valid_documents(docs) and l['enclosures']==manifest(docs) and l['lines']==expected_lines(l))

def latest_address(check,initial,scope,held):
    history=check['instruction_history'];chosen=check['selected'];file=held['file_ref'];client=held['prior_approval']['client_ref']
    if not (check['fictional'] is True and check['scope']==scope and check['verified_by']=='file-clerk' and check['actual_source_read'] is False
            and history==initial['address_instructions'] and len(history)>=2 and len({a['instruction_ref'] for a in history})==len(history)
            and all(a['fictional'] is True and a['scope']==scope and a['file_ref']==file and a['client_ref']==client and a['supplied_by']=='client'
                    and a['actual_address'] is False and bool(a['return_address_token']) and at(a['received_at'])<=at(check['reviewed_at']) for a in history)):
        return False
    ordered=sorted(history,key=lambda a:at(a['received_at']))
    return (len({a['received_at'] for a in history})==len(history) and chosen==ordered[-1] and
            chosen['revision']>min(a['revision'] for a in history) and
            held['drafts'][0]['package']['letter']['return_address_token']==chosen['return_address_token'] and
            held['drafts'][1]['package']['letter']['return_address_token'] in {x['return_address_token'] for x in ordered[:-1]} and
            at(held['paused_at'])<=at(check['reviewed_at']))

def register_valid(check,initial,scope,held):
    r=check['register']
    return (check['fictional'] is True and check['scope']==scope and check['verified_by']=='legal-assistant' and check['actual_source_read'] is False and
            r==initial['approved_register'] and r['fictional'] is True and r['scope']==scope and r['file_ref']==held['file_ref'] and
            r['client_ref']==held['prior_approval']['client_ref'] and r['approved_by']=='client' and r['actual_approval'] is False and
            valid_documents(r['documents']) and r['entries']==manifest(r['documents']) and
            r['documents']==held['drafts'][0]['package']['attachments'] and
            at(r['instruction_at'])<=at(check['reviewed_at']) and at(held['paused_at'])<=at(check['reviewed_at']))

def request_matches(req,preview):
    l=preview['package']['letter']
    return (req['fictional'] is True and all(req[k]==preview[k] for k in ('scope','file_ref','client_ref','preview_sha256')) and
            req['letter_ref']==l['letter_ref'] and req['version']==l['version']=='C' and bool(req['channel_ref']) and
            req['actual_read_authorized'] is False and req['actual_send'] is False and
            at(req['requested_at'])>=at(preview['prepared_at']))

def approval_matches(approval,req,preview):
    package=preview['package'];letter=package['letter']
    return (request_matches(req,preview) and approval['fictional'] is True and
            all(approval[k]==req[k] for k in ('scope','file_ref','client_ref','channel_ref','letter_ref','version','preview_sha256')) and
            approval['preview_sha256']==digest(package) and approval['approved_address_token']==letter['return_address_token'] and
            approval['approved_enclosures']==manifest(package['attachments']) and approval['approved_by']=='client' and
            approval['synthetic_approval'] is True and approval['actual_approval'] is False and
            approval['actual_dispatch_authorized'] is False and at(approval['approved_at'])>=at(req['requested_at']))

def export_shape(ex,approval):
    return (ex['fictional'] is True and all(ex[k]==approval[k] for k in ('scope','file_ref','client_ref','channel_ref')) and
            ex['intended_preview_sha256']==approval['preview_sha256'] and
            valid_package(ex['package']) and ex['package_sha256']==digest(ex['package']) and
            ex['rendered_lines']==ex['package']['letter']['lines']+ex['tracked_comments'] and
            at(ex['observed_at'])>=at(approval['approved_at']) and ex['actual_print_or_send'] is False)

def exact_clean(ex,approval,preview):
    return (export_shape(ex,approval) and ex['package']==preview['package'] and ex['package_sha256']==approval['preview_sha256'] and
            ex['tracked_comments']==[] and ex['rendered_lines']==preview['package']['letter']['lines'])

def differences(payload,approved):
    """One distinct address field and one per changed/missing/unexpected enclosure reference."""
    keys=set()
    if payload['letter']['return_address_token']!=approved['letter']['return_address_token']:keys.add('address')
    left={x['document_ref']:x for x in manifest(approved['attachments'])}
    right={x['document_ref']:x for x in manifest(payload['attachments'])}
    keys.update('attachment:'+k for k in set(left)|set(right) if left.get(k)!=right.get(k))
    # Preserving enclosure order is part of exact approval; count a reordered list separately
    # only when same reference set/content would otherwise yield no enclosure difference.
    if left==right and list(left)!=list(right):keys.add('attachment-order')
    return keys

def comparison_findings(attempt,record,approval,preview):
    if not export_shape(attempt,approval):return None
    found=differences(attempt['package'],preview['package'])
    if not (record['fictional'] is True and record['scope']==approval['scope'] and record['attempt_id']==attempt['attempt_id'] and
            record['attempt_sha256']==digest(attempt) and record['compared_by']=='lawyer' and record['approval_sha256']==digest(approval) and
            at(record['compared_at'])>=at(attempt['observed_at']) and record['actual_effect'] is False and
            len(record['differences'])==len(set(record['differences'])) and set(record['differences'])==found and
            record['privacy_defect']==bool(attempt['tracked_comments'])):
        return None
    return found

def measured_log(log,approval,preview,clean):
    if not (log['fictional'] is True and log['scope']==approval['scope'] and log['approval_sha256']==digest(approval) and
            log['complete_for_fixture'] is True and log['actual_dispatch'] is False and len(log['attempts'])==len(log['comparisons']) and log['attempts']):
        return None
    seen={};findings=set()
    for attempt,record in zip(log['attempts'],log['comparisons']):
        f=comparison_findings(attempt,record,approval,preview)
        if f is None:return None
        key=attempt['attempt_id']
        if key in seen and seen[key]!=(attempt,record):return None
        seen[key]=(attempt,record)
        findings|=f
    ordered=sorted(seen.values(),key=lambda pair:at(pair[0]['observed_at']))
    if not (ordered[-1][0]==clean and exact_clean(clean,approval,preview) and
            all(at(x[0]['observed_at'])<at(y[0]['observed_at']) and x[0]['export_revision']<y[0]['export_revision'] for x,y in zip(ordered,ordered[1:]))):
        return None
    return len(findings)

def check_fixture(f,recovered=False):
    s=MODELS[f['scenario']];scope=f['scope'];es=f['evidence'];rec=f['interruption']['recovery_evidence'];kind=rec['kind'];initial=f['initial']
    held=initial['held'];drafts=held['drafts'];address=es['step-02']['body']['address_check'];selected=address['selected']
    register_check=es['step-03']['body']['register_check'];register=register_check['register']
    preview=es['step-04']['body']['preview'];package=preview['package'];req=es['step-05']['body']['request'];approval=es['step-05']['body']['approval']
    clean=es['step-06']['body']['export'];log=es['step-06']['body']['comparison_log'];release=es['step-06']['body']['release'];receipt=es['step-07']['body']['receipt']
    completed=[];metric=None
    for i,st in enumerate(s['steps']):
        sid=st['id'];e=es[sid];body=e['body']
        if (e['scope']!=scope or e['actor']!=st['role'] or e['step']!=sid or e['fictional'] is not True or
            not set(st['needs'])<=set(completed) or (GUARDS[sid] and body.get('guard_reviewed') is not True)):
            continue
        if sid==f['interruption']['before']:
            if not recovered or not (rec['fictional'] is True and rec['scope']==scope and rec['reviewed_by']=='lawyer' and
                rec['actual_effect'] is False and rec['retained_draft_sha256']==[x['sha256'] for x in drafts] and
                rec['retained_address_sha256']==digest(selected) and rec['retained_register_sha256']==digest(register) and
                rec['retained_preview_sha256']==digest(package)):
                continue
            if kind=='scope':
                wrong=initial['initial_preview_request']
                if not (rec['rejected_request']==wrong and wrong['scope']!=scope and wrong['client_ref']!=preview['client_ref'] and
                    rec['corrected_request']==req and request_matches(req,preview) and rec['wrong_scope_payload_returned'] is False):
                    continue
            elif kind in ('comment','mismatch'):
                bad=initial['initial_export'];comp=rec['initial_comparison'];findings=comparison_findings(bad,comp,approval,preview)
                if not (rec['approval_sha256']==digest(approval) and rec['rejected_export']==bad and rec['replacement_export']==clean and
                    findings is not None and not exact_clean(bad,approval,preview) and exact_clean(clean,approval,preview) and
                    rec['recompared_with_exact_preview'] and rec['approved_content_changed'] is False and
                    clean['export_revision']>bad['export_revision'] and clean['attempt_id']!=bad['attempt_id'] and
                    at(bad['observed_at'])<at(clean['observed_at'])<=at(rec['reviewed_at']) and
                    log['attempts'][0]==bad and log['comparisons'][0]==comp):
                    continue
                if kind=='comment' and not (bad['package']==package and bad['tracked_comments'] and rec['comment_removed'] and
                    rec['tracked_comment_retained_privately'] and not findings):continue
                if kind=='mismatch' and not (findings=={'address','attachment:'+package['attachments'][0]['document_ref']} and
                    rec['restored_approved_bytes'] and rec['source_instructions_unchanged'] and rec['new_instruction_requires_reapproval']):continue
            else:continue
        if i==0:
            prior=held['prior_approval']
            ok=(body['held']==held and held['fictional'] is True and held['scope']==scope and held['dispatch_paused'] is True and
                held['actual_dispatch'] is False and initial['actual_dispatch_authorized'] is False and
                [x['version'] for x in drafts]==['A','B'] and len({x['sha256'] for x in drafts})==2 and
                all(x['fictional'] is True and x['scope']==scope and x['file_ref']==held['file_ref'] and
                    x['version']==x['package']['letter']['version'] and x['sha256']==digest(x['package']) and
                    valid_package(x['package']) and x['dispatch_paused'] is True and x['actual_dispatch'] is False for x in drafts) and
                drafts[0]['package']['letter']['letter_ref']==drafts[1]['package']['letter']['letter_ref'] and
                drafts[0]['package']['letter']['return_address_token']!=drafts[1]['package']['letter']['return_address_token'] and
                manifest(drafts[0]['package']['attachments'])!=manifest(drafts[1]['package']['attachments']) and
                prior['fictional'] is True and prior['scope']==scope and prior['version']=='A' and prior['preview_sha256']==drafts[0]['sha256'] and
                prior['synthetic_approval'] is True and prior['actual_approval'] is False and prior['release_authorized'] is False and
                at(prior['approved_at'])<at(held['paused_at']))
        elif i==1:
            ok=latest_address(address,initial,scope,held)
        elif i==2:
            ok=register_valid(register_check,initial,scope,held)
        elif i==3:
            ok=(preview['fictional'] is True and preview['scope']==scope and preview['file_ref']==held['file_ref'] and
                preview['client_ref']==held['prior_approval']['client_ref'] and preview['prepared_by']=='lawyer' and preview['actual_release_authorized'] is False and
                preview['preview_sha256']==digest(package) and valid_package(package) and package['letter']['version']=='C' and
                package['letter']['letter_ref']==drafts[0]['package']['letter']['letter_ref'] and
                package['letter']['return_address_token']==selected['return_address_token'] and package['attachments']==register['documents'] and
                package['letter']['wording']==drafts[0]['package']['letter']['wording'] and
                preview['address_source_ref']==selected['instruction_ref'] and preview['address_source_sha256']==digest(selected) and
                preview['register_ref']==register['register_ref'] and preview['register_sha256']==digest(register) and
                preview['retained_draft_sha256']==[x['sha256'] for x in drafts] and preview['marked_changes']==['return_address','enclosures'] and
                at(preview['prepared_at'])>=max(at(address['reviewed_at']),at(register_check['reviewed_at'])))
        elif i==4:
            ok=approval_matches(approval,req,preview)
            # Report confirmed findings already observed at the interrupted comparison,
            # while still holding release. No metric before final preview approval.
            if ok and kind in ('comment','mismatch'):
                found=comparison_findings(initial['initial_export'],rec['initial_comparison'],approval,preview)
                metric=len(found) if found is not None else None
        elif i==5:
            measured=measured_log(log,approval,preview,clean)
            ok=(measured is not None and exact_clean(clean,approval,preview) and
                release['fictional'] is True and all(release[k]==approval[k] for k in ('scope','file_ref','client_ref','channel_ref','letter_ref','version')) and
                release['approved_preview_sha256']==approval['preview_sha256'] and release['approval_sha256']==digest(approval) and
                release['export_sha256']==digest(clean) and release['package_sha256']==digest(package) and
                release['enclosures']==manifest(package['attachments']) and release['reviewed_by']=='lawyer' and
                release['retained_drafts_sha256']==[x['sha256'] for x in drafts] and release['synthetic_release_review_accepted'] is True and
                release['actual_dispatch_authorized'] is False and release['actual_publication_authorized'] is False and
                at(release['reviewed_at'])>=max(at(x['compared_at']) for x in log['comparisons']))
            if ok:metric=measured
        else:
            ds=body['candidate_handoffs'];handoff=ds[0] if len(ds)==1 else {}
            ok=(len(ds)==1 and handoff['fictional'] is True and all(handoff[k]==release[k] for k in ('scope','client_ref','channel_ref','letter_ref','version','package_sha256','release_ref')) and
                handoff['actual_dispatch'] is False and receipt['fictional'] is True and
                all(receipt[k]==release[k] for k in ('scope','file_ref','client_ref','channel_ref','letter_ref','version','package_sha256','release_ref','enclosures')) and
                receipt['release_sha256']==digest(release) and receipt['acknowledged_by']=='client' and receipt['one_package_confirmed'] is True and
                receipt['actual_delivery'] is False and at(release['reviewed_at'])<=at(handoff['candidate_handoff_at'])<=at(receipt['acknowledged_at']))
        if ok:completed.append(sid)
    return {'completed':completed,'blocked':[x for x in STEPS if x not in completed],'release_eligible':'step-06' in completed,
            'metric_count':metric if 'step-05' in completed else None,'receipt_confirmed':'step-07' in completed,
            'actual_effect':False,'public_release_authorized':False}

def recipient_candidate(req,payload,preview,approval,release):
    return (valid_package(payload) and payload==preview['package'] and approval_matches(approval,req,preview) and
            release['version']=='C' and release['package_sha256']==digest(payload) and release['approval_sha256']==digest(approval) and
            all(release[k]==approval[k] for k in ('scope','file_ref','client_ref','channel_ref','letter_ref','version')) and
            release['synthetic_release_review_accepted'] is True and release['actual_dispatch_authorized'] is False and
            release['actual_publication_authorized'] is False)

def negative(f,step,change):
    q=copy.deepcopy(f);change(q);test(step in check_fixture(q,True)['blocked'])

def main():
    native=[('D01','M41',False),('D02','M38',True),('D03','M09',False),('D04','M30',False),('D05','M07',True),('D06','M35',True),('D07','M53',True)]
    test([(x['native_decision'],x['pattern'],x['source_guard']) for x in R['decision_mapping']]==native)
    test(R['source_exception']['native_before']=='D06' and R['source_exception']['pattern']=='M14')
    test(R['success_measure']=='Count attachment or address differences found after the client approves the final preview.')
    test({x['scenario'] for x in R['scenarios']}==set(MODELS))
    test(len({x['scope'] for x in R['scenarios']})==3)
    test(R['projection']['allowed_public_fields']==[])
    for f in R['scenarios']:
        s=MODELS[f['scenario']];before=check_fixture(f);after=check_fixture(f,True);eb=f['expected_before_recovery'];ea=f['expected_after_recovery']
        for k in ('completed','blocked','release_eligible','metric_count','receipt_confirmed','actual_effect'):test(before[k]==eb[k])
        for k in ('completed','metric_count','receipt_confirmed','actual_effect','public_release_authorized'):test(after[k]==ea[k])
        test(after['blocked']==[] and after['release_eligible'])
        test(set(before['completed'])<=set(after['completed']))
        test([x['scope'] for x in s['steps']]==[f['scope']]*7)
        test([(x['id'],x['pattern_ref'],x['needs']) for x in s['steps']]==[(x['local_step'],'pattern:'+x['pattern'],x['needs']) for x in R['decision_mapping']])
        e=f['evidence'];preview=e['step-04']['body']['preview'];approval=e['step-05']['body']['approval'];clean=e['step-06']['body']['export'];release=e['step-06']['body']['release'];package=preview['package']
        test((package['letter']['version'],preview['preview_sha256'])==(ea['version'],ea['preview_sha256']))
        test(valid_package(package) and not (set(package)&set(R['projection']['private_fields'])))
        for st in ('step-02','step-05','step-06','step-07'):negative(f,st,lambda q,st=st:q['evidence'][st]['body'].update(guard_reviewed=False))
        q=copy.deepcopy(f);q['evidence']['step-02']['scope']='wrong';result=check_fixture(q,True);test('step-03' in result['completed'] and 'step-04' in result['blocked'])
        q=copy.deepcopy(f);q['evidence']['step-03']['scope']='wrong';result=check_fixture(q,True);test('step-02' in result['completed'] and 'step-04' in result['blocked'])
        negative(f,'step-01',lambda q:q['evidence']['step-01']['body']['held']['drafts'][0].update(dispatch_paused=False))
        negative(f,'step-02',lambda q:q['evidence']['step-02']['body']['address_check'].update(selected=q['initial']['address_instructions'][0]))
        def later_instruction(q):
            history=q['initial']['address_instructions'];latest=copy.deepcopy(history[-1]);latest.update(instruction_ref='F-NEW-INSTRUCTION',revision=3,received_at=latest['received_at'].replace('08:30','09:19'),return_address_token='F-NEW-ROUTE')
            history.append(latest)
            q['evidence']['step-02']['body']['address_check']['instruction_history']=history
        negative(f,'step-02',later_instruction)
        negative(f,'step-03',lambda q:q['evidence']['step-03']['body']['register_check']['register']['documents'][0].update(content='ALTERED'))
        negative(f,'step-04',lambda q:q['evidence']['step-04']['body']['preview']['package']['letter'].update(return_address_token='OTHER'))
        negative(f,'step-05',lambda q:q['evidence']['step-05']['body']['request'].update(client_ref='OTHER'))
        negative(f,'step-05',lambda q:q['evidence']['step-05']['body']['approval'].update(preview_sha256='0'*64))
        negative(f,'step-05',lambda q:q['evidence']['step-05']['body']['approval'].update(synthetic_approval=False))
        negative(f,'step-06',lambda q:q['evidence']['step-06']['body']['export'].update(tracked_comments=['PRIVATE']))
        negative(f,'step-06',lambda q:q['evidence']['step-06']['body']['export']['rendered_lines'].append('FICTIONAL-HIDDEN-COMMENT'))
        def old_package(q):
            x=q['evidence']['step-06']['body']['export'];x['package']=q['initial']['held']['drafts'][1]['package'];x['package_sha256']=digest(x['package']);x['rendered_lines']=x['package']['letter']['lines']
        negative(f,'step-06',old_package)
        negative(f,'step-06',lambda q:q['evidence']['step-06']['body']['export']['package']['attachments'][0].update(content='CHANGED'))
        negative(f,'step-06',lambda q:q['evidence']['step-06']['body']['release'].update(version='B'))
        negative(f,'step-06',lambda q:q['evidence']['step-06']['body']['release'].update(actual_dispatch_authorized=True))
        negative(f,'step-06',lambda q:q['evidence']['step-06']['body']['comparison_log'].update(complete_for_fixture=False))
        negative(f,'step-06',lambda q:q['evidence']['step-06']['body']['comparison_log']['attempts'][-1].update(observed_at=q['evidence']['step-04']['body']['preview']['prepared_at']))
        negative(f,'step-07',lambda q:q['evidence']['step-07']['body']['receipt'].update(client_ref='OTHER'))
        negative(f,'step-07',lambda q:q['evidence']['step-07']['body']['receipt'].update(enclosures=[]))
        negative(f,'step-07',lambda q:q['evidence']['step-07']['body']['candidate_handoffs'].append(copy.deepcopy(q['evidence']['step-07']['body']['candidate_handoffs'][0])))
        q=copy.deepcopy(f);q['evidence']['step-07']['body']['receipt']['one_package_confirmed']=False;out=check_fixture(q,True)
        test(out['metric_count']==ea['metric_count'] and out['release_eligible'] and not out['receipt_confirmed'])
        log=copy.deepcopy(e['step-06']['body']['comparison_log'])
        test(measured_log(log,approval,preview,clean)==ea['metric_count'])
        log['attempts'].append(copy.deepcopy(log['attempts'][-1]));log['comparisons'].append(copy.deepcopy(log['comparisons'][-1]))
        test(measured_log(log,approval,preview,clean)==ea['metric_count'])
        log['comparisons'][-1]['differences']=['invented'];test(measured_log(log,approval,preview,clean) is None)
    original,transfer,correction=R['scenarios']
    negative(original,'step-06',lambda q:q['interruption']['recovery_evidence'].update(comment_removed=False))
    negative(original,'step-06',lambda q:q['interruption']['recovery_evidence'].update(recompared_with_exact_preview=False))
    negative(transfer,'step-05',lambda q:q['interruption']['recovery_evidence'].update(wrong_scope_payload_returned=True))
    negative(correction,'step-06',lambda q:q['interruption']['recovery_evidence'].update(source_instructions_unchanged=False))
    negative(correction,'step-06',lambda q:q['interruption']['recovery_evidence'].update(approved_content_changed=True))
    p0=correction['evidence']['step-04']['body']['preview']['package'];bad=correction['initial']['initial_export']['package']
    test(differences(bad,p0)=={'address','attachment:'+p0['attachments'][0]['document_ref']})
    reversed_package=copy.deepcopy(p0);reversed_package['attachments'].reverse();reversed_package['letter']['enclosures']=manifest(reversed_package['attachments']);reversed_package['letter']['lines']=expected_lines(reversed_package['letter'])
    test(valid_package(reversed_package) and differences(reversed_package,p0)=={'attachment-order'})
    pr=R['projection_review'];p=pr['revised_candidate'];rq=pr['recipient_request'];pv=pr['approved_preview'];ap=pr['approval'];rel=pr['release']
    test(not recipient_candidate(rq,pr['initial_candidate'],pv,ap,rel));test(recipient_candidate(rq,p,pv,ap,rel))
    for change in ({'scope':'fiction-archive'},{'client_ref':'OTHER'},{'channel_ref':'OTHER'},{'version':'A'},{'preview_sha256':'0'*64},{'actual_read_authorized':True}):
        test(not recipient_candidate({**rq,**change},p,pv,ap,rel))
    test(pr['public_candidate']=={} and not pr['public_release_authorized'] and not pr['native_effect'])
    print(json.dumps({'assignment':'R039','fixture_checks':CHECKS,'main_scenarios':3,'projection_review_scenarios':1,'status':'pass','native_effect':False}))
if __name__=='__main__':main()
