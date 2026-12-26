"""Inspect a fixed fictional E036 evidence graph. No owner API, scheduler or access service."""
import copy
import hashlib
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).parent
F = json.loads((ROOT / 'rehearsal.json').read_text())
PACK = json.loads((ROOT / 'pack.json').read_text())
SOURCE = json.loads((ROOT / 'source-verification.json').read_text())
# Fixed purpose-specific projections, not trust in a payload's own field declaration.
POLICIES = {
    'request': ('school-a','guardian-communication','primary-classroom','w015',['learner_key','date','catchup_requested']),
    'slot': ('school-a','primary-classroom','school-coordination','w018',['activity','date','slot','generic_access_requirement']),
    'schedule': ('school-a','school-coordination','primary-classroom','w015',['activity','date','slot','room','status','request_digest']),
    'class_view': ('school-a','primary-classroom','primary-classroom','w011',['activity','plan','route','room','slot']),
    'task': ('school-a','primary-classroom','guardian-communication','w002',['plan','date','prompt']),
    'language': ('school-a','primary-classroom','guardian-communication','w030',['plan','date','prompt']),
    'day_view': ('daycare-a','early-learning','early-learning','w002',['activity','trays','regular_slot','generic']),
}
def digest(x):
    return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def require(condition,message):
    if not condition:
        raise ValueError(message)

def fictional(value,scope):
    require(value['classification']=='fictional_simulation' and value['scope']==scope,'wrong scope or nonfictional evidence')

def successor(old,new,scope):
    fictional(old,scope); fictional(new,scope)
    require(old['model']==new['model'] and old['record_id']==new['record_id'] and new['revision']==old['revision']+1 and new['previous_digest']==digest(old),'invalid correction predecessor/version')

def accept(kind, handoff, source, current_revision):
    """Only the explicit fictional port contract, with no grant or real effect."""
    scope,src,dest,role,fields=POLICIES[kind]
    grant,envelope,receipt=(handoff[k] for k in ('grant','envelope','receipt'))
    for item in (source,grant,envelope):
        fictional(item,scope)
    require(source['model']==src and source['revision']==current_revision,'stale source or wrong model')
    require(grant['fixture_permission'] is True and grant['native_permission'] is False and grant['revoked'] is False,'fixture permission denied or revoked')
    require(grant['fields']==fields and grant['source_model']==src and grant['destination_model']==dest and grant['recipient_role']==role,'wrong policy scope or field set')
    require(grant['record_id']==source['record_id'] and grant['revision']==current_revision and grant['source_digest']==digest(source),'wrong policy record/version')
    require(envelope['source_model']==src and envelope['destination_model']==dest and envelope['recipient_role']==role and envelope['record_id']==source['record_id'] and envelope['revision']==current_revision and envelope['source_digest']==digest(source) and envelope['fixture_policy']==grant['grant_id'],'envelope mismatches policy/current source')
    require(envelope['native_effect'] is False and envelope['payload']=={k:source['data'][k] for k in fields},'projection contains excess, incorrect or private data')
    require(receipt is not None,'missing candidate receipt')
    fictional(receipt,scope)
    require(receipt['recipient_role']==role and receipt['destination_model']==dest and receipt['reference']==envelope['reference'] and receipt['envelope_digest']==digest(envelope) and receipt['source_digest']==digest(source) and receipt['status']=='fictional_acceptance_only' and receipt['native_effect'] is False,'wrong candidate receipt')
    return receipt

def rejected(kind, handoff, source, current_revision):
    try:
        accept(kind,handoff,source,current_revision)
    except ValueError:
        return True
    return False

def inspect(fixture,stage='final',require_language=False):
    r,h=fixture['records'],fixture['handoffs'];cur=fixture['current_revisions']
    require(fixture['initial_state']==dict(completed=[],scope='school-a',daycare_scope='daycare-a',independent_scope='school-b',native_effect=False),'incorrect initial scope')
    # Independent daycare branch, with no classroom data.
    inventory,preference=fixture['day_inventory'],fixture['day_preference']
    fictional(inventory,'daycare-a');fictional(preference,'daycare-a')
    successor(r['day_before'],r['day_current'],'daycare-a')
    day=r['day_current']['data']
    require(day['activity']=='picture-sort' and preference['preference']=='pictures' and inventory['source_revision']==2 and day['inventory_digest']==digest(inventory) and day['trays']==inventory['actual_trays']==2 and day['regular_slot']==r['day_before']['data']['regular_slot'] and day['generic'] is True,'incorrect daycare material correction')
    accept('day_view',h['day_view'],r['day_current'],cur['day_current'])
    active=fixture['active_day_board_digests']
    outdated_visible=sum(ref!=digest(r['day_current']) for ref in active)
    require(active==[digest(r['day_current'])] and outdated_visible==0,'outdated daycare board still active')
    # Private family request and independently completed route draft.
    for key in ['notice','route_draft','independent_school']:
        fictional(r[key],'school-b' if key=='independent_school' else 'school-a')
    notice=r['notice']['data']
    require(notice['catchup_requested'] is True and notice['date']=='2030-05-10' and notice['learner_key']=='fictional-learner-01','wrong absence request')
    request=accept('request',h['request'],r['notice'],cur['notice'])
    successor(r['plan_before'],r['plan_current'],'school-a')
    plan=r['plan_current']['data'];prior=r['plan_before']['data']
    require(r['route_draft']['data']['generic'] is True and plan['draft_digest']==digest(r['route_draft']) and plan['request_receipt_digest']==digest(request),'missing independent draft or request evidence')
    require(plan['activity']==prior['activity'] and plan['date']==notice['date'] and prior['stations']==4 and plan['stations']==prior['stations']-1 and plan['plan']=='Plan B' and plan['route']==['square','ramp','new door','counter'] and plan['schedule_status']=='proposed','incorrect absence adaptation')
    accept('slot',h['slot'],r['plan_current'],cur['plan_current'])
    confirmation=fixture['teacher_confirmation']; inventory=fixture['room_inventory']
    fictional(confirmation,'school-a'); fictional(inventory,'school-a')
    require(confirmation['actor']=='w015' and confirmation['confirmed'] is True and confirmation['native_effect'] is False and confirmation['slot_envelope_digest']==digest(h['slot']['envelope']),'teacher confirmation missing')
    require(inventory['date']==plan['date'] and inventory['slot']==plan['slot'],'wrong room inventory period')
    rooms={room['room']:room for room in inventory['rooms']}
    require(len(rooms)==len(inventory['rooms']) and rooms['fictional-room-a']['holds']==['other-fictional-activity'],'missing independent room conflict')
    # Reject a structurally consistent stale candidate receipt; room A is held.
    require(r['schedule_before']['data']['conflict'] is True and r['schedule_before']['data']['status']=='held','missing room conflict')
    require(rejected('schedule',h['stale_schedule'],r['schedule_before'],cur['schedule_current']),'stale schedule accepted')
    if stage=='schedule-held':
        return dict(held=['primary-classroom/room-accept','school-coordination/schedule-receipt','primary-classroom/peer-view','primary-classroom/catchup-offer','guardian-communication/teacher-response','guardian-communication/language-check','guardian-communication/guardian-receipt'],retained=['guardian-communication/notice','primary-classroom/private-intake','primary-classroom/route-draft','primary-classroom/review-task','school-coordination/slot-request','school-coordination/teacher-confirm'],independent=['early-learning/educator-close'])
    successor(r['schedule_before'],r['schedule_current'],'school-a')
    sched=r['schedule_current']['data']
    require(sched['conflict'] is False and sched['room']=='fictional-room-b' and sched['status']=='fictional-confirmed' and sched['request_digest']==digest(h['slot']['envelope']),'invalid corrected room')
    require(all(sched[k]==plan[k] for k in ['activity','date','slot','generic_access_requirement']),'room response not for requested slot')
    chosen=rooms[sched['room']]
    require(sched['teacher_confirmation_digest']==digest(confirmation) and sched['room_inventory_digest']==digest(inventory) and chosen['generic_access_requirement']==plan['generic_access_requirement'] and not chosen['holds'],'room not confirmed/available')
    room_receipt=accept('schedule',h['schedule'],r['schedule_current'],cur['schedule_current'])
    if stage=='schedule-recovered':
        return dict(room=sched['room'],schedule_revision=r['schedule_current']['revision'],stale_schedule_rejected=True)
    # Generic class view has no learner/family data.
    successor(r['board_before'],r['board_current'],'school-a')
    board=r['board_current']['data']
    require(all(board[k]==plan[k] for k in ['activity','plan','route','slot']) and board['room']==sched['room'] and board['schedule_receipt_digest']==digest(room_receipt),'board does not use accepted plan/room')
    accept('class_view',h['class_view'],r['board_current'],cur['board_current'])
    # Only own learner's private catch-up task; version and prior response checked.
    successor(r['task_before'],r['task_current'],'school-a')
    task=r['task_current']['data']
    require(task['learner_key']==notice['learner_key'] and task['date']==notice['date'] and task['plan']==plan['plan'] and task['plan_digest']==digest(r['plan_current']) and task['schedule_receipt_digest']==digest(room_receipt) and task['request_receipt_digest']==digest(request),'wrong learner or task revision')
    require(task['prompt']=='Trace the route from square to new door and counter.','task is not current plan')
    require(rejected('task',h['stale_task'],r['task_before'],cur['task_current']),'stale cached task accepted')
    # Language path is unavailable, not falsely executed. Optional for understood English.
    require(rejected('language',h['language'],r['task_current'],cur['task_current']),'unqualified language support accepted')
    if stage=='language-held' or require_language:
        return dict(held=['guardian-communication/guardian-receipt'],retained=['primary-classroom/peer-view','primary-classroom/catchup-offer'],reason='stale task copy or required language review missing')
    accepted_task=accept('task',h['task'],r['task_current'],cur['task_current'])
    delivery=fixture['delivery'];fictional(delivery,'school-a')
    require(delivery['recipient_role']=='w002' and delivery['task_envelope_digest']==digest(h['task']['envelope']) and delivery['revision']==r['task_current']['revision'] and delivery['format']=='checked-readable-paper-fixture' and delivery['language']=='en' and notice['language_preference']=='en' and delivery['language_support_required'] is False and delivery['language_path']=='unavailable_optional' and delivery['current_task_readable'] is True and delivery['confirmed'] is True and delivery['native_effect'] is False,'delivery unavailable or required language support missing')
    require(accepted_task['envelope_digest']==delivery['task_envelope_digest'],'receipt not for confirmed text')
    receipts=[h[k]['receipt']['receipt_id'] for k in ['request','slot','schedule','class_view','task','day_view']]
    require(len(receipts)==len(set(receipts)),'duplicate acceptance identifier')
    require(r['independent_school']['revision']==1 and r['independent_school']['data']['stations']==4 and digest(r['independent_school'])==fixture['independent_school_initial_digest'],'independent school changed')
    requests=fixture['family_request_log']; deliveries=fixture['family_delivery_log']
    require(requests==[dict(request_id=h['request']['envelope']['reference'],receipt_digest=digest(request))] and deliveries==[dict(reference=h['task']['envelope']['reference'],receipt_digest=digest(accepted_task))],'family request/receipt log inconsistent')
    private_receipts=len(deliveries); extra_requests=len(requests)-1
    return dict(classroom=dict(stations_before=prior['stations'],stations_after=plan['stations'],plan=plan['plan'],room=board['room'],private_catchup_receipts=private_receipts,public_private_fields=len(set(h['class_view']['envelope']['payload'])-set(POLICIES['class_view'][-1]))),coordination=dict(current_schedule_revision=r['schedule_current']['revision'],conflicting_current_holds=int(sched['conflict'])),guardian=dict(current_task_revision=r['task_current']['revision'],private_task_receipts=private_receipts,extra_requests_needed=extra_requests,language_path=delivery['language_path']),daycare=dict(current_revision=r['day_current']['revision'],trays=day['trays'],outdated_visible=outdated_visible),independent_school_digest=digest(r['independent_school']),native_effect=False,authorization_granted=False)

class RehearsalTests(unittest.TestCase):
    def test_final(self):
        self.assertEqual(inspect(F),F['expected'])
    def test_schedule_held(self):
        self.assertEqual(inspect(F,'schedule-held'),F['exception_states']['before_schedule_recovery'])
    def test_schedule_recovered(self):
        self.assertEqual(inspect(F,'schedule-recovered'),F['exception_states']['after_schedule_recovery'])
    def test_language_hold(self):
        self.assertEqual(inspect(F,'language-held'),F['exception_states']['before_language_recovery'])
    def test_required_language_missing(self):
        self.assertEqual(inspect(F,require_language=True),F['exception_states']['before_language_recovery'])
    def test_mapping_and_dag(self):
        for model in PACK['models']:
            scenario=model['scenarios'][0];steps=scenario['steps'];seen=set()
            for step in steps:
                self.assertTrue(set(step['needs'])<=seen)
                self.assertIn(step['role'],[role['id'] for role in model['roles']])
                m=next(m for m in SOURCE['source_to_local'] if m['model']==model['id'] and m['local_step']==step['id'])
                self.assertEqual(step['pattern_ref'],'pattern:'+m['pattern'])
                self.assertEqual(step['role'],m['local_role'])
                self.assertIn('workflow:'+m['source_workflow'],SOURCE['source_entries'])
                seen.add(step['id'])
            self.assertIn(scenario['interruption']['before'],seen)
    def test_stale_schedule(self):
        self.assertTrue(rejected('schedule',F['handoffs']['stale_schedule'],F['records']['schedule_before'],2))
    def test_stale_task(self):
        self.assertTrue(rejected('task',F['handoffs']['stale_task'],F['records']['task_before'],2))
    def test_optional_unavailable(self):
        self.assertTrue(rejected('language',F['handoffs']['language'],F['records']['task_current'],2))
        self.assertEqual(inspect(F)['guardian']['language_path'],'unavailable_optional')
    def test_cross_school_even_valid_self_digest(self):
        with self.assertRaises(ValueError):
            accept('slot',F['handoffs']['slot'],F['records']['independent_school'],1)
    def test_projection_allowlist_rejects_self_authorizing_reason(self):
        case=copy.deepcopy(F['handoffs']['request'])
        case['grant']['fields'].append('family_reason')
        case['envelope']['payload']['family_reason']=F['records']['notice']['data']['family_reason']
        case['receipt']['envelope_digest']=digest(case['envelope'])
        with self.assertRaises(ValueError):accept('request',case,F['records']['notice'],1)

def mutation(path,value):
    def test(self):
        fixture=copy.deepcopy(F);target=fixture
        for key in path[:-1]:target=target[key]
        target[path[-1]]=value
        with self.assertRaises(ValueError):inspect(fixture)
    return test
for kind in ['request','slot','schedule','class_view','task','day_view']:
    for name,path,value in [
        ('permission_denied',['grant','fixture_permission'],False),
        ('revoked',['grant','revoked'],True),
        ('native_permission',['grant','native_permission'],True),
        ('scope',['envelope','scope'],'school-other'),
        ('recipient',['envelope','recipient_role'],'w030' if kind!='task' else 'w018'),
        ('old_revision',['envelope','revision'],0),
        ('source_digest',['envelope','source_digest'],'0'*64),
        ('native_effect',['envelope','native_effect'],True),
        ('private_payload',['envelope','payload'],{'family_reason':'PRIVATE'}),
        ('receipt_digest',['receipt','envelope_digest'],'0'*64),
        ('receipt_scope',['receipt','scope'],'school-other'),
        ('receipt_status',['receipt','status'],'native-delivery'),
    ]:setattr(RehearsalTests,'test_'+kind+'_'+name,mutation(['handoffs',kind]+path,value))
for name,path,value in [
    ('teacher_confirmation',['teacher_confirmation','confirmed'],False),
    ('room_holds',['room_inventory','rooms',1,'holds'],['other-fictional-activity']),
    ('room_inventory_scope',['room_inventory','scope'],'school-other'),
    ('stale_active_day',['active_day_board_digests'],[digest(F['records']['day_before'])]),
    ('family_request_duplicate',['family_request_log'],F['family_request_log']*2),
    ('family_delivery_missing',['family_delivery_log'],[]),
    ('plan_predecessor',['records','plan_current','previous_digest'],'0'*64),
    ('room_predecessor',['records','schedule_current','previous_digest'],'0'*64),
    ('task_predecessor',['records','task_current','previous_digest'],'0'*64),
    ('day_predecessor',['records','day_current','previous_digest'],'0'*64),
    ('route_draft',['records','route_draft','data','route'],['private']),
    ('wrong_stations',['records','plan_current','data','stations'],4),
    ('conflict',['records','schedule_current','data','conflict'],True),
    ('wrong_learner',['records','task_current','data','learner_key'],'fictional-other'),
    ('wrong_trays',['records','day_current','data','trays'],3),
    ('unreadable_delivery',['delivery','current_task_readable'],False),
    ('required_language',['delivery','language_support_required'],True),
    ('wrong_language',['delivery','language'],'fr'),
    ('unknown_delivery',['delivery','confirmed'],False),
    ('delivery_stale',['delivery','revision'],1),
    ('independent_changed',['records','independent_school','data','stations'],3),
    ('duplicate_receipt',['handoffs','task','receipt','receipt_id'],F['handoffs']['request']['receipt']['receipt_id']),
]:setattr(RehearsalTests,'test_'+name,mutation(path,value))

if __name__=='__main__':
    unittest.main(verbosity=2)
