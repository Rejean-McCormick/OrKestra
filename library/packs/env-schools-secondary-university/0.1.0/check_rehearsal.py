"""Verify this fixed fictional composition evidence; no workflow, grading or identity service."""
import copy
import hashlib
import json
import unittest
from pathlib import Path
ROOT=Path(__file__).parent
F=json.loads((ROOT/'rehearsal.json').read_text())
PACK=json.loads((ROOT/'pack.json').read_text())
SOURCE=json.loads((ROOT/'source-verification.json').read_text())
POLICIES={
 'packet':('university-a','university-teaching','research-supervision','w088',['statement','placements','credits','grid_key']),
 'return':('university-a','research-supervision','university-teaching','w019',['packet_digest','packet_revision','counts','rule_break','undocumented_choices','status','limitations']),
 'feedback_a':('university-a','university-teaching','university-teaching','w013-A',['member','attempt_id','criterion','component','component_digest','review_digest','observation']),
 'feedback_b':('university-a','university-teaching','university-teaching','w013-B',['member','attempt_id','criterion','component','component_digest','review_digest','observation']),
 'log_view':('secondary-a','secondary-learning','secondary-learning','w012',['request','samples','unit','claims']),
 'notebook_view':('adult-a','secondary-learning','secondary-learning','w016',['diagrams','question']),
 'trial_view':('vocational-a','vocational-training','vocational-training','practice-reviewer',['trial_id','date','sheet_revision','source_reference','observations'])
}
def digest(x):return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def require(condition,message):
    if not condition:raise ValueError(message)
def fictional(x,scope):
    require(x['classification']=='fictional_simulation' and x['scope']==scope,'wrong scope or nonfictional evidence')
def successor(old,new,scope):
    fictional(old,scope);fictional(new,scope)
    require(old['model']==new['model'] and old['record_id']==new['record_id'] and new['revision']==old['revision']+1 and new['previous_digest']==digest(old),'invalid version or predecessor')
def accept(kind,port,source,current):
    scope,src,dest,recipient,fields=POLICIES[kind]
    grant,envelope,receipt=(port[k] for k in ['grant','envelope','receipt'])
    for x in [grant,envelope,source]:fictional(x,scope)
    require(source['model']==src and source['revision']==current,'stale or wrong source')
    require(grant['fixture_permission'] is True and grant['native_permission'] is False and grant['revoked'] is False,'fixture policy unavailable')
    require(grant['source_model']==src and grant['destination_model']==dest and grant['recipient']==recipient and grant['fields']==fields,'policy recipient/fields mismatch')
    require(grant['record_id']==source['record_id'] and grant['revision']==current and grant['source_digest']==digest(source),'policy source mismatch')
    require(envelope['source_model']==src and envelope['destination_model']==dest and envelope['recipient']==recipient and envelope['record_id']==source['record_id'] and envelope['revision']==current and envelope['source_digest']==digest(source) and envelope['fixture_policy']==grant['grant_id'],'envelope scope/version mismatch')
    require(envelope['native_effect'] is False and envelope['payload']=={k:source['data'][k] for k in fields},'projection includes excess or incorrect data')
    require(receipt is not None,'receipt absent')
    fictional(receipt,scope)
    require(receipt['recipient']==recipient and receipt['destination_model']==dest and receipt['reference']==envelope['reference'] and receipt['source_digest']==digest(source) and receipt['envelope_digest']==digest(envelope) and receipt['status']=='fictional_acceptance_only' and receipt['native_effect'] is False,'invalid receipt')
    return receipt
def rejected(kind,port,source,current):
    try:accept(kind,port,source,current)
    except ValueError:return True
    return False

def edges(placements):
    """Unit-square classroom model. Count each exposed side, not research truth claims."""
    cells=set(); counts=[];shared=[]
    for point in placements:
        require(isinstance(point,list) and len(point)==2 and all(type(n) is int for n in point),'invalid grid point')
        x,y=point;require((x,y) not in cells,'duplicate tile')
        adjacent=sum((x+dx,y+dy) in cells for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)])
        require(not cells or adjacent>0,'disconnected tile')
        cells.add((x,y));shared.append(adjacent)
        counts.append(sum((a+dx,b+dy) not in cells for a,b in cells for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]))
    require(len(cells)==4,'expected four tiles')
    return counts,shared

def inspect_independent(f):
    r,p=f['records'],f['ports'];cur=f['current_revisions']
    raw=r['raw_log'];fictional(raw,'secondary-a')
    require(raw['data']['request']==dict(time='12:00',event='lighting-request',value='on') and raw['data']['unit']=='fictional light units','incorrect event meaning')
    samples=raw['data']['samples'];require(samples==[dict(time='12:00',reading=8),dict(time='12:01',reading=None),dict(time='12:02',reading=7)],'raw sample changed')
    successor(r['extract_before'],r['extract_current'],'secondary-a')
    before,after=r['extract_before']['data'],r['extract_current']['data']
    require(before['samples'][1]['reading']==0 and before['raw_digest']==digest(raw),'missing explicit export defect')
    require(after['request']==raw['data']['request'] and after['unit']==raw['data']['unit'] and after['samples']==samples and after['raw_digest']==digest(raw),'export does not match source')
    require(after['claims']==['Observed 8 at 12:00 and 7 at 12:02; 12:01 unknown.'],'unsupported missing minute conclusion')
    accept('log_view',p['log_view'],r['extract_current'],cur['extract'])
    successor(r['notebook_before'],r['notebook_current'],'adult-a')
    nb=r['notebook_current']['data'];old=r['notebook_before']['data']
    require(old['diagrams']['row']==old['diagrams']['square'] and nb['question']==old['question'] and nb['diagrams']['row']==old['diagrams']['row'],'missing saved question/old sketch')
    ar,_=edges(nb['diagrams']['row']);asq,_=edges(nb['diagrams']['square'])
    require(ar[-1]==10 and asq[-1]==8,'incorrect resumed diagrams')
    accept('notebook_view',p['notebook_view'],r['notebook_current'],cur['notebook'])
    trial=r['trial'];fictional(trial,'vocational-a');t=trial['data']
    require(t['trial_id']=='03' and t['sheet_revision']=='fictional-sheet-1' and t['source_reference']=='trial-03/restricted-source-v1' and f['cropped_trial']==dict(trial_id='03',restricted_other_trainee=t['restricted_other_trainee']),'missing restricted original/cropped source')
    require(t['guided']['kind']=='guided' and t['guided']['events'] and t['guided']['sample_id']!='03','guided history unavailable')
    receipt=accept('trial_view',p['trial_view'],trial,cur['trial'])
    comment=f['peer_comment'];fictional(comment,'vocational-a')
    require(comment['recipient']=='practice-reviewer' and comment['trial_id']=='03' and comment['source_digest']==digest(trial) and comment['receipt_digest']==digest(receipt) and comment['native_effect'] is False,'comment not linked to trial')
    criteria=t['criteria'];values=t['observations']
    require(criteria==dict(position_max_offset=3,alignment_max_offset=2,opening_required=True,unit='fictional grid units'),'criteria changed')
    require(type(values['opening_usable']) is bool and all(type(values[k]) is int and values[k]>=0 for k in ['position_offset','alignment_offset']),'invalid observations')
    events=t['help_events'];require(len({e['id'] for e in events})==len(events),'duplicate help event')
    names=['position','alignment','opening']
    for e in events:require(e['kind'] in ['prompt','direct_help'] and e['criteria'] and set(e['criteria'])<=set(names),'invalid help event')
    met=[values['position_offset']<=criteria['position_max_offset'],values['alignment_offset']<=criteria['alignment_max_offset'],values['opening_usable']]
    unaided=[k for k,m in zip(names,met) if m and not any(k in e['criteria'] for e in events)]
    require('alignment' not in unaided,'next goal inconsistent')
    return dict(secondary=dict(missing_samples=sum(x['reading'] is None for x in after['samples']),unsupported_missing_minute_claims=0),adult=dict(row_edges=ar[-1],square_edges=asq[-1],rough_notes_shared='rough_work' in p['notebook_view']['envelope']['payload']),vocational=dict(selected_trial=t['trial_id'],prompt_count=sum(e['kind']=='prompt' for e in events),criteria_met_without_help=unaided,next_goal='alignment',other_trainee_exported='restricted_other_trainee' in p['trial_view']['envelope']['payload']))

def caption_state(f,late=False):
    r=f['records'];cap=f['caption'];absent=f['absence']
    require(cap==dict(credits=[dict(label='Contributor A',contribution='Original row drawing'),dict(label='Contributor B',contribution='Square counterexample')],packet_revision=r['packet_current']['revision']),'unsupported credit or private caption fields')
    require(f['public_release_authorized'] is False,'actual publication not authorized')
    agreements=list(f['caption_agreements'])
    if late:
        ret=f['late_return'];fictional(ret,'university-a')
        require(ret['status']=='returned' and ret['member']=='A' and ret['previous_digest']==digest(absent) and ret['date']>absent['date'],'no current return evidence')
        agreements.append(f['late_confirmation'])
    matched=set()
    for agreement in agreements:
        fictional(agreement,'university-a')
        require(agreement['member'] in ['A','B'] and agreement['confirmation']=='fictional_exact_wording_agreement' and agreement['native_effect'] is False,'invalid wording agreement')
        if agreement['caption_digest']==digest(cap):
            if agreement['member']=='A':require(late and agreement['date']>=f['late_return']['date'],'absent member cannot silently confirm')
            require(agreement['member'] not in matched,'duplicate agreement')
            matched.add(agreement['member'])
    return 'candidate_wording_confirmed_no_publication' if matched=={'A','B'} else 'held_missing_current_A_agreement'

def inspect(f,stage='final'):
    r,p=f['records'],f['ports'];cur=f['current_revisions']
    require(f['initial_state']==dict(completed=[],main_scope='university-a',native_effect=False),'invalid initial state')
    independent=inspect_independent(f)
    ca,cb=r['component_a'],r['component_b']
    for comp,name,shape in [(ca,'A','row'),(cb,'B','square')]:
        fictional(comp,'university-a');d=comp['data']
        require(comp['model']=='university-teaching' and comp['revision']==1 and d['member']==name and d['component']==shape and d['attempt_id']=='attempt-'+name,'wrong contribution owner')
    absent=f['absence'];fictional(absent,'university-a')
    require(absent['member']=='A' and absent['status']=='absent' and absent['no_reassignment'] is True,'absence scope or reassignment')
    for comp,account in zip([ca,cb],f['contribution_handoffs']):
        fictional(account,'university-a');d=comp['data']
        require(account['component_digest']==digest(comp) and account['member']==d['member'] and account['observer']==('fictional-peer-B' if d['member']=='A' else 'fictional-peer-A') and d['date']<account['date']<absent['date'] and account['confirmation']=='fictional_independent_handoff_account','unsupported attribution')
    require(len(f['contribution_handoffs'])==2,'missing contribution history')
    old,new=r['packet_before'],r['packet_current'];successor(old,new,'university-a')
    credits=[dict(member=c['data']['member'],component=c['data']['component'],component_digest=digest(c)) for c in [ca,cb]]
    placements={c['data']['component']:c['data']['positions'] for c in [ca,cb]}
    expected_statement=dict(id='fictional-grid-rule',revision=1,rule='Each new tile after the first shares exactly one full edge.',classification='fictional_simulation')
    for packet in [old,new]:
        require(packet['data']['credits']==credits and packet['data']['placements']==placements and packet['data']['statement']==expected_statement,'changed underlying contribution or rule')
    require(old['data']['grid_key'] is None,'missing axes exception')
    accept('packet',p['old_packet'],old,1)
    require(rejected('packet',p['old_packet'],old,cur['packet']),'stale submission accepted as current')
    require(r['review_before']['data']['packet_digest']==digest(old) and r['review_before']['data']['status']=='held_ambiguous_axes' and r['review_before']['data']['counts'] is None,'old review must remain held')
    require(rejected('return',p['stale_return'],r['review_before'],cur['review']),'stale return accepted')
    if stage=='held':
        return dict(retained=['university-teaching/pin-team-work','university-teaching/hold-absence','university-teaching/submit-packet','research-supervision/accept-packet'],blocked=['research-supervision/reconstruct','research-supervision/return-review','university-teaching/accept-review','university-teaching/private-explanations','university-teaching/caption-hold'],independent=['secondary-learning/qualify-conclusion','secondary-learning/resume','vocational-training/observation'])
    packet_receipt=accept('packet',p['current_packet'],new,cur['packet'])
    grid=new['data']['grid_key']
    require(grid==dict(origin=[0,0],order=['x','y'],positive_x='right',positive_y='up',practice_point=[2,1]),'undocumented grid choice')
    practice=f['practice_point'];fictional(practice,'university-a')
    require(practice['reviewer']=='research-reviewer' and practice['packet_digest']==digest(new) and practice['selected_cell']==grid['practice_point'] and practice['receipt_digest']==digest(packet_receipt),'independent grid key unconfirmed')
    counts={};breaks=[]
    for name,positions in placements.items():
        counts[name],shared=edges(positions)
        breaks.extend(dict(shape=name,step=i,shared_edges=n) for i,n in enumerate(shared,1) if i>1 and n!=1)
    require(len(breaks)==1,'unexpected rule break')
    review=r['review_current'];successor(r['review_before'],review,'university-a')
    v=review['data']
    require(v['packet_digest']==digest(new) and v['packet_revision']==cur['packet'] and v['reviewer']=='research-reviewer' and v['practice_digest']==digest(practice) and v['packet_receipt_digest']==digest(packet_receipt),'review provenance missing')
    require(v['status']=='fictional_reviewed' and v['counts']==counts and v['rule_break']==breaks[0] and v['undocumented_choices']==0 and v['limitations']=='Classroom reconstruction only; no claim about priority.','review result or scope invalid')
    returned=accept('return',p['current_return'],review,cur['review'])
    explanations=[]
    for key,comp,expected in [('feedback_a',ca,'Row contribution supports observed final count 10.'),('feedback_b',cb,'Square counterexample supports observed final count 8 and two shared edges at step 4.')]:
        feedback=r[key];fictional(feedback,'university-a');d=feedback['data']
        require(d['attempt_id']==comp['data']['attempt_id'] and d['member']==comp['data']['member'] and d['component']==comp['data']['component'] and d['component_digest']==digest(comp) and d['review_digest']==digest(review) and d['return_receipt_digest']==digest(returned) and d['criterion']=='versioned-contribution' and d['observation']==expected and d['grade'] is None,'private explanation unsupported')
        explanations.append(d)
    require(rejected('feedback_a',p['feedback_a'],r['feedback_a'],1) and p['feedback_a']['receipt'] is None,'absent contributor must not appear delivered')
    accept('feedback_b',p['feedback_b'],r['feedback_b'],1)
    state=caption_state(f);require(state=='held_missing_current_A_agreement','unexpected caption release')
    receipt_ids=[p[k]['receipt']['receipt_id'] for k in ['current_packet','current_return','feedback_b','log_view','notebook_view','trial_view']]
    require(len(receipt_ids)==len(set(receipt_ids)),'duplicate receipt')
    fictional(r['independent'],'university-b');require(digest(r['independent'])==f['independent_initial_digest'],'independent institution changed')
    return dict(research=dict(packet_revision=new['revision'],review_revision=review['revision'],row_counts=counts['row'],square_counts=counts['square'],square_rule_break_step=breaks[0]['step'],undocumented_choices=v['undocumented_choices']),university=dict(absent_member=absent['member'],preserved_contributions=len(credits),reassigned_contributions=sum(c['member']!=o['member'] for c,o in zip(new['data']['credits'],old['data']['credits'])),private_explanations=len(explanations),private_receipts=1,pending_receipts=['A'],caption_state=state,public_release=False),**independent,independent_digest=digest(r['independent']),native_effect=False)

class RehearsalTests(unittest.TestCase):
    def test_final(self):self.assertEqual(inspect(F),F['expected'])
    def test_hold(self):self.assertEqual(inspect(F,'held'),F['expected_held'])
    def test_late_caption_only(self):self.assertEqual(caption_state(F,late=True),'candidate_wording_confirmed_no_publication')
    def test_stale_agreement(self):self.assertEqual(caption_state(F),'held_missing_current_A_agreement')
    def test_actual_math(self):
        self.assertEqual(edges([[0,0],[1,0],[2,0],[3,0]]),([4,6,8,10],[0,1,1,1]))
        self.assertEqual(edges([[0,0],[1,0],[0,1],[1,1]]),([4,6,8,8],[0,1,1,2]))
    def test_duplicate_tile(self):
        with self.assertRaises(ValueError):edges([[0,0],[1,0],[1,0],[1,1]])
    def test_disconnected(self):
        with self.assertRaises(ValueError):edges([[0,0],[3,0],[4,0],[5,0]])
    def test_mapping_dag(self):
        mapping=SOURCE['source_to_local']
        for m in PACK['models']:
            for sc in m['scenarios']:
                visited=set()
                for step in sc['steps']:
                    self.assertTrue(set(step['needs'])<=visited)
                    self.assertIn(step['role'],[r['id'] for r in m['roles']])
                    row=next(x for x in mapping if x['model']==m['id'] and x['scenario']==sc['id'] and x['local_step']==step['id'])
                    self.assertEqual(step['pattern_ref'],'pattern:'+row['pattern'])
                    self.assertEqual(step['role'],row['local_role'])
                    visited.add(step['id'])
                self.assertIn(sc['interruption']['before'],visited)
    def test_stale_submission(self):self.assertTrue(rejected('packet',F['ports']['old_packet'],F['records']['packet_before'],2))
    def test_stale_return(self):self.assertTrue(rejected('return',F['ports']['stale_return'],F['records']['review_before'],2))
    def test_absent_pending(self):self.assertTrue(rejected('feedback_a',F['ports']['feedback_a'],F['records']['feedback_a'],1))
    def test_self_authorizing_private_field(self):
        x=copy.deepcopy(F['ports']['current_packet']);x['grant']['fields'].append('private_course_note');x['envelope']['payload']['private_course_note']='FICTIONAL PRIVATE COURSE NOTE';x['receipt']['envelope_digest']=digest(x['envelope'])
        with self.assertRaises(ValueError):accept('packet',x,F['records']['packet_current'],2)
    def test_cross_institution(self):
        with self.assertRaises(ValueError):accept('packet',F['ports']['current_packet'],F['records']['independent'],1)
    def test_cached_caption_does_not_accept(self):
        x=copy.deepcopy(F);x['late_confirmation']['caption_digest']=x['caption_agreements'][0]['caption_digest']
        self.assertEqual(caption_state(x,late=True),'held_missing_current_A_agreement')

def mutate(path,value):
    def test(self):
        x=copy.deepcopy(F);target=x
        for key in path[:-1]:target=target[key]
        target[path[-1]]=value
        with self.assertRaises(ValueError):inspect(x)
    return test
for key in ['current_packet','current_return','feedback_b','log_view','notebook_view','trial_view']:
    for name,path,val in [
        ('denied',['grant','fixture_permission'],False),('revoked',['grant','revoked'],True),('native_grant',['grant','native_permission'],True),
        ('foreign_scope',['envelope','scope'],'university-b'),('wrong_recipient',['envelope','recipient'],'w013-A'),
        ('stale_version',['envelope','revision'],0),('wrong_source',['envelope','source_digest'],'0'*64),
        ('private_payload',['envelope','payload'],{'absence_reason':'PRIVATE'}),('effect',['envelope','native_effect'],True),
        ('receipt_digest',['receipt','envelope_digest'],'0'*64),('receipt_scope',['receipt','scope'],'other'),('receipt_status',['receipt','status'],'native-delivery')]:
        setattr(RehearsalTests,'test_'+key+'_'+name,mutate(['ports',key]+path,val))
for name,path,val in [
 ('lost_credit',['records','packet_current','data','credits'],[]),('reassigned',['records','packet_current','data','credits',0,'member'],'B'),('shared_login_without_account',['contribution_handoffs',0,'confirmation'],None),
 ('packet_predecessor',['records','packet_current','previous_digest'],'0'*64),('review_predecessor',['records','review_current','previous_digest'],'0'*64),
 ('grid_key',['records','packet_current','data','grid_key'],None),('grid_reviewer',['practice_point','selected_cell'],[1,2]),
 ('wrong_counts',['records','review_current','data','counts','square'],[4,6,8,10]),('wrong_rule_break',['records','review_current','data','rule_break','step'],3),
 ('review_for_wrong_packet',['records','review_current','data','packet_digest'],'0'*64),('no_priority_limit',['records','review_current','data','limitations'],'Priority established'),
 ('wrong_attempt',['records','feedback_b','data','attempt_id'],'attempt-A'),('wrong_contribution',['records','feedback_b','data','component_digest'],'0'*64),
 ('grade',['records','feedback_b','data','grade'],100),('absent_delivered',['ports','feedback_a','receipt'],F['ports']['feedback_b']['receipt']),
 ('caption_private',['caption','credits'],[{'assessment':'PRIVATE'}]),('publication',['public_release_authorized'],True),
 ('incorrect_missing',['records','extract_current','data','samples',1,'reading'],0),('stale_notebook',['records','notebook_current','previous_digest'],'0'*64),
 ('wrong_trial',['records','trial','data','trial_id'],'04'),('wrong_comment',['peer_comment','trial_id'],'04'),('duplicate_prompt',['records','trial','data','help_events'],F['records']['trial']['data']['help_events']*2),
 ('foreign_independent',['records','independent','data','status'],'changed'),('dup_receipt',['ports','feedback_b','receipt','receipt_id'],F['ports']['current_return']['receipt']['receipt_id'])]:
    setattr(RehearsalTests,'test_'+name,mutate(path,val))
if __name__=='__main__':
    unittest.main(verbosity=2)
