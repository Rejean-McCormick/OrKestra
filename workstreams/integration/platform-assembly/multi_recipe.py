"""Proposed local extension: multiple pinned recipe selections per design scope.

Frozen preview owns World candidate topology and the frozen assembly planner
owns capability reference planning. No native state, authorization, owner
qualification, or cross-scope/cross-recipe data relationship is introduced.
"""
from hashlib import sha256
import json
from pathlib import Path
from jsonschema import Draft202012Validator
from orkestra.core import ROOT, load_catalog, preview, ValidationError
from orkestra.ecosystem import assembly

HERE=Path(__file__).resolve().parent
def obj(fields):
    return {"type":"object","properties":fields,"required":list(fields),"additionalProperties":False}
def arr(item, limit):
    return {"type":"array","minItems":1,"maxItems":limit,"items":item}
ID={"type":"string","pattern":"^[a-z][a-z0-9-]{0,47}$"}
VERSION={"type":"string","pattern":"^[0-9]+\\.[0-9]+\\.[0-9]+$","maxLength":32}
DIGEST={"type":"string","pattern":"^[a-f0-9]{64}$"}
PARAMETERS=obj({"organization":{"type":"string","minLength":1,"maxLength":150},"territory":{"type":"string","minLength":1,"maxLength":150},"language":{"type":"string","pattern":"^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$","maxLength":32}})
SELECTION=obj({"alias":ID,"pack_id":ID,"version":VERSION,"pack_sha256":DIGEST,"bindings_sha256":DIGEST,"recipe":ID})
CONTEXT=obj({"scope":ID,"parameters":PARAMETERS,"selections":arr(SELECTION,16),"default_selection":ID})
REQUEST=obj({"format":{"const":"orkestra.multi-recipe-request/0.1"},"mode":{"const":"simulation"},"ecosystem_sha256":DIGEST,"contexts":arr(CONTEXT,16)})

def plan(request,root=ROOT):
    Draft202012Validator(REQUEST).validate(request)
    if len(json.dumps(request,ensure_ascii=False).encode())>200_000:raise ValidationError('Request too large')
    contexts=request["contexts"]
    if len({x['scope'] for x in contexts})!=len(contexts):raise ValidationError('Duplicate design scope')
    packs,_=load_catalog(root)
    result=[]
    for ctx in sorted(contexts,key=lambda c:c['scope']):
        selections=ctx['selections'];scope=ctx['scope']
        if len({s['alias'] for s in selections})!=len(selections):raise ValidationError('Duplicate selection alias')
        # Reject conflicting version identities of the same pack within one
        # design scope. Reuse exact same pack bytes under distinct aliases is
        # permitted; actual isolation of a native build is the owner's task.
        revisions={}
        for s in selections:
            pin=(s['version'],s['pack_sha256'],s['bindings_sha256'])
            if s['pack_id'] in revisions and revisions[s['pack_id']]!=pin:raise ValidationError('Conflicting pack revisions within scope')
            revisions[s['pack_id']]=pin
        model_preview=preview({
            'format':'orkestra.composition-request/1.0','universe_key':scope,'mode':'simulation','parameters':ctx['parameters'],
            'selections':[{'alias':s['alias'],'pack_id':s['pack_id'],'version':s['version'],'sha256':s['pack_sha256'],'recipe':s['recipe']} for s in selections],
            'default_selection':ctx['default_selection']},packs)
        bindings=[];required=[];optional=[]
        for s in sorted(selections,key=lambda r:r['alias']):
            pinned=assembly({'format':'orkestra.assembly-request/1.0','mode':'simulation','ecosystem_sha256':request['ecosystem_sha256'],
                    'contexts':[{'scope':scope,'parameters':ctx['parameters'],**{k:s[k] for k in ('pack_id','version','pack_sha256','bindings_sha256','recipe')}}]},root)['contexts'][0]
            # Retain binding IDs as a two-component key, not string concatenation.
            # This avoids collisions and never creates a cross-selection graph edge.
            for b in pinned['bindings']:
                bindings.append({'selection':s['alias'],'binding':b})
            required.extend({'selection':s['alias'],'binding_id':b} for b in pinned['required_unresolved'])
            optional.extend({'selection':s['alias'],'binding_id':b} for b in pinned['optional_unresolved'])
        result.append({'scope':scope,'model_preview':model_preview,'bindings':bindings,'required_unresolved':required,'optional_unresolved':optional,'handoff_state':'blocked' if required else 'reference_plan_only','native_importable':False,'owner_approval':False})
    out={'format':'orkestra.multi-recipe-preview/0.1','ecosystem_sha256':request['ecosystem_sha256'],'contexts':result,'simulation_only':True,'native_effect':False,'native_importable':False,'cross_scope_data_access':False,'cross_selection_data_access':False}
    out['sha256']=sha256(json.dumps(out,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
    return out
