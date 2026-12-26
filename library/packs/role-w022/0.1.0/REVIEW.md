# R022 review — 2026-12-23

## Admission status

Revised **candidate_design_only**, tested offline. Reserved version 0.1.0 kept for branch review; changed bytes are not an immutable admitted version. Maintainer must decide explicit reconciliation or successor before replacement. R022 was developed against a fresh original checkpoint, with no R003/R007/R021 merge during isolated work. No actual patient information, clinical use, release, publication, notification, booking, authorization or owner effect.

## Review of checkpoint gaps

| Observed weakness | Revision |
|---|---|
| Generic tokens, same fixture scope | Three independent scope/referral records, assigned principals, specific raw-pinned receipt, intake acknowledgment, chosen contact and plan. Independent organizations reuse H62 without sharing records. |
| Named fallback mentioned but not modeled | Explicit local practice contact who accepts fictional missed-call follow-up; no invented lead W role or authority. |
| Recovery token only | Retired desk route withdrawn and replaced with current verified fictional extension token; D03 independent choice retained. |
| Transfer/correction mostly paraphrased | Missing intake acknowledgment at non-clinical counter; revoked callback permission and explicit fresh consent, preserving valid intake. |
| No concrete success measure | Calendar date arithmetic from receipt to exact patient read-back of desk, date and named fallback: 3 / 5 / 6 synthetic days, no count when unconfirmed. |
| Static projection | Exact scope/referral/plan/principal/audience fixture checks; minimized scheduling fields; restricted reason excluded, revoked/no-message permission prevents preview, neutral generic preview is not sent. |
| Generic native handoff | Orgo fictional scheduling proposal narrowly scoped, Klinik restricted record reference, Konfid policy reference, optional Kontexte; Pathos and Mediatheque excluded. |

## Source integrity and rights

Frozen upstream SHA-256: `b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f`.
Frozen ecosystem SHA-256: `e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783`.
W022 original SHA-256: `c93f2178e5ebf5ad103bdf58837dc5006859e67038eeabccca448d923ea1e4e4`.
Verified W022 D01–D05, guards, prerequisites, M04/M26/M07/M29/M37 and M38 interruption before D04. W007/W026/W028/W036 source-byte verification for limited analogies; no role identity or mandate inferred. Verified Kontexte messagers-en-mouvement entry.

All six suggested owners' catalogue evidence members and Orgo's source evidence were checked against the SmartDump, including both Kontexte locators; relevant owner instructions and supplemental source contracts are listed in source-verification.json. Source bytes identify captured material; no representation of live availability, rights, signature, adoption, qualification or authorization. No upstream software or corpus redistribution license asserted. No actual identifiers/phone numbers/contact details, diagnosis, referral reason or clinical record; all records, dates, labels and tokens fictional and non-dialable. No external source claims.

## Digests

| Artifact | Checkpoint SHA-256 | Revised SHA-256 |
|---|---|---|
| pack.json | `7441ba8e7bcfa54a63b1db0f1b93c14c53edd3d32b45972cce3585b23fa5c88f` | `8219dcd876ad2052b6a117ff363d1d3cf51559a18b09a09e1f08031a57b6b129` |
| bindings.json | `8f41e638192c8f226e628323f0d47031f20067d867bc789a19d8e41cc8311286` | `6374969cf701cbf458483e765e4c6edacbd0ba624fbde0ee6ec299db5d9bc333` |
| replay.json | `608e75f758dd8dfc4dff1c47b23f80398a5fd1fe8455cdb6e40f1d8e5cef845c` | `f6a6fe1f9bc2373b363542f2aa51993d63d04336097c029c75e1458df1ea41d2` |

Both requests pin exact candidate pack bytes; assembly pins revised overlay bytes. digest-changes.json lists all scoped files except itself. All 1769 original archive members outside this reserved namespace were compared byte-for-byte with the checkpoint, including both frozen indices; no shared file change or unrelated namespace change.

## Executed local validation

- Scoped fixture checker: PASS, 361 counted checks across three scenarios; receipt-to-confirmation dates yield 3, 5 and 6 fictional calendar days. No actual notification, booking or clinical result.
- All 14 fictional mock receipts, acknowledgments, callback choices and plans referenced and exact raw file-byte pins verified.
- `python -m orkestra validate`: PASS, 143 packs and 143 overlays, 401 upstream refs and 55 components.
- `python -m unittest discover -s tests -v`: PASS, 42 tests, original tests unchanged.
- `node --test tests/launchpad.test.js`: PASS, 5 tests.
- `python -m orkestra preview library/packs/role-w022/0.1.0/composition.json`: PASS, plan `e98f1e213e4a1afa2742027f38cd232d48a964fb48e834582e331cfe5c875793`, native_importable=false.
- `python -m orkestra assembly library/packs/role-w022/0.1.0/assembly.json`: PASS as blocked design plan, fingerprint `3240e30bd3b250958787c50cbef1999a72e344d6a170a0d5473f5b2350d9e201`; both contexts required callback-coordination-proposal unresolved, no owner approval, cross-scope data access or native effect.
- Exact wrong pack and binding pins: expected rejection, exit 2 each.
- Full upstream and ecosystem verifiers: PASS, no mismatches; byte identity only.
- Owner Studio session, actual booking desk verification, actual call/reply or booking, clinical qualification, owner policy adoption, actual Orgo/Klinik delivery: NOT RUN / unresolved.

## Limitations and next acceptance

This is a bounded local fictional record checker, not a referral domain engine, notification service, patient contact directory, booking system, permission authority or clinical application. All dates and outcomes are hand-authored hypothetical events, not institutional performance metrics or actual service confirmation. Current synthetic extension tokens are deliberately non-dialable; no independent real recipient or call tested. The source-specific measure records patient read-back of expected next call, not delivery or time to treatment. A named practice contact is a fictional role participant, not a real assignment or authorization. Callback choice applies only to the exact fixture scope and referral revision; no real grants. Generic message preview is neutral and not sent.

Klinik remains private record owner, and no clinical material is handled. Orgo owns operational state and requires an approved exact contract, current route and authorized minimal fields/receipt before real integration. Konfid production bridge remains unresolved. Pathos and Mediatheque not selected; no pathology knowledge or transfer of private receipts to a source custody service. No DaaT/IK connection or native activation. Actual clinician/institution/rights and privacy review, scoped identity/permission, retention/withdrawal, format, message policy, and owner-delivery receipt require separate independent review. If actual interoperability requires missing owner details, request them rather than inventing a contract.

Proposed shared change (notes only): reviewed minimal scope-specific receipt/contact-choice envelope may separate confirmation of receiving desk, call plan, explicit message permission and actual delivery/booking receipt. No shared schemas/code/index changes. The 4-pack cumulative archive, if assembled, must retain separate namespaces/digests and be validated without claiming admission.

Inventory: 1 model, 4 roles, 3 scenarios, 3 fictional dossiers, 2 recipes, 5 bindings, 14 scoped mock records, evidence files and manual test checker.
