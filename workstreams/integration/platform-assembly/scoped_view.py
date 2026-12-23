"""Fixture-only P012 read-view -> P009 authorize_read adapter.

The inventory and receipt callback are caller-configured trusted test inputs,
not part of the untrusted workstream request. No native route is executed.
"""
from copy import deepcopy
from facade import dispatch

ROUTE_FIELDS=frozenset({'id','scope','label','owner_ref','return_point'})

def project(request, *, approved, inventory, receipt_port, now, subject):
    """Run the personal-view planner with resource-scoped projection checks.

    inventory: {(scope,id): {"version": exactVersion, "route": exactRoute}}
    receipt_port: trusted synthetic fixture evaluating each P009 request
    now: trusted synthetic clock, not taken from request
    subject: trusted fixture principal, not taken from request
    """
    q=deepcopy(request)
    if not isinstance(q,dict) or not isinstance(q.get('payload'),dict):
        return dispatch('P012',q,{},approved)
    payload=q['payload']
    # Reject by hiding all scopes if the caller's claimed subject is not the
    # fixture principal. Do not expose counts or reasons about affiliations.
    if payload.get('subject')!=subject:
        return dispatch('P012',q,{},approved)
    rows=payload.get('destinations')
    if not isinstance(rows,list) or len(rows)>200:
        return dispatch('P012',q,{},approved)
    index={}
    for row in rows:
        if not isinstance(row,dict): continue
        key=(row.get('scope'),row.get('id'))
        if not all(isinstance(x,str) for x in key):continue
        index.setdefault(key,[]).append(row)
    def scoped_read(query):
        base={'fixture_only':True,'scope':query.get('scope'),'subject':query.get('subject'),'operation':query.get('operation'),'allowed':False,'revoked':False,'visible_ids':[]}
        if query.get('subject')!=subject or query.get('operation')!='read-view':
            return base
        scope=query.get('scope')
        allowed=[]
        for (row_scope,rid), requested in sorted(index.items()):
            if row_scope!=scope or len(requested)!=1: continue
            candidate=inventory.get((scope,rid))
            if not isinstance(candidate,dict):continue
            route=candidate.get('route')
            if not isinstance(route,dict) or frozenset(route)!=ROUTE_FIELDS or route!=requested[0]:continue
            # P009 uses resource id, scope, exact version, and the trusted clock.
            policy_request={'format':'orkestra.workstream-request/1.0','workstream':'access-policy','operation':'authorize_read','request_id':f'fixture-read-{len(allowed)}','simulation_only':True,
                            'payload':{'scope':scope,'subject':subject,'resource':rid,'version':candidate.get('version'),'now':now,'projection':deepcopy(route)}}
            result=dispatch('P009',policy_request,{'P015':receipt_port},approved)
            data=result.get('data',{})
            # P012 cannot consume partial route fields: hide destination unless
            # P009 authorized every exact field the route preview would reveal.
            if result.get('status')=='ok' and data.get('fixture_allow') is True and data.get('native_action_approved') is False and data.get('view')==route:
                allowed.append(rid)
        return {**base,'allowed':True,'visible_ids':sorted(allowed)}
    return dispatch('P012',q,{'P009':scoped_read},approved)
