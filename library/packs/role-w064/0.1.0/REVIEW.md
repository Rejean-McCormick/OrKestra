# R064 assignment review — 2026-12-23

**Revised local candidate only; not admitted, owner-qualified or deployed.**

## Audit and changes

Initial checkpoint included the exact decision mapping, a model, two recipes, three scenarios, three dossiers and a generic token/scope checker. Adapted actions reused original labels and had no realistic document inventory, task list, effective-date/sign-off linkage, complete recheck or issue-specific recipient receipt. The revision makes the three scenarios concretely different; preserves original and rejected records as history; retains the approved scope; verifies the complete corrected record before candidate issue-only clearance; and computes hours to acknowledged receipt. A fourth fictional dossier covers separate clearance/receipt authority. Kontexte becomes optional, Konnaxion city receipt is required/unresolved because D06 names its received-files station, and Médiathèque evidence custody is optional/unresolved. KeyFlow remains unbound. No prior R061–R063 was merged during this isolated assignment.

## Verified sources and rights

- W064: 4d6695a761dd5091acfe1133866883716bb2c18797a28a6a2d659c03787103e4.
- Exact foreperson focal W062: cbefa3116bfe815185b534a973ffe04d19b18389c475ed8038206e29c79690ee.
- Related W063: 1e19207493b7be149cd1551b3b64811f8d1dbbdce9bb16b06e26d1bcc9bb8972.
- Analogous W035: 1c3dac8514f85f56e30e8aaeeede78482b43e6b24429af89852a8759f01d8e1b.
- Related W061: 9435e62aea728402cdceb6a93674a4397fe91c7ef5f9cd85bbf808255469e804.
- Related W065: 59891dea105f774c0dfd8f52a19487a448cff4cd74670a262ffb7bbed3d48be0.
- Frozen upstream index: b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f.
- Frozen ecosystem catalogue: e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783.

All W064 six decision IDs, patterns, actors, source places, guards, prerequisites, M04 exception before D05, privacy boundary and metric verified against actual source. All three source decision actors mapped; W035/W063 analogies not exact mandates. Read source role/index and owner Studio/contract docs and consulted relevant owner evidence/instructions. Actual archive/evidence checks include:
- kOA-Workflow docs/roles.md: d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6.
- Kontexte docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md: 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854.
- Kontexte docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md: e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9.
- Orgo README.md: 43b5050baa59d0a1068a43843bfa0e7e5065eded22b2158d142739ab37cc80cc.
- KeyFlow README.md: 0d1442e3e0de42a36d7951e96424be25d7ee1bb3f48844f807ba7bd529c806fe.
- Médiathèque README.md: 985c98fae169eb68d6788958501435ade478cebb2b2645298bd79c8fc72a8990.
- Konnaxion README.md: a0638151b1ae8073e6ebccc16b0edad2e3eeb94b1255e961b4d62587423b966a.

Capture is partial; exact bytes are source evidence, not proof of licensing, authentic decisions, active adoption or deployment. All dossiers fictional/not_applicable; no actual private records or public facts, drawings or source corpus reproduced. Brief source IDs/labels are reference-only for private design review. Maintainer must review rights prior to release.

## Executed validations

| Check | Result |
|---|---|
| tools/verify_upstream.py with expanded SmartDump | PASS: 401 references, 196 unique files, zero mismatches |
| tools/verify_ecosystem.py with expanded SmartDump | PASS: 55 components, 62 evidence files, zero mismatches |
| Source W064 D/M/guard/actor/place/prerequisites, exception, scope boundary, measure | PASS: all six decisions and M04 |
| python -m orkestra validate | PASS: 143 packs and 143 overlays |
| python -m unittest discover -s tests -v | PASS: 42 tests |
| node --test tests/launchpad.test.js | PASS: 5 tests |
| check_replay.py (opt-in) | PASS: 368 checks across three fictional scenarios; 3/4.5/5.5 hours; reopening pending and no publication for every scenario |
| python -m orkestra preview library/packs/role-w064/0.1.0/composition.json | PASS: exact pack digest, candidate-only, native_importable=false |
| python -m orkestra assembly library/packs/role-w064/0.1.0/assembly.json | PASS: exact pack and overlay digests; both contexts blocked, owner-handoff/city-receipt required; evidence-custody optional unresolved |
| Negative composition digest, pack digest and overlay digest | PASS: all three rejected |
| Two-context assembly scope/effect assertions | PASS: no actual grant, effects, import, approval or cross-scope access |

Preview fingerprint: 6be1cce41d4c7e09304fce1738b32f848a7d64129f39df06f72340e6e490b22e.
Assembly fingerprint: ceb8a200429b6108eaf67f81f2c6a8a42334ecbfc8997cf47711fb576cb31b20.

## Limits

Finite read-only synthetic verifier; not actual inspection, signature validation, generalized input/ACL engine, native workflow execution, safety decision, database write, permission, publication or reopening. The proposed package's deterministic local JSON hash supports fixture integrity comparisons only. Rechecking all pages in the fixture is a documentary assertion, not technical inspection guidance. A separate valid owner decision is mandatory for actual reopening, publication or other task clearances. Owner contract, source/document custody, actual signatory authority, source authenticity, required task/evidence details, retention/revocation, real recipient identity/policy and real reopening conditions must be domain-reviewed independently. No owner Studio session executed, no native contract tests or qualification because adoption and authorization are absent. Locale parameters are not translated content. Konnaxion original city recipient and analogous nonmunicipal recipient owners require separately scoped contracts. No invented IK adoption, DaaT connection, World activation or cross-Universe native relationship.

## Immutable candidate decision

Checkpoint pack SHA-256: 898fcd9750a4f83187b375471df672098e7ec084450252d6b988a4a4a0d0af89.
Revised pack SHA-256: cc9448b0230f3be1c32c17dc79b912e5649d63446bcdf101be25db550fab60ce.
Checkpoint bindings SHA-256: 551afd8b0fd9f66883980130bec3be297cedcf3d175b54ea1e22ade6bfd2826d.
Revised bindings SHA-256: b330c9e7fef99814a5bcafea6ff576e2a6d4bd7ec73050300e397b97c7fc9d78.

Same reserved version, competing changed bytes. Maintainer must reconcile admission, version decision and repin requests/central ledger; do not silently replace an admitted revision. Frozen indices, core, shared tests, prior candidate archives and unrelated namespaces remain unchanged. See validation-evidence.json for file-by-file digest comparison.
