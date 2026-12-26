# R097 — Review and evidence ledger

**Status:** locally implemented and tested fictional candidate; immutable admission, native interoperability, owner qualification and deployment not established. Revised bytes retain the draft version 0.1.0 for review, not an admitted replacement.

## Pins verified against the supplied baseline and SmartDump

| Item | SHA-256 |
|---|---|
| library/upstream/index.json | b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f |
| library/ecosystem/catalog.json | e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783 |
| Expanded 55-repository SmartDump ZIP | d3ed7545efe9d3caf6f46755e1acaa8d8bb6f474fc60beefcd333f1b0d73f526 |
| kOA-Workflow_Code_snapshot.zip | 3a890166f25207e3c912606d6dd4ca2f99036948073aa6a0e8bebb953ed687eb |
| data/roles/W097.json | 656b88c04b6b85d3f4d62eec3e2daf3736a847b7c39b916a78dc77155a9ae768 |
| data/patterns.json | af27348ad470befa2ff4dd4e3936b1bb890ea7d630b3be86078d460bdfe49334 |
| data/roles/W051.json | 23194fa1dff458f57bc828305d725778b14bf69cbe6ac13fbe55afdb9d5f98dd |
| data/roles/W086.json | 8eeefd693e4d297d41e16950bec8396b02700140a0fff76a2b0dbcba21332c71 |
| data/cases.json (case:ksm-news-evidence) | b66c412442a6e59901d215332b8cfec128d77869fd5ae588f392132b73be06c4 |

All six source decisions, prerequisites, original guards, named actors, and M51 recovery were verified against W097 and the frozen pattern registry. W051 and W086 are explicit analogies, not identical role identities. Related archival case is solely a historical analogy. Capture date 2026-12-23 is not live status.

## Verified owner sources and boundaries

File-byte evidence (archive pins and all six catalogue evidence entries verified in the SmartDump). Every adopted_contract is null in this capture. Observed local contracts do not qualify cross-product adoption.

| Owner / candidate capability | Archive SHA-256 | Source and evidence SHA-256 |
|---|---|---|
| kOA-Workflow / koa-workflow.role-rehearsal | 3a890166f25207e3c912606d6dd4ca2f99036948073aa6a0e8bebb953ed687eb | docs/roles.md — d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6; docs/contract.md — 58346703a6a81f974dad0799c3a46bcf9e4e104a324951d238206573ec823e79 |
| Kontexte / kontexte.mission-frames | c55ee91b4170f4e769d3f9cdffaac5157dbbc9503d5b8868e1a5c220b06f06b8 | docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md — 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854; docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md — e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 |
| Mediatheque / mediatheque.evidence-custody | 0699a16a3a55023af540f4bfe2b8f0638ffc9380e6844777b1079485cae1fc1d | README.md — 985c98fae169eb68d6788958501435ade478cebb2b2645298bd79c8fc72a8990; docs/25_source_authority.md — 806b21649a36811b1b4bda53566869c41e595b2a1bf81d5ac7596fdbcf52fedc; docs/26_encyk_source_handoff_v2.md — a5f647efffc778adda5b8ed208822922512082f90e9afb4c949bd0cebac9681b |
| Spek / spek.editorial-recipes | 85f2abad51c587a2c100585f588d8141339668d1eabc2cf853ccae99479316a9 | docs/POINT_ENTREE_REGISTRES_SPEK.md — c046bf3753999b947a050a8729646a5bc4d3e05c8020e564926ffa24d0b9f785; docs/CONTRACTS.md — a2029233a5cf41ad6b9bb4345c642278cd51596b2d91f3a88e109f774d5d3b72 |
| Konfid / konfid.policy-binding | 617acf5fc20110fd876cb3f655aa392e59af5a65e700f682dac0f013872944da | docs/BRANCH08_POLICY_BRIDGE.md — c1d599a6fa5874a5b205e61b88618c422abe859e5ce9d4e8439c35647d636825 |

- Workflow: native exercise contract 1.1 observed, not an OrKestra import contract. Standalone Studio present, not invoked. Workflow retains native execution and pattern meaning.
- Kontexte: notice-ambigue verified in the existing frame index; no adopted exact frame-to-role route or native assignment profile.
- Mediatheque: engine 0.5.1 observed; version 2.0.0 local Encyk source handoff candidate is not a signed adoption for this workflow. Source snapshots/representations differ from semantics, committee approval and reader permissions. Required native handoff profile/digest, scoped actor permissions, accepted evidence format and receipt remain unresolved.
- Konfid: Branch 08 reports SPEC_DECISION_REQUIRED; distinct producer/consumer raw policy envelopes do not establish a common supported transport, consent or grants. Owner policy is authoritative.
- Spek: v0.8.0a1 observed; local experimental layouts do not establish Framework handoff, meeting approval or epistemic arbitration. Editorial capability omitted intentionally as not materially necessary.
- All actual native OrKestra contract versions/digests remain null/unresolved. No driver, endpoint, operational authorization, external connectivity or source rights were inferred. No DaaT connection or IK profile requested.

## Implementation decisions and limitations

The checkpoint had source mapping and a declarative token replay but no concrete record access exercise. This revision implements an in-memory fictional archive, immutable record hashes, exact current motion and reviewed prior revision, independent sample access, a deliberately vulnerable obsolete shortcut, scoped revocation and verified recovery, an approved-only date index, and restricted result projection. The old shortcut's pre-recovery leak is intentional and synthetic only; no reader's actual archive is touched. Generic denial does not reveal whether a requested record exists. Three fictional contexts deliberately reuse IDs to exercise scope isolation. The index refuses ambiguity for duplicate date within the same scope; a real committee with more than one meeting on a date needs an owner-reviewed non-leaking disambiguation policy. This is not a secure storage product, real signature verification, permission engine, or a production authorization test. Fixture permits and receipts are synthetic, not native or transferable. No real people, live factual claims or source publication. Owner source labels and evidence paths are reference-only, not a declaration of redistribution rights.

The local checker now uses standard-library hashlib, datetime, time and sys in addition to json/pathlib for exact pins, ISO dates, measured local search and CLI selection. The existing I001 checker-admission policy pins earlier checker bytes and restricts imports. New checker requires maintainer inspection and explicit digest/import-policy review; no I001 bypass or shared changes are included. Earlier contributions not applied. Integration gates not rerun.

## Executed tests (isolated checkpoint + only R097 edits)

| Check | Result |
|---|---|
| python library/packs/role-w097/0.1.0/check_replay.py | PASS — 179 assertions/check groups across 3 scenarios; graph, provenance and scope, exact motion/room, revision correction, sample reader/reviewer access, old shortcut leak/revocation, denied direct/bookmark/search, index tamper, projection and cross-scope isolation |
| checker --scenario original / transfer / correction | PASS — each final D, exact approved room, one result, generic old-link denial, reviewer retains C |
| checker --lookup each scenario 2027-05-10 | PASS — date-only actual machine lookup, original 79,848 ns, transfer 143,743 ns, correction 69,603 ns in one observed run; not benchmarks or human times |
| python -m orkestra validate | PASS — 143 packs, 143 bindings, 401 upstream refs, 55 ecosystem components, offline schema/semantic checks only |
| python -m unittest discover -s tests -v | PASS — 42 tests |
| node --test tests/launchpad.test.js | PASS — 5 tests |
| python -m orkestra preview library/packs/role-w097/0.1.0/composition.json | PASS — candidate-only exact pack pin |
| python -m orkestra assembly library/packs/role-w097/0.1.0/assembly.json | PASS — two separate scopes, owner-handoff required and blocked in both, no owner approval/native import/native effect/cross-scope access; fingerprint 3a8bc20a0d7bca47b9852a0ad51524757aec88518f601b89dd2682bfdf5fcf7a |
| assembly with first bindings_sha256 replaced by 64 zeroes (temporary request outside repository) | PASS — rejected, exit 2, Missing pack/binding overlay or digest mismatch |
| tools/verify_roles.py source coverage check against supplied source archive | PASS — R097 six decisions/three scenarios, source-mapped candidate, native qualification unresolved |

Human task timing procedure in README; fictional 25/34/41 s are not measurements. Shared tests are regression checks, not owner acceptance.

## Immutable digest changes

| Artifact | Checkpoint SHA-256 | Revised SHA-256 |
|---|---|---|
| pack.json | d2f675910c25f7ac22af20822844f5bf165728e3ac6c6efbd4f2a03a4f26722b | acb6be7c157ff302ddeef6779b818402e11e6e3ce8f6c0bc91c9bff5775443aa |
| bindings.json | 34cbbd457c960c751a364513edce745c6e9d9d3daa5ae424d1099bbd78fc2388 | 3300d5d2d4784a6cdcf1b5bc6b1024613d00258168cbd0c22e11fb04c977f84c |
| check_replay.py | 9b74d58d650d14c2a337f27fb6af51d74e5f75b85d7b1cf6a9dd72fb3e5d1a43 | 27bcead907af4eea10fea07d800cc8419a54264e1b0300eb4c8ba4809d82fcf5 |

Maintainer review of all revised namespace bytes is required before replacement. The exact composition and assembly requests track the revised pins, not the checkpoint's admitted identity. No shared schema or index modification proposed beyond future review of specific checker admission.
