# R027 candidate review

## Disposition
Revised design candidate for role-w027@0.1.0, not admitted immutable bytes. Generic checkpoint scenario and proof descriptions audited against exact source. Replaced with concrete notification-only receipt and counter evidence, queue records, exact same-event correlation, batch and stale preview, individual suppression, private clarification, bounded observation and acknowledgment artifacts. Earlier contributions neither modified nor merged. Maintainer review required before replacement.

## Sources and rights
- W027 source member exact hash 9bca99b987c7f4164426f6e29f1318a60c9dc0cd6ef6e91256fb549b59faa90b; six native decisions/seven distinct pattern IDs including M14, source guards and dependencies verified. W036/W076/W058/W007 role references are explicit analogies.
- Both frozen indices preserved and verified. 401 upstream refs (196 unique archive members); all 55 observed owners and 62 selected evidence files verified against expanded SmartDump. All catalogue evidence for eight relevant owners consulted and matched; Orgo and Kor included because source stations name them. Source-verification.json contains exact archive/member hashes and supplementary docs; no adopted contracts.
- No actual public-source claims, external source records, owner source redistribution, product names, clinical or customer data. All concrete artifacts newly authored fictional data. Byte verification establishes identity of references only; rights, authority, current facts and clinical/operational applicability unqualified.

## Executed tests
| Check | Actual result |
|---|---|
| python -m orkestra validate | PASS; 143 packs and 143 overlays, 401 refs, 55 components |
| python -m unittest discover -s tests -v | PASS; 42/42 |
| node --test tests/launchpad.test.js | PASS; 5/5 |
| python tools/verify_upstream.py SMARTDUMP | PASS; 401 refs, 196 unique files, no mismatches |
| python tools/verify_ecosystem.py SMARTDUMP | PASS; 55 owners, 62 evidence files, no mismatches |
| python library/packs/role-w027/0.1.0/check_replay.py | PASS; 3 positive scenarios, 90 deliberate rejection checks; zero additional same-collection alerts per 15–30 simulated observation window, one unrelated delivery and one acknowledged fictional private clarification per case |
| python -m orkestra preview library/packs/role-w027/0.1.0/composition.json | PASS; candidate-only, not native-importable |
| python -m orkestra assembly library/packs/role-w027/0.1.0/assembly.json | PASS as offline preview; 2 independent scopes BLOCKED by required Orgo proposal; optional Kor proposal unresolved, no owner approval/native effect/cross-scope access |
| Modified pack / overlay digest | PASS; each rejected with CLI exit 2 |
| Scope | PASS; 1,769 baseline files outside reserved directory unchanged; both frozen indices preserved |

Full observed outputs in test-results.json. Native Workflow Studio and actual notification/clinical owners not executed. Checker is a static fictional evidence inspector, not a live queue, messaging, policy, identity, workflow or pharmacy engine. Actual service behavior, delivery telemetry, clinical safety/validity, long-term post-correction observation and owner qualification not tested.

## Raw-byte digest comparison
| Artifact | Checkpoint SHA-256 | Revised SHA-256 |
|---|---|---|
| pack.json | 57b25a992145451cb98924a51edcb8d4cf0fa139959cafe28f797e5dac4db231 | 26027babdd27d29c56c132f6ee078153c1978cfa43719a3694035583e7242ccc |
| bindings.json | 6035a2c05e9e1076920ddc92ba5ec58b8526505a18d0baba3f649e9b622e3dda | 8c9a93bc5106f85a28af2495e378ee2027eddf63214659545e5c50c03bf87e7e |
| replay.json | ffdee9a2ce04b0de1ee81ecb0820814e1689f480a30a0709743aaa0c857c713d | c2aa29bb5b0859d31a7f54021fc0519129f6ee3f7a0bd905de8dd9c9dac50068 |

Complete file-level changes in digest-changes.json (manifest excludes itself). Revised pack and binding pins in composition and assembly.

## Authority / privacy gaps
- Required Orgo notification-review proposal unresolved: exact owner interface and adoption, scope-aware identity/local policy, event correlation and current queue revision, individual suppression semantics, runtime concurrency/freshness and receipt verification remain unqualified. No state or queue change, actual customer send or real collection.
- Kor optional customer-filtered surface remains blocked/unqualified, Konfid app-local policy authoritative and production bridge unresolved. Klinik and Pathos intentionally omitted as dependencies because this is notification-only, no clinical data. Mediatheque evidence custody reviewed but unnecessary and unqualified. No actual publication, cross-Universe connection, IK adoption or DaaT.
- Original and unrelated receipt/raw-alert references remain unchanged; earlier stale proof retained as history; only repeated alert updated in synthetic queue. A different same-collection alert ID or repeated delivery occurrence is counted in negative observation tests. One unrelated delivery in the authored log shows intended selective semantics, not proof of operational reliability.
- Reminder log accepts only scoped notification record fields; customer view only own receipt/status with explicit same-scope fixture permission. No product or personal information. Fixture principals, acceptance flags and hashes are not live authentication or receipt authority. All packaged files are fictional engineering review data, not deployed segregation. Scope reuse with same P83 label tested.
- Cross-pack combinations remain proposals; no earlier pack admission or owner agreement assumed. No shared schema/core changes.
