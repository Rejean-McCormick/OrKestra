
"""Offline candidate operation; never invokes an owner runtime."""
from pathlib import Path, PurePosixPath
from datetime import date as Date
import hashlib, json, re
from jsonschema import Draft202012Validator
C=json.loads(Path(__file__).with_name('contract.json').read_text())
SLUG=C['workstream']
class Failure(Exception):
    def __init__(self, status, code): self.status=status;self.code=code
def require(condition, code='invalid-payload'):
    if not condition: raise Failure('rejected',code)
def block(condition, code='unresolved'):
    if condition: raise Failure('blocked',code)
def hd(x): return isinstance(x,str) and re.fullmatch('[0-9a-f]{64}',x) is not None
def fingerprint(x): return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode()).hexdigest()
def date(x): return Date.fromisoformat(x)
def rights(x): block(x not in ('reference_only','licensed_for_reuse'),'rights-unresolved')
def safe_path(x):
    return isinstance(x,str) and bool(x) and not x.startswith('/') and '\\' not in x and ':' not in x and all(y not in ('','.','..') for y in x.split('/'))
def keys(x, names):
    require(isinstance(x,dict) and set(x)==set(names.split()),'invalid-structure')
def strings(x, names):
    require(all(isinstance(x.get(k),str) and 0<len(x[k])<=512 for k in names.split()),'invalid-field')
def validate_ref(r,s):
    keys(r,'owner id version digest scope');strings(r,'owner id version scope')
    block(r['scope']!=s,'reference-unavailable');require(hd(r['digest']),'invalid-digest');return r
def validate_subject(r):
    keys(r,'namespace id revision');strings(r,'namespace id revision');return r
def validate_record(r,s):
    keys(r,'id version owner_ref review scope');strings(r,'id review scope')
    block(r['scope']!=s,'reference-unavailable');validate_ref(r['owner_ref'],s)
    require(type(r['version']) is int and r['version']>0 and r['review'] in ('pending','stale','correction'),'invalid-dossier')
    return r
def compare_claims(a,b,s):
    for x in (a,b):
        keys(x,'subject scope predicate value kind valid_on evidence')
        block(x['scope']!=s,'reference-unavailable');validate_subject(x['subject']);validate_ref(x['evidence'],s);date(x['valid_on'])
    relation='NOT_ASSESSED'
    if a['subject']==b['subject'] and a['kind'] in ('descriptive','normative') and b['kind'] in ('descriptive','normative'):
        if a['predicate']!=b['predicate']: relation='complementary'
        elif a['valid_on']!=b['valid_on']: relation='revision-candidate'
        elif a['kind']!=b['kind']: relation='NOT_ASSESSED'
        elif a['value']==b['value']: relation='consistent-fixture'
        elif a['kind']=='normative': relation='normative-disagreement'
        else:relation='direct-conflict-candidate'
    return {'relation':relation,'left':a,'right':b,'truth_verdict':None}
def merge_diff(p,s):
    b,l,u=(p[k] for k in ('base','local','upstream'))
    for r in (b,l,u):
        keys(r,'label models scope');block(r['scope']!=s,'reference-unavailable');require(isinstance(r['models'],list) and isinstance(r['label'],str),'invalid-design')
    merged={'scope':s}; conflicts={}
    for k in ('label','models'):
        if l[k]==u[k] or u[k]==b[k]:merged[k]=l[k]
        elif l[k]==b[k]:merged[k]=u[k]
        else:conflicts[k]={'base':b[k],'local':l[k],'upstream':u[k]}
    return {'merged_nonconflicting':merged,'conflicts':conflicts,'base_digest':fingerprint(b)}
def validate_workflow(w):
    keys(w,'id digest decisions interruption')
    require(re.fullmatch(r'W\d{3}',w['id']) is not None and hd(w['digest']) and isinstance(w['decisions'],list) and bool(w['decisions']),'invalid-workflow')
    ids=set()
    for d in w['decisions']:
        keys(d,'id pattern requires guard proof');strings(d,'id pattern proof');require(type(d['guard']) is bool,'invalid-guard');require(d['id'] not in ids and re.fullmatch(r'M\d{2}',d['pattern']) is not None and isinstance(d['requires'],list),'invalid-decision');ids.add(d['id'])
    pending={d['id']:set(d['requires']) for d in w['decisions']}; seen=set()
    while pending:
        ready={k for k,v in pending.items() if v<=seen};require(bool(ready),'invalid-prerequisites')
        seen.update(ready)
        for k in ready:del pending[k]
    keys(w['interruption'],'step owner recovery');strings(w['interruption'],'step owner recovery');require(w['interruption']['step'] in ids,'invalid-interruption')
    path=Path(__file__).resolve().parents[3]/'library/upstream/index.json'
    raw=path.read_bytes()
    require(hashlib.sha256(raw).hexdigest()=='b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f','upstream-pin-mismatch')
    entry=json.loads(raw)['entries'].get('workflow:'+w['id'])
    require(entry is not None and entry['sha256']==w['digest'],'source-pin-mismatch')
    require(set(d['pattern'] for d in w['decisions'])<=set(entry['pattern_ids']),'source-pattern-mismatch')
    return w
def source_workflow(w,ports,s):
    a=validate_workflow(w)
    proof=trusted(ports,'workflow-source',s,{'workflow_id':a['id'],'source_digest':a['digest']})
    block(proof.get('graph_digest')!=fingerprint(a),'source-graph-unverified')
    return a
def validate_intent(i,s):
    keys(i,'id scope version digest subject');strings(i,'id scope version subject')
    block(i['scope']!=s,'reference-unavailable');require(hd(i['digest']),'invalid-digest');return i
def validate_receipt(r,i,s):
    keys(r,'id intent_id scope version digest state')
    require(r['scope']==s and r['intent_id']==i['id'] and r['version']==i['version'] and r['digest']==i['digest'],'receipt-mismatch')
    require(r['state'] in ('unknown','accepted','rejected'),'invalid-receipt');return r
def validate_profile(q):
    keys(q,'id version digest sender receiver external');strings(q,'id version sender receiver')
    require(hd(q['digest']) and type(q['external']) is bool and q['sender']!=q['receiver'],'invalid-profile')
    block(q['external'],'external-connection-unavailable');return q
def verify_adoption(ports,q,s):
    r=trusted(ports,'profile-adoption',s,{'profile':q})
    block(r.get('fixture_profile')!=q or r.get('adopted_for_fixture') is not True,'profile-unadopted')
def checked_entries(entries,s,asof):
    now=date(asof);out=[];paths=set()
    for r in entries:
        keys(r,'path digest scope rights expires');block(r['scope']!=s,'reference-unavailable')
        rights(r['rights']);require(safe_path(r['path']) and hd(r['digest']) and r['path'] not in paths,'unsafe-entry')
        block(date(r['expires'])<now,'expired-entry');paths.add(r['path']);out.append(r)
    return sorted(out,key=lambda r:r['path'])
def validate_translation(r,s):
    keys(r,'id locale label digest scope');strings(r,'id locale label scope');block(r['scope']!=s,'reference-unavailable')
    require(re.fullmatch(r'[a-z]{2,3}(?:-[A-Z]{2})?',r['locale']) is not None and hd(r['digest']),'invalid-translation');return r
def trusted(ports,name,s,details):
    block(name not in ports or not callable(ports[name]),'port-unavailable')
    response=ports[name]({'scope':s,'version':'0.1.0','simulation_only':True,**details})
    block(not isinstance(response,dict) or response.get('scope')!=s or response.get('version')!='0.1.0' or response.get('allowed') is not True or response.get('simulation_only') is not True,'port-denied-or-unqualified')
    return response
def run(request,ports):
    r=request if isinstance(request,dict) else {}
    result={'format':'orkestra.workstream-result/1.0','workstream':SLUG,'operation':r.get('operation') if isinstance(r.get('operation'),str) and re.fullmatch('[a-z][a-z0-9_]{0,63}',r['operation']) else 'invalid','request_id':r.get('request_id') if isinstance(r.get('request_id'),str) and 0<len(r['request_id'])<=128 else 'invalid','simulation_only':True,'native_effect':False,'status':'ok','data':{},'issues':[]}
    try:
        keys(r,'format workstream operation request_id simulation_only payload')
        require(r['format']=='orkestra.workstream-request/1.0' and r['workstream']==SLUG and r['simulation_only'] is True and result['request_id']!='invalid','invalid-envelope')
        require(r['operation'] in C['operations'],'unknown-operation')
        require(len(json.dumps(r,allow_nan=False))<1000000,'input-too-large')
        schema=C['operations'][r['operation']]['request_schema']
        require(Draft202012Validator(schema).is_valid(r['payload']),'invalid-payload')
        p=r['payload'];s=p['scope']
        for name in ['fixture-authority']+C['dependency_ports']:
            e=trusted(ports,name,s,{'operation':r['operation'],'payload_digest':fingerprint(p)})
            if name=='fixture-authority': block(e.get('payload_digest')!=fingerprint(p),'policy-request-mismatch')
        data=OPERATIONS[r['operation']](p,s,ports)
        require(Draft202012Validator(C['operations'][r['operation']]['result_schema']).is_valid(data),'invalid-local-result')
        result['data']=data
    except Failure as e:
        result.update(status=e.status,data={},issues=[{'code':e.code,'message':'Local operation did not proceed; see contract and evidence prerequisites.'}])
    except (KeyError,ValueError,TypeError,AttributeError,RecursionError,OverflowError):
        result.update(status='rejected',data={},issues=[{'code':'invalid-payload','message':'Malformed or unsupported local fixture.'}])
    except Exception:
        result.update(status='error',data={},issues=[{'code':'controlled-error','message':'Local fixture operation failed without disclosing details.'}])
    return result

def resolve_workflow(p,s,ports):
    w=source_workflow(p['workflow'],ports,s); require(w['digest']==p['expected_digest'],'wrong-source-pin')
    return {'workflow_ref':{'id':w['id'],'digest':w['digest']},'decisions':[d['id'] for d in w['decisions']]}

def compile_rehearsal(p,s,ports):
    w=source_workflow(p['workflow'],ports,s); require(set(p['covered'])=={d['id'] for d in w['decisions']},'coverage-gap')
    return {'rehearsal':w,'native_run':False}

def replay_fixture(p,s,ports):
    w=source_workflow(p['workflow'],ports,s); completed=p['completed']; seen=set()
    ds={d['id']:d for d in w['decisions']}
    for k in completed:
        require(k in ds and k not in seen and set(ds[k]['requires'])<=seen,'prerequisite-not-met');seen.add(k)
    require(p['interrupted']==w['interruption']['step'] and p['interrupted'] not in seen,'invalid-interruption')
    return {'remaining':sorted(set(ds)-seen),'interruption':w['interruption'],'native_run':False}

OPERATIONS={'resolve_workflow':resolve_workflow,'compile_rehearsal':compile_rehearsal,'replay_fixture':replay_fixture}
