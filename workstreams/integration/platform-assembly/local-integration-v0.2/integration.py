"""I003 v0.2: fixed local rehearsal scenarios, not a runtime/owner gateway."""
from pathlib import Path
from copy import deepcopy as cp
from collections import Counter
import hashlib, json, importlib.util, sys, stat, ast
if not __debug__:raise RuntimeError("Run I003 verification without Python optimization")
from jsonschema import Draft202012Validator

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
PRE=HERE.parent/'local-integration-v0.1'
INPUTS=json.loads((HERE/'reviewed-inputs.json').read_text(encoding='utf-8'))
def raw(rel):
    p=ROOT
    for part in rel.split('/'):
        assert part and part not in ('.','..') and '\\' not in part and ':' not in part
        p=p/part
        st=p.lstat()
        assert not stat.S_ISLNK(st.st_mode) and not getattr(st,'st_file_attributes',0)&1024
    b=p.read_bytes()
    assert hashlib.sha256(b).hexdigest()==INPUTS[rel], rel
    return b
def read(rel):return json.loads(raw(rel))
def load_code(rel,name):
    spec=importlib.util.spec_from_loader(name,loader=None,origin=str(ROOT/rel))
    m=importlib.util.module_from_spec(spec);m.__file__=str(ROOT/rel)
    exec(compile(raw(rel),m.__file__,'exec'),m.__dict__)
    return m
# All imported candidate/helper and earlier integration bytes are pinned before execution.
for rel in INPUTS:raw(rel)
v1=load_code(PRE.relative_to(ROOT).as_posix()+'/integration.py','i003_v01')
PINS=v1.PINS['modules']; E=v1.envelope; fp=v1.fingerprint
NEW=set(PINS)-v1.EXECUTABLE
EXTRA={'P002':{'P001','P024'},'P007':{'P006'},'P012':{'P008','P009','P010'},
       'P013':{'P003','P010','P015'},'P014':{'P013','P010','P015'},
       'P017':{'P016'},'P018':{'P015'},'P020':{'P008','P009','P019','P021'},
       'P021':{'P008','P009','P015'},'P022':{'P015'},'P023':{'P001','P015'},
       'P024':{'P015'}}
def fixture(task,name):return read(PINS[task]['namespace']+'/fixtures/'+name+'.json')
def req(task,name):return fixture(task,'request-'+name)
def ok(r):
    assert r['status']=='ok',r
    return r['data']
def blocked(r):
    assert r['status']!='ok' and r['data']=={},r
    return r['issues'][0]['code']
def reply(q,data):return {'request':cp(q),'fixture_only':True,'data':cp(data)}
def success(q, data):
    return {**{k:q[k] for k in ('operation','request_id','workstream')},'format':'orkestra.workstream-result/1.0','simulation_only':True,'native_effect':False,'status':'ok','issues':[],'data':data}
class Session(v1.LocalRehearsal):
    def __init__(self):
        self.custom={};self.registry_allow=set();self.integrity_scopes=set();self.local_subjects={};self.policy_allow=set();self.projections=[]
        super().__init__()
    def load(self,task):
        assert task in PINS
        self.contracts[task]=read(PINS[task]['namespace']+'/contract.json')
        if task not in self.modules:self.modules[task]=load_code(PINS[task]['namespace']+'/module.py','i003v02_'+task)
        return self.modules[task]
    def helper(self,task,filename='test_module.py'):
        # Some unchanged test helpers use a sibling import or their own spec. All
        # files were checked first and module.py is verified again before use.
        original=sys.modules.get('module'); paths=sys.path[:]
        sys.modules['module']=self.load(task)
        try:
            rel=PINS[task]['namespace']+'/tests/'+filename
            # The isolated tests sometimes reload their own module through a
            # file loader. Use the already verified byte-buffer module instead;
            # do not allow a cached pyc to supply a candidate implementation.
            tree=ast.parse(raw(rel),filename=str(ROOT/rel))
            def module_reload(node):
                if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name) and node.targets[0].id in ('spec','m','mod'):
                    return ast.unparse(node.value).startswith(('importlib.util.spec_from_file_location(', 'importlib.util.module_from_spec('))
                return isinstance(node,ast.Expr) and ast.unparse(node.value).startswith('spec.loader.exec_module(')
            tree.body=[node for node in tree.body if not module_reload(node)]
            spec=importlib.util.spec_from_loader('fixture_'+task,loader=None,origin=str(ROOT/rel))
            h=importlib.util.module_from_spec(spec);h.__file__=str(ROOT/rel)
            h.m=h.mod=self.modules[task]
            exec(compile(tree,h.__file__,'exec'),h.__dict__)
            return h
        finally:
            sys.path[:]=paths
            if original is None:sys.modules.pop('module',None)
            else:sys.modules['module']=original
    def allowed(self,q,require_subject=False):
        s=q.get('scope')
        return super().allowed(q,require_subject) or (s in self.local_subjects and s not in self.denied and (not require_subject or q.get('subject')==self.local_subjects[s]))
    def fixture(self,task,port,q):
        s=q.get('scope')
        if task=='P015' and s in self.integrity_scopes:
            self.fixture_trace[task+':'+port]+=1
            return {**q,'allowed':s not in self.denied}
        if task=='P001' and any(s==a and q.get('namespace')==b and q.get('revision') in (None,c) for a,b,c in self.registry_allow):
            self.fixture_trace[task+':'+port]+=1
            versions=sorted(c for a,b,c in self.registry_allow if a==s and b==q['namespace'])
            allowed=s not in self.denied
            return {**q,'fixture_only':True,'allowed':allowed,'revoked':not allowed,'visible_versions':versions if allowed else []}
        if task=='P009' and q.get('payload_sha256') in self.policy_allow:
            self.fixture_trace[task+':'+port]+=1
            if s in self.denied:return None
            if port=='fixture-policy-state':return {'fixture_only':True,'binding':cp(q),**cp(self.policy['state'])}
            return {'fixture_only':True,'binding':cp(q),**cp(self.policy['receipt']),'allowed_fields':[]}
        return super().fixture(task,port,q)
    def ports(self,task):
        if task in self.custom:return {k:v for k,v in self.custom[task].items() if (task,k) not in self.disabled_edges}
        return super().ports(task)
    def call(self,task,q,parent=None,mode='envelope'):
        assert parent is None or task in (v1.ROUTES.get(parent,set())|EXTRA.get(parent,set())),(parent,task)
        m=self.load(task);self.validators['request'].validate(q)
        op=q['operation'];c=self.contracts[task]['operations'][op]
        assert q['workstream']==PINS[task]['namespace'].split('/')[-1]
        r=m.run(cp(q),self.ports(task));self.validators['result'].validate(r)
        assert all(r[k]==q[k] for k in ('workstream','operation','request_id')) and r['native_effect'] is False and r['simulation_only'] is True
        if r['status']=='ok':
            assert not r['issues']; Draft202012Validator(c.get('result',c.get('result_schema'))).validate(r['data'])
        else: assert r['issues'] and r['data']=={},r
        self.trace.append({'consumer':parent or 'local-slice','provider':task,'operation':op,'status':r['status'],'mode':mode})
        return r
    def wires(self,task,ports,providers=()):
        p={}
        for k,f in ports.items():
            def wrapped(q,k=k,f=f):
                self.fixture_trace[task+':'+k]+=1
                return f(q)
            p[k]=wrapped
        for k in providers:p[k]=lambda q,k=k:self.call(k,q,task)
        self.custom[task]=p
    def admit_artifact(self,scope,a):
        # Only from pinned fixtures or exact staged pack bytes.
        self.registry_allow.add((scope,a['pack_id'],a['version']));self.integrity_scopes.add(scope)
        p={k:a[k] for k in ('version','pack_json','bindings_json','pack_sha256','bindings_sha256')}
        p.update(scope=scope,namespace=a['pack_id'])
        return ok(self.call('P001',E('P001','admit_candidate',p,'v02-admit-'+a['pack_id'])))
    def digest(self,parent,scope,content,digest):
        return self.call('P015',E('P015','verify_digest',{'scope':scope,'content':content,'expected_digest':digest},'v02-integrity-'+digest[:20]),parent,'integrity-projection')
    def observe(self,task,db,alter=None):
        def port(name):
            def handler(q):
                d=next((cp(x['data']) for x in db['rows'] if x['port']==name and x['lookup']==q['lookup'] and q['binding']['subject']==db['subject']),{})
                if alter:d=alter(name,q,d)
                return reply(q,d)
            return handler
        self.wires(task,{n:port(n) for n in self.load(task).C['ports']})
    def evidence(self):
        return {'trace':cp(self.trace),'fixture_calls':dict(sorted(self.fixture_trace.items()))}

def artifact(row):
    p={k:row[k] for k in ('pack_id','version','pack_sha256','bindings_sha256')}
    loc='library/packs/'+p['pack_id']+'/'+p['version']+'/'
    for kind in ('pack','bindings'):p[kind+'_json']=v1.safe_bytes(loc+kind+'.json',p[kind+'_sha256']).decode()
    return p

def discovery(s):
    t=s.helper('P002');f=t.FixturePorts();scope=t.SCOPE
    # Only the three real library rows; other isolated private examples have no
    # admitted P001 pack projection and must not be promoted.
    f.rows=[x for x in f.rows if x['row']['pack_id'] in ('starter-civic','starter-education')]
    for a in {r['row']['pack_id']:artifact(r['row']) for r in f.rows}.values():s.admit_artifact(scope,a)
    def reg(q):
        r=f.registry(q)
        if not r['allowed'] or r['revoked']:return {**r,'rows':[]}
        result=[]
        for x in r['rows']:
            if not x['visible'] or x['revoked']:continue
            a=x['row'];p={k:a[k] for k in ('pack_id','version','pack_sha256','bindings_sha256')};p['scope']=scope
            got=s.call('P001',E('P001','resolve_revision',p,'v02-discovery-'+a['model_id']),'P002','registry-projection')
            if got['status']=='ok':result.append(x)
        return {**r,'rows':result}
    # Explicit fictional translation inventory tied to exact selected pack+recipe+model.
    labels={'citizen-communications':'Communications citoyennes'}
    def locale(q):
        x=next((x['row'] for x in f.rows if all(x['row'][k]==q[k] for k in ('pack_id','version','recipe_id','model_id','pack_sha256','bindings_sha256'))),None)
        if not x or q['scope']!=scope or q['subject']!=t.SUBJECT:return None
        source={'recipe_id':x['recipe_id'],'version':x['version'],'digest':x['pack_sha256']}
        records=[]
        for lang,label in [('en',x['label']),('fr',labels.get(x['model_id']))]:
            if label:
                rec={'scope':scope,'source':source,'id':x['model_id'],'locale':lang,'label':label,'revision':1,'previous_digest':None,'projection':None}
                rec['digest']=s.load('P024').record_digest(rec);records.append(rec)
        p={'scope':scope,'source':source,'id':x['model_id'],'locale':q['locale'],'fallback':None,'records':records}
        q2=E('P024','resolve_locale',p,'v02-locale-'+x['model_id'])
        def grant(proof):
            allowed=proof['scope']==scope and proof['source']==source and scope not in s.denied and proof['operation']=='resolve_locale' and proof['payload_digest']==s.load('P024').fingerprint(p)
            return {**proof,'allowed':allowed,'native_effect':False,'qualification':'fixture_only'}
        def integrity(proof):
            g=grant(proof)
            if g['allowed']:g['allowed']=s.digest('P024',scope,artifact(x)['pack_json'],source['digest'])['status']=='ok'
            return g
        s.wires('P024',{'fixture-authority':grant,'P009':grant,'P015':integrity})
        got=s.call('P024',q2,'P002','locale-projection')
        if got['status']!='ok':return None
        d=got['data']
        return {'fixture_only':True,'echo':cp(q),'allowed':True,'revoked':False,'coverage':d['coverage'],'label':d['label'],'resolved_locale':d['resolved_locale'],'authority_changed':False,'native_effect':False}
    ports=f.ports();ports.update(P001=reg,P024=locale);s.wires('P002',ports)
    build=ok(s.call('P002',t.request('build_index')))
    q=t.request('query_models',query=t.EXACT,locale='fr');d=ok(s.call('P002',q))
    assert d['matches'] and d['matches'][0]['id']==t.EXACT
    assert d['matches'][0]['label']=='Communications citoyennes' and d['matches'][0]['localization']=='exact'
    assert all(x['destination'] is None for row in d['matches'] for x in row['owner_hints'])
    s.disabled_edges.add(('P002','P024'))
    blocked(s.call('P002',q))
    s.disabled_edges.clear()
    assert any(r['provider']=='P024' and r['status']=='ok' for r in s.trace),s.trace[-5:]
    f.generation+=1; s.denied.add(scope)
    hidden=s.call('P002',q)
    assert hidden['status']!='ok' or not hidden['data']['matches'],hidden
    return {'count':build['count'],'exact_id':t.EXACT,'revoked_hidden':True}

def lifecycle(s):
    p=s.prepare();compiled=ok(s.call('P006',E('P006','compile_candidate',p,'v02-compile')))
    t=s.helper('P007');f=t.FixturePorts();q=req('P007','prepare_build_intent')
    q['payload']['target']['digest']=compiled['sha256']
    def compiler(x):
        r=f.callback('P006')(x)
        ref=x['context']['candidate_ref']
        if ref==q['payload']['target'] and x['binding']['scope']==v1.SCOPE:
            r['data']=ok(s.call('P006',E('P006','compile_candidate',p,'v02-lifecycle-compile'),'P007','candidate-projection'))
        return r
    ports=f.get();ports['P006']=compiler;s.wires('P007',ports)
    d=ok(s.call('P007',q));assert not d['activation_performed'] and not d['rollback_performed']
    bad=cp(q);bad['payload']['target']['digest']='0'*64
    blocked(s.call('P007',bad))
    return {'intent_sha256':d['intent_sha256'],'native_handoff_state':d['native_handoff_state']}

def dossier_view_refresh(s):
    c=v1.CIVIC;scope=c['scope'];s.integrity_scopes.add(scope);s.local_subjects[scope]=c['subject']
    for idx in (0,1):ok(s.call('P010',s.publication_request('register_reference',idx)))
    t=s.helper('P013');f=t.Fixture()
    graph=cp(t.GQ);graph['scope']=scope
    for a in graph['artifacts']:s.admit_artifact(scope,a)
    base={'scope':scope,'principal':c['subject'],'role':c['role'],'identity_version':c['identity_version'],'dossier_id':'fictional-dossier'}
    refs=[{'owner':c['owner'],'ref':v1.TOPIC,'version':r['version'],'digest':r['digest']} for r in s.notice[:2]]
    def graph_port(q):
        r=f.graph(q);r['allowed']=q['scope']==scope and q['principal']==c['subject'] and q['recipe']==t.RECIPE
        r['graph_request']=cp(graph);return r
    def policy(q):
        r=f.policy(q);r['allowed']=r['allowed'] and all(q[k]==v for k,v in base.items()) and scope not in s.denied;return r
    def review(q):
        r=f.review(q);r['allowed']=r['allowed'] and q['reference'] in refs and q['scope']==scope;return r
    ports=dict(f.ports,**{'fixture-graph':graph_port,'fixture-policy':policy,'fixture-review':review})
    s.wires('P013',ports,('P003','P015','P010'))
    create=E('P013','create_candidate',{**base,'recipe':t.RECIPE,'reference':refs[0]},'v02-dossier-create')
    initial=ok(s.call('P013',create));assert ok(s.call('P013',create))['idempotent']
    revise=E('P013','revise_dossier',{**base,'expected_revision':1,'expected_digest':initial['revision_sha256'],'reason':'correction','reference':refs[1]},'v02-dossier-revise')
    ok(s.call('P013',revise))
    timeline=E('P013','timeline',base,'v02-dossier-timeline')
    hist=ok(s.call('P013',timeline));assert len(hist['timeline'])==2
    def shared_ref(i,kind):
        return {'scope':scope,'owner':c['owner'],'namespace':'fictional-ns','id':v1.TOPIC,'version':refs[i]['version'],'digest':refs[i]['digest'],'kind':kind}
    # Reference projection, not a custodian assertion. P015 does not verify
    # source bytes here: notice contents are intentionally not in the capture.
    sr=[shared_ref(0,'source'),shared_ref(1,'source')]
    source_db=fixture('P014','registry');source_db['subject']=c['subject'];source_db['rows']=[r for r in source_db['rows'] if r['port']=='fixture-clock']
    for i,r in enumerate(sr):
        for phase in ('before','after'):
            source_db['rows'].append({'port':'fixture-policy','lookup':{'ref':r,'phase':phase},'data':{'allowed':True,'revoked':False,'native_authority':False}})
        source_db['rows'].append({'port':'P015','lookup':{'ref':r},'data':{'ref':r,'available':True,'revoked':False,'native_verified':False}})
        source_db['rows'].append({'port':'fixture-custody','lookup':{'ref':r},'data':{'ref':r,'custody_confirmed':True,'observed_on':'2026-12-2'+str(i),'rights':'review-permitted','revoked':False}})
    def refresh_port(name,q,d):
        ref=q['lookup'].get('ref')
        if ref not in sr:return d
        i=sr.index(ref)
        if name=='P013':
            tr=s.call('P013',timeline,'P014','timeline-reference-projection')
            available=tr['status']=='ok' and any(x['reference']==refs[i] for x in tr['data']['timeline'])
        elif name=='P010':
            got=s.call('P010',s.publication_request('get_revision',i),'P014','publication-reference-projection')
            available=got['status']=='ok' and got['data']['reference']=={**refs[i],'scope':scope}
        else:return d
        return {'ref':ref,'available':available,'revoked':not available,'native_verified':False}
    s.observe('P014',source_db,refresh_port)
    p={'classification':'fictional','scope':scope,'subject':c['subject'],'source_version':c['source_version'],'old':sr[0],'new':sr[1]}
    refresh=E('P014','propose_update',p,'v02-source-update')
    u=ok(s.call('P014',refresh));assert u['change']=='revision-changed' and not u['canonical_replaced']
    # An independently defined fictional route rule; P009 does not grant navigation.
    vref=shared_ref(1,'publication');view_db=fixture('P012','registry')
    route=cp(next(x['data'] for x in view_db['rows'] if x['port']=='fixture-route'))
    route.update(ref=vref,route_scope=scope,return_scope=scope,draft_ref=None,label='Fictional notice reference')
    view_db={'subject':c['subject'],'rows':[{'port':'fixture-route','lookup':{'ref':vref},'data':route}]}
    def view_port(name,q,d):
        if q['lookup'].get('ref')!=vref:return d
        if name=='P008':
            identity={k:c[k] for k in ('scope','subject','owner','role','source_version')};identity['version']=c['identity_version']
            a=s.call('P008',E('P008','resolve_context',identity,'v02-view-identity'),'P012','identity-projection')
            return {'scope':scope,'subject':c['subject'],'resolved':a['status']=='ok','authority':False}
        if name=='P009':
            payload={**c,'resource':v1.TOPIC,'version':vref['version'],'resource_digest':vref['digest'],'projection':{}}
            a=s.call('P009',E('P009','authorize_read',payload,'v02-view-policy'),'P012','empty-policy-projection')
            permit=a['status']=='ok' and a['data']['view']=={} and not a['data']['native_action_approved']
            return {'allowed':permit,'revoked':not permit,'native_authority':False}
        if name=='P010':
            a=s.call('P010',s.publication_request('get_revision',1),'P012','publication-reference-projection')
            available=a['status']=='ok' and a['data']['reference']=={**refs[1],'scope':scope}
            return {'ref':vref,'available':available,'revoked':not available,'native_verified':False}
        return d
    s.observe('P012',view_db,view_port)
    q=E('P012','build_view',{'classification':'fictional','scope':scope,'scopes':[scope],'subject':c['subject'],'target_scope':scope,'source_version':c['source_version'],'destinations':[vref]},'v02-view')
    view=ok(s.call('P012',q));assert len(view['groups'])==1 and not view['route_executed']
    ok(s.call('P010',s.publication_request('revoke_projection',1)))
    hidden=ok(s.call('P012',q));assert hidden['groups']==[],hidden
    blocked(s.call('P014',refresh))
    history=ok(s.call('P013',timeline));assert all(x['reference']!=refs[1] for x in history['timeline'])
    return {'dossier_events':len(hist['timeline']),'refresh':u['change'],'view_groups':len(view['groups']),'revoked_view_groups':len(hidden['groups']),'revoked_dossier_events':len(history['timeline'])}

def semantic(s):
    a,b=fixture('P016','registry'),fixture('P017','registry')
    q=req('P016','resolve');left,right=q['payload']['left'],q['payload']['right']
    claims=[r for r in b['rows'] if r['port']=='fixture-claim' and r['lookup']['ref']['version']=='0.1.0']
    for rec,sub in zip(claims,[left,right]):
        rec['data']['subject_ref']=sub
        b['rows'].append({'port':'P015','lookup':{'ref':sub},'data':{'ref':sub,'available':True,'revoked':False,'native_verified':False}})
        for phase in ('before','after'):b['rows'].append({'port':'P009','lookup':{'ref':sub,'phase':phase},'data':{'allowed':True,'revoked':False,'native_authority':False}})
    mode=['confirmed']
    def alter(n,x,d):
        if n=='fixture-mapping':d['state']='owner-confirmed-fixture' if mode[0]=='confirmed' else 'ambiguous'
        if n=='P009' and mode[0]=='denied':d['allowed']=False
        return d
    s.observe('P016',a,alter)
    def align(n,x,d):
        if n!='P016':return d
        if x['lookup']!={'left':left,'right':right}:return {}
        r=s.call('P016',q,'P017','subject-alignment-projection')
        relation=r['data'].get('resolution','undecided')
        if relation not in ('same-exact-reference','fixture-confirmed-reference'):relation='undecided'
        return {'left':left,'right':right,'relation':relation,'native_confirmed':False}
    s.observe('P017',b,align)
    cmp=req('P017','compare')
    d=ok(s.call('P017',cmp));assert d['relation']=='direct-conflict' and not d['truth_asserted']
    for flag in ('ambiguous','denied'):
        mode[0]=flag;r=ok(s.call('P017',cmp));assert r['relation']=='NOT_ASSESSED' and r['claims']==[]
    return {'relation':d['relation'],'ambiguous_and_denied':'NOT_ASSESSED','truth_asserted':False}

def fork(s):
    db=fixture('P018','registry');scope=req('P018','merge')['payload']['scope'];s.integrity_scopes.add(scope)
    def verify(n,q,d):
        if n=='P015' and d:
            design=next((r['data']['design'] for r in db['rows'] if r['port']=='P001' and r['lookup']==q['lookup']),None)
            if design is None:d['available']=False
            else:
                got=s.digest('P018',scope,v1.canonical(design).decode(),d['ref']['digest'])
                d['available']=got['status']=='ok'
        if n=='P017' and d:d['state']='unresolved'
        return d
    s.observe('P018',db,verify)
    p=ok(s.call('P018',req('P018','fork')));m=ok(s.call('P018',req('P018','merge')))
    assert m['conflicts'] and not m['applied'] and p['opt_in_required']
    bad=req('P018','wrong-base');blocked(s.call('P018',bad))
    return {'fork_digest':p['fork_digest'],'conflicts':len(m['conflicts']),'applied':False}

def offline(s):
    t=s.helper('P023');f=t.FixturePorts();s.integrity_scopes.add(f.db['scope'])
    def prove(q):
        r=f.handle('P015',q)
        if r['allowed'] and r['data']:
            src=next((x for x in f.db['sources'] if x['selector']==q['selector']),None)
            allowed=bool(src)
            if src:
                for kind in ('pack','bindings'):
                    got=s.digest('P023',q['scope'],src[kind+'_text'],src['selector'][kind+'_sha256'])
                    allowed=allowed and got['status']=='ok'
            if not allowed:r.update(allowed=False,data={})
        return r
    for src in f.db['sources']:
        a={k:src['selector'][k] for k in ('pack_id','version','pack_sha256','bindings_sha256')}
        a.update(pack_json=src['pack_text'],bindings_json=src['bindings_text'])
        s.admit_artifact(f.db['scope'],a)
    def registry(q):
        r=f.handle('P001',q)
        if r['allowed'] and r['data']:
            p={k:q['selector'][k] for k in ('pack_id','version','pack_sha256','bindings_sha256')};p['scope']=q['scope']
            a=s.call('P001',E('P001','resolve_revision',p,'v02-export-'+p['pack_id']),'P023','registry-projection')
            if a['status']!='ok':r.update(allowed=False,data={})
        return r
    ports=f.ports();ports.update(P015=prove,P001=registry);s.wires('P023',ports)
    q=req('P023','build_export_plan');res=s.call('P023',q);d=ok(res)
    validate=t.val_request(q,res)
    assert ok(s.call('P023',validate))['valid']
    cache=ok(s.call('P023',req('P023','invalidate_cache')));assert cache['invalidated']
    f.db['sources'][0]['available']=False
    blocked(s.call('P023',validate))
    return {'archive_sha256':d['archive_sha256'],'invalidated_count':len(cache['invalidated']),'revocation_blocks_revalidation':True}

def observability(s):
    t=s.helper('P022','fixture_ports.py');f=t.Fixture();s.integrity_scopes.update(f.config['scopes'])
    s.wires('P022',f.ports,('P015',))
    a=ok(s.call('P022',t.request('append_audit')));assert not a['live_health']
    again=ok(s.call('P022',t.request('append_audit')));assert again['idempotent']
    r=ok(s.call('P022',t.request('report_validation')));assert not r['logs_are_qualification']
    f.revoked.add('fictional-alpha');blocked(s.call('P022',t.request('report_validation')))
    return {'audit_revision':a['revision'],'idempotent':again['idempotent'],'live_health':False,'logs_are_qualification':False}

def delivery(s):
    t=s.helper('P020','fixture_ports.py');w=t.World('unknown')
    q=req('P020','prepare');p=q['payload'];d=p['delivery'];i=d['intent'];scope=d['scope']
    s.integrity_scopes.add(scope);s.local_subjects[scope]=i['subject']
    s.admit_artifact(scope,artifact(p['rehearsal']['selection']))
    plan=ok(s.call('P019',E('P019','compile_rehearsal',p['rehearsal'],'v02-orgo-plan')))
    p['plan_sha256']=plan['plan_sha256']
    # Exact dedicated local fixture policy matrix for this designated intent.
    # The explicit owner contexts are the existing P008 fictional editor rows.
    def identity(owner):return {'scope':scope,'subject':i['subject'],'owner':owner,'role':i['role'],'version':d['identity_version'],'source_version':d['source_version']}
    ip=ok(s.call('P008',E('P008','resolve_context',identity('orgo.operational-work'),'v02-orgo-identity')))
    digest=fp({'payload':p,'identity_digest':fp(ip)})
    def permit(owner,resource_digest,action):
        v={**identity(owner),'version':i['version'],'resource':i['id'],'resource_digest':resource_digest,
           'identity_version':d['identity_version'],'projection':{}}
        if action:v['intent']=action
        s.policy_allow.add(fp(v))
    permit('orgo.operational-work',digest,'p020-prepare-handoff');permit('orgo.operational-work',digest,None)
    proposal=fp({k:d[k] for k in ('scope','profile','intent','source_version','identity_version')})
    for owner in ('orgo.operational-work','konnaxion.civic-context'):permit(owner,proposal,'p021-prepare-envelope')
    m=s.load('P021')
    expected=m.proposed(d,'prepare_envelope','v02-fixed')
    # Rebind request correlation only; the fixed semantic case is independent of
    # the caller. No profile adoption or owner-signed receipt is created.
    def bilateral(b):
        assert {k:v for k,v in b.items() if k!='request_id'}=={k:v for k,v in expected.items() if k!='request_id'}
        return {'binding':cp(b),'decision':'allow','fixture_only':True,'native_adopted':False,
                'receiver_fixture_confirmed':True,'scope_enabled':True,'sender_fixture_confirmed':True}
    def history(b):
        assert {k:v for k,v in b.items() if k!='request_id'}=={k:v for k,v in expected.items() if k!='request_id'}
        return {'binding':cp(b),'fixture_only':True,'known_proposal_digest':None}
    s.wires('P021',{'fixture-bilateral':bilateral,'fixture-intent-history':history},('P008','P009','P015'))
    s.wires('P020',w.ports(),('P008','P009','P019','P021'))
    intent=ok(s.call('P020',q));assert not intent['executed']
    assert ok(s.call('P020',q))['idempotent']
    track=E('P020','track_receipt',p,'v02-orgo-track')
    state=ok(s.call('P020',track));assert state['state']=='unknown' and state['retry_allowed'] is False
    s.disabled_edges.add(('P021','fixture-bilateral'))
    blocked(s.call('P020',q))
    return {'plan_sha256':p['plan_sha256'],'proposal_digest':intent['p021_proposal_digest'],'receipt_state':state['state'],'retry_allowed':False,'sent':False}

SCENARIOS=(discovery,lifecycle,dossier_view_refresh,semantic,fork,delivery,observability,offline)
def exercise():
    prior=read(PRE.relative_to(ROOT).as_posix()+'/expected-evidence.json')
    scenarios={};trace=[];fixtures=Counter()
    for scenario in SCENARIOS:
        s=Session();result=scenario(s)
        trace.extend(s.trace);fixtures.update(s.fixture_trace)
        scenarios[scenario.__name__]={'result':result,'calls':len(s.trace)}
    seen={x['provider'] for x in trace if x['status']=='ok'}
    assert NEW<=seen,NEW-seen
    edges=Counter((x['consumer'],x['provider'],x['mode']) for x in trace if x['consumer']!='local-slice' and x['status']=='ok')
    successful_pairs={(x['consumer'],x['provider']) for x in prior['successful_real_edges']}|{(a,b) for a,b,_ in edges}
    return {'format':'orkestra.i003-local-integration/0.2','simulation_only':True,'native_effect':False,'release_admission':'blocked',
            'routed_modules':sorted(seen|set(prior['routed_modules'])), 'new_modules':sorted(NEW),
            'new_module_calls':len(trace),'prior_module_calls':prior['module_calls'],'module_calls':len(trace)+prior['module_calls'],
            'successful_real_edges':[{'consumer':a,'provider':b} for a,b in sorted(successful_pairs)],
            'phase2_successful_edges':[{'consumer':a,'provider':b,'mode':m,'call_count':n} for (a,b,m),n in sorted(edges.items())],
            'phase2_status_counts':dict(sorted(Counter(x['status'] for x in trace).items())),
            'phase2_fixture_calls':dict(sorted(fixtures.items())),'scenarios':scenarios}
if __name__=='__main__':print(json.dumps(exercise(),sort_keys=True,indent=2))
