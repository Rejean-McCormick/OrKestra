# R088 review — 2026-12-23

**Status:** locally implemented and tested synthetic candidate; changed bytes are not an admitted immutable version. Native qualification, deployment and owner approval are unresolved.

## Sources and rights

- Expanded SmartDump SHA-256: `d3ed7545efe9d3caf6f46755e1acaa8d8bb6f474fc60beefcd333f1b0d73f526`, matches catalogue source pin.
- Frozen upstream index: `b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f`; frozen ecosystem catalogue: `e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783`. Both verified and unchanged.
- W088: kOA-Workflow_Code_snapshot.zip / data/roles/W088.json SHA-256 `8eec3d1c14078a0608daed775b61eed02d2c1cd0bd3254eff5b130c321a7b71f`; upstream snapshot version 1.2.1. All 6 decisions, guards, needs, actor names, M refs and M56 recovery/proof preserved. W019 role analogy hash `561e441c8ceb327e2c31ae795198a9684c6fb6e12676dade8ec52e053bbe14a5`; patterns source data/patterns.json hash `af27348ad470befa2ff4dd4e3936b1bb890ea7d630b3be86078d460bdfe49334`; archived case source data/cases.json hash `b66c412442a6e59901d215332b8cfec128d77869fd5ae588f392132b73be06c4`. No external claim or current factual source. Source references only; no upstream redistribution rights established.
- All seven referenced owner archive pins matched catalogue and all nine evidence files matched exact byte hashes:
- Verified candidate owner evidence bytes in prompt:
- koa-workflow.role-rehearsal: docs/roles.md SHA-256 d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6
- kontexte.mission-frames: docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md SHA-256 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854, docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md SHA-256 e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9
- katalyse.research-return: README.md SHA-256 7b700aadb5272e4606faafdadd00976236c9c6e479cf6add775d7a5d5be6175a
- skope.source-discovery: README.md SHA-256 93cda79cda277b98fd5ba1bf075b91f914bcbd5a370113e8edad565d2a7b605d
- mediatheque.evidence-custody: README.md SHA-256 985c98fae169eb68d6788958501435ade478cebb2b2645298bd79c8fc72a8990
- kristalizer.knowledge-staging: README.md SHA-256 a6a62c956ee4156e4bf286d7f77603507dc4707d46debf33c687035529df1cdb
- kristal-manager.federation-registry: docs/FEDERATION_CURRENT_R9.md SHA-256 f3363ff691271fbaf2bfb96756359fe976af46cc439ad2e0ac2753ef04371636, docs/SEMANTIC_RECONCILIATION_V515.md SHA-256 c4f9fefb12fce6636f3f010f263f76558d2705f0553ac4dd54082e27ff3117f0

- Workflow source describes role contract 1.1; snapshot pin version 1.2.1 is not adoption. Katalyse archived README 0.3.0 and v2 workbench contract (docs/implementation/V02_WORKBENCH.md) concern authorized candidate returns, not accepted canon. Kontexte frame index names journal-exploration; not adopted as a native mapping. For all referenced capabilities catalogue adopted_contract is null; actual qualified interfaces, permissions and receipts unresolved.

## Changes against checkpoint

| File | Checkpoint SHA-256 | Revised SHA-256 |
|---|---|---|
| pack.json | 988f3a40c5bcd6fa12407eb68684ff2c979671e322c72b9fa189c520d5414704 | fa3c7a5446a4f61897146ccc15c9cfd5149b332e56a4a7c037667395bd34fbb0 |
| bindings.json | 4d40dc66de706ec7b9915b325529b55c3a6473b4607c4dc463d05858c5a53841 | b50f862f6d27d8b8aa88c8cd4df46855577d765cb12936f292be5e0ddb79b439 |
| check_replay.py | 9b74d58d650d14c2a337f27fb6af51d74e5f75b85d7b1cf6a9dd72fb3e5d1a43 | acfd27beb9aafb2abde47968ce2b97d7b59939a75e254e96740ed35b3cd8998c |

Replaced abstract evidence tokens with inspectable ordered fictional drawings, independently computed counts, closed blind packet, real practice-placement comparison, a distinct five-tile tactile scenario and stale-edition refusal despite equal totals. Kept native graph and source privacy/measure. Added optional unresolved custody, not gratuitous acquisition or canon coupling. Both recipes pin exact revised pack/overlay bytes; no other namespaces changed.

## Actual executed checks

- Python local checker: PASS, 69 assertion groups across three cases; D01–D04 retained and D05–D06 blocked on interruption; all six complete only after synthetic scoped recovery and comparison. Original 10/8 with violation at placement 4, transfer 12/10 at placement 4, correction 10/8 with equal-count stale edition rejected. Undocumented choices 2→0, 2→0, 0→0. Separate packet export and independent recount for all 3: PASS; malformed/unsupported origin recount rejected (exit 1). No native effect.
- Read-only `python workstreams/integration/role-admission/verify_roles.py SMARTDUMP`: PASS (100 source maps checked, not sibling implementations executed; R088 exact mapping verified).
- `python -m orkestra validate`: PASS (143 packs/143 overlays; 401 upstream references; 55 ecosystem components).
- `python -m unittest discover -s tests -v`: PASS (42 tests).
- `node --test tests/launchpad.test.js`: PASS (5 tests).
- `python -m orkestra preview library/packs/role-w088/0.1.0/composition.json`: PASS (two-context recipe).
- `python -m orkestra assembly library/packs/role-w088/0.1.0/assembly.json`: PASS (simulation plan fingerprint `92b4bd24ca2396ad05b1869a2be916cd290d80617058e433c9b093bdb3e1a11c`); both independent scopes report required owner-handoff blocked, optional evidence-custody-proposal unresolved; owner_approval=false, native_importable=false, native_effect=false, cross_scope_data_access=false.
- Negative altered overlay pin: PASS (exit 2, missing pack/binding overlay or digest mismatch).

## Review gaps and integration proposal

No live source or actual identities used. No proof of human reviewer competence/speed, actual custody, institutional policy, deployment or owner approval. The local projection is a scoped synthetic example, not a generic access-control system. The checker demonstrates unit-grid counting, not arbitrary geometry or a native workflow engine. The transfer and correction analogies require domain review; the W019 collaborator analogy is not exact role identity. Full source-native interface and exact profile adoption, rights and receipt review remain unresolved.

I001's existing archive inspector accepts only a single previously reviewed checker digest and restricted imports. This revised checker intentionally uses standard-library hashlib and sys in addition to json/pathlib, enabling real local calculation/pins and CLI. Maintainer must review source and the new digest/import policy before admitting or executing this contribution through I001; no bypass or shared modification was made. The gate was not rerun. A new immutable version or explicit maintainer decision is required before replacement. Earlier assignments are not automatically merged.
