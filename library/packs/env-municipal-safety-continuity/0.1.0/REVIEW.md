# E012 — Candidate review evidence

Local implementation and validation only. Maintainer admission required for changed bytes.

## Checkpoint audit

Checkpoint had four models, two recipes, generic repeated revision scenarios and token-based expected receipts, five dossiers and no verified public-source candidates. It did not execute withdrawal, scope-specific approval, archive visibility or feedback review. Preserved model/recipe IDs; differentiated DAGs, source metadata and deterministic finite verifier. Four scenarios / 4 models / 2 recipes / 8 dossiers / 22 bindings. Seven source roles. No shared files or owner repos edited.

## Exact source verification

Frozen upstream SHA-256 b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f; ecosystem SHA-256 e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783. Verified all 401 references (196 unique files), 55 archives and 62 evidence members; no mismatches. Required baseline documentation and starter packs byte-identical to previously inspected E006 checkpoint. Byte identity verifies provenance, not truth, authorization or current rights.

| Reference | Archive member | SHA-256 |
|---|---|---|
| workflow:W036 | kOA-Workflow_Code_snapshot.zip / data/roles/W036.json | 9ed5d6e99ad6c16df4ebac39f3d9838be86434a7bf0ec3a3bf448bf94341dcae |
| workflow:W037 | kOA-Workflow_Code_snapshot.zip / data/roles/W037.json | dfef2af31c315c7dfdd83b4a21fbb0db562c6378aa1b8de08a828eab8bd040a4 |
| workflow:W038 | kOA-Workflow_Code_snapshot.zip / data/roles/W038.json | 49453320a8d681e91b90b3205d0d9c5e7c85c3fdb14d2e32140875b449d5d704 |
| workflow:W039 | kOA-Workflow_Code_snapshot.zip / data/roles/W039.json | e4cc2a5ba4ac1bca071ba1eabead4304f625255c56d6dc90a48fee9387b367ce |
| workflow:W040 | kOA-Workflow_Code_snapshot.zip / data/roles/W040.json | 479eedc78418c5eda8960bb4bc8011ed8f370b2518676fcdce13872de4083b85 |
| workflow:W081 | kOA-Workflow_Code_snapshot.zip / data/roles/W081.json | 9d1eb2a3a5a8074f4c03a9931a2ca2805d93558749d112f332f51a0a0c183726 |
| workflow:W097 | kOA-Workflow_Code_snapshot.zip / data/roles/W097.json | 656b88c04b6b85d3f4d62eec3e2daf3736a847b7c39b916a78dc77155a9ae768 |
| world:levis/levis-securite-civile | Konnaxion-Worlds_Code_snapshot.zip / universes/levis/worlds/levis-securite-civile/world.yaml | a90e3b22e2f994588305b95a7c03c94152086aea229b73c2acca941b19cc01e2 |
| world:levis/levis-police | Konnaxion-Worlds_Code_snapshot.zip / universes/levis/worlds/levis-police/world.yaml | 4f11486a26aacd6531bf0f21a418ef0111eb26fd204f82df381d35dbd0e4d7f4 |
| world:levis/levis-incendie | Konnaxion-Worlds_Code_snapshot.zip / universes/levis/worlds/levis-incendie/world.yaml | c1c3e78e830f0f33fbccf5286ba74f4bb3ac24697ec97d1bc36aca8c2397952c |

Pattern references verified via data/patterns.json (frozen index); M titles and native guards mapped in README. Worlds v0.5.0 with 2026-09-29 baseline metadata: reference only, not current department registry. No actual activation.

### Owner catalogue evidence

| Capability | Archive member | SHA-256 | Boundary |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | Native decision/pattern IDs; do not recreate Workflow Studio. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | Reference existing frames; no replacement mission bank. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | Reference existing frames; no replacement mission bank. |
| konfid.policy-binding | Konfid_Code_snapshot.zip / docs/BRANCH08_POLICY_BRIDGE.md | c1d599a6fa5874a5b205e61b88618c422abe859e5ce9d4e8439c35647d636825 | No universal app grants; app-local policy authoritative. |
| orgo.operational-work | Orgo_Code_snapshot.zip / README.md | 43b5050baa59d0a1068a43843bfa0e7e5065eded22b2158d142739ab37cc80cc | Orgo owns case/task/effect; no direct state write. |
| konnaxion-worlds.world-pack | Konnaxion-Worlds_Code_snapshot.zip / README_UNIVERSES_NESTED_V3.md | ae97f50281234ea948e09a82aa70a7eec76b084acadc90b309d7d1a8bea2a945 | Owner accepts and assigns WorldRelease; preview never activates. |
| konnaxion.civic-context | Konnaxion_Code_snapshot.zip / README.md | a0638151b1ae8073e6ebccc16b0edad2e3eeb94b1255e961b4d62587423b966a | No finalized civic decision or native state write. |
| kor.mobile-projection | Kor_Code_snapshot.zip / README.md | e9f5d638665360c81a18385f550b9a5806588f1a2736f906fde351c92323761f | Owner-filtered projection; no cross-tenant inbox. |
| mediatheque.evidence-custody | Mediatheque_Code_snapshot.zip / README.md | 985c98fae169eb68d6788958501435ade478cebb2b2645298bd79c8fc72a8990 | Accepted source/snapshot custody and receipts; not knowledge authority. |
| keyflow.parameter-forms | KeyFlow_Code_snapshot.zip / README.md | 0d1442e3e0de42a36d7951e96424be25d7ee1bb3f48844f807ba7bd529c806fe | Local form preview; no independent form engine or implicit grants. |

Owner instructions/contracts consulted: Workflow docs/contract.md; Kontexte AGENTS.md and both catalogue docs; Konnaxion AGENTS.md, docs/Technical-Reference/CONTRACTS.txt; Orgo AGENTS.md, docs/Technical-Reference/CONTRACTS.md, docs/Technical-Reference/v3/3-Orgo v3 - Task Case and Workflow Contract.md; Konfid AGENTS.md and branch 08 policy bridge; KeyFlow AGENTS.md and README; Kor AGENTS.md, docs/27_TOTAL_DELIVERY_CONTRACT.md; Worlds AGENTS.md and README_UNIVERSES_NESTED_V3; Médiathèque AGENTS.md, README, docs/10_ps7_contract.md. Snapshots only; no exact native notice lifecycle, public route, cross-owner profile or policy admission established.

## Rights, privacy and unresolved gaps

Four dated document candidates on official municipal publisher site inspected 2026-12-23. Exact publication day unavailable; date evidence/effective period recorded independently, with scope caveats. No source document bytes packaged. Reference-only, licence unverified, proposed review 2027-01-23; no owner or legal review, no current applicability or source facts asserted. All fixtures synthetic; no tactical detail or real contacts. No actual approval, legal advice, clinical or operational guidance. W039/W040 only independent-review analogies.

Local readback withholds stale and uncertain content; actual offline invalidation and withdrawal receipts not implemented or qualified. Exact scope, supported mode, policy/identity, source evidence and owner adoption require I003–I005 review. Checker evaluates finite local fixture data, not alert publication, custody, submission or workflow execution.

## Executed checks

- python -m orkestra validate: PASS 143 packs, 143 overlays, 401 refs, 55 components.
- python -m unittest discover -s tests -v: PASS 42/42.
- node --test tests/launchpad.test.js: PASS 5/5.
- check_rehearsal.py: PASS 161/161 assertion groups, two independent scopes, five phases. Exact source, receipt/recipient, stale/denied paths, fictional approval/withdrawal, offline suppression, late old event, readback, restricted history and aggregate units tested.
- tools/verify_upstream.py: PASS 401 refs / 196 unique files.
- tools/verify_ecosystem.py: PASS 55 archives / 62 evidence files.
- python -m orkestra preview: PASS SHA-256 999717ae0bbbd0cc3a46456a4dd1683649ebba3ebfb7fb3ea0234824579e0d49.
- python -m orkestra assembly: PASS as blocked design-only plan SHA-256 711d2d2642ce3b877003c56fad152268413066d086da90878e21470da0b71ef1.
  - case-alpha: required unresolved feedback-policy, feedback-work, notice-mobile, notice-owner, notice-policy, plan-policy, plan-work, records-custody, records-policy; optional unresolved feedback-civic, feedback-mobile, plan-world, records-work; blocked.
  - case-beta: required unresolved notice-mobile, notice-owner, notice-policy, plan-policy, plan-work; optional unresolved plan-world; blocked.
- Four negative assembly requests (wrong ecosystem/pack/overlay pin, duplicate scope) rejected; reversed-context request identical; six unique candidate keys; no grant/import/effect/cross-scope access.
- Native replay not run, not qualified; no deployment.

## Digest changes relative to checkpoint

Eight earlier files revised, two added. REVIEW self-hash delivered externally. All unrelated namespaces and frozen indices unchanged.

| File | Checkpoint SHA-256 | Revised SHA-256 |
|---|---|---|
| README.md | 0db62b536ce66c187966150634721a2aefe4588b4bfcee09b44aab76036e9ca4 | 680c5dfa2948959ab14542a085373e40a0aa91d5cf12c83b94518770b0a12dd2 |
| REVIEW.md | 64e94abcf20bc7a1f6845b3d112974925aadf203c0d17fe3da332f74af66aab0 | See delivered bytes |
| assembly-request.json | d8ed969f5c548fadfd66d616d67143c759744d869572485e8069d4ae101979ec | d1d81364337d8c0e4ac85a8f307949067ecf5fb44547a984e49dbaabe41d56d7 |
| bindings.json | a6c35a33f7e36a53665906b143144d821c5166eca6ad890c66cab74f12d1dfe3 | dcc47542b3180f971f91b8c9196f25d26b3a2a3d7c0e4d4a1b1fdfaddf208ad7 |
| check_rehearsal.py | NEW | 64ee52bd8583b5cad02c288cfe306bef343812930d0a74a3c80795dafb5b1d74 |
| composition-request.json | 4d87980cfe30964e57db172b3b72f072d7d6571a65436e872a9301d4c0e15cb0 | 008dfe25ace15bde547329dcf1c71f10bdb73387924f5f3bc45e1bff064b925d |
| pack.json | fc1b437e9b5912197532ef600b9234663879dffff9fef79a91fea374698cb2ac | 5369d1dc65ffb5ce1ae9618884974c45ef2b76c64a8217cc271c30eb78161305 |
| rehearsal.json | 1406f55ff47d225c6e878996fddc3ea60609fe86f866458bf8825db16da85a06 | 36069d475facc1f832d28e00738766951f884d5329b713fb631c1895da59fd44 |
| source-notes.json | NEW | a1ff5408ec78db4ec599ed1aaff5197ee5eda37201abfe784ea17e04bd1ac654 |
| validation.json | 099f752b7f7534f7f0063065546cdfd1e9af85577228dcf9d5a5c7e7d2d502fa | c73c914bb48f8f888b05da18a5e49749ee56977de4ef26366374ab84662fbd00 |
