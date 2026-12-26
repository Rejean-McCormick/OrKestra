# R008 — revised candidate review

Review date: 2026-12-23. Candidate design only; local regression tested; maintainer admission and owner qualification unresolved.

## Source and rights

- W008 source SHA-256: `d137bdcb68550ae3690be2aa495ac85934fe56e22cd1d5df0f3510ca80a54d9c`. Directly verified all five decision IDs, patterns, actors, place labels, dependencies and guards; M47 exception target, action, proof and recovery; source measure and privacy boundary.
- W074 Transport dispatcher: role analogy for transit dispatcher; source SHA-256: `7bb541eca28d9a748f10d8058dae648951238bc369df4624c0e35c43c7276fca`. No equivalent authority inferred.
- W096 Data analyst: role analogy for service planner; source SHA-256: `2071cdd7d1f586ca4fcd59ea773984f96c845c6ab3ef72b6eec3c3ee08e1230f`. No equivalent authority inferred.
- W073 Bus driver: candidate adjacent reuse only; source SHA-256: `67694f1d636fc3ce8507b1b1a21078992eac641f61c0632ca782694d92b746c6`. No equivalent authority inferred.
- Frozen upstream index: `b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f`; ecosystem catalogue: `e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783`. Both unchanged.
- Full source verification: 401 refs (196 unique files), 55 components (62 evidence files), zero mismatches. Byte identity does not prove current status, source truth, rights, signature or native adoption.
- All stops, trip IDs, times, path estimates, accessible-space confirmations, observations, notices and receipts are synthetic. No actual identifiable records, trip advice, accessibility certification, public planning decision, rights or release approval claimed.

Exact catalogue evidence considered (archive/selected bytes matched, adopted_contract null):

- konnaxion.civic-context: Konnaxion_Code_snapshot.zip / README.md — `a0638151b1ae8073e6ebccc16b0edad2e3eeb94b1255e961b4d62587423b966a`.
- orgo.operational-work: Orgo_Code_snapshot.zip / README.md — `43b5050baa59d0a1068a43843bfa0e7e5065eded22b2158d142739ab37cc80cc`.
- koa-workflow.role-rehearsal: kOA-Workflow_Code_snapshot.zip / docs/roles.md — `d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6`.
- kontexte.mission-frames: Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md — `71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854`.
- kontexte.mission-frames: Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md — `e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9`.
- koa-wormhole.context-navigation: kOA-Wormhole_Code_snapshot.zip / kOA-Wormhole-Navigation.md — `2709a6bb1343d7ace5738ee3f57c10c00dbda13e8fcabec6ddc1cfafe133619e`.
- kor.mobile-projection: Kor_Code_snapshot.zip / README.md — `e9f5d638665360c81a18385f550b9a5806588f1a2736f906fde351c92323761f`.

Relevant owner instructions and catalogue evidence consulted. Workflow distinguishes rehearsal from mandate; Kontexte distinguishes frame from actual mission; Orgo owns operational workflow and RBAC, Kor owns filtered mobile surfaces and stale action handling. Konnaxion civic context is not a transport-schedule authority; Wormhole resolves owner-authorized context navigation, not physical transfer routes. No qualified dispatch, schedule, actual path/space or owner receipt interface established.

## Audit changes

- Replaced generic evidence tokens with scoped fictional schedule, trip/stop-linked observations, notice revisions, accessibility confirmation, remaining time estimate, acknowledged replacement and actual comparison. No substitute trip wait time for original elapsed transfer.
- Original late bay change needs later departure; campus variant can keep same departure; evening variant rejects withdrawn/unconfirmed accessibility and accepts a newer departure. D03 independent from D02/D04; all three preserve original observations.
- W074/W096 workflow role analogies. Planner allowlist emits stop numbers and relevant trip timing only after scoped review; contact and unrelated travel history remain private; no public projection.
- Required native operational handoff changed from Kor alone to Orgo (source-native place), Kor optional surface, Kontexte optional frame analogy. Konnaxion/Wormhole omitted. Actual transit authority and owner adoption unresolved.
- Pack: checkpoint `ca844de66a3ba3aa3ba04d8e7222d7b9c33919ea430e835356b3792973b3e5df` → revised `0318b9a257ea9f5f88c1453691c1254bc8b24ab82b70734fe4faeca4a6d643f0`.
- Binding: checkpoint `6511bdefae58bcb36967816e783a4b83160498db26704c3bf124cb0c645f4a63` → revised `3ae8f765a76dcdeee01021098e17cc717488d8d8edcb9f8e0cceee7916000ab5`. Same reserved version is a revised competing candidate, not admitted immutable replacement. Original digests recorded in checkpoint-digests.json; composition and assembly pins updated.
- All 1769 original checkpoint files outside R008 were byte-identical during branch testing. Earlier revised branches not merged.

## Executed validation

| Check | Result |
|---|---|
| python tools/verify_upstream.py SMARTDUMP | PASS 401 refs |
| python tools/verify_ecosystem.py SMARTDUMP | PASS 55 owners / 62 evidence files |
| python -m orkestra validate | PASS 143 packs / 143 overlays |
| python -m unittest discover -s tests -v | PASS 42 methods |
| node --test tests/launchpad.test.js | PASS 5 tests |
| python library/packs/role-w008/0.1.0/check_replay.py | PASS 10 methods with positive/negative subcases |
| python -m orkestra preview .../composition.json | PASS candidate-only |
| python -m orkestra assembly .../assembly.json | PASS blocked plan in two independent scopes |
| altered assembly overlay digest | Correctly rejected, exit 2 |

Assembly digest: `a4fcce959ac2b7039c0bb77c71408a835d7833471d8701ccdeead4af8ce4ae65`. Required Orgo and optional Kor handoff unresolved in both scopes. No permission granted, native import/effect or cross-scope read. See validation-evidence.json.

## Limitations and remaining review

- Times are integer minutes within a single fictional service day; no overnight/timezone/DST conversion, live route finding, accessible path validation, verified seat reservation, statistical inference, timetable change, cryptographic receipt or physical boarding confirmation. Fixture guards indicate local rehearsal review, not actual owner approval.
- Fixed evidence checker and audience projection are not a generic dispatch engine, policy resolver or anonymization service. Actual trip/stop/time details can be identifying even without contact; owner must review minimization, permission, contract version, freshness, revocation and receipts.
- I001 maintainer reconciles immutable bytes; no shared index/schema/core modifications or automatic earlier branch admission.
