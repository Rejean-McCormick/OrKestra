# R042 — Revised-candidate implementation evidence

**Status:** candidate_design_only. Locally tested against the consolidated checkpoint; not admitted, owner-qualified or deployed. Changed bytes at the same reserved version require explicit maintainer review and a successor version if an immutable prior candidate has been admitted.

## Source, owner evidence and rights

- Frozen source index SHA-256: `b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f`.
- Frozen ecosystem catalogue SHA-256: `e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783`.
- Exact W042 file kOA-Workflow_Code_snapshot.zip/data/roles/W042.json SHA-256: `59d7e729c4f02315886879d433be9cb5f5e6706ff312a3bf8a36ed6d79512c3a`, matched original SmartDump file and upstream index. Source D01–D05 pattern, role, guard and prerequisite mapping verified; M43 interruption before D05, recovery, proof, measure and privacy boundary preserved. Local steps are not native IDs.
- W044 Shelf stocker file SHA-256 `5c273fe251deb87c0853451193d59eafd0fa9164fbe162253348347508089543`; W076 Shipping and receiving clerk file SHA-256 `dbc2e942fa0fdab4b8ff7f1ffde82dc36ad4f5ae848e9f086662a0bbec08b92f`. Both match the retained index. Their physical-location and item-specific handoff analogies support the W042 branch associate; no exact branch associate focal W ID or mandate asserted.
- Verified complete archive digest and every pinned evidence member for kOA-Workflow, Kontexte, Orgo, KeyFlow and Kor from the 2026-12-23 SmartDump. All listed member locators/hashes and adoption status are in replay.json source_verification. Owner source instructions/readmes and relevant contracts reviewed against this same capture.
- Workflow: docs/roles.md and docs/contract.md distinguish source authored role routes and exercises from real rights; standalone Studio and role plan/session are owner paths. Kontexte: the exact stock-et-commande indexed frame (insufficient stock / missing invitations) and reusable role/mission documentation were inspected; reference analogy only.
- Orgo: docs/Technical-Reference/v3/3-Orgo v3 - Task Case and Workflow Contract.md places canonical Case/Task mutation in organization-scoped Work, resolved actor/authorization context and versioned simulation; external operations use independent receipts and idempotency. This does not specify an adopted inventory/retail-hold or checkout contract. KeyFlow README describes local form preview; Kor README/total delivery contract describes owner-filtered authorized projection, not authority to read or collect customer orders.
- No source adoption, owner grant, real shopper identity, authoritative inventory resolver, reservation/checkout transaction contract, or exact IK profile established. Missing contract is unresolved, not permission to invent one. Source scope is partial; no live availability implied.
- All scenario data and identifiers are fictional. Source decisions, labels and pointers are retained for private design review, with no downstream license or public redistribution grant asserted. No live public factual claims or research were needed; role/rights and domain review remain open. No sensitive real data, native effect, owner changes, actual sale/loan, or publication performed.

## Checkpoint changes

| Artifact | Checkpoint SHA-256 | Revised SHA-256 |
|---|---|---|
| pack.json | dfa27599d97e33aa0c0ba6494b3f583b6321cefac84f05a74138b093188e9744 | b7fa5a58ae056022fa3b99bcc23fca883bd0b5a00093dee871d03cace3132de5 |
| bindings.json | 8f7130fb80eb06deb20a152320b3127a47b88927de5c9db5ba883f7a3bd5d322 | 45d3aa9b7ef031b683c8be8ea134eaf3ac8e54575b5c2c4dc810685c00a0d9a1 |

The prior candidate had a single model, two recipes repeating the same model, generic token-level replay and no concrete stock, reservation or collection validation. This revision preserves its focal actor/role IDs and original step mapping while replacing generic evidence with physical pair verification, explicit time-scoped hold and notice revisions, granted versus refused recovery, refusal/release distinct from collection, corrected carton/location, pre-travel agreement and one receipt. Added a dedicated scoped pickup-desk model, a bounded reference relation and separate Orgo handoff proposal, a nested allowlist projection, distinct organization fixtures, a source-verified actor analogy and optional Kontexte reference. Reproducible assembly check added. No native inventory or workflow executor, form engine or global records created.

## Executed checks

| Test | Actual result |
|---|---|
| python -m orkestra validate | PASS — 143 packs / 143 binding overlays, 401 refs, 55 components |
| python -m unittest discover -s tests -v | PASS — 42 tests |
| node --test tests/launchpad.test.js | PASS — 5 tests |
| python library/packs/role-w042/0.1.0/check_replay.py | PASS — 8 test methods, many per-case assertions; 3 full scenarios and dedicated scoped pickup analogue |
| python library/packs/role-w042/0.1.0/check_assembly.py | PASS — 3 methods, including 2 tamper subtests and one duplicate-scope rejection |
| python -m orkestra preview library/packs/role-w042/0.1.0/composition.json | PASS — exact pinned preview |
| python -m orkestra assembly library/packs/role-w042/0.1.0/assembly.json | PASS — isolated, blocked native handoffs |
| python workstreams/integration/role-admission/verify_roles.py SMARTDUMP | PASS — full source mapping including R042 |

Assembly fingerprint: `211e1bde3d16817a9d50affec78e5a1f2c1816c5ebaadadf40c9e31ba2b0d52b`.
skate-shop: owner-handoff blocked; gear-library: owner-handoff and desk-owner-handoff blocked. No permission, native import, effect or cross-scope data access. A successful plan is not an owner operation.

The three fictional main rehearsals each record one visit after the first delivered notice, one collection receipt and zero active holds (original has no release; transfer and correction each have one separately released historical hold). Fixture tests reject locator-only proof, mismatching sides, wrong branch/organization/case/actor/version/guard, stale or refused extension, missing or wrong release/recheck, reused old code after refusal, wrong/undelivered notice, early/extra visit, expired or wrong-carton collection, double receipt and residual active hold. Privacy tests suppress top-level and nested contact data.

## Limits and admission

Fixture checks validate declared local records and their expected sequence, not authenticated owner evidence, a live stock count, real reservation concurrency or transaction/notification delivery. The projection assumes a current fixture hold presented by an owner port; a real resolver must independently validate its identity, revision, policy, expiry, and prior collection and idempotency. Actual branch change, replacement, release and checkout require the appropriate inventory/retail/lending owner, scoped permission and genuine receipts, and Orgo coordination only with an adopted interface. Domain review of fictional adaptations, licensing/rights review, receipt/notification policy and real owner qualification remain open. No native Workflow Studio replay, service or deployment was attempted.

Inventory: 2 models, 2 recipes, 4 scenarios (3 complete role rehearsals plus 1 pickup-only analogue), 4 fictional dossiers, 2 unique modeled actor roles, 5 capability bindings. The shopper/member is an external scenario participant; not an invented native role. R041 and all sibling work remain unchanged from the supplied checkpoint in this isolated working copy. digest-changes.json records original and revised file digests, excluding its own digest.
