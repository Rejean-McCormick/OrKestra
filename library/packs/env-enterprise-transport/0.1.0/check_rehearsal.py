"""Check the fixed fictional E033 cases without any runtime, network or owner calls."""
from pathlib import Path
from collections import Counter
from datetime import datetime
import copy
import hashlib
import json

HERE = Path(__file__).resolve().parent
D,W,S,A = 'dispatch','warehouse-operations','shipping-receiving','delivery-acceptance'
def sha(x):
    return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest()
def evaluate(f, versions=(2,2,2,2), passenger_version=2):
    sc, order = f['primary_scope'], f['order_id']
    tags=f['expected_tags']; received=tags[:8]; missing=[tags[8]]; delayed=[tags[9]]
    assert len(tags)==len(set(tags))==10
    def scope(x,m):
        return x.get('scope')==sc+'/'+m and x.get('order_id')==order
    def chain(h,m,v):
        old=h[0];current=h[v-1]
        return current,(v==2 and len(h)==2 and scope(old,m) and scope(current,m)
                        and old['revision']=='r1' and old['supersedes'] is None
                        and current['revision']=='r2' and current['supersedes']==sha(old))
    def accept_receipt(key, source,target,kind,payload,revision,issuer,audience):
        x=f['candidate_receipts'][key];r=x['receipt'];g=x['fixture_grant'];a=x['acknowledgement']
        expected={'classification':'fictional_candidate_receipt','from_scope':sc+'/'+source,
                  'to_scope':sc+'/'+target,'order_id':order,'revision':'r2','kind':kind,'payload':payload,
                  'source_sha256':sha(revision),'issuer_role':issuer,'native_effect':False,'owner_approval':False}
        return (r==expected and g=={'scope':sc+'/'+target,'audience':audience,'receipt_sha256':sha(r),'allowed':True,'fixture_only':True}
                and a=={'scope':sc+'/'+target,'actor':audience,'receipt_sha256':sha(r),'accepted':True,'fixture_only':True})
    completed=[]; blocked={}; accepted_receipts=[]
    def checkpoint(k,ok,reason):
        if ok:completed.append(k)
        else:blocked[k]=reason
        return ok
    def receipt(k,available,*args):
        ok=checkpoint(k,available and accept_receipt(k,*args),'source unavailable, wrong scope/revision/payload, missing grant or acknowledgement')
        if ok:accepted_receipts.append(k)
        return ok
    book,book_chain=chain(f['booking_history'],D,versions[0]);hold=f['delay_custody'];ack=f['driver_ack']
    delay_ok=checkpoint('dispatch:held-transfer',scope(hold,D) and hold['tag'] in delayed and hold['status']=='delayed-held'
                        and hold['custody_id']=='HOLD-10-FICT' and hold['carrier_ack'] is True,'delayed custody not established')
    dispatch_ok=checkpoint('dispatch:current-appointment',book_chain and book['active_booking']=='slot-current'
                           and book['old_withdrawn'] is True and book['verified_by']=='dock-clerk'
                           and scope(ack,D) and ack['actor']=='driver' and ack['revision']=='r2'
                           and ack['booking_sha256']==sha(book) and ack['at_scheduled_stop'] is True,
                           'stale/ambiguous appointment or missing driver acknowledgement')
    dw=receipt('dispatch-warehouse',delay_ok and dispatch_ok,D,W,'planning-only',
               {'booking':book['active_booking'],'delayed':delayed,'custody_ref':hold['custody_id']},book,'dispatcher','receiving-clerk')
    scan,scan_chain=chain(f['scan_history'],W,versions[1]);old=f['scan_history'][0]
    count_ok=checkpoint('warehouse:unique-count',scan_chain and Counter(old['scans'])==Counter(received+['08'])
                        and Counter(scan['scans'])==Counter(received) and scan['signed_by']=='receiving-clerk'
                        and scan['defect'] is None,'duplicate, missing or unsigned corrected scan')
    rev=f['warehouse_review']
    part_ok=checkpoint('warehouse:local-review',count_ok and scope(rev,W) and rev['actor']=='handler'
                        and rev['reviewer']=='warehouse-supervisor' and rev['scan_sha256']==sha(scan)
                        and rev['received']==received and rev['missing']==missing and rev['delayed']==delayed
                        and set(rev['follow_up'])==set(missing+delayed) and rev['final_disposition'] is False,
                        'review absent, partition mismatch or disposition overclaim')
    ws=receipt('warehouse-shipping',dw and part_ok,W,S,'arrival-count-only',
               {'received':received,'missing':missing,'delayed':delayed},rev,'handler','shipping-clerk')
    slip,slip_chain=chain(f['slip_history'],S,versions[2]);room_assign=f['room_assignments']
    old_labels=f['slip_history'][0]['labels']
    counts=dict(Counter(room_assign[t] for t in received))
    labels_ok=checkpoint('shipping:corrected-labels',slip_chain and slip['tags']==received
                         and old_labels['08']!=room_assign['08']
                         and slip['labels']=={t:room_assign[t] for t in received}
                         and counts=={'hall':5,'annex':3} and slip['reviewer']=='shipping-clerk'
                         and slip['status']=='reviewed-partial','draft/wrong room labels or quantities')
    custody=f['courier_custody']
    custody_ok=checkpoint('shipping:held-custody',scope(custody,S) and custody['actor']=='courier'
                          and custody['tag']=='10' and custody['status']=='held-no-delivery'
                          and custody['custody_ref']==hold['custody_id'],'custody absent or claimed delivered')
    sa=receipt('shipping-acceptance',ws and labels_ok and custody_ok,S,A,'partial-slip-only',
               {'tags':received,'room_counts':counts,'missing':missing,'delayed':delayed},slip,'shipping-clerk','institution-receiver')
    ins=f['inspection'];pol=f['partial_policy'];dec,dec_chain=chain(f['acceptance_history'],A,versions[3])
    inspected=checkpoint('acceptance:local-inspection',scope(ins,A) and ins['actor']=='inspector'
                         and ins['observed']==received and ins['eligible']==received and ins['unavailable']==missing+delayed,
                         'unavailable or mismatched inspection evidence')
    decision_ok=checkpoint('acceptance:partial-decision',sa and inspected and dec_chain
                           and scope(pol,A) and pol['actor']=='institution-receiver'
                           and pol['partial_permitted'] is True and pol['final_acceptance_requires_all'] is True
                           and pol['fixture_only'] is True and dec['actor']=='institution-receiver'
                           and dec['inspection_sha256']==sha(ins) and dec['policy_sha256']==sha(pol)
                           and dec['accepted']==received and dec['missing']==missing and dec['delayed']==delayed
                           and Counter(dec['accepted']+dec['missing']+dec['delayed'])==Counter(tags)
                           and dec['order_open'] is True and dec['final_acceptance'] is False
                           and dec['status']=='reviewed-partial',
                           'no accepted current slip, invalid policy, inspection, revision or exact partial decision')
    # Separate passenger record; no cargo reference, private field or grant imported.
    passenger=f['passenger_variant']; v=passenger['bulletins'][passenger_version-1]; pv=passenger['acknowledgement']
    valid=(passenger['scope']=='passenger-beta/dispatch' and passenger['scope']!=sc+'/'+D
           and datetime.fromisoformat(v['valid_from'])<=datetime.fromisoformat(passenger['transfer_time'])<datetime.fromisoformat(v['valid_until'])
           and v['step_free'] is True and passenger_version==2
           and v['supersedes_sha256']==sha(passenger['bulletins'][0])
           and pv['revision']==v['revision'] and pv['bus_driver_stop']==pv['attendant_stop']==v['stop']
           and pv['meeting_time']==passenger['transfer_time'] and passenger['window_held'] is True)
    checkpoint('passenger:window-held',passenger['window_held'] is True,'window absent')
    checkpoint('passenger:current-transfer',valid,'expired bulletin or meeting mismatch')
    final={'requested_count':len(tags),'received_count':len(received) if part_ok else None,
           'accepted_count':len(received) if decision_ok else 0,'accepted':received if decision_ok else [],
           'missing':missing if part_ok else [],'delayed':delayed if part_ok else [],
           'missing_count':1 if part_ok else None,'delayed_count':1 if part_ok else None,
           'order_open':True,'final_acceptance':False,'native_effect':False}
    return {'completed':completed,'blocked':blocked,'accepted_candidate_receipts':accepted_receipts,
            'result':final,'room_counts':counts if labels_ok else None,'public_projection':[],
            'owner_approval':False,'actual_shipment':False,'actual_permission_granted':False}
def run():
    f=json.loads((HERE/'rehearsal.json').read_text());good=evaluate(f)
    assert not good['blocked'] and len(good['accepted_candidate_receipts'])==3
    exp=f['expected']
    assert all(good['result'][k]==exp[k] for k in good['result'])
    assert good['room_counts']==exp['room_counts']
    negative=[]
    def probe(name,change,blocked,retained=(),versions=(2,2,2,2),passenger_version=2):
        x=copy.deepcopy(f);change(x);v=evaluate(x,versions,passenger_version)
        assert blocked in v['blocked'],(name,v)
        assert all(k in v['completed'] for k in retained),(name,v)
        if blocked!='passenger:current-transfer':
            assert v['result']['accepted_count']==0 and v['result']['order_open']
        negative.append({'case':name,'blocked':v['blocked'],'retained':v['completed'],'result':v['result']})
    nop=lambda x:None
    probe('stale dispatch booking',nop,'dispatch:current-appointment',('dispatch:held-transfer','warehouse:unique-count','acceptance:local-inspection'),versions=(1,2,2,2))
    probe('duplicate scan before recovery',nop,'warehouse:unique-count',('dispatch-warehouse','shipping:held-custody'),versions=(2,1,2,2))
    probe('wrong label before recovery',nop,'shipping:corrected-labels',('warehouse-shipping','acceptance:local-inspection'),versions=(2,2,1,2))
    probe('complete acceptance draft rejected',nop,'acceptance:partial-decision',('shipping-acceptance',),versions=(2,2,2,1))
    probe('expired passenger bulletin',nop,'passenger:current-transfer',('passenger:window-held','acceptance:partial-decision'),passenger_version=1)
    probe('no delayed custody',lambda x:x['delay_custody'].__setitem__('carrier_ack',False),'dispatch:held-transfer',('warehouse:unique-count',))
    probe('wrong offline readback digest',lambda x:x['driver_ack'].__setitem__('booking_sha256','0'*64),'dispatch:current-appointment')
    probe('withdrawn scan history changed',lambda x:x['scan_history'][0]['scans'].pop(),'warehouse:unique-count')
    probe('missing item falsely recorded received',lambda x:x['warehouse_review']['received'].append('09'),'warehouse:local-review')
    probe('delayed item marked delivered',lambda x:x['courier_custody'].__setitem__('status','delivered'),'shipping:held-custody')
    probe('inspection falsely accepts missing item',lambda x:x['inspection']['eligible'].append('09'),'acceptance:local-inspection')
    probe('partial permission unavailable',lambda x:x['partial_policy'].__setitem__('partial_permitted',False),'acceptance:partial-decision',('shipping-acceptance',))
    probe('final acceptance fabricated',lambda x:x['acceptance_history'][1].__setitem__('final_acceptance',True),'acceptance:partial-decision')
    probe('duplicate accepted tag',lambda x:x['acceptance_history'][1]['accepted'].append('08'),'acceptance:partial-decision')
    for k in f['candidate_receipts']:
        for field,value in [('to_scope','case-beta/warehouse-operations'),('revision','r1'),('source_sha256','0'*64),('owner_approval',True)]:
            probe(k+' '+field,lambda x,k=k,field=field,value=value:x['candidate_receipts'][k]['receipt'].__setitem__(field,value),k)
        probe(k+' denied grant',lambda x,k=k:x['candidate_receipts'][k]['fixture_grant'].__setitem__('allowed',False),k)
        probe(k+' absent acknowledgement',lambda x,k=k:x['candidate_receipts'][k]['acknowledgement'].__setitem__('accepted',False),k)
        probe(k+' private field injected',lambda x,k=k:x['candidate_receipts'][k]['receipt']['payload'].__setitem__('private_contact','FICTIONAL PRIVATE'),k)
    return {'classification':'fictional_simulation','corrected_end_to_end':good,'negative_checks':negative,'negative_count':len(negative),
            'scope':'Fixed local fixture verification only; no physical evidence, real authentication, owner permission, receipt, operation or delivery.'}

if __name__=='__main__':
    print(json.dumps(run(),indent=2))
