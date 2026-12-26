# R067 assignment review — 2026-12-23

**Revised local candidate only; not admitted, owner-qualified or deployed.**

## Audit and changes

Checkpoint had source graph, three correctly sourced decision actors, two recipes, three abstract scenarios, three dossiers and generic token checker. It lacked concrete slot overlap, independently accepted host designation, withdrawal/reconfirmation, room-specific admission/departure, actual fixture metric, report metadata/receipt binding, and negative credential-field tests. The revision uses three distinct fictional organizations and interruptions (same-window replacement, changed booking and window, undesignated substitute refusal), explicitly preserves D01/D02 when the slot is unchanged, and revises only the affected branch when timing changes. It records separate facility designation, host/centre/visitor acceptance, host admission observation, exact attendance and report metadata digest, and report receipt. The fourth dossier separates receipt from coverage. Kontexte becomes optional; Kor is an optional source-station reference; Orgo remains required unresolved; KeyFlow omitted. No earlier revised pack merged.

## Verified sources and rights

- W067: 412df293a4a7da4a7936629e63d7a927fff49eff077ff34e6e168247b837f913.
- W069 Building superintendent: e14605a837040c4f8cdeb14ee6292d63cbe8cc79c18070614df3f242a2a6e7cc.
- W085 Event coordinator: 76411b3fcf4feff8d1f4ae12c3eb35a913db9b730c67cce354ebebaf175a89ca.
- W072 Delivery courier: e6e5e75014356435e8710272445bd982ebf0cc3cea0a96c93c71f6185924978f.
- Related W062 Construction foreperson: cbefa3116bfe815185b534a973ffe04d19b18389c475ed8038206e29c79690ee.
- Frozen upstream index: b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f.
- Frozen ecosystem catalogue: e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783.

All six W067 source decision IDs, patterns, actors, guards, places and prerequisites verified, as well as M11 exception before D05, its owner, recovery/proof, measure and scope boundary. W067 origins empty; W069/W085/W072 are analogies rather than exact standalone W role matches or mandates. Kontexte salle-a-configurer exists as a room-preparation frame; not an actual access procedure. Consulted relevant owner instructions, source docs and pinned evidence:
- kOA-Workflow docs/roles.md: d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6.
- Kontexte docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md: 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854.
- Kontexte docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md: e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9.
- Orgo README.md: 43b5050baa59d0a1068a43843bfa0e7e5065eded22b2158d142739ab37cc80cc.
- Kor README.md: e9f5d638665360c81a18385f550b9a5806588f1a2736f906fde351c92323761f.
- KeyFlow README.md: 0d1442e3e0de42a36d7951e96424be25d7ee1bb3f48844f807ba7bd529c806fe.

All four dossiers fictional/not_applicable. No real people, hosts, rooms, appointments, credentials, reports, private site info, safety findings or live approvals. Source mapping reference-only for private design review; byte verification is not source factual verification, license evidence, owner adoption or permission. Rights review required before release.

## Executed validations

| Check | Result |
|---|---|
| tools/verify_upstream.py with expanded SmartDump | PASS: 401 references, 196 unique files, zero mismatches |
| tools/verify_ecosystem.py with expanded SmartDump | PASS: 55 components, 62 evidence files, zero mismatches |
| W067 source coverage and boundary | PASS: six decisions, M11 exception, all three actors and exact measure |
| python -m orkestra validate | PASS: 143 packs and 143 overlays |
| python -m unittest discover -s tests -v | PASS: 42 tests |
| node --test tests/launchpad.test.js | PASS: 5 tests |
| check_replay.py | PASS: 3,957 assertion evaluations including expected-negative paths; 59 mutation rejections across three cases |
| python -m orkestra preview library/packs/role-w067/0.1.0/composition.json | PASS: exact pack pin, candidate-only, native_importable=false |
| python -m orkestra assembly library/packs/role-w067/0.1.0/assembly.json | PASS: exact pack and overlay pins; both scopes required owner-handoff blocked |
| Negative composition/assembly pack and overlay digests | PASS: all three incorrect pins rejected |
| Two-context assembly scope/effect policy assertions | PASS: no grant, native effect, import, approval or cross-scope access |

Original 6 minutes from latest accepted and original scheduled start; transfer 4 minutes from newly accepted start, 54 from original; correction 9 from both. Held-state admission is unknown, never an implied zero or completed visit. All results fictional; receipt only, no technical acceptance. Preview fingerprint: 2ab99cacfd3d39f126715dbf173b15bccd771109aa630ee7d3ed6852a36f961d. Assembly fingerprint: da1accb627a6ca7c6de54ad857c89e407827c4596201e140063a2c99b459b194.

## Gaps and limits

Read-only finite fixture assertions; not native execution, actual appointment scheduling, electrical inspection, work instruction or safety decision, authentication, cryptographic signer verification, universal credential detection, access controller or data-transfer authorization. Entry credentials are excluded; synthetic field allowlists and exact report metadata are exercised with harmless rejected-field markers, not a general sanitizer. Determine real facility booking/host authority, actual host/recipient identity, precise permissions, owner-approved access procedure, current supported Orgo/Kor interface and policy, exact real admission and report custody/receipt separately. KeyFlow not needed yet, no duplicate form engine. No real report generated; canonical JSON digest is fixture metadata integrity comparison only, not proof of report truth or signer authority. No owner Studio session/import or native qualification tests. Language parameters not translated artifacts. No IK adoption, active DaaT connection or World activation.

## Immutable candidate decision

Checkpoint pack SHA-256: 520fa6446757d8afa433e3d75ba3213bb80a730d4133a8599405b6f0d9d54a69.
Revised pack SHA-256: 4a7469f4e90edefed80fcb8a8b42b1c889d11e60749b7925dadbf841319d53e4.
Checkpoint bindings SHA-256: dd19dec2c155d7d446f7594e6d42e7ce134e228198f319c03ac7ac58c3d47946.
Revised bindings SHA-256: 3cfc1c21661e225e9655ea81791920fed78da34b1f98425a09b52d10f68f1858.

Same reserved version, changed bytes, not an admitted immutable version. Maintainer must review replacement/version and repin ledger. Frozen indices, shared core and tests, unrelated namespaces preserved. File-by-file comparison and check evidence in validation-evidence.json.
