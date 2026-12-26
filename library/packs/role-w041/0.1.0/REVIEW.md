# R041 revised-candidate evidence and admission review

**Status:** candidate_design_only; local fixture tests passed. Not admitted, not owner-qualified, not deployed. Maintainer review required before replacing the checkpoint; same pack ID/version now has different bytes.

## Source and rights verification (2026-12-23 capture)

- Frozen upstream index: `b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f`.
- Frozen ecosystem catalogue: `e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783`.
- W041: kOA-Workflow_Code_snapshot.zip/data/roles/W041.json, `b95551ad597a9c4657a4dc5a22529722c6c8a9f20f45f5f63e2970e20e3c7c9b`; matched index and actual member bytes, all six decision/pattern/actor/guard/prerequisite mappings, M38 exception, original success measure and privacy boundary.
- Verified supporting W035, W074, W076 member bytes and indexed references; consulted role records. They are documented analogies, not exact upstream identity or mandate.
- Verified every pinned catalogue evidence member and whole owner archive for kOA-Workflow, Kontexte, Orgo, Konnaxion, KeyFlow and Kor (see source_verification in replay.json, including every locator and hash). Consulted kOA-Workflow README, docs/roles.md and docs/contract.md; Kontexte frame index and universal frame; Orgo README/owner instructions/v3 workflow contract; Konnaxion owner instructions/README; KeyFlow and Kor owner instructions and README; Kor total delivery contract. The actual `transport-commande` index entry is a candidate frame analogy.
- All captured owner adoption fields are null. No supported bilateral access-notice resolver, booking operation, grant, receipt validation, versioned publication contract or IK profile adoption is established for this composition. Do not infer API availability from source descriptions.
- Source references are for this private design review. No upstream corpus redistribution/license, authority, or real-world fact is asserted. All business records and times are fictional; no live public research, driver details, real credentials, network call, owner effect or actual publication. Public-source candidates were not needed for this assignment. Source licenses/actual rights and applicable policies remain owner/domain review items.

## Changes from the implementation checkpoint

| Artifact | Checkpoint SHA-256 | Revised SHA-256 |
|---|---|---|
| pack.json | 341dee062140645f865b8fcd64316b87eeeffadf11a81e18fdd4deb9b8d0b08b | 8506044c1981574e3b35b61418784acedababdcb1d50f3d801034e13966e3006 |
| bindings.json | c9a579402af0d416a962b80b664e063f7b910b14c1631ea130fee58f72f5e8fe | c6c355a4585c589df217d3c20b6a8d0074ff8f9076cf9410b0716754fef4b409 |

Audited initial single-model, generic-token candidate. Replaced token-only rehearsal with three distinct case scopes and timestamped domain evidence, calculated full slots and receipt lag, retained historical/independent evidence through scoped interruptions, tested withdrawal/refusal, and added a distinct access-only city model rather than duplicate the private booking model. Clarified role analogies, privacy allowlist, optional Kontexte reference versus necessary owner handoffs, candidate recipes and owner gaps. Kept stable original local role and step IDs and frozen source pins. New city model uses separate local step IDs; not a native World. All pack and overlay request digests updated. No shared changes proposed beyond the maintainer's normal immutable-version admission procedure.

## Executed tests against the extracted consolidated checkpoint

| Check | Result |
|---|---|
| python -m orkestra validate | PASS — 143 packs, 143 overlays, 401 retained refs, 55 components |
| python -m unittest discover -s tests -v | PASS — 42 tests |
| node --test tests/launchpad.test.js | PASS — 5 tests |
| python library/packs/role-w041/0.1.0/check_replay.py | PASS — 7 test methods (with many per-case/subtest assertions); 3 main rehearsals + city candidate projection |
| python -m orkestra preview library/packs/role-w041/0.1.0/composition.json | PASS — exact pinned candidate |
| python -m orkestra assembly library/packs/role-w041/0.1.0/assembly.json | PASS — planner produced two isolated scopes and blocked required native handoffs |
| workstreams/integration/role-admission/verify_roles.py SMARTDUMP | PASS — shared source-graph verifier, including revised R041 |
| assembly isolation and negative pin/scope checks | PASS — rejected tampered pack digest, tampered binding digest and duplicate scope; no native effect, permission, importability or cross-scope access |

Assembly fingerprint: `f3341787f53ff594f936d60ac4e806fbd4055cc9ba389bbb8ab6b3b7e373f6d6`.
Scope market-private: owner-handoff unresolved. Scope pantry-private: city-notice-handoff and owner-handoff unresolved. The planner passing is not a successful handoff. No live service, owner-native replay, deployment, domain acceptance or rights certification was attempted.

## Remaining review

The checker is a bounded local test of fixed synthetic evidence and declared timing/identity constraints. It is not a booking executor, a general workflow engine, an authentication mechanism or proof of authentic evidence. Exact notice issue semantics, carrier receipts and minimum necessary permissions need city/app/transport owners' approved scope, signed/adopted contracts and independent tests. Domain reviewer must evaluate the variant analogy and assumed staffing durations. All actual owner assignments, publication, corrections and revocation remain out of scope. The expanded SmartDump satisfies source evidence needs for local review; live source access/authorization must be requested separately if native implementation is later required.

Artifact inventory: 2 models, 2 recipes, 4 scenarios (3 full role rehearsals plus 1 city-only analogue), 4 fictional dossiers, 4 unique actor roles, 5 capability bindings. `digest-changes.json` records each file's prior and revised digest; it excludes its own self-referential digest.
