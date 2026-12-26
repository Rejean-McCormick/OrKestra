# R055 — Payroll clerk: The hour missing from a split shift

**role-w055@0.1.0 | Revised candidate design only | Fictional offline proof rehearsal**

## Capability and accountability

Follow one employee-private time-record query from the original submission receipt and a confirmed handover interval through a single corrected split-shift draft, explicitly linked duplicate requests, exact-version supervisor review, dated employee receipt and acknowledgement. Preserve the original record and both requests. Do not calculate wages, rates, overtime, benefits or any pay; no payroll, scheduling, register, workflow, identity or notification engine is introduced.

| Actor | Sees / receives | Owns or proposes in this rehearsal | Handoff / recipient |
|---|---|---|---|
| Payroll clerk | Restricted request, original receipt/version and split segments, exact shift-log confirmation and related requests | Privately records the query, locates the original, drafts one correction and links additional request references; sends sample dated receipt | Corrected version to shift supervisor; employee-specific receipt to employee; no pay calculation or register write |
| Shift supervisor | Scoped shift and handover log, both segments, exact corrected draft | Confirms final interval and checks both segments, accepts exact version in fictional review | Approval proof to clerk, not a legal decision, operational grant or pay approval |
| Employee | Own original submission and own private corrected record | Submits/clarifies request and acknowledges corrected receipt; no access to anyone else's time record | Request and explicit acknowledgement to payroll clerk |

W055 directly names payroll clerk, shift supervisor and employee as decision actors/contributor; payroll clerk is the only exact lead W055 role. No distinct lead W ID for shift supervisor or generic employee found in the 100-role index. W058 (Team supervisor, coverage/shift handover analogy) supports the supervisor context, not an identity or authority equivalence. W056 (Human resources adviser, employee personally reviews a private request and responds, D02/M07 and D05/M55) supports the employee contribution analogy, not an HR/clinical mandate. These refs are source verified; the specific role mappings require domain review. No invented native W role IDs or real permissions.

## Exact W055 decision coverage

Source: `kOA-Workflow_Code_snapshot.zip/data/roles/W055.json`. SHA-256 `97cd9e78fa5999ac15a9bbae4fcde891182bc651c7cd7cfa2bafa015407dc12a`. Native decision/pattern IDs and station labels are documentary references, not native Orgo operations.

| Source | Pattern | Actor | Local step / structured proof | Source guard | Prerequisites |
|---|---|---|---|---|---|
| D01 | M01 | Payroll clerk | step-01: private dated request, exact shift and original receipt, missing interval | false; scoped proof required | none |
| D02 | M38 | Shift supervisor | step-02: scoped current shift log and dated final-interval confirmation | true: reviewed fictional confirmation | D01 |
| D03 | M04 | Payroll clerk | step-03: exact original record version/fingerprint, receipt and both split segments | false | D01 |
| D04 | M42 | Payroll clerk | step-04: one corrected segment; original and log hashes, one interval and first request link | false | D02, D03 |
| D05 | M35 | Shift supervisor | step-05: exact recovered version/digest, both reviewed segments and date/minute | true: explicit fictional version approval | D04 |
| D06 | M52 | Payroll clerk | step-06: dated private correction receipt with original receipt link; employee acknowledgement tied to both receipts and exact version, original unchanged | true: own-record reviewed nonrevoked fixture | D05 |
| R1 before D05 | M23 | Payroll clerk | interruption.recovery_evidence: link two request versions to same draft and interval, no double count | reviewed recovery before approval | D04 |

D02 and D03 are independent after D01. Failure in either preserves the other completed checkpoint. The exact source interruption is a second request covering the same hour. Match both receipts to the same shift and interval; link the second request to the existing draft, checking the hour appears once. Preserve original record version 1 and initial draft version 2; version 3 adds only the related request link, without changing the corrected segments. Supervisor review must bind to this latter exact version and fingerprint; a previous version approval is not sufficient.

## Three concrete fictional variants

All dates (2040), employee/shift/request IDs and times are invented samples, not real worker records. The original shift is on 2040-05-15; subsequent request/approval/receipt/acknowledgement timestamps are fictional local minutes on 2040-05-16. Shift interval arithmetic verifies sample record consistency only, never computes pay.

| Scenario | Concrete trigger/recovery | Request receipt → acknowledgement | Elapsed |
|---|---|---|---:|
| original / fiction-a | Print workshop original segments 08:00–12:00 and 14:00–17:00; log confirms final 17:00–18:00. Exact duplicate request for that hour arrives; link both request IDs to same draft, extend second segment only once. | 09:00 → 09:33 | 33 min |
| transfer / fiction-b | Library programme original segments 09:00–11:00 and 15:00–16:30; log confirms omission 16:30–17:30. Secondary channel covers only 17:00–17:30. Verify containment, link related request without adding a half-hour. | 10:00 → 10:29 | 29 min |
| correction / fiction-c | Equipment depot original segments 07:00–10:00 and 13:00–15:00; log confirms 15:00–16:00. Second request has superseded receipt. Retain rejected pairing/query version as private history; accept explicit corrected request version referencing exact original; review new draft version. | 13:00 → 13:40 | 40 min |

The transfer case tests partially overlapping but fully contained evidence, not merely a renamed duplicate. An interval outside the confirmed final hour fails closed; it requires separate authorized review. The correction case tests refusal/replacement of misbound evidence, not a silent reassignment. Related request count is two, corrected interval count one in all three. Distinct case/employee/shift scopes ensure no cross-organization or cross-employee linkage.

**Original success measure: Minutes from receipt of the correction request to the employee’s acknowledgement.** Calculate the acknowledgement minute minus the first received request minute only if D06 verifies dated acknowledgement, both receipt refs, exact draft version/hash and scope/private recipient. Before any successful D06 the measurement is unavailable (null), not zero; approval/issuance is not acknowledgement. No actual pay calculation, payroll approval, overtime rule or employment determination.

## Local replay and actual owner tooling

From repository root:
```sh
python library/packs/role-w055/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w055/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w055/0.1.0/assembly.json
```

Each replay contains initial original record and receipt, shift log, request versions, step proofs, hold/recovery and expected states. `check_fixture(f)` demonstrates D01–D04 retained and D05/D06 blocked. `check_fixture(f, recovered=True)` verifies recovery, supervisor and employee receipt proofs; it never writes anything. Negative tests reject cross-scope/case/employee/shift data, bad receipt/version, duplicate or extended segment, uncontained overlap, missing request link, misbound/revoked recipient, stale/rejected approval, wrong acknowledgement receipt/date lineage, elapsed time before issue, unexpected private view data, and changed original/register/pay-processing samples.

Authorized native source inspection: captured `kOA-Workflow/docs/contract.md` and `docs/studio.md` document the standalone `kOA-Workflow-Studio.html`. Open in an approved offline source workspace, choose **100 roles**, find W055, review **Brief** and ordinary route, then use **Rehearse the interruption** for R1 before D05, inspect retained D02/D03 via **History**. The native Studio is not executed or imported by this pack. This synthetic checker is not a general workflow engine and does not create native tasks.

## Model/recipe matrix and suggested reuse

| Model | Recipe | Local candidate world keys | Appropriate boundary |
|---|---|---|---|
| capability | focused | lab (default) | Private multi-actor time-record correction, employee-specific receipt and supervisor handoff |
| capability | review-context | lab (default), review | Independent review only where actual separate lifecycle or authority warrants it; typed references to separately authorized minimal correction status receipt, no employee data copy |

Both carry organization, territory and language. The assembly fixture reuses identical design bytes in distinct fiction-a and fiction-b contexts, no shared records or implied rights. A real payroll or HR context owns individual time records, access and separate payroll processing. Do not create one native World per role or imply cross-Universe access. Candidate future design reuse may include R058 shift supervision and R056 employee private review, or a workforce environment. These are proposals, not required sibling-pack imports or admitted contracts.

## Privacy and no pay calculation

| Restricted fields (employee-specific record/review only) | Candidate summary or separate scoped receipt |
|---|---|
| Employee/shift identity, date, original record/receipt, individual shift segment times, reported intervals and handover log | Synthetic checkpoint status, elapsed request-to-acknowledgement measurement, related-request count and single-interval count |
| Detailed correction receipt, draft fingerprint, supervisor review and request-revision history | Employee's own private receipt has both corrected segments, dated revision and original receipt; not public or visible to colleagues |
| Employee contact, register snapshot, any pay-processing record | No projection; unchanged sample token, no pay calculation or payroll effect |

The checker validates exact employee-specific recipient fixture (same scope/employee/shift, own-record audience, reviewed, nonrevoked), does not output the receipt or hours, and requires acknowledgement from that same fictional employee. Exact allowlist on the private receipt prevents extra individual records. A role label or fixture is not actual authorization. No public release, actual employee notification, pay processing or registry modification is authorized. No personal data in this pack. Actual source receipts, identity, permissions, access expiry/revocation, secure delivery, retention, payroll authority and any later entry must be established by owners; the checker cannot protect raw files from a reader who has them.

## Owner references and authority gaps

- **kOA-Workflow** `koa-workflow.role-rehearsal`: required design reference to W055 and verified W058/W056 analogies and M patterns; no replacement Studio.
- **Kontexte** `kontexte.mission-frames`: optional existing neutral frame `horaires-contradictoires` (group calendar); broad scheduling analogy only, not the same workflow or adopted mission.
- **Orgo** `orgo.operational-work`: required unresolved handoff proposal for private correction work/receipt coordination. Orgo owns Cases/Tasks/business authorization/effects; no claim that W055 station names are usable native APIs. Exact time-record correction interface, supported mode, approval/version authority, secure receipt and acknowledgement contract unresolved. No payroll/registry write.
- **Konfid** `konfid.policy-binding`: optional documented scoped policy/identity/revocation boundary, not a real grant or connected transport; the pinned Branch 08 document notes production transport unresolved and incompatible raw policy envelopes. Actual owner enforcement remains authoritative.
- KeyFlow local preview excluded: no form engine required to verify a single fictional correction; any future parameter-form blueprint requires explicit owner contract, not a grant.

No DaaT/IK connection assumed. Both assembly scopes correctly block on required owner-handoff; optional references do not confer rights. See REVIEW.md and changes.json for verified source and test evidence.
