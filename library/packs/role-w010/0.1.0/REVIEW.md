# R010 — revised candidate review

Review date: 2026-12-23. Candidate design only; local regression tested; maintainer admission and owner qualification unresolved.

## Source and rights

- W010 source SHA-256: `0e90cf02a17da715dbcb9da075a97e4678f7a3d719ee09017646dbfee2648532`. Directly verified all five decision IDs, patterns, actors, place labels, dependencies and guards; M29 exception target, action, proof and recovery; source measure and privacy boundary.
- W087 Librarian: mending schedule analogy; source SHA-256: `87f5e994fdd2705ab061d862a29eaf51c8cec39a3ad3d3b1b3202d008b563675`. No equivalent authority inferred.
- W058 Team supervisor: shift coordination analogy; source SHA-256: `acf0598256dfca83a9cadea2c9a5b524f5320466507332471d4e2022e861726d`. No equivalent authority inferred.
- W052 Office receptionist: alternate desk receipt analogy; source SHA-256: `f78e5d3fa66f57ecee2de1136c10963906ead197b37a4e0f64aa9f92ed6a82d8`. No equivalent authority inferred.
- W089 Community activity leader: candidate reuse only; source SHA-256: `579630a6541c893dd61a6873d31ec7993194c1d119f3d8f5ee16677f51cb2a31`. No equivalent authority inferred.
- Frozen upstream index: `b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f`; ecosystem catalogue: `e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783`. Both unchanged.
- Full source verification: 401 refs (196 unique files), 55 components (62 evidence files), zero mismatches. Byte identity does not prove current status, source truth, rights, signature or native adoption.
- All volunteers, table/desk identifiers, claim numbers, contacts, coverage, custody, inquiry events and credit records fictional. No personal data, real collection, repair, deployment, credential, redistribution rights or actual attendance asserted.

Exact catalogue evidence considered (archive/selected bytes matched, adopted_contract null):

- konnaxion.civic-context: Konnaxion_Code_snapshot.zip / README.md — `a0638151b1ae8073e6ebccc16b0edad2e3eeb94b1255e961b4d62587423b966a`.
- orgo.operational-work: Orgo_Code_snapshot.zip / README.md — `43b5050baa59d0a1068a43843bfa0e7e5065eded22b2158d142739ab37cc80cc`.
- koa-workflow.role-rehearsal: kOA-Workflow_Code_snapshot.zip / docs/roles.md — `d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6`.
- kontexte.mission-frames: Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md — `71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854`.
- kontexte.mission-frames: Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md — `e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9`.
- akor.collaborative-mission: Akor_Code_snapshot.zip / docs/wiki/Integration-Contracts.md — `fdb60ce7b7ee5767efcb801aa154b72881b330deea02835dfeb75f27f61656ed`.

Relevant owner instructions and catalogue evidence consulted. Workflow distinguishes rehearsal from mandate; Kontexte distinguishes frame from live mission; Orgo owns operational work and authorization, not formal service credentials by inference. Konnaxion civic context unnecessary for private handoff; Akor contract design guide is not a published API/operational task grant. No owner-adopted compatible contract or actual custody/service receipt interface established.

## Audit changes

- Replaced evidence tokens with scoped fictional request, initial explicit relief acceptance, one open/two ready claim-numbered items, named desk cover plus explicit acceptance, outgoing confirmation, two separate custody records, revised relief acceptance and current tray validation. Independent D02/D03 preserved.
- Original late bus, theatre variant with two inquiries about one item, correction with withdrawn relief and stale duplicated tray copy reconciled against scoped claim stubs. No silent reassignment; no fresh repairs while table is paused.
- Defined unattended physical table minutes separately from unattended tray custody: 12/5/20 respectively, zero uncovered tray minutes, zero/one/zero distinct items needing patron clarification. Credited first hour exactly 60 minutes regardless of delayed takeover.
- W087/W058/W052 role analogies, explicit local desk steward recovery actor. Three actual minimized board JSON snapshots pinned by byte digest; private leaving reason, contacts, individual service credit, raw claim stubs and inquiry events stay off board. Credit projection separate, scoped and fictional.
- Required handoff moved from Konnaxion to Orgo operational coordination (source-native place); Kontexte optional frame analogy; Akor/Konnaxion not coupled. No owner contract adoption or credentials.
- Pack: checkpoint `9b23453dea1f1503cf4e3ae28fd35daa57187844344e739f0f21dc6df853318e` → revised `fb0dad6cc31c5f1b0a58401c35711ec21bab603bbbd6cae759d8b993509348db`.
- Binding: checkpoint `86204aec62a6d124931c9a88255a94418878ed14c8e649bd46ac2f6cb6a97f5b` → revised `c5055c147362c8d541db7a0baff6bc8ce72836353e9a29d73abd003d2ee4ec94`. Same reserved version is a revised competing candidate, not admitted immutable replacement. Original digests recorded in checkpoint-digests.json; composition and assembly pins updated.
- All 1769 original checkpoint files outside R010 were byte-identical during isolated branch testing. Earlier revised branches not merged during R010 implementation.

## Executed validation

| Check | Result |
|---|---|
| python tools/verify_upstream.py SMARTDUMP | PASS 401 refs |
| python tools/verify_ecosystem.py SMARTDUMP | PASS 55 owners / 62 evidence files |
| python -m orkestra validate | PASS 143 packs / 143 overlays |
| python -m unittest discover -s tests -v | PASS 42 methods |
| node --test tests/launchpad.test.js | PASS 5 tests |
| python library/packs/role-w010/0.1.0/check_replay.py | PASS 10 methods with positive/negative subcases |
| python -m orkestra preview .../composition.json | PASS candidate-only |
| python -m orkestra assembly .../assembly.json | PASS blocked plan in two independent scopes |
| altered assembly overlay digest | Correctly rejected, exit 2 |

Assembly digest: `dc7bfb7c4a4476f5fe2c3060d0abcf4bcbe1bbca5892c210dc7b86a981a8c676`. Required Orgo handoff unresolved in both scopes. No permission granted, native import/effect or cross-scope read. See validation-evidence.json.

## Limitations and remaining review

- Single fictional service day and fixed two-interval timeline. Counts unstaffed physical table even when paused at staffed desk; no claim of real coverage, safety, item condition, credentials or labor verification. Integer fictional minutes not actual elapsed tracking; query events not real patron contact.
- Fixed board snapshots and fixture projections are not a live board, general custody/credential verifier, role/assignment authority or privacy anonymization. Actual owner eligibility, claims, custody, service record and release contracts, data minimization and independently qualified receipts required.
- I001 maintainer reconciles immutable bytes; no shared index/schema/core modifications or automatic earlier branch admission.
