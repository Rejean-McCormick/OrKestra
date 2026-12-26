# R033 — Candidate review and evidence

Assignment R033, Conversation 04 / 01 of 17. Status: **revised candidate design only; local evidence checks passed; maintainer admission and owner qualification pending**. Revised bytes use the reserved path/version solely as requested for branch review. They must not overwrite the admitted or checkpoint identity automatically.

## Baseline and source verification

- Expanded SmartDump SHA-256: d3ed7545efe9d3caf6f46755e1acaa8d8bb6f474fc60beefcd333f1b0d73f526 (matched frozen catalogue). Checkpoint archive SHA-256: 70ce4adf860dab40f32a01328c13902938a73b18994d4186845bb5e7ff7b7d34.
- Both frozen indices verified, unchanged: upstream/index.json b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f; ecosystem/catalog.json e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783.
- kOA-Workflow snapshot data/roles/W033.json SHA-256 93aedabb47986f08bccd1640a76022e6cccb50583918dfae2a53a2fd24dbca7e. Verified source graph, seven decisions, eight patterns including M23 recovery, actual actors, guard flags, prerequisites, measure and privacy boundary.
- workflow:W035 (adjacent analogy only) data/roles/W035.json SHA-256 1c3dac8514f85f56e30e8aaeeede78482b43e6b24429af89852a8759f01d8e1b; data/patterns.json SHA-256 af27348ad470befa2ff4dd4e3936b1bb890ea7d630b3be86078d460bdfe49334. Verified actual pattern IDs and W035 bytes.
- Consulted all six candidate owner archives, verified each archive digest against the catalogue and every listed evidence locator/byte hash. Read owner README/available instructions and source orientation. No connection or execution of owner code.

| Capability | Verified catalogue evidence locator | SHA-256 |
|---|---|---|
| koa-workflow.role-rehearsal | docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 |
| kontexte.mission-frames | docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 |
| kontexte.mission-frames | docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 |
| konnaxion.civic-context | README.md | a0638151b1ae8073e6ebccc16b0edad2e3eeb94b1255e961b4d62587423b966a |
| konnaxion-worlds.world-pack | README_UNIVERSES_NESTED_V3.md | ae97f50281234ea948e09a82aa70a7eec76b084acadc90b309d7d1a8bea2a945 |
| orgo.operational-work | README.md | 43b5050baa59d0a1068a43843bfa0e7e5065eded22b2158d142739ab37cc80cc |
| koa-wormhole.context-navigation | kOA-Wormhole-Navigation.md | 2709a6bb1343d7ace5738ee3f57c10c00dbda13e8fcabec6ddc1cfafe133619e |

Kontexte source frame conseil-du-village confirmed in both pinned Markdown index and data/trames/catalogue-neutral-v0.2.json (SHA-256 b475de9ede688045dc1bff76b0ded1ebeec5fda121327f8dfc5d0eb37d45367e). Educational frame analogy only, not a civic mandate or mission deployment.

Konnaxion owner docs/Technical-Reference/INTERACTION_KERNEL_INTEGRATION.md (SHA-256 440f99e91888f87fb2d6f0132f20afc0a25dd36050991e152728133651c26a5a) documents a target governance.decision.execute/1.0.0 profile and pending cross-product qualification. This is not proof of adoption by OrKestra or scoped authorization. Orgo AGENTS.md and README retain independent tenant/work authority. Worlds README retains separate release and isolation; Wormhole navigation does not carry authority. All six catalogue entries use snapshot_reference_only/adopted_contract=null. No owner-specific payload, contract version adoption, receipt or live access is fabricated.

## Audit findings and decisions

Checkpoint had one model repeated twice in the fuller recipe, generic variant action text, generic token proof and no actual calculated measure or meaningful projected decision/delivery fields. Revised candidate retains the original W033 mappings and the exact source exception/recovery, gives each scenario separate organization/scope and populated fictional record versions, checks the two real guard locations, demonstrates scoped independent evidence, adds a refusal of one owner before D05, uses exact projection allowlists, and adds a distinct notice review model and required Orgo handoff. This is model-level design, not a new engine.

Counts: 2 local models (3 unique functional actors; 5 role declarations across models), 2 recipes, 4 fictional scenarios (3 main decision-route cases and 1 notice-projection review), 5 fictional dossier seeds, 8 binding rows across 6 owners. No external source records; all content is fictional or pinned reference metadata.

Rights: no upstream redistribution license inferred; source-native identifiers and short mapping/action and proof references preserved only as required for authorized private review. No source archives or native code included. Domain/legal/rights review required before wider reuse. Real current facts intentionally not researched or asserted; if needed, obtain the competent council's dated adopted minutes, decision location/version, public release policy, delivery notices and source rights through owner review. All dates in the scenario (2030) are synthetic. No real contact details, private identity or government decision. Authorized public/member projection is a future owner action, not a permission conferred by our checker.

## Actual executed checks

| Command or check | Result |
|---|---|
| python library/packs/role-w033/0.1.0/check_replay.py | PASS: 82 local assertion groups; three full fixture cases and scoped projection review. Wrong scope, stale version, wrong actor, missing guard/recovery, refused acceptance, wrong location/revision, missing owner, extra private fields and cross-context evidence rejection. No native effect. |
| python -m orkestra validate | PASS: 143 packs, 143 binding overlays, 401 source refs, 55 ecosystem owners. |
| python -m unittest discover -s tests -v | PASS: 42/42 tests. |
| node --test tests/launchpad.test.js | PASS: 5/5 tests. |
| python -m orkestra preview library/packs/role-w033/0.1.0/composition.json | PASS: exact bytes, candidate-only. Preview hash ca1135c643a4675d70f29bf5a50f7c026e98bc872fd20014bfdbf5eac8c14ad4. |
| python -m orkestra assembly library/packs/role-w033/0.1.0/assembly.json | PASS: exact pack/overlay pins; two independently scoped contexts with three distinct world keys. Plan hash a0173511f672df57fb1699bc946f3926c81354c75ffd2ca56a937cadc3f1cf44. Both blocked: required civic and work handoffs unresolved; notice handoff additionally dependency-unresolved in full context. Optional Worlds handoff unresolved. All permissions and native effects false. |
| Assembly negative pins and scope assertions | PASS: wrong pack and binding digests rejected; no cross-scope data access/grants/effects. Initial auxiliary test used wrong preview key name; corrected to candidate_world_key, then the distinct-key check passed. |
| python workstreams/integration/role-admission/verify_roles.py PATH_TO_SMARTDUMP | PASS: independent 100-role source map verifier including R033; seven W033 decisions match. |

The new checker is source-reviewable, scenario-specific, reads only sibling JSON, and has no external writes or owner execution. It uses explicit field checks, not real identity resolution or signature validation; it is not a native engine or security certification. The integration gate inspect_candidates.py pins the checkpoint checker bytes and its exact eight-member archive manifest. The checker hash changed deliberately; **do not bypass the reviewed checker allowlist**. Maintainer must inspect the revised checker and archive digest, rerun admission, and register an appropriate reviewed successor or replacement decision. Native Studio/manual member/client rehearsal not executed and remains distinct from local assertions. The shared core, schema, manifests, indexes and unrelated branches are unchanged.

## Byte changes, compared with checkpoint (raw file SHA-256)

| File | Checkpoint | Revised |
|---|---|---|
| pack.json | f4d611d51bc01f5fecdcabb3bf8c2a638467c0290d2e042857e263154776ca66 | 584d247a9793eccfad9367a8768ad0fc2e87039f34ec724df34dc8b3049b7d67 |
| bindings.json | 583e22a3cb849bc0905be1397b9ef482d954c1e47d6ea9a4a0f1d175ac57435e | 96acf65cd7ca123d12b520ec8737b7ad7a6805033e00806b6ecaa5bd41e65921 |
| replay.json | 37ad20f99eaa498e6e76262743b39c030d101847a408317cdf56878a479886d7 | db229067a1397f3aca5940596c7edd4fb4829e5e035f5c76ea20ccc0ee5d55b1 |
| check_replay.py | 9b74d58d650d14c2a337f27fb6af51d74e5f75b85d7b1cf6a9dd72fb3e5d1a43 | a3e52565d95815dd331e1e7c6c9a971f150965da2a8ad1c7c42104a79050c5ca |
| assembly.json | 33c894306ce16797f4eab23ab4432a568579212c3f8bf7cc040717d54bc84f51 | 568f0e53c65830ce12247a3c0f432948b6cef730dc67250fabc8c2a53590a913 |
| composition.json | 0611cfe35aee7f9c7696e1975a8ea62767d5b463717156c20ad8a209ee1d1c2d | 75f46b835086a8d4c6c4191df411033312b95f10d2c03f16b0269a3ea7f2ecab |

README.md and REVIEW.md rewritten (original hashes 13f96d7dc1cf233ef2a32fe72b3c28bedbb296a29c3db1bcaf65a0ccb40518e9 and a4063befa73b0f314502a0ee34da931e10237b89e6eac3b889cb2ad96ae2642b); exact final hashes are computed from the returned archive by the maintainer rather than circular self-hash. No added or removed files from the checkpoint namespace.

## Remaining authority and contract gaps

- Civic authority, legal applicability, actual council minutes, owner recipient/version identity and publication rights need domain and owner review. Simulated mayor/clerk actions are not mandates.
- Orgo native WorkflowVersion/Case/Task/Signal contracts, organization/tenant scoping and receipt verification must be separately adopted for this use; Konnaxion approval/release must remain separate. No execution from this pack.
- Native Worlds serialization/WorldRelease creation, promotion and lifecycle remain unavailable through this candidate.
- Public projection, member policy, corrections, revocation and exact reader scope/version must be enforced by the actual owner resolver. Independent receipt and authorization missing; no implied IK or DaaT connection.
- Maintain self-contained scenario fixtures and the frozen baseline; a future shared versioned publication projection/acceptance contract may reuse these tests after review, not add fields to the closed schemas unilaterally.

No deployment, owner modification, actual publication, or production qualification. Branch ready for maintainer candidate review only.
