# R049 assignment review

**Status:** Revised candidate design only. Source verified, local fictional functionality tested. No owner-qualified interoperability or operational deployment. Same-version changed bytes require maintainer review before replacement/admission.

## Source and rights verification

Used consolidated checkpoint and expanded 55-owner SmartDump dated 2026-12-23. Read complete assignment, original W049 graph and relevant owner sources; shared architecture, security, parallel program, library, civic portfolio, contributing, ecosystem/binding guidance, schemas and starter examples are identical to earlier inspected checkpoint. No earlier branch merged.

- `library/upstream/index.json`: `b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f` (401 refs).
- `library/ecosystem/catalog.json`: `e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783` (55 captured owners, not deployment).
- W049 exact JSON `kOA-Workflow_Code_snapshot.zip/data/roles/W049.json`: `8e61443ff3b70eb635fbe9028d76b118cfa9753ce201b2ce0d302983d524302e`. Six authored decisions, seven pattern refs, collaborator labels, prerequisites, guards, exception M41, measure and privacy verified against source.
- W048 Hotel front desk clerk: `d0e5efee8b7d4000f41012a2a2acad4c4a7694d1c2254cb67652d1587e04394e`; W069 Building superintendent: `e14605a837040c4f8cdeb14ee6292d63cbe8cc79c18070614df3f242a2a6e7cc`; W052 Office receptionist: `f78e5d3fa66f57ecee2de1136c10963906ead197b37a4e0f64aa9f92ed6a82d8`; W085 Event coordinator: `76411b3fcf4feff8d1f4ae12c3eb35a913db9b730c67cce354ebebaf175a89ca`. Exact role JSONs verified; separate analogies for attendant and organizer, not actual collaborator mandates. Both are actual authored W049 actors; no invented W role ID.

| Owner capability | Exact catalogue evidence locator | SHA-256 |
|---|---|---|
| koa-workflow.role-rehearsal | docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 |
| kontexte.mission-frames | docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 |
| kontexte.mission-frames | docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 |
| orgo.operational-work | README.md | 43b5050baa59d0a1068a43843bfa0e7e5065eded22b2158d142739ab37cc80cc |
| kor.mobile-projection | README.md | e9f5d638665360c81a18385f550b9a5806588f1a2736f906fde351c92323761f |
| keyflow.parameter-forms | README.md | 0d1442e3e0de42a36d7951e96424be25d7ee1bb3f48844f807ba7bd529c806fe |

Verified all five corresponding archive digests and exact catalogue member bytes; see replay.json. Observed `salle-a-configurer` existing Kontexte frame. Verified owner captures match earlier inspection of kOA-Workflow 1.2.1 contract 1.1 (authored exercises, not authority); Kontexte 0.4.0 (situations/simulations not real acts); Orgo 0.2.0 (tenant work/task/effect authority, actual authorization and mutation receipt required); Kor 0.7.0 (filtered owner-authorized projection, no independent inbox or authority, complete delivery qualification distinct); KeyFlow 0.1.0 (local draft form preview only). Relevant owner scope/contract documents were inspected in these same pinned archives earlier in track. No adopted contract for actual venue access, key issue/return, found-property custody or calendar posting. Do not infer actual permission or native API from the catalogue or source place references.

Rights: supplied source references for private design exercise, no redistribution or external licensing established. No real key, key codes, actual credential, instructions for entry, key replacement, cleaning or property handling; all identifiers, evidence, receipts, conditions, chair counts, dates/minutes, contacts and organizations fictional. No public source records or real property facts. Dossiers fictional/not_applicable.

## Audit and revised pins

Checkpoint had one model repeated in fuller review recipe, generic variants, token-only replay. Revised two distinct local models, concrete event and assignment evidence, independently completed outside-only work, scope/guard/plan checks, initial denied access and subsequent verified assignment variant, exact found-property receipt with correction/refusal variant, current organizer recheck, single matching private return and signed turnover, elapsed handover measure and closed calendar projection. Counts: 2 models, 3 unique modeled actors, 2 recipes, 4 dossiers, 4 scenarios (3 full + 1 subset), 6 bindings.

| Artifact | Checkpoint SHA-256 | Revised SHA-256 |
|---|---|---|
| pack.json | a8959c388585a6af80f2594ce1d714e6003fc1aa35e8c51d624676de28954afe | 5da258839dea00a09722bba0d49ab373d455fae5df22bc70d5d0b2bda254ae97 |
| bindings.json | e85331adbed6fee0e7ea8a6765cbd5a4eb4b222792669700f34806292b8e8b | 725aa96ca194751b0de92b49fb4e172acedf6ddf7cff0011bb606479903b87ac |

Member-level comparison in digest-changes.json. Both frozen indices and all unrelated checkpoint namespaces preserved; no shared schema/core change. Candidate remains same version with changed bytes.

## Actual local validation

| Command/check | Result |
|---|---|
| `python -m orkestra validate` | PASS — 143 packs, 143 overlays, 401 refs, 55 owners; offline schema/semantic only |
| `python -m unittest discover -s tests -v` | PASS — 42 tests |
| `node --test tests/launchpad.test.js` | PASS — 5 tests |
| `python library/packs/role-w049/0.1.0/check_replay.py` | PASS — 9 test methods, 3 full scenarios and 1 handoff subset with negative mutations |
| `python -m orkestra preview library/packs/role-w049/0.1.0/composition.json` | PASS — exact pack pin |
| `python -m orkestra assembly library/packs/role-w049/0.1.0/assembly.json` | PASS — exact pack/overlay/catalogue pins; native handoffs blocked |
| `python library/packs/role-w049/0.1.0/check_assembly.py` | PASS — 3 tests; independent scopes, tampered pins and duplicate scope rejected |
| `python workstreams/integration/role-admission/verify_roles.py <expanded SmartDump ZIP>` | PASS — source-reference verification, not formal maintainer admission |

Assembly fingerprint: `11cd674fe0cd4edfce7eb2d9226489b049f0910c6c9e0fad7224ddb54f82095f`. willow-hall required unresolved owner-handoff; campus-room required unresolved owner-handoff and custody-handoff-proposal. No native import, effects, permission or cross-scope data access.

Before key issue D01 and D03 retained, D02/D04–D06 blocked; before M41 recovery D01–D04 historical records retained, D05/D06 blocked. The three full cases show handover time (request to D06 signed accepted turnover with return) 35, 43, 44 fictional minutes respectively; chair counts 24, 15, 24. No actual hall entry, reset, receipt issuance, key return, calendar publication or performance result. Negative mutations reject wrong current assignment, wrong receipt tag/collector, missing joint recheck, refusal, stale layout, duplicate or mismatched return, credential injection and scope/guard errors.

## Scope, limitations and review gates

- Only building attendant/actual custody owner may authorize entry/key replacement. Fictional assignment/issue markers and key refs are not even usable credentials or access grants. Real identity, policy, maximum key lifetime, revocation/loss, custody and signed receipt controls must be owner-qualified. No duplicate issue or lock/key control system introduced.
- Actual room reset, current layout, property ownership, site conditions and handling are not certified by fixture counts or records. Cleaner cannot infer right to enter, remove/dispose property or accept on behalf of organizer. Actual found-property collection/return/disposition policy and venue acceptance contract unresolved. The fixture models receipt and review only.
- Source privacy boundary: never put key identifier or custody details into event calendar. Closed candidate calendar fields only hall label, event title, event start minute, turnover status; require exact scope/booking/active reviewed access and signed handover. No public release, actual calendar connection, global identity or cross-context data. Real field-level consent/policy/enforcement and review required.
- Orgo retains work/effects lifecycle, actual building/key and property owners retain authoritative records, organizer accepts actual room. Kor optional reference not an adopted projection or permission grant. KeyFlow unnecessary. DaaT/IK not adopted, no native Worlds or owner activation.
- W049 source-native tooling only referenced; no native replay/import conducted. Frame and collaborator analogies and future compositions with sibling models remain proposals, not dependencies. No actual physical safety, service speed or operational performance asserted. Maintainer byte review and respective owner qualification required before promotion.
