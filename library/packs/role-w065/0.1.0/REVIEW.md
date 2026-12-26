# R065 assignment review — 2026-12-23

**Revised local candidate only; not admitted, owner-qualified or deployed.**

## Audit and changes

The checkpoint contained a source mapping, model, two recipes, three scenarios, dossiers and a generic token/scope checker. The revision adds distinct physical box references and exact label sets, expected order/location, initial and corrected packing-list revisions, sender correction, both rescans, refusal evidence, linked receipts and foreperson-owned revised schedule. It retains the original 12/18 route and adds separate inter-store foreign-order and wrong-material refusal cases. D01–D04 remain valid during the D05 interruption; D05/D06 remain held until the specific recovery is proven. The fourth fictional dossier concerns receipt and correction authority. Kontexte is optional contextual reference; Orgo remains required unresolved; Kor is omitted. No earlier revised pack has been merged.

## Verified sources and rights

- W065: 59891dea105f774c0dfd8f52a19487a448cff4cd74670a262ffb7bbed3d48be0.
- W062 exact foreperson: cbefa3116bfe815185b534a973ffe04d19b18389c475ed8038206e29c79690ee.
- W076 shipping and receiving clerk analogy: dbc2e942fa0fdab4b8ff7f1ffde82dc36ad4f5ae848e9f086662a0bbec08b92f.
- W075 warehouse material handler analogy: 540fdf813a3d3696a39242e34e5d0adc3d532774a04a7bc863c9256a277a4e04.
- W044 related scope analogy: 5c273fe251deb87c0853451193d59eafd0fa9164fbe162253348347508089543.
- Frozen upstream index: b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f.
- Frozen ecosystem catalogue: e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783.

Verified all six W065 decision IDs, actors, patterns, source guards, source places and prerequisites, exception M41 before D05 and recovery/proof, measure and authority boundary. W065 origins is empty; W076 is an analogy, not an exact receiving-clerk mandate. The Kontexte colis-egare frame is a lost-parcel analogy, not an adopted logistics contract. Relevant owner instructions and evidence consulted:
- kOA-Workflow docs/roles.md: d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6.
- Kontexte docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md: 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854.
- Kontexte docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md: e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9.
- Orgo README.md: 43b5050baa59d0a1068a43843bfa0e7e5065eded22b2158d142739ab37cc80cc.
- Kor README.md: e9f5d638665360c81a18385f550b9a5806588f1a2736f906fde351c92323761f.

All dossier data is fictional/not_applicable; no actual people, shipments, counts, schedule commitments, public facts or private records included. Source IDs and brief mapping labels are reference-only; byte verification is not license evidence, factual validation, owner adoption or deployment. Rights review required before release.

## Executed validations

| Check | Result |
|---|---|
| tools/verify_upstream.py with expanded SmartDump | PASS: 401 references, 196 files, zero mismatches |
| tools/verify_ecosystem.py with expanded SmartDump | PASS: 55 components, 62 evidence files, zero mismatches |
| W065 source mapping and boundary | PASS: six decisions, M41 exception, source metric and all three actors |
| python -m orkestra validate | PASS: 143 packs and 143 overlays |
| python -m unittest discover -s tests -v | PASS: 42 tests |
| node --test tests/launchpad.test.js | PASS: 5 tests |
| check_replay.py | PASS: 301 finite fixture checks across three cases |
| python -m orkestra preview library/packs/role-w065/0.1.0/composition.json | PASS: exact pack pin; candidate-only, native_importable=false |
| python -m orkestra assembly library/packs/role-w065/0.1.0/assembly.json | PASS: exact pack and overlay pins; required owner-handoff blocked in both contexts |
| Negative composition/assembly pack and overlay digest tests | PASS: all three incorrect pins rejected |
| Two-context assembly scope and effect assertions | PASS: no owner approval, permissions, native effects, import or cross-scope access |

Original 12/18: 3 simulated hours; campus 6/10: 4 simulated hours; contractor 5/8: 5.5 simulated hours. Measure is receipt latency, not a promise or an actual KPI. Preview fingerprint: b1a9a04379b28dbc76e4ed7a90b0017eb5a176a2fdfef2cceea9bc445f88fd4c. Assembly fingerprint: 9916d4313aa6f200e9225b52899aa01490a409a1781fabcf70d47c8495d56a1c.

## Limits

Finite read-only fixture checks, not native workflow execution, generalized inventory validation, signer authentication, ACL enforcement, stock movement, substitute approval, labour assignment or actual schedule changes. Real order/dock/packing-list custody, sender identity, actual scans, real destination and receipt, scope and authorized schedule owner must be verified by the respective owners. Foreperson owns substitutions and schedule; neither labourer nor clerk receives that authority. Exact supported Orgo handoff, actual materials owner, data access, policy and receipts remain unresolved. No native Studio session or contract qualification executed; local guidance references owner tooling only. Language parameters are not a translation of the fixture. No native World activation, global records, IK adoption or active DaaT connection.

## Immutable candidate decision

Checkpoint pack SHA-256: f27f1076a2e05fb032bd449fa0215e0c2e04c11a6fa5b55bfe296ec0f1c1c953.
Revised pack SHA-256: 93ceaba476da58f05a18cedb1295656ba79a0f8bee657e1bdc154650cc3e407a.
Checkpoint bindings SHA-256: 9e7f3d9004a7ee507415012163c0d504629337866f6247e07cf6299a43c2a410.
Revised bindings SHA-256: 5626ebfe7e9349e2bb6bc8f72b53795815af46508ae120984d000f5b045eb293.

Same reserved version, changed bytes, not an admitted immutable release. Maintainer review and reconciliation of ledger/version/pins required before replacement. Frozen indices, shared core/schemas/tests and all unrelated directory contents preserved. See validation-evidence.json for file-by-file comparison and executed evidence.
