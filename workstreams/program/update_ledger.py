"""Rebuild assignment ledger from reviewed candidate evidence (no implied admission)."""
import hashlib,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def read(rel):return json.loads((ROOT/rel).read_text())
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def main():
    manifest=read('branch-prompts/manifest.json')
    rrows={r['assignment']:r for r in read('workstreams/integration/role-admission/admission-manifest.json')['records']}
    erows={r['task_id']:r for r in read('workstreams/integration/environment-assembly/staged-artifact-manifest.json')['environment_candidates']}
    prows={r['task_id']:r for r in read('workstreams/integration/platform-assembly/reviewed-module-manifest.json')['workstreams']}
    lines=(ROOT/'workstreams/integration/platform-assembly/INTERFACE-MATRIX.md').read_text().splitlines()
    gaps={m.group(1):line.split('|')[-2].strip() for line in lines if (m:=re.match(r'\| (P\d{3}) ',line))}
    tasks=[]
    for b in manifest['branches']:
        tid=b['task_id'];folder=ROOT/b['path'];prompt=next((ROOT/'branch-prompts').glob(f"{b['number']:03d}-*.md"))
        artifacts=[]
        for p in sorted(folder.rglob('*')):
            if p.is_symlink():raise ValueError('symlink')
            if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc':
                artifacts.append({'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p),'bytes':p.stat().st_size})
        row={'task_id':tid,'title':b['title'],'namespace':b['path'],'dependencies':b['dependencies'],'prompt':prompt.relative_to(ROOT).as_posix(),'prompt_sha256':sha(prompt),'capabilities':b['ecosystem_capabilities'],'artifacts':artifacts,'artifact_count':len(artifacts),'owner_qualification':'not-established','deployment':'not-performed','native_effect':False,'assignment_completion_certified':False}
        if tid.startswith('R'):
            r=rrows[tid]; row.update(status='reviewed-local-candidate',level='source-mapped and locally tested',tests={k:r[k] for k in ('replay','preview','assembly','pin_rejection','scope_isolation','handoff')},counts=r['counts'],source_sha256=r['source_sha256'],pack_sha256=r['pack_sha256'],bindings_sha256=r['bindings_sha256'],limitations=['Alternate and correction cases adapt the original route as candidate analogies; substantive human domain/rights review pending.','Only fictional guard/evidence replay, not native owner execution.','Owner-specific field permission and publication contracts unresolved.'],received_archive_sha256=r['archive_sha256'])
        elif tid.startswith('E'):
            e=erows[tid];v=read(b['path']+'validation.json');row.update(status='reviewed-design-candidate',level='locally schema/preview/assembly tested',tests=v['checks'],counts={k:e[k] for k in ('models','recipes','dossier_count','binding_count')},pack_sha256=e['pack_sha256'],bindings_sha256=e['bindings_sha256'],limitations=['Fictional decision and acceptance scenarios specified, not executed through owner workflow runtime.','Role reuse is a candidate immutable reference, not adopted integration.','Domain and source rights/freshness review pending.'])
        elif tid.startswith('P'):
            p=prows[tid];row.update(status='reviewed-local-implementation-candidate',level='implemented and locally tested isolated operations',tests={'suite_exit_code':p['tests']['exit_code'],'fixture_pairs':len(p['fixture_pairs']),'log':'workstreams/integration/platform-assembly/reviewed-module-manifest.json'},limitations=[gaps.get(tid,'Remaining local dependency adapters require reviewed contracts.'),'Native owner contract adoption and operational authorization unavailable.'])
        else:
            dispositions={
                'I001':('candidate-admission-reviewed','Local role review, archive/pin checks and local replay tests pass; domain/rights and owner review remain pending.'),
                'I002':('local-design-gate-reviewed','All environment design candidate checks and cross-scope fixture projection passed; semantic role reuse and native approval remain open.'),
                'I003':('blocked-incomplete-platform-integration','Local workstreams and partial adapters passed tests; full dependency interface matrix and owner review are unresolved.'),
                'I004':('blocked-prerequisites','I002/I003 full acceptance and explicit owner-authoritative contracts, grants and independent qualification receipts unavailable. Native qualification not executed.'),
                'I005':('blocked-prerequisites','Authorized owner read boundary and accepted I003 unavailable. Local fixture staging not equivalent to native UX qualification.'),
                'I006':('checkpoint-not-release-approval','Upstream full gates not accepted; consolidated checkpoint and reproducible local tests only, no final release publication.')}
            state,limit=dispositions[tid];row.update(status=state,level='gate review/readiness evidence',tests={'evidence_namespace':b['path']},limitations=[limit])
        tasks.append(row)
    out={'format':'orkestra.program-ledger/1.0','generated_date':'2026-12-23','source_upstream_sha256':manifest['baseline_upstream_sha256'],'ecosystem_sha256':manifest['ecosystem_sha256'],'task_count':len(tasks),'counts':{'role_candidates':len(rrows),'environment_candidates':len(erows),'platform_candidates':len(prows),'integration_gate_records':6},'definition':'Assignment completion is not certified by candidate artifacts or passing scoped checks alone. Qualification and deployment require separate evidence.','decisions':['Retain frozen source indexes, core and schemas.','Apply count-independent regression test correction documented in docs/adr/0001-campaign-test-count.md.','Restrict native effects and preserve independent context boundaries; only local fixture ports.','Stage all candidate namespaces; final release approval blocked.'],'tasks':tasks}
    (ROOT/'workstreams/program/ledger.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
    cat=read('library/ecosystem/catalog.json'); seen={c['capability_id']:[] for c in cat['components']}
    for t in tasks:
        for c in t['capabilities']:seen[c].append(t['task_id'])
    caps=[{'capability_id':c['capability_id'],'repository':c['repository'],'source_evidence':c['evidence'],'archive_sha256':c['archive_sha256'],'candidate_assignment_refs':seen[c['capability_id']],'evidence_level':'documented pinned snapshot; assignment references may have local fixture tests but not a native capability test','adopted_contract':None,'owner_qualification':False,'active_connection':None,'deployment':False} for c in cat['components']]
    (ROOT/'workstreams/integration/release-candidate/capability-evidence.json').write_text(json.dumps(caps,indent=2)+'\n')
    print('Ledger rows:',len(tasks),'all with artifacts:',all(x['artifact_count']>0 for x in tasks))
if __name__=='__main__':main()
