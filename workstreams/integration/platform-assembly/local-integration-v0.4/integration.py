"""Staged successor-only local rehearsal; no default routing or native adapter."""
from pathlib import Path
from copy import deepcopy as cp
from collections import Counter
import hashlib,json,importlib.util,stat,sys
from jsonschema import Draft202012Validator
if not __debug__: raise RuntimeError('Python optimization is not supported')
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def verified(path,expected):
    p=ROOT
    for part in path.split('/'):
        assert part and part not in ('.','..') and ':' not in part and '\\' not in part
        p=p/part;st=p.lstat()
        assert not stat.S_ISLNK(st.st_mode) and not getattr(st,'st_file_attributes',0)&1024
    assert sha(p)==expected,path
    return p
PINS=read(HERE/'reviewed-code-pins.json')
for path,digest in PINS.items(): verified(path,digest)
def load(path,name):
    p=verified(path,PINS[path]);spec=importlib.util.spec_from_loader(name,loader=None,origin=str(p))
    mod=importlib.util.module_from_spec(spec);mod.__file__=str(p)
    exec(compile(p.read_bytes(),str(p),'exec'),mod.__dict__)
    return mod
v3=load((HERE.parent/'local-integration-v0.3/integration.py').relative_to(ROOT).as_posix(),'i003v03_pinned')
v1=v3.v1;v2=v3.v2
E=v3.E;fp=v3.fp;ok=v3.ok;blocked=v3.blocked
SLUGS={'P007':'lifecycle','P011':'subscriptions','P018':'fork-sync'}
def successor(task):
    p=HERE/'successors'/SLUGS[task]
    m=load((p/'module.py').relative_to(ROOT).as_posix(),'successor_'+task)
    c=read(p/'contract.json')
    old=read(ROOT/'workstreams/platform'/SLUGS[task]/'contract.json')
    assert c['version']=='0.2.0' and c['operations']==old['operations']
    assert c['native_effect'] is False and c['simulation_only'] is True
    return m
def stage(s,task):
    # Local test session only. Stable wire schemas; original review and installed
    # module remain unchanged. All provider calls still use reviewed v0.3 routes.
    s.modules[task]=successor(task)
    return s.modules[task]
def lifecycle(s):
    m=stage(s,'P007')
    prepare=v3.lifecycle(s)
    # Fixed independent documentary and issuer fixtures from the staged
    # successor, not a kernel status or real owner's approval.
    helper=s.helper('P007')
    fx=helper.FixturePorts()
    ports=fx.get();ports['documentary-receipt-fixture']=ports.pop('P021')
    touched=[]
    def never(x):touched.append(x);raise RuntimeError('Kernel must not be invoked')
    ports['P021']=never
    q=v3.req('P007','verify_receipt')
    r=m.run(q,ports);data=ok(r)
    assert data['review_state']=='fictional-review-receipts-checked' and not data['native_acceptance']
    assert data['native_handoff_state']=='blocked' and not touched
    saved=ports.pop('documentary-receipt-fixture')
    assert blocked(m.run(q,ports))=='port-unavailable'
    ports['documentary-receipt-fixture']=saved
    fx.now+=10**8
    assert blocked(m.run(q,ports))=='receipt-invalid'
    return {'local_prepare':prepare,'documentary_parties_checked':len(data['checked_review_parties']),
            'no_kernel_dispatch':not touched,'missing_document_blocks':True,'expired_receipt_blocks':True,'native_acceptance':False}
def watch(s):
    stage(s,'P011')
    ok(s.call('P010',s.publication_request('register_reference',0)))
    ok(s.call('P011',s.watch_request('follow_topic')))
    ok(s.call('P010',s.publication_request('register_reference',1)))
    touched=[]
    def never(x):touched.append(x);raise RuntimeError('Kernel must not be invoked')
    s.custom['P011']={**s.ports('P011'),'P021':never}
    request=s.watch_request('resolve_follow')
    data=ok(s.call('P011',request))
    assert data['suggestion_count']==1 and not data['native_subscription']
    assert ok(s.call('P011',request))==data
    r=ok(s.call('P011',s.watch_request('propose_delivery')))
    assert r['delivery_state']=='unsupported-no-watch-profile' and not r['delivered'] and not touched
    s.denied.add(request['payload']['scope'])
    blocked(s.call('P011',request))
    return {'local_suggestions':data['suggestion_count'],'deterministic_pull':True,'revocation_blocks':True,
            'native_delivery':r['delivery_state'],'no_kernel_dispatch':not touched}

def fork(s):
    m=stage(s,"P018")
    scope='fictional-fork-review';s.integrity_scopes.add(scope)
    # Start from the pinned fictional P023 reference pack, not from a live
    # repository release. A second in-memory version is an explicit simulation.
    source=v3.fixture('P023','fixture-ports')['sources'][0]
    old={k:source['selector'][k] for k in ('pack_id','version','pack_sha256','bindings_sha256')}
    old.update(pack_json=source['pack_text'],bindings_json=source['bindings_text'])
    pack=json.loads(old['pack_json']);overlay=json.loads(old['bindings_json'])
    pack['version']='0.2.0';pack['recipes'][0]['title']='Fictional incoming recipe title'
    text=json.dumps(pack,ensure_ascii=False,sort_keys=True,separators=(',',':'))
    overlay.update(version='0.2.0',pack_sha256=v3.sha(text));binding_text=json.dumps(overlay,ensure_ascii=False,sort_keys=True,separators=(',',':'))
    new={'pack_id':old['pack_id'],'version':'0.2.0','pack_json':text,'bindings_json':binding_text,'pack_sha256':v3.sha(text),'bindings_sha256':v3.sha(binding_text)}
    artifacts=[old,new];designs=[];refs=[]
    for a in artifacts:
        s.admit_artifact(scope,a);recipe=json.loads(a['pack_json'])['recipes'][0]
        assert not recipe['relations']
        # Explicit reversible display aliases for fictional-only model IDs;
        # null denotes a declared parameter with no captured default.
        design={'label':recipe['title'],'models':sorted({'fictional-'+w['model'] for w in recipe['worlds']}),
                'parameters':{'param-'+k:None for k in recipe['parameters']},'dependencies':[]}
        designs.append(design);refs.append(v3.reference(scope,v3.OWNER,'fictional-fork-recipe',a['version'],fp(design),'recipe'))
    # The review record is configured independently for the one fixed design
    # exercise before any operation is called. It is never minted from a query.
    overlay={'label':'Fictional local recipe title'}
    local=cp(designs[0]);local.update(overlay)
    candidate,conflicts=m.merge(designs[0],local,designs[1])
    lookup={'base':refs[0],'upstream':refs[1],'scope':scope,'subject':v3.SUB,
            'local_digest':fp(local),'candidate_digest':fp(candidate),'conflicts_digest':fp(conflicts)}
    record={**lookup,'reviewer':'fictional-design-reviewer','state':'unresolved','revoked':False,'native_confirmed':False}
    touched=[]; review_calls=[]
    def trap(x):touched.append(x);raise RuntimeError('Claim classifier is not a design reviewer')
    def port(n,x,d):
        r=x['lookup'].get('ref')
        if x['binding']['subject']!=v3.SUB:return {}
        if n=='design-review-fixture':
            review_calls.append(cp(x['lookup']))
            return cp(record) if x['lookup']==lookup else {}
        if r not in refs:return {}
        i=refs.index(r)
        if n=='P009' or n=='fixture-policy':
            return {'allowed':scope not in s.denied,'revoked':scope in s.denied,'native_authority':False}
        if n=='P015':return v3.evidence(r,s.verify_content('P018',r,v1.canonical(designs[i]).decode()))
        if n=='P001':
            a=artifacts[i];p={k:a[k] for k in ('pack_id','version','pack_sha256','bindings_sha256')};p['scope']=scope
            answer=s.call('P001',E('P001','resolve_revision',p,'v03-fork-'+a['version']),'P018','registry-design-projection')
            if answer['status']!='ok' or any(answer['data'][k]!=v for k,v in p.items()):return {}
            return {'ref':r,'design':designs[i],'candidate_only':True}
        return d
    def callback(n):
        def fn(x):return v2.reply(x,port(n,x,{}))
        return fn
    s.wires('P018',{n:callback(n) for n in m.C['ports']})
    s.custom['P018']['P017']=trap
    p={'classification':'fictional','scope':scope,'subject':v3.SUB,'source_version':v3.DATE,
       'base':refs[0],'base_digest':refs[0]['digest'],'overlay':overlay}
    f=ok(s.call('P018',E('P018','create_fork_plan',p,'v03-fork-plan')));assert not f['applied']
    q=E('P018','propose_merge',{**p,'upstream':refs[1]},'v03-fork-review')
    d=ok(s.call('P018',q));assert d['conflicts'] and d['review_state']=='conflict-review-required' and not d['applied']
    assert len(review_calls)==2 and not touched
    stale=cp(q);stale['payload']['overlay']={'label':'Fictional altered local recipe'}
    blocked(s.call('P018',stale))
    record['revoked']=True
    blocked(s.call('P018',q))
    record['revoked']=False
    s.disabled_edges.add(('P018','design-review-fixture'))
    blocked(s.call('P018',q));s.disabled_edges.clear()
    s.denied.add(scope);blocked(s.call('P018',q))
    assert not touched
    return {'registered_versions':2,'conflicts':len(d['conflicts']),'merge_review':'unresolved',
            'stale_overlay_blocks':True,'revoked_review_blocks':True,'missing_review_blocks':True,
            'scope_revocation_blocks':True,'claim_classifier_not_called':True,'applied':False}

def exercise():
    prior=read(HERE.parent/'local-integration-v0.3/expected-evidence.json')
    results={};trace=[]
    for case in (lifecycle,watch,fork):
        s=v3.Session()
        data=case(s);results[case.__name__]={'result':data,'module_calls':len(s.trace)}
        trace.extend(s.trace)
    retired=[('P007','P021'),('P011','P021'),('P018','P017')]
    assert all((r['consumer'],r['provider']) not in retired for r in trace)
    actual={(r['consumer'],r['provider']) for r in trace if r['status']=='ok' and r['consumer']!='local-slice'}
    prior_edges={(r['consumer'],r['provider']) for r in prior['successful_real_edges']}
    assert actual<=prior_edges
    assert {('P007','P006'),('P007','P008'),('P007','P009'),('P011','P008'),('P011','P009'),('P011','P010'),('P018','P001'),('P018','P015')}<=actual
    return {'format':'orkestra.i003-local-successor-review/0.4','simulation_only':True,'native_effect':False,
            'successor_versions':{task:'0.2.0' for task in SLUGS},'successors_admitted':False,
            'original_declared_pairs':65,'original_successful_pairs':62,'original_blocked_pairs':3,
            'proposed_local_graph_pairs':62,'retired_or_deferred_pairs': [{'consumer':a,'provider':b} for a,b in retired],
            'new_real_pairs':0,'reexercised_real_pairs':len(actual),'previous_canonical_module_calls':prior['module_calls'],
            'additional_traced_module_calls':len(trace),'release_admission':'blocked','scenarios':results}
if __name__=='__main__':print(json.dumps(exercise(),sort_keys=True,indent=2))
