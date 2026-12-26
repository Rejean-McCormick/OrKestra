# R001 — revised candidate review

Review date: 2026-12-23. Candidate design only; maintainer admission and native qualification remain unresolved.

## Source and rights

- W001 source SHA-256: `ab1142b0b4228b34cfff44d8bb85aac74af0c832cdd5c84859c434c8d7af74c4`. Verified six decision IDs, patterns, actors, dependencies, guards and places directly to source; M04 before D04 with exact recovery and proof.
- W064 Site inspector analogy checked: `4d6695a761dd5091acfe1133866883716bb2c18797a28a6a2d659c03787103e4`. W008 and W035 candidate reuse references checked. No role equivalence.
- Frozen upstream index: `b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f`; ecosystem catalogue: `e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783`. Both unchanged.
- Full source verification: 401 references (196 unique files), 55 components (62 evidence files), zero mismatches. Bytes do not establish source truth, rights, current status, signature or adoption.
- All examples fictional. No actual identifiable people, live information, external research or credentials. Supplied source decision references for private design review only; no redistribution right asserted. Rights and domain review remain required.

Catalogue evidence considered (all bytes matched; adopted_contract null):

- konnaxion.civic-context: Konnaxion_Code_snapshot.zip / README.md — `a0638151b1ae8073e6ebccc16b0edad2e3eeb94b1255e961b4d62587423b966a`.
- konnaxion-worlds.world-pack: Konnaxion-Worlds_Code_snapshot.zip / README_UNIVERSES_NESTED_V3.md — `ae97f50281234ea948e09a82aa70a7eec76b084acadc90b309d7d1a8bea2a945`.
- orgo.operational-work: Orgo_Code_snapshot.zip / README.md — `43b5050baa59d0a1068a43843bfa0e7e5065eded22b2158d142739ab37cc80cc`.
- koa-workflow.role-rehearsal: kOA-Workflow_Code_snapshot.zip / docs/roles.md — `d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6`.
- kontexte.mission-frames: Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md — `71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854`.
- kontexte.mission-frames: Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md — `e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9`.
- koa-wormhole.context-navigation: kOA-Wormhole_Code_snapshot.zip / kOA-Wormhole-Navigation.md — `2709a6bb1343d7ace5738ee3f57c10c00dbda13e8fcabec6ddc1cfafe133619e`.
- kor.mobile-projection: Kor_Code_snapshot.zip / README.md — `e9f5d638665360c81a18385f550b9a5806588f1a2736f906fde351c92323761f`.
- mediatheque.evidence-custody: Mediatheque_Code_snapshot.zip / README.md — `985c98fae169eb68d6788958501435ade478cebb2b2645298bd79c8fc72a8990`.

Relevant owner instructions and catalogue evidence consulted; Workflow docs/contract.md separates exercise from mandates, Kontexte distinguishes frame from mission and World. No bilateral adoption, native interface version, grant or receipt established.

## Changes

- Concrete scenario-specific evidence chains, independent scope and case IDs, time offsets, stop identity and revised sketch references replace generic token validity. Correction case preserves the independently completed inspection while rejecting stale stop identity.
- Guard, case, actor, recovery, time and dependency checks added; projection constructed from crossing/check-time allowlist only, no publication authorization.
- Orgo operational handoff added; frame optional; Konnaxion handoff depends on operational proposal. Same one multi-role model and two recipes retained.
- Pack: checkpoint `f9e940a61aeccdb577bd9c6a65364e8be9970528f56074cf61decc9f4503cec8` → revised `1e62a7a4776d00cd0cc098b1162505f48d816690864c280a9ff544ab8dc480d3`.
- Binding: checkpoint `34e1cb63ef787828f20007806ff4f3d36e6e130c9c41e614755a97d4f144fa31` → revised `7143475f0e66c8ff2408001457f02266fd5f9a882a7fd7a4e0343032e31d85fc`. Requests pinned to revised bytes. Same reserved version is a competing candidate, not admitted replacement. checkpoint-digests.json lists previous file hashes.

## Executed validation

| Test | Result |
|---|---|
| python tools/verify_upstream.py SMARTDUMP | PASS 401 refs |
| python tools/verify_ecosystem.py SMARTDUMP | PASS 55 owners / 62 evidence files |
| python -m orkestra validate | PASS 143 packs / 143 overlays |
| python -m unittest discover -s tests -v | PASS 42 methods |
| node --test tests/launchpad.test.js | PASS 5 tests |
| python library/packs/role-w001/0.1.0/check_replay.py | PASS 8 methods with positive/negative subcases |
| python -m orkestra preview .../composition.json | PASS, candidate only |
| python -m orkestra assembly .../assembly.json | PASS blocked plan in both scopes |
| altered assembly overlay digest | Correctly rejected, exit 2 |

Assembly digest: `d4ba5f6bb1cd32db2110c64c0761921bd65c7d5546e3ded8eca90536daf7c092`. Both operational-handoff and owner-handoff unresolved; no grant, effect, native import or cross-scope data read. See validation-evidence.json. Full consolidated tests now pass unchanged; prior role-only-stage failure superseded.

## Remaining gaps

- Domain and rights review; native rehearsal not executed. No source truth, actual signs/map, owner policies, deployment or publication validated. Times are fictional offsets, not performance measures.
- Checker verifies only authored fictional exercises, not signatures, actual evidence, authorization or a general workflow runtime. Owner must qualify exact supported mode, contract, authorization and receipt.
- I001 maintainer must reconcile competing immutable bytes. No shared schema/core/index edits, no unrelated namespaces.
