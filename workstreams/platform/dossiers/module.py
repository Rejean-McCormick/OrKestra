"""P013: scoped recipe dossier metadata. No owner content or native effects."""
from pathlib import Path
from hashlib import sha256
from typing import Mapping, Callable
import json
import re
from jsonschema import Draft202012Validator
from orkestra.core import schema, ValidationError

DIR = Path(__file__).resolve().parent
ROOT = DIR.parents[2]
C = json.loads((DIR / 'contract.json').read_text(encoding='utf-8'))
FLAGS = dict(native_handoff_state='blocked', native_qualification='unresolved',
             operational_case=False)
FIX = dict(fixture_only=True, simulation_only=True, version='0.1.0')
OWNER = {o['capability_id']: o for o in C['owner_dependencies']}

class Stop(Exception):
    def __init__(self, status, code):
        self.status, self.code = status, code

def reject(code='invalid-payload'):
    raise Stop('rejected', code)

def need(condition, code='dependency-unresolved'):
    if not condition:
        raise Stop('blocked', code)

def valid(spec, value):
    return Draft202012Validator(spec).is_valid(value)

def encode(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(',', ':'), allow_nan=False).encode('utf-8')

def fp(value):
    return sha256(encode(value)).hexdigest()

def plain(value, budget):
    stack = [(value, 0)]
    count = 0
    while stack:
        x, level = stack.pop()
        count += 1
        if level > 32 or count > 200000:
            raise ValueError('JSON budget')
        if type(x) is dict:
            if len(x) > 512 or any(type(k) is not str or len(k) > 512 for k in x):
                raise ValueError('JSON key')
            stack.extend((v, level+1) for v in x.values())
        elif type(x) is list:
            if len(x) > 2000:
                raise ValueError('JSON list')
            stack.extend((v, level+1) for v in x)
        elif type(x) not in (str, int, bool, float, type(None)):
            raise ValueError('JSON type')
        elif type(x) is str and len(x) > budget:
            raise ValueError('JSON string')
    raw = encode(value)
    if len(raw) > budget:
        raise ValueError('JSON bytes')
    return json.loads(raw)

def call(ports, name, q):
    f = ports.get(name)
    need(callable(f), 'dependency-unresolved')
    try:
        r = plain(f(plain(q, 8000000)), 8000000)
    except Exception:
        raise Stop('blocked', 'dependency-unresolved') from None
    need(type(r) is dict)
    return r

def pins():
    try:
        _verify_pins()
    except OSError:
        raise Stop('blocked', 'dependency-pin-unresolved') from None

def _verify_pins():
    for path, digest in C['frozen_pins'].items():
        need(sha256((ROOT / path).read_bytes()).hexdigest() == digest, 'source-pin-unresolved')
    for pin in C['predecessor_pins'].values():
        d = ROOT / 'workstreams/platform' / pin['workstream']
        for name, key in [('module.py','module_sha256'), ('contract.json','contract_sha256')]:
            need(sha256((d/name).read_bytes()).hexdigest() == pin[key], 'dependency-pin-unresolved')

def envelope(workstream, op, rid, p):
    return dict(format='orkestra.workstream-request/1.0',workstream=workstream,
                operation=op,request_id=rid,simulation_only=True,payload=p)

def dep(ports, name, op, rid, p):
    spec=C['ports'][name]['operations'][op]
    need(valid(spec['request'],p),'dependency-unresolved')
    q=envelope(C['predecessor_pins'][name]['workstream'],op,'p013-'+fp([rid,name,op,p]),p)
    r=call(ports,name,q)
    try:
        schema('workstream-result',r)
    except (ValidationError, ValueError, TypeError):
        raise Stop('blocked','dependency-unresolved') from None
    need(all(r[k]==q[k] for k in ('workstream','operation','request_id'))
         and r['simulation_only'] is True and r['native_effect'] is False
         and r['status']=='ok' and r['issues']==[] and valid(spec['result'],r['data']))
    return r['data']

def exact_fixture(ports,name,q,fields):
    r=call(ports,name,q)
    need(set(r)==set(fields)|set(FIX)|{'query'} and r['query']==q
         and all(type(r[k]) is type(v) and r[k]==v for k,v in FIX.items()))
    return r

class Context:
    def __init__(self, request, ports):
        self.p=request['payload'];self.ports=ports;self.rid=request['request_id']
        self.op=request['operation'];self.command=fp([self.op,self.p])
        self.ctx={k:self.p[k] for k in ('scope','principal','role','identity_version','dossier_id')}
        self.ctx.update(operation=self.op,request_id=self.rid,payload_sha256=fp(self.p),**FIX)

    def policy(self, event=None):
        q={**self.ctx,'event_sha256': None if event is None else fp(event)}
        r=exact_fixture(self.ports,'fixture-policy',q,['allowed','revoked'])
        need(r['allowed'] is True and r['revoked'] is False,'scope-unavailable')

    def graph(self, recipe):
        q={**self.ctx,'recipe':recipe}
        r=exact_fixture(self.ports,'fixture-graph',q,['allowed','revoked','review_eligible','graph_request'])
        need(r['allowed'] is True and r['revoked'] is False,'scope-unavailable')
        need(r['review_eligible'] is True,'admission-unresolved')
        p=r['graph_request']
        need(isinstance(p,dict) and p.get('scope')==self.p['scope'])
        g=dep(self.ports,'P003','resolve_graph',self.rid,p)
        need(g['scope']==self.p['scope'] and g['graph_sha256']==fp({k:v for k,v in g.items() if k!='graph_sha256'}))
        need(g['native_qualified'] is False and g['permission_granted'] is False)
        requested={n['id']:n['pin'] for n in p['nodes']}
        actual={n['id']:n['pin'] for n in g['nodes']}
        need(len(requested)==len(p['nodes']) and len(actual)==len(g['nodes'])
             and requested==actual and recipe in actual.values()
             and sorted(g['order'])==sorted(actual)
             and sorted(map(fp,g['edges']))==sorted(map(fp,p['edges'])), 'admission-unresolved')

    def reference(self, ref, purpose='publication'):
        owner=OWNER[ref['owner']]
        q={**self.ctx,'reference':ref,'purpose':purpose}
        r=exact_fixture(self.ports,'fixture-review',q,['allowed','revoked','rights','review_eligible','freshness'])
        need(r['allowed'] is True and r['revoked'] is False,'reference-unavailable')
        need(r['rights'] in ('reference_only','licensed_for_reference'),'rights-unresolved')
        need(r['review_eligible'] is True,'admission-unresolved')
        need(r['freshness'] in ('current','stale'),'reference-unavailable')
        for e in owner['evidence']:
            design={'owner':ref['owner'],'id':e['locator'],'version':'2026-12-23',
                    'digest':e['sha256'],'scope':self.p['scope']}
            resolved=dep(self.ports,'P015','resolve_ref',self.rid,
                         {'scope':self.p['scope'],'reference':design,'expected_digest':e['sha256'],'verification':'catalogue_reference'})
            need(resolved['reference']==design and resolved['evidence_level']=='pinned-catalogue-member-reference-only')
        lineage=None
        if purpose=='publication':
            ps=C['ports']['P010']['operations']['get_revision']['request']
            need(ref['owner'] in ps['properties']['owner']['enum'] and ref['owner']=='konnaxion.civic-context','unsupported-owner')
            payload={**ref,'scope':self.p['scope'],'subject':self.p['principal'],
                     'identity_version':self.p['identity_version'],'role':self.p['role'],
                     'source_version':'2026-12-23'}
            lineage=dep(self.ports,'P010','get_revision',self.rid,payload)
            need(lineage['reference']=={**ref,'scope':self.p['scope']},'reference-unavailable')
        return r['freshness'],lineage

    def visible(self,event):
        self.policy(event)
        self.graph(event['recipe'])
        freshness,lineage=self.reference(event['reference'])
        if event['subject'] is not None:
            self.reference(event['subject'],'subject')
        return freshness,lineage

    def store(self, action, **kwargs):
        q={'scope':self.p['scope'],'dossier_id':self.p['dossier_id'],'action':action,**FIX,**kwargs}
        r=exact_fixture(self.ports,'fixture-store',q,['accepted','rows','token'])
        need(r['accepted'] is True,'store-conflict')
        rows=r['rows']
        need(isinstance(rows,list) and len(rows)<=128 and r['token']==fp(rows),'store-unavailable')
        prev=None
        for i,row in enumerate(rows,1):
            need(valid(C['store_row_schema'],row),'store-unavailable')
            e=row['event']
            need(e['scope']==self.p['scope'] and e['dossier_id']==self.p['dossier_id']
                 and e['revision']==i and type(e['revision']) is int,'store-unavailable')
            if prev is None:
                need(e['kind']=='created' and e['review']=='pending' and e['subject'] is None,'store-unavailable')
            else:
                need(e['recipe']==prev['recipe'] and e['kind']!='created','store-unavailable')
                if e['kind']=='correction':
                    need(e['review']=='correction-review' and e['subject'] is None
                         and same_identity(e['reference'],prev['reference'])
                         and e['reference']['version']!=prev['reference']['version']
                         and e['reference']['digest']!=prev['reference']['digest'],'store-unavailable')
                    need(not any(x['event']['reference']['version']==e['reference']['version']
                                 for x in rows[:i-1]),'store-unavailable')
                elif e['kind']=='stale':
                    need(e['review']=='stale-review' and e['subject'] is None and e['reference']==prev['reference'],'store-unavailable')
                elif e['kind']=='subject-link':
                    need(e['review']=='subject-review' and e['subject'] is not None and e['reference']==prev['reference'],'store-unavailable')
            prev=e
        if action=='compare_and_swap':
            need(rows==kwargs['rows'],'store-conflict')
        return rows,r['token']

def same_identity(a,b):
    return (a['owner'],a['ref'])==(b['owner'],b['ref'])

def pin(ref):
    return {k:ref[k] for k in ('version','digest')}

def operate(c):
    p=c.p; c.policy()
    need(all(callable(c.ports.get(name)) for name in ('P015','P010','P003','fixture-graph','fixture-review','fixture-store')), 'dependency-unresolved')
    rows,token=c.store('load')
    if c.op=='timeline':
        events=[]
        for row in rows:
            try:
                freshness,_=c.visible(row['event'])
            except Stop:
                # Denied/unresolved is indistinguishable from absence; no count or edge disclosure.
                continue
            events.append({**{k:v for k,v in row['event'].items() if k!='revision'}, 'reference_freshness':freshness})
        return {**FLAGS,'timeline':events}
    current=rows[-1]['event'] if rows else None
    key={'create_candidate':'candidate','revise_dossier':'revision','link_subject':'link_proposal'}[c.op]
    if current is not None:
        freshness,old_lineage=c.visible(current)
        if rows[-1]['command_sha256']==c.command:
            return {**FLAGS,key:current,'revision_sha256':fp(current),'idempotent':True}
    if c.op=='create_candidate':
        if current is not None: reject('revision-conflict')
        c.graph(p['recipe'])
        f,_=c.reference(p['reference'])
        need(f=='current','source-stale')
        event={k:p[k] for k in ('scope','dossier_id','recipe','reference')}
        event.update(revision=1,kind='created',review='pending',subject=None)
    else:
        need(current is not None,'reference-unavailable')
        if type(p['expected_revision']) is not int or p['expected_revision']!=current['revision'] or p['expected_digest']!=fp(current):
            reject('revision-conflict')
        need(len(rows)<128,'store-conflict')
        event={**current,'revision':current['revision']+1,'subject':None}
        if c.op=='revise_dossier':
            ref=p['reference']
            if p['reason']=='stale':
                if ref!=current['reference']: reject('invalid-payload')
                if current['kind']=='stale': reject('no-change')
                need(freshness=='stale','source-stale')
                event.update(kind='stale',review='stale-review')
            else:
                old=current['reference']
                if (not same_identity(old,ref) or ref['version']==old['version']
                    or ref['digest']==old['digest']
                    or any(r['event']['reference']['version']==ref['version'] for r in rows)):
                    reject('revision-conflict')
                f,new_lineage=c.reference(ref)
                need(f=='current','source-stale')
                need(old_lineage.get('superseded_by')==pin(ref) and new_lineage.get('supersedes')==pin(old),'lineage-unresolved')
                event.update(reference=ref,kind='correction',review='correction-review')
        else:
            need(freshness=='current','source-stale')
            if current['subject']==p['subject']: reject('no-change')
            f,_=c.reference(p['subject'],'subject')
            need(f=='current','source-stale')
            event.update(subject=p['subject'],kind='subject-link',review='subject-review')
    c.policy(event)
    result={**FLAGS,key:event,'revision_sha256':fp(event),'idempotent':False}
    if not valid(C['operations'][c.op]['result_schema'],result): reject('invalid-payload')
    c.store('compare_and_swap',expected_token=token,rows=rows+[{'event':event,'command_sha256':c.command}])
    return result

def run(request: dict, ports: Mapping[str, Callable[[dict],dict]]) -> dict:
    r=request if type(request) is dict else {}
    op=r.get('operation'); rid=r.get('request_id')
    result=dict(format='orkestra.workstream-result/1.0',workstream='dossiers',
                operation=op if type(op) is str and re.fullmatch('[a-z][a-z0-9_]{0,63}',op) else 'invalid',
                request_id=rid if type(rid) is str and 0<len(rid)<=128 else 'invalid',
                simulation_only=True,native_effect=False,status='ok',data={},issues=[])
    try:
        r=plain(request,32768)
        schema('workstream-request',r)
        if r['workstream']!='dossiers' or r['operation'] not in C['operations']:reject('invalid-envelope')
        if r['simulation_only'] is not True or not valid(C['operations'][r['operation']]['request_schema'],r['payload']):reject()
        pins()
        data=operate(Context(r,ports))
        if not valid(C['operations'][r['operation']]['result_schema'],data):reject()
        result['data']=data
    except Stop as e:
        result.update(status=e.status,data={},issues=[dict(code=e.code,message='Local fixture operation did not proceed; prerequisite unresolved or request rejected.')])
    except (ValidationError,ValueError,TypeError,RecursionError):
        result.update(status='rejected',data={},issues=[dict(code='invalid-payload',message='Malformed or unsupported local fixture.')])
    except Exception:
        result.update(status='error',data={},issues=[dict(code='controlled-error',message='Local fixture operation failed without disclosing details.')])
    return result
