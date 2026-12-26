"""Exact local readiness inventory. This gate never authorizes native effects."""
from pathlib import Path
import hashlib,json
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
def load(p):return json.loads((ROOT/p).read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
CAT='library/ecosystem/catalog.json'
UP='library/upstream/index.json'
I2='workstreams/integration/environment-assembly/final-review-2026-12-24/environment-review.json'
I3='workstreams/integration/platform-assembly/local-integration-v0.4/expected-evidence.json'
PRIOR='workstreams/integration/native-qualification/final-review-2026-12-24/readiness.json'
I1='workstreams/integration/role-admission/review-2026-12-24/I001-reviewed-role-manifest.json'
REQUIRED={
 'konnaxion-worlds.world-pack':'Exact WorldRelease acceptance, scope, parser, version/digest and separately authorized activation',
 'konnaxion-universe-worlds-manager.world-review':'Owner-local preview/load contract and explicit scoped owner action',
 'orgo.operational-work':'Exact owner case/task handoff, effect permission, independent receipt and recovery protocol',
 'konnaxion-capsule-manager.capsule-plan':'Exact capsule plan interface, artifact set, nonprivileged preflight and separate promotion decision',
 'konnaxiondiag.capsule-qualification':'Fresh independent diagnostic over exact scope/release; historical expired Gate cannot be reused',
 'levelupdiag-orgo.orgo-qualification':'Independent exact Orgo target qualification and acceptance evidence',
 'interaction-kernel.adopted-profile':'Exact bilateral OrKestra profile/version/schema/digest and TCK, adoption by both owners; unrelated profiles are not substitutes',
 'koa-linux-koali.platform-admission':'Owner platform admission, explicit scoped effect permission and rollback decision',
 'daat.external-interop':'External-only use, approved endpoint/rights/contract if ever required; not an internal dependency'
}
def exercise():
    assert sha(CAT)=='e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783'
    assert sha(UP)=='b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f'
    catalog=load(CAT);i2=load(I2);i3=load(I3);prior=load(PRIOR)
    assert sha(I1)==i2['I001_manifest_sha256']
    assert i2['I001_status']=='blocked_admission_pending' and i2['handoff_states']=={'blocked':81} and not i2['native_effect']
    assert i3['original_successful_pairs']==62 and not i3['native_effect'] and i3['successors_admitted'] is False
    assert prior['status']=='blocked-native-qualification' and not prior['native_effect']
    by_id={x['capability_id']:x for x in catalog['components']}
    assert set(REQUIRED)=={x['capability_id'] for x in prior['owners']}
    owners=[]
    for old in prior['owners']:
        id=old['capability_id'];c=by_id[id]
        assert (c['repository'],c['archive_sha256'],c['evidence'])==(old['repository'],old['archive_sha256'],old['evidence'])
        assert c['adopted_contract'] is None and old['native_contract'] is None and old['adoption']=='unresolved'
        owners.append({**old,'required_next_evidence':REQUIRED[id],
                       'status':'disabled-external-only' if id=='daat.external-interop' else 'blocked',
                       'owner_contract_version':None,'owner_contract_digest':None,'permission_receipt':None,'independent_qualification_receipt':None})
    return {'assignment':'I004','format':'orkestra.i004-local-readiness/0.1',
            'status':'blocked-native-qualification','native_effect':False,'native_operations_attempted':0,
            'release_admission':'blocked','owners':owners,'local_review_status':'completed-blocker-review',
            'input_pins':{p:sha(p) for p in (CAT,UP,I1,I2,I3,PRIOR)},
            'prerequisites':{'I001':'admission-pending','I002':'81-local-contexts-blocked-for-native-handoff',
                             'I003':'three-local-successors-staged-not-admitted','owner_approved_contracts':'not-supplied'},
            'source_scope':'Frozen catalogue byte evidence only; installer checks the exact SmartDump separately. No owner authentication, live probe or adoption.',
            'DaaT':prior['DaaT'],'next_gates':['C0 admission/review of I001/I002/I003 candidate revisions',
              'Obtain exact authoritative owner contracts and permissions; independent scoped qualification',
              'I005 authorized read/host UI qualification; I006 release decision; no auto promotion']}
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Verification requires non-optimized Python')
    print(json.dumps(exercise(),sort_keys=True,indent=2))
