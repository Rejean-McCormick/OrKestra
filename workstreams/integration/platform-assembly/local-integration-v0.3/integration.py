"""I003 v0.3: reviewed fixed fictional inter-module exercises, not a service."""
from pathlib import Path
import hashlib,json,sys,importlib.util,stat
from collections import Counter
from copy import deepcopy as cp
from jsonschema import Draft202012Validator
if not __debug__:raise RuntimeError('Verification requires Python without optimization')
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
PRE=HERE.parent/'local-integration-v0.2'
PINS=json.loads((HERE/'prior-pins.json').read_text(encoding='utf-8'))
def checked(rel):
    p=ROOT
    for x in rel.split('/'):
        assert x and x not in ('.','..') and ':' not in x and '\\' not in x
        p=p/x;st=p.lstat();assert not stat.S_ISLNK(st.st_mode) and not getattr(st,'st_file_attributes',0)&1024
    b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==PINS[rel],rel;return b
for k in PINS:checked(k)
rel=(PRE/'integration.py').relative_to(ROOT).as_posix()
spec=importlib.util.spec_from_loader('i003_v02',loader=None,origin=str(ROOT/rel))
v2=importlib.util.module_from_spec(spec);v2.__file__=str(ROOT/rel)
exec(compile(checked(rel),v2.__file__,'exec'),v2.__dict__)
v1=v2.v1; E=v2.E; fp=v2.fp; fixture=v2.fixture; req=v2.req; ok=v2.ok; blocked=v2.blocked; artifact=v2.artifact
sha=lambda s:hashlib.sha256(s.encode('utf-8')).hexdigest()
DATE='2026-12-23';VER='0.1.0';OWNER='konnaxion.civic-context';SUB='fictional-reader';ROLE='fictional-reviewer'
# These are fixed proposed local projections. Three unsupported pairs are not
# placed on the dispatch allowlist (see blocked_contracts).
NEW={'P005':{'P001','P024'},'P007':{'P008','P009'},'P012':{'P011','P019','P020'},
     'P014':{'P015'},'P016':{'P009','P013','P015'},'P017':{'P009','P015'},'P018':{'P001'},
     'P022':{'P009'},'P023':{'P009','P010'},'P024':{'P009'}}
# Only extend the imported in-memory review harness; repository code is immutable.
v2.EXTRA={k:set(v) for k,v in v2.EXTRA.items()}
for k,vs in NEW.items():v2.EXTRA.setdefault(k,set()).update(vs)

def reference(scope,owner,ident,version,digest,kind):
    return {'scope':scope,'owner':owner,'namespace':'fictional-ns','id':ident,'version':version,'digest':digest,'kind':kind}
def core_ref(r):return {'owner':r['owner'],'ref':r['id'],'version':r['version'],'digest':r['digest']}
def evidence(r,available):return {'ref':cp(r),'available':bool(available),'revoked':not available,'native_verified':False}
class Session(v2.Session):
    """All authority is a fixed independent fictional case; no runtime routing."""
    def __init__(self):
        self.policy_fields={};super().__init__()
    def fixture(self,task,port,q):
        if task=='P009' and q.get('payload_sha256') in self.policy_fields:
            self.fixture_trace[task+':'+port]+=1
            if q['scope'] in self.denied:return None
            if port=='fixture-policy-state':return {'fixture_only':True,'binding':cp(q),**cp(self.policy['state'])}
            return {'fixture_only':True,'binding':cp(q),**cp(self.policy['receipt']),'allowed_fields':self.policy_fields[q['payload_sha256']]}
        return super().fixture(task,port,q)
    def explicit_identity(self,scope,subject=SUB,owner=OWNER,role=ROLE):
        # Only called during scenario setup with explicit fictional constants,
        # never dynamically in response to a provider query.
        self.integrity_scopes.add(scope)
        if self.identity['principal']!=subject:
            self.identity['principal']=subject;self.identity['contexts']=[]
        c=next((x for x in self.identity['contexts'] if (x['scope'],x['owner'],x['subject'])==(scope,owner,subject)),None)
        if c is None:
            # Unique owner-local solely fictional record, not an owner role.
            tag=fp([scope,owner,subject])[:16];aid='fictional-account-'+tag;aff='fictional-affiliation-'+tag
            c={'scope':scope,'owner':owner,'subject':subject,'version':VER,'account_ref':aid,
               'allowed_affiliations':[aff],'allowed_roles':[role],'affiliations':[{'scope':scope,'owner':owner,'subject':subject,'version':VER,'account_ref':aid,'affiliation_ref':aff,'visible':True,'active':True,'revoked':False,'role_mappings':[{'functional_role':role,'native_role':'fictional-role-'+tag,'allowed':True}]}]}
            self.identity['contexts'].append(c)
        else:
            assert role in c['allowed_roles']
        return {'scope':scope,'subject':subject,'owner':owner,'role':role,'version':VER,'source_version':DATE}
    def policy_payload(self,ident,resource,digest,version=VER,action=None,projection=None):
        p={**ident,'identity_version':ident['version'],'version':version,'resource':resource,'resource_digest':digest,'projection':projection or {}}
        if action:p['intent']=action
        return p
    def grant(self,p):
        # Only setup registers complete case-specific payloads. No per-request
        # grant creation; generic P009 permission never fabricates a domain right.
        self.policy_fields[fp(p)]=sorted(p['projection'])
    def policy_result(self,consumer,p,rid):
        op='authorize_action_intent' if 'intent' in p else 'authorize_read'
        return self.call('P009',E('P009',op,p,rid),consumer,'exact-policy-projection')
    def permitted(self,consumer,p,rid):
        r=self.policy_result(consumer,p,rid)
        return r['status']=='ok' and r['data']['view']==p['projection'] and r['data']['fixture_allow'] and not r['data']['native_action_approved']
    def verify_content(self,consumer,r,content):
        return self.digest(consumer,r['scope'],content,r['digest'])['status']=='ok'

def form_and_locale(s):
    scope=v1.SCOPE;identity=s.explicit_identity(scope)
    ok(s.admit(scope));pack=json.loads(s.pack_text)
    f=v1.form_fixture(scope);mapping=f['mapping']
    recipe=next(x for x in pack['recipes'] if x['id']==mapping['recipe_id'])
    assert set(recipe['parameters'])=={x['field_id'] for x in mapping['fields']}
    # Registry owns candidate recipe parameter IDs, not type rules. Exact
    # independently authored form descriptor stays in the local fixture.
    def registry(q):
        r=s.fixture('P005','P001',q)
        if not r['allowed']:return r
        p={'scope':scope,**s.pin};a=s.call('P001',E('P001','resolve_revision',p,'v03-parameter-registry'),'P005','recipe-field-corroboration')
        if a['status']!='ok' or not set(recipe['parameters'])==set(r['mapping_field_ids'] if 'mapping_field_ids' in r else [x['field_id'] for x in r['mapping']['fields']]):
            r.update(allowed=False,revoked=True)
            r.pop('mapping',None);r.pop('mapping_digest',None)
        return r
    # P024 exact label records bound to form schema bytes (not the recipe's
    # native authority); localization source is the independently pinned form.
    source={'recipe_id':mapping['recipe_id'],'version':VER,'digest':f['digest']}
    cases={}
    for field in mapping['fields']:
        i=field['field_id'];label=f['projection']['labels'][i]['text']
        rec={'scope':scope,'source':source,'id':i,'locale':'en','label':label,'revision':1,'previous_digest':None,'projection':None}
        rec['digest']=s.load('P024').record_digest(rec)
        p={'scope':scope,'source':source,'id':i,'locale':'en','fallback':None,'records':[rec]}
        digest=s.load('P024').fingerprint(p)
        policy=s.policy_payload(identity,'fictional-form',digest,action='resolve-fictional-label')
        s.grant(policy);cases[i]=(p,digest,policy)
    def proof_case(proof):
        return next((x for x in cases.values() if proof['scope']==scope and proof['source']==source and proof['operation']=='resolve_locale' and proof['payload_digest']==x[1]),None)
    def local_grant(proof):
        allowed=proof_case(proof) is not None and scope not in s.denied
        return {**proof,'allowed':allowed,'native_effect':False,'qualification':'fixture_only'}
    def policy_port(proof):
        out=local_grant(proof);case=proof_case(proof)
        if out['allowed']:out['allowed']=s.permitted('P024',case[2],'v03-label-policy-'+case[0]['id'])
        return out
    def integrity(proof):
        out=local_grant(proof)
        if out['allowed']:out['allowed']=s.digest('P024',scope,v1.canonical(mapping).decode(),source['digest'])['status']=='ok'
        return out
    s.wires('P024',{'fixture-authority':local_grant,'P009':policy_port,'P015':integrity})
    def translation(q):
        r=s.fixture('P005','P024',q)
        if not r['allowed']:return r
        labels={}
        for i in sorted(q['label_keys']):
            if i not in cases:return None
            p=cases[i][0]
            got=s.call('P024',E('P024','resolve_locale',p,'v03-form-label-'+i),'P005','exact-label-projection')
            if got['status']!='ok' or got['data']['coverage']!='exact' or got['data']['stable_id']!=i:return None
            labels[i]={'label_key':q['label_keys'][i],'text':got['data']['label']}
        projection={**f['projection'],'labels':labels}
        if fp(projection)!=q['translation_digest']:return None
        r['projection']=projection;return r
    s.wires('P005',{'fixture-authority':lambda q:s.fixture('P005','fixture-authority',q),'P001':registry,'P024':translation})
    p={'scope':scope,'subject':SUB,'recipe_id':mapping['recipe_id'],'form_id':mapping['form_id'],'version':VER,'schema_digest':f['digest'],
       'locale':'en','translation_version':VER,'translation_digest':f['translation_digest'],'values':v1.PARAMETERS[scope]}
    q=E('P005','resolve_parameters',p,'v03-form')
    d=ok(s.call('P005',q));assert d['values']==v1.PARAMETERS[scope] and d['presentation']['labels']==f['projection']['labels']
    s.disabled_edges.add(('P024','P009'));blocked(s.call('P005',q));s.disabled_edges.clear()
    # Missing/changed form must not display any values or labels.
    bad=cp(q);bad['payload']['schema_digest']='0'*64;blocked(s.call('P005',bad))
    return {'fields':sorted(d['values']),'exact_labels':len(d['presentation']['labels']),'policy_missing_blocks':True}

def lifecycle(s):
    scope=v1.SCOPE;ident=s.explicit_identity(scope)
    p=s.prepare();compiled=ok(s.call('P006',E('P006','compile_candidate',p,'v03-compile')))
    t=s.helper('P007');f=t.FixturePorts();q=req('P007','prepare_build_intent');l=q['payload']
    l.update(subject=SUB,role=ROLE);l['target']['digest']=compiled['sha256'];f.db.update(subject=SUB,role=ROLE)
    intent_sha=s.load('P007').fingerprint(s.load('P007').make_intent(l))
    policy=s.policy_payload(ident,l['intent_id'],intent_sha,action='prepare-fictional-build');s.grant(policy)
    expected=s.load('P007').fingerprint(l)
    def correct(x):
        b=x['binding'];return b['scope']==scope and b['subject']==SUB and b['role']==ROLE and b['recipe']==l['recipe'] and b['payload_sha256']==expected
    def adapter(n,x):
        r=f.callback(n)(x);r['data']={}
        if not correct(x):return r
        if n=='P006' and x['context']['candidate_ref']==l['target']:
            r['data']=ok(s.call('P006',E('P006','compile_candidate',p,'v03-lifecycle-compile'),'P007','candidate-projection'))
        if n=='P008':
            a=s.call('P008',E('P008','resolve_context',ident,'v03-lifecycle-identity'),'P007','identity-projection')
            r['data']={'resolved':a['status']=='ok','revoked':a['status']!='ok','authority_granted':False}
        if n=='P009':
            permit=s.permitted('P007',policy,'v03-lifecycle-policy')
            r['data']={'fixture_allow':permit,'revoked':not permit,'native_action_approved':False}
        return r
    ports=f.get();ports.update({n:lambda x,n=n:adapter(n,x) for n in ('P006','P008','P009')});ports.pop('P021')
    s.wires('P007',ports)
    d=ok(s.call('P007',q));assert d['intent_sha256']==intent_sha and not d['activation_performed']
    s.denied.add(scope);blocked(s.call('P007',q))
    return {'intent_sha256':intent_sha,'revocation_blocks':True,'native_acceptance':False}

def view(s):
    # Reuse exact previously reviewed Orgo/kernel fictional case; then route the
    # actual outputs into personal-view. No route is obtained from those outputs.
    delivery=v2.delivery(s);s.disabled_edges.clear()
    q=req('P020','prepare');q['payload']['plan_sha256']=delivery['plan_sha256'];p=q['payload']
    c=v1.CIVIC;scope=c['scope']
    ok(s.call('P010',s.publication_request('register_reference',0)))
    f=ok(s.call('P011',s.watch_request('follow_topic')))
    assert f['saved_intent'] and not f['native_subscription']
    handoff=ok(s.call('P020',q));assert not handoff['executed']
    orgo='orgo.operational-work'
    refs=[reference(scope,OWNER,'fictional-follow',VER,fp(f['intent']),'follow'),
          reference(scope,orgo,'fictional-rehearsal',VER,p['plan_sha256'],'rehearsal'),
          reference(scope,orgo,'fictional-handoff',VER,handoff['proposal_digest'],'handoff')]
    idents={OWNER:s.explicit_identity(scope),orgo:s.explicit_identity(scope,owner=orgo,role='editor')}
    policies={r['id']:s.policy_payload(idents[r['owner']],r['id'],r['digest']) for r in refs}
    for policy in policies.values():s.grant(policy)
    db={'subject':SUB,'rows':[]}
    original=fixture('P012','registry')
    template=next(x['data'] for x in original['rows'] if x['port']=='fixture-route')
    for r in refs:
        route={**template,'ref':r,'label':'Fictional '+r['kind']+' review','route_scope':scope,'return_scope':scope,'draft_ref':None,
               'route_key':'fictional-route-'+r['kind'],'return_key':'fictional-return-'+r['kind']}
        db['rows'].append({'port':'fixture-route','lookup':{'ref':r},'data':route})
    def port(n,x,d):
        r=x['lookup'].get('ref')
        if x['binding']['subject']!=SUB or r not in refs:return {}
        if n=='P009':
            allowed=s.permitted('P012',policies[r['id']],'v03-view-policy-'+r['kind'])
            return {'allowed':allowed,'revoked':not allowed,'native_authority':False}
        if n=='P008':
            a=s.call('P008',E('P008','resolve_context',idents[r['owner']],'v03-view-id-'+r['kind']),'P012','identity-projection')
            return {'scope':scope,'subject':SUB,'resolved':a['status']=='ok','authority':False}
        if n=='P011' and r['kind']=='follow':
            a=s.call('P011',s.watch_request('resolve_follow'),'P012','saved-follow-reference')
            available=a['status']=='ok' and a['data']['saved_intent'] and fp(a['data']['intent'])==r['digest'] and not a['data']['native_subscription']
            return evidence(r,available)
        if n=='P019' and r['kind']=='rehearsal':
            a=s.call('P019',E('P019','compile_rehearsal',p['rehearsal'],'v03-view-rehearsal'),'P012','local-rehearsal-reference')
            return evidence(r,a['status']=='ok' and a['data']['plan_sha256']==r['digest'] and not a['data']['native_run'])
        if n=='P020' and r['kind']=='handoff':
            a=s.call('P020',q,'P012','local-handoff-reference')
            return evidence(r,a['status']=='ok' and a['data']['proposal_digest']==r['digest'] and not a['data']['executed'])
        return d
    s.observe('P012',db,port)
    query=E('P012','build_view',{'classification':'fictional','scope':scope,'scopes':[scope],'subject':SUB,'target_scope':scope,'source_version':DATE,'destinations':refs},'v03-all-destinations')
    a=ok(s.call('P012',query));assert not a['route_executed'] and len(a['groups'])==1
    assert {x['ref']['kind'] for x in a['groups'][0]['destinations']}=={'follow','rehearsal','handoff'}
    s.disabled_edges.add(('P012','P020'))
    b=ok(s.call('P012',query));assert {x['ref']['kind'] for x in b['groups'][0]['destinations']}=={'follow','rehearsal'}
    s.disabled_edges.clear();s.denied.add(scope);assert ok(s.call('P012',query))['groups']==[]
    return {'destinations':3,'without_handoff_port':2,'after_revocation':0,'route_executed':False}

def source_subject_claims(s):
    scope=v1.CIVIC['scope'];c=v1.CIVIC;s.integrity_scopes.add(scope);s.local_subjects[scope]=SUB;ident=s.explicit_identity(scope)
    # New explicitly fictional source bytes WITH known exact digests. The
    # previous captured notice pointers lacked content; do not invent that content.
    texts=['Fictional source revision A: review note.','Fictional source revision B: corrected review note.']
    s.notice=[{'version':'1.0.'+str(i),'digest':sha(t),'supersedes':None} for i,t in enumerate(texts)]
    s.notice[1]['supersedes']={k:s.notice[0][k] for k in ('version','digest')}
    for i in (0,1):ok(s.call('P010',s.publication_request('register_reference',i)))
    refs=[reference(scope,OWNER,v1.TOPIC,r['version'],r['digest'],'source') for r in s.notice]
    subject_text='Fictional subject A: scoped review object.'
    subj=reference(scope,OWNER,'fictional-subject-a',VER,sha(subject_text),'subject')
    cr=[core_ref(r) for r in refs];sub=core_ref(subj)
    t=s.helper('P013');f=t.Fixture();graph=cp(t.GQ);graph['scope']=scope
    for a in graph['artifacts']:s.admit_artifact(scope,a)
    base={'scope':scope,'principal':SUB,'role':ROLE,'identity_version':VER,'dossier_id':'fictional-dossier'}
    def graph_port(q):
        r=f.graph(q);r['allowed']=q['scope']==scope and q['principal']==SUB and q['recipe']==t.RECIPE;r['graph_request']=cp(graph);return r
    def policy(q):
        r=f.policy(q);r['allowed']=r['allowed'] and all(q[k]==v for k,v in base.items()) and scope not in s.denied;return r
    def review(q):
        r=f.review(q);r['allowed']=r['allowed'] and q['reference'] in cr+[sub] and q['scope']==scope;return r
    ports=dict(f.ports,**{'fixture-graph':graph_port,'fixture-policy':policy,'fixture-review':review});s.wires('P013',ports,('P003','P015','P010'))
    a=ok(s.call('P013',E('P013','create_candidate',{**base,'recipe':t.RECIPE,'reference':cr[0]},'v03-create')))
    b=ok(s.call('P013',E('P013','revise_dossier',{**base,'expected_revision':1,'expected_digest':a['revision_sha256'],'reason':'correction','reference':cr[1]},'v03-revise')))
    ok(s.call('P013',E('P013','link_subject',{**base,'expected_revision':2,'expected_digest':b['revision_sha256'],'subject':sub},'v03-link-subject')))
    time=E('P013','timeline',base,'v03-timeline')
    hist=ok(s.call('P013',time));assert len(hist['timeline'])==3 and hist['timeline'][-1]['subject']==sub
    source_db={'subject':SUB,'rows':[x for x in fixture('P014','registry')['rows'] if x['port']=='fixture-clock']}
    for i,r in enumerate(refs):
        for phase in ('before','after'):
            source_db['rows'].append({'port':'fixture-policy','lookup':{'ref':r,'phase':phase},'data':{'allowed':True,'revoked':False,'native_authority':False}})
        source_db['rows'].append({'port':'fixture-custody','lookup':{'ref':r},'data':{'ref':r,'custody_confirmed':True,'observed_on':'2026-12-2'+str(i),'rights':'review-permitted','revoked':False}})
    def source_port(n,x,d):
        r=x['lookup'].get('ref')
        if r not in refs or x['binding']['subject']!=SUB:return d
        i=refs.index(r)
        if n=='P015':
            return evidence(r,s.verify_content('P014',r,texts[i]))
        if n=='P013':
            a=s.call('P013',time,'P014','timeline-reference-projection')
            return evidence(r,a['status']=='ok' and any(y['reference']==cr[i] for y in a['data']['timeline']))
        if n=='P010':
            a=s.call('P010',s.publication_request('get_revision',i),'P014','publication-reference-projection')
            return evidence(r,a['status']=='ok' and a['data']['reference']=={**cr[i],'scope':scope})
        return d
    s.observe('P014',source_db,source_port)
    common={'classification':'fictional','scope':scope,'subject':SUB,'source_version':DATE}
    refresh=E('P014','propose_update',{**common,'old':refs[0],'new':refs[1]},'v03-refresh')
    result=ok(s.call('P014',refresh));assert result['change']=='revision-changed' and not result['canonical_replaced']
    s.disabled_edges.add(('P014','P015'));blocked(s.call('P014',refresh));s.disabled_edges.clear()
    # Same exact scoped subject is actually linked to the candidate dossier.
    # Two independent fictional claim bodies deliberately disagree.
    claim_bodies=[{'kind':'observation','subject_ref':subj,'context':'fictional-study','measure':'count','population':'fictional-group','unit':'items','as_of':DATE,'value':x,'supersedes':None} for x in (10,15)]
    claims=[reference(scope,OWNER,'fictional-claim-'+str(i),VER,fp(body),'claim') for i,body in enumerate(claim_bodies)]
    policies={r['id']:s.policy_payload(ident,r['id'],r['digest'],r['version']) for r in [subj,*claims]}
    for p in policies.values():s.grant(p)
    content={subj['id']:subject_text,**{r['id']:v1.canonical(x).decode() for r,x in zip(claims,claim_bodies)}}
    def common_port(task,n,x,d):
        r=x['lookup'].get('ref')
        if x['binding']['subject']!=SUB or r not in [subj,*claims]:return {}
        if n=='P009':
            allowed=s.permitted(task,policies[r['id']],'v03-'+task+'-policy-'+r['id'])
            return {'allowed':allowed,'revoked':not allowed,'native_authority':False}
        if n=='P015':return evidence(r,s.verify_content(task,r,content[r['id']]))
        return d
    def alignment_port(n,x,d):
        if n=='fixture-mapping' and x['lookup']=={'left':subj,'right':subj}:
            return {'left':subj,'right':subj,'state':'candidate','canonical_refs':[]}
        if n=='P013' and x['lookup'].get('ref')==subj:
            a=s.call('P013',time,'P016','dossier-subject-link-projection')
            return evidence(subj,a['status']=='ok' and any(y['subject']==sub for y in a['data']['timeline']))
        return common_port('P016',n,x,d)
    s.observe('P016',{'subject':SUB,'rows':[]},alignment_port)
    align=E('P016','resolve_subject',{**common,'left':subj,'right':subj},'v03-alignment')
    a=ok(s.call('P016',align));assert a['resolution']=='same-exact-reference' and not a['truth_asserted']
    def compare_port(n,x,d):
        if n=='P016' and x['lookup']=={'left':subj,'right':subj}:
            a=s.call('P016',align,'P017','subject-alignment-projection')
            return {'left':subj,'right':subj,'relation':a['data'].get('resolution','undecided'),'native_confirmed':False}
        if n=='fixture-claim' and x['lookup'].get('ref') in claims:
            r=x['lookup']['ref'];return {'ref':r,**claim_bodies[claims.index(r)]}
        return common_port('P017',n,x,d)
    s.observe('P017',{'subject':SUB,'rows':[]},compare_port)
    cmp=E('P017','compare',{**common,'left':claims[0],'right':claims[1]},'v03-claims')
    a=ok(s.call('P017',cmp));assert a['relation']=='direct-conflict' and not a['truth_asserted']
    s.disabled_edges.add(('P016','P013'))
    b=ok(s.call('P017',cmp));assert b['relation']=='NOT_ASSESSED' and b['claims']==[]
    s.disabled_edges.clear()
    f.denied_refs.add(sub['digest'])
    b=ok(s.call('P017',cmp));assert b['relation']=='NOT_ASSESSED' and b['claims']==[]
    s.denied.add(scope);a=ok(s.call('P017',cmp));assert a['relation']=='NOT_ASSESSED' and a['claims']==[]
    return {'source_digest_checks':2,'dossier_events':3,'subject_link':'same-exact-reference','claim_relation':'direct-conflict','denied_relation':'NOT_ASSESSED','truth_asserted':False}

def fork(s):
    scope='fictional-fork-review';s.integrity_scopes.add(scope)
    # Start from the pinned fictional P023 reference pack, not from a live
    # repository release. A second in-memory version is an explicit simulation.
    source=fixture('P023','fixture-ports')['sources'][0]
    old={k:source['selector'][k] for k in ('pack_id','version','pack_sha256','bindings_sha256')}
    old.update(pack_json=source['pack_text'],bindings_json=source['bindings_text'])
    pack=json.loads(old['pack_json']);overlay=json.loads(old['bindings_json'])
    pack['version']='0.2.0';pack['recipes'][0]['title']='Fictional incoming recipe title'
    text=json.dumps(pack,ensure_ascii=False,sort_keys=True,separators=(',',':'))
    overlay.update(version='0.2.0',pack_sha256=sha(text));binding_text=json.dumps(overlay,ensure_ascii=False,sort_keys=True,separators=(',',':'))
    new={'pack_id':old['pack_id'],'version':'0.2.0','pack_json':text,'bindings_json':binding_text,'pack_sha256':sha(text),'bindings_sha256':sha(binding_text)}
    artifacts=[old,new];designs=[];refs=[]
    for a in artifacts:
        s.admit_artifact(scope,a);recipe=json.loads(a['pack_json'])['recipes'][0]
        assert not recipe['relations']
        # Explicit reversible display aliases for fictional-only model IDs;
        # null denotes a declared parameter with no captured default.
        design={'label':recipe['title'],'models':sorted({'fictional-'+w['model'] for w in recipe['worlds']}),
                'parameters':{'param-'+k:None for k in recipe['parameters']},'dependencies':[]}
        designs.append(design);refs.append(reference(scope,OWNER,'fictional-fork-recipe',a['version'],fp(design),'recipe'))
    db={'subject':SUB,'rows':[]}
    def port(n,x,d):
        r=x['lookup'].get('ref')
        if x['binding']['subject']!=SUB:return {}
        if n=='P017':
            # No recipe design review operation exists in P017; retain a
            # structured unresolved observation, NEVER map claim agreement.
            if x['lookup']=={'base':refs[0],'upstream':refs[1]}:
                return {**x['lookup'],'native_confirmed':False,'state':'unresolved'}
            return {}
        if r not in refs:return {}
        i=refs.index(r)
        if n=='P009' or n=='fixture-policy':
            return {'allowed':scope not in s.denied,'revoked':scope in s.denied,'native_authority':False}
        if n=='P015':return evidence(r,s.verify_content('P018',r,v1.canonical(designs[i]).decode()))
        if n=='P001':
            a=artifacts[i];p={k:a[k] for k in ('pack_id','version','pack_sha256','bindings_sha256')};p['scope']=scope
            answer=s.call('P001',E('P001','resolve_revision',p,'v03-fork-'+a['version']),'P018','registry-design-projection')
            if answer['status']!='ok' or any(answer['data'][k]!=v for k,v in p.items()):return {}
            return {'ref':r,'design':designs[i],'candidate_only':True}
        return d
    s.observe('P018',db,port)
    p={'classification':'fictional','scope':scope,'subject':SUB,'source_version':DATE,
       'base':refs[0],'base_digest':refs[0]['digest'],'overlay':{'label':'Fictional local recipe title'}}
    f=ok(s.call('P018',E('P018','create_fork_plan',p,'v03-fork-plan')));assert not f['applied']
    q=E('P018','propose_merge',{**p,'upstream':refs[1]},'v03-fork-review')
    d=ok(s.call('P018',q));assert d['conflicts'] and d['review_state']=='conflict-review-required' and not d['applied']
    s.disabled_edges.add(('P018','P017'));why=blocked(s.call('P018',q));s.disabled_edges.clear()
    s.disabled_edges.add(('P018','P001'));blocked(s.call('P018',q))
    return {'registered_versions':2,'conflicts':len(d['conflicts']),'merge_review':'unresolved','missing_review_port':why,'applied':False}

def audit(s):
    t=s.helper('P022','fixture_ports.py');f=t.Fixture();scope='fictional-alpha';cfg=f.config['scopes'][scope];subject=cfg['subject']
    c=cfg['policy_context'];ident=s.explicit_identity(scope,subject=subject,owner=c['owner'],role=c['role'])
    for action,projection in [('append-fictional-audit',{}),(None,{'state':'reference-only'})]:
        p=s.policy_payload(ident,cfg['plan']['id'],cfg['plan']['sha256'],cfg['plan']['version'],action,projection);s.grant(p)
    s.wires('P022',f.ports,('P009','P015'))
    a=ok(s.call('P022',t.request('append_audit')));assert not a['authorization_granted'] and not a['live_health']
    b=ok(s.call('P022',t.request('append_audit')));assert b['idempotent']
    r=ok(s.call('P022',t.request('report_validation')));assert not r['logs_are_qualification']
    s.denied.add(scope);blocked(s.call('P022',t.request('report_validation')))
    return {'audit_revision':a['revision'],'idempotent':True,'actual_policy_revoked':True,'native_qualification':'unresolved'}

def offline(s):
    t=s.helper('P023');f=t.FixturePorts();scope=f.db['scope'];subject=f.db['subject']
    ident=s.explicit_identity(scope,subject=subject)
    # Separate fixed fictional publication availability and redistribution
    # rights. Never turn P010 pointer visibility or P009 empty projection into
    # a copyright/license assertion.
    sources=f.db['sources'];published={};store={};withdrawn=set()
    policy=f.db['policy']
    s.policy['state'].update(policy_revision=policy['version'],policy_digest=policy['digest'])
    s.policy['receipt'].update(policy_revision=policy['version'],policy_digest=policy['digest'])
    main=s.policy_payload(ident,'fictional-offline-policy',policy['digest'],policy['version'])
    s.grant(main);right_queries={};pub_queries={};artifacts={}
    for src in sources:
        sel=src['selector'];pack_id=sel['pack_id'];version=sel['version'];digest=sel['pack_sha256']
        a={k:sel[k] for k in ('pack_id','version','pack_sha256','bindings_sha256')};a.update(pack_json=src['pack_text'],bindings_json=src['bindings_text'])
        s.admit_artifact(scope,a);artifacts[pack_id]=a
        rights=s.policy_payload(ident,pack_id,digest,version,action='review-fictional-export');s.grant(rights);right_queries[pack_id]=rights
        # Explicit fixed fixture pointer register/read/revoke permissions.
        pub={k:ident[k] for k in ('scope','subject','owner','role','source_version')};pub.update(identity_version=ident['version'],ref=pack_id,version=version,digest=digest)
        pub_queries[pack_id]=pub;published[pack_id]={'version':version,'digest':digest,'supersedes':None}
        for action in (None,'register-reference','revoke-projection'):
            s.grant(s.policy_payload(ident,pack_id,digest,version,action))
    def publication(x):
        p=x['payload'];op=x['operation'];ref=p['ref'];expected=pub_queries.get(ref)
        allowed=bool(expected and p==({**expected,'supersedes':None} if op=='register_reference' else expected) and scope not in s.denied)
        return {'fixture_only':True,'binding':cp(x),'decision':'allow' if allowed else 'deny',
                'state':('withdrawn' if ref in withdrawn else 'available') if allowed else 'unavailable','epoch':1,'record':cp(published[ref]) if allowed else None}
    def storage(x):
        key=tuple(x['key'][k] for k in ('scope','owner','ref'))
        if key[:2]!=(scope,OWNER) or key[2] not in published:return None
        state=store.get(key,{'records':[],'revoked':[]});token=fp(state)
        if x['action']=='snapshot':return {'fixture_only':True,'binding':cp(x),'state':cp(state),'token':token}
        commit=x['action']=='compare_and_swap' and x['expected']==token
        if commit:store[key]=cp(x['state'])
        return {'fixture_only':True,'binding':cp(x),'committed':commit}
    s.wires('P010',{'fixture-publication':publication,'fixture-store':storage},('P009','P015'))
    for p in pub_queries.values():ok(s.call('P010',E('P010','register_reference',{**p,'supersedes':None},'v03-register-'+p['ref'])))
    def exact_source(q):
        return next((x for x in sources if x['selector']==q.get('selector')),None)
    def policy_port(q):
        r=f.handle('P009',q)
        if not r['allowed']:return r
        src=exact_source(q)
        p=main if q['purpose']=='policy' else right_queries.get(src['selector']['pack_id']) if src else None
        # P023's independent rights/policy registry (including expiry and
        # license classification) is still required in addition to actual P009.
        allowed=p is not None and s.permitted('P023',p,'v03-distribution-policy-'+q['purpose'])
        if not allowed:r.update(allowed=False,data={})
        return r
    def publication_port(q):
        r=f.handle('P010',q);src=exact_source(q)
        if not r['allowed'] or not src:return {**r,'allowed':False,'data':{}}
        p=pub_queries[src['selector']['pack_id']]
        a=s.call('P010',E('P010','get_revision',p,'v03-export-pointer-'+p['ref']),'P023','publication-reference-projection')
        visible=a['status']=='ok' and a['data']['reference']=={k:p[k] for k in ('scope','owner','ref','version','digest')}
        if not visible:r.update(allowed=False,data={})
        return r
    def registry(q):
        r=f.handle('P001',q);src=exact_source(q)
        if r['allowed'] and src:
            p={k:src['selector'][k] for k in ('pack_id','version','pack_sha256','bindings_sha256')};p['scope']=scope
            a=s.call('P001',E('P001','resolve_revision',p,'v03-export-registry-'+p['pack_id']),'P023','registry-projection')
            if a['status']!='ok':r.update(allowed=False,data={})
        return r
    def integrity(q):
        r=f.handle('P015',q);src=exact_source(q)
        if r['allowed'] and src:
            for k in ('pack','bindings'):
                if s.digest('P023',scope,src[k+'_text'],src['selector'][k+'_sha256'])['status']!='ok':r.update(allowed=False,data={})
        return r
    ports=f.ports();ports.update(P009=policy_port,P010=publication_port,P001=registry,P015=integrity);s.wires('P023',ports)
    q=req('P023','build_export_plan');res=s.call('P023',q);d=ok(res);validate=t.val_request(q,res)
    assert ok(s.call('P023',validate))['valid']
    # Independent fictional license revocation does not change actual P009
    # permission or P010 pointer; it MUST still prevent export.
    sources[0]['may_export']=False;blocked(s.call('P023',validate));sources[0]['may_export']=True
    # Revoke exact local publication pointer; rights unchanged.
    p=pub_queries[sources[0]['selector']['pack_id']];ok(s.call('P010',E('P010','revoke_projection',p,'v03-revoke-export-pointer')))
    blocked(s.call('P023',validate))
    return {'archive_sha256':d['archive_sha256'],'rights_revoked_blocks':True,'pointer_revoked_blocks':True,'activation':False}

UNSUPPORTED={
 ('P007','P021'):'lifecycle-receipt-shape-unavailable',
 ('P011','P021'):'unsupported-no-watch-profile',
 ('P018','P017'):'recipe-design-review-not-claim-reconciliation'
}
def blocked_contracts(s):
    # Exercise a valid KERNEL receipt status independently, never substitute a
    # profile on behalf of lifecycle. It cannot serve as a lifecycle receipt.
    k=s.helper('P021');s.wires('P021',k.ports_for(k.records('verify_receipt')))
    kernel=ok(s.call('P021',req('P021','verify_receipt')))
    assert 'receipt' not in kernel and kernel['native_verified'] is False
    l=s.helper('P007');f=l.FixturePorts();q=req('P007','verify_receipt')
    good=f.get();good.pop('P021');s.wires('P007',good);absent=blocked(s.call('P007',q))
    assert absent=='port-unavailable'
    def incompatible(x):
        r=f.callback('P021')(x);r['data']=cp(kernel);return r
    good['P021']=incompatible;s.wires('P007',good)
    bad=blocked(s.call('P007',q));assert bad=='receipt-unresolved'
    # A watch proposal must never dispatch a governance profile, even if a
    # callable P021 port is supplied. Existing P011 design expressly refuses.
    ok(s.call('P010',s.publication_request('register_reference',0)))
    ok(s.call('P011',s.watch_request('follow_topic')))
    ok(s.call('P010',s.publication_request('register_reference',1)))
    touched=[]
    def trap(x):touched.append(x);raise AssertionError('Unsupported delivery port must not be called')
    ports=s.ports('P011');ports['P021']=trap;s.custom['P011']=ports
    r=ok(s.call('P011',s.watch_request('propose_delivery')))
    assert not touched and r['delivery_state']=='unsupported-no-watch-profile' and not r['delivered']
    # P017 has no design-merge review operation. Verify the result contract
    # cannot fulfill P018's separate recipe-review schema.
    c=s.contracts['P021'];assert not any('watch' in x.lower() for x in c['known_profiles'])
    c=s.load('P017').C
    assert set(c['operations'])=={'classify_relation','compare','prepare_review'}
    p=s.load('P018').C['ports']['P017']['data_schema']
    for op in c['operations'].values():
        assert not set(p['required'])<=set(op['result']['properties'])
    return {'P007-P021':bad,'P011-P021':r['delivery_state'],'P018-P017':'unsupported-result-shape','native_effect':False}

SCENARIOS=(form_and_locale,lifecycle,view,source_subject_claims,fork,audit,offline,blocked_contracts)
def exercise():
    prior=json.loads(checked((PRE/'expected-evidence.json').relative_to(ROOT).as_posix()))
    gaps=json.loads(checked((PRE/'INTERFACE-GAPS.json').relative_to(ROOT).as_posix()))['gaps']
    missing={(x['consumer'],x['provider']) for x in gaps}
    planned={(a,b) for a,vs in NEW.items() for b in vs}
    assert missing==planned|set(UNSUPPORTED) and not planned&set(UNSUPPORTED)
    trace=[];scenarios={};fixture_calls=Counter()
    for scenario in SCENARIOS:
        s=Session();data=scenario(s);trace.extend(s.trace);fixture_calls.update(s.fixture_trace)
        scenarios[scenario.__name__]={'result':data,'calls':len(s.trace)}
    # Only actual successful calls to supported providers count. Independent
    # mismatch probes and fixture-only unresolved observations never count.
    edge_counts=Counter((x['consumer'],x['provider'],x['mode']) for x in trace if x['consumer']!='local-slice' and x['status']=='ok')
    pairs={(a,b) for a,b,_ in edge_counts}
    prior_pairs={(x['consumer'],x['provider']) for x in prior['successful_real_edges']}
    assert planned<=pairs,planned-pairs
    assert not set(UNSUPPORTED)&pairs
    assert (pairs-prior_pairs)==planned,(pairs-prior_pairs)^planned
    return {'format':'orkestra.i003-local-integration/0.3','simulation_only':True,'native_effect':False,'release_admission':'blocked',
            'routed_modules':prior['routed_modules'],'reviewed_remaining_pairs':len(missing),
            'new_successful_pairs':[{'consumer':a,'provider':b} for a,b in sorted(planned)],
            'explicitly_blocked_pairs':[{'consumer':a,'provider':b,'reason':r} for (a,b),r in sorted(UNSUPPORTED.items())],
            'successful_real_edges':[{'consumer':a,'provider':b} for a,b in sorted(prior_pairs|pairs)],
            'phase3_successful_edges':[{'consumer':a,'provider':b,'mode':m,'call_count':n} for (a,b,m),n in sorted(edge_counts.items())],
            'prior_module_calls':prior['module_calls'],'new_module_calls':len(trace),'module_calls':prior['module_calls']+len(trace),
            'phase3_status_counts':dict(sorted(Counter(x['status'] for x in trace).items())),
            'phase3_fixture_calls':dict(sorted(fixture_calls.items())),'scenarios':scenarios}

if __name__=='__main__':print(json.dumps(exercise(),indent=2,sort_keys=True))
