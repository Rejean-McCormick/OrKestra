# R021 — Two times on the shift board

**role-w021@0.1.0 · revised candidate design only · fictional documentation handoff**

W021 concerns an ambiguity in a fictional visit record K81: check-in at 07:40 and an entry at 08:05. The nurse knows which timestamp the next shift needs to reconstruct the documentation history. The work capability is to ascertain the event each clock records, link the independently verified receipts to a labelled amendment, and verify the incoming shift's acknowledgment. It is documentation-only rehearsal, not a clinical record system, clinical interpretation, care decision, actual patient data, or a new native World for each nurse.

## Role and acceptance boundary

| Local role | Verified source mapping | Sees / receives | Owns or proposes | Acceptance |
|---|---|---|---|---|
| registered-nurse | W021 focal D01/D04 | Flagged entries, assigned desk and batch evidence, restricted amendment | Flags ambiguity, proposes differentiated labels, links original receipts and records explicit fictional sign-off | Incoming nurse verifies and acknowledges the current amendment; actual record authority remains Klinik |
| registration-clerk | W021 authored D02; W026 medical receptionist and W036 public service counter clerk limited analogies | Assigned original desk receipt, visit/date and receipt label; no other case | Supplies scoped arrival/receipt evidence | Registered nurse reviews the receipt, not the clerk's job title |
| records-clerk | W021 authored D03; W097 Records officer limited revision/provenance analogy | Assigned import receipt, original record reference, receipt revision and timestamp label | Supplies/retracts or corrects assigned batch receipt, preserving earlier evidence | Registered nurse reviews current receipt; no overwrite of historical source |
| incoming-nurse | W021 authored D05 and M04 interruption; same profession as W021 lead, not a separate W ID | Current private assignment, accepted amendment and original receipt refs | Resolves correct bookmark, explains both labels, acknowledges and requests clarification if needed | Source owner retains amendment authority; incoming acknowledgment records understanding only |

W026 concerns same-surname booking disambiguation, W036 distinguishes counter receipts and restricted contact information, W097 concerns incompatible document versions. They are exact source references for limited analogies only, not proof of identity, mandates or cross-pack interoperability. There is no distinct lead W named registration clerk, records clerk or incoming nurse in this capture; W021 supplies each exact authored actor label. The service-counter transfer maps nurse roles to outgoing and incoming administrative documentation reviewers **only as a pattern analogy**, not clinical authority.

## Source-to-local decision coverage

Byte-verified kOA-Workflow snapshot, `data/roles/W021.json`. Native decision IDs refer to the source exercise, not native operations implemented by this pack. The source guard describes manual sign-off in Workflow Studio, not an ACL or authorization.

| Decision | Pattern | Actor | Local fixture / specific evidence | Prerequisites | Guard |
|---|---|---|---|---|---|
| D01 | M40 | Registered nurse | step-01: review ticket links both original entries and observed unlabelled values | none | false; no provisional single time passed |
| D02 | M38 | Registration clerk | step-02: raw-byte-pinned desk receipt, exact visit/date/entry, arrival or received label | D01 | false; receipt still required |
| D03 | M38 | Records clerk | step-03: raw-byte-pinned batch receipt, exact visit/date/entry, upload or indexed label, receipt revision | D01 | false; missing or withdrawn is not accepted |
| D04 | M23 | Registered nurse | step-04: private amendment pins both current receipts, original entries and distinct clock labels; former revision remains history | D02, D03 | true; explicit fictional review |
| D05 | M27 | Incoming nurse | step-05: verified current private assignment and bookmark, acknowledgment identifies both labels and originals | D04 | true; explicit fictional acknowledgment |
| Exception before D05 | M04 | Incoming nurse | Observed bookmark opens yesterday's shift; replace using current assignment, exact scope/visit/date/shift, amendment revision and digest | D04 | no current handoff accepted until verified |

The source's original recovery is to compare visit and shift date, open K81 from the current assignment and replace the outdated bookmark. The fixture separates D02/D03 branches; a navigation problem need not invalidate correctly reviewed receipts. A missing or withdrawn receipt does invalidate D03 and descendants, not the independent desk receipt. We never sort the clock values or choose the earlier time as mechanically authoritative: the meaning follows the explicitly labelled verified receipt.

Kontexte's pinned index contains `horaires-contradictoires`, an existing frame for conflicting schedules. It is an optional analogy for timestamp ambiguity in the service-counter adaptation, not a created or adopted clinical or administrative mission. Source stations name Klinik and Orgo; these remain design evidence, never native links.

## Concrete fictional scenarios

All date labels, timestamps, receipt files, assignment identities and observations are invented or drawn from the supplied fictional source case. No actual visit or clinical details are included. The case label K81 deliberately appears in two unrelated fictional scopes to demonstrate why a visit label is insufficient for identity.

| Scenario / scope | Initial ambiguity | Scoped interruption and recovery | Accepted private labels | Second-explanation count |
|---|---|---|---|---:|
| original / fiction-k81-a | 07:40 check-in, 08:05 second entry | Bookmark points to previous date/shift; D01–D04 remain current; replace from current assignment and acknowledge | arrival 07:40; upload 08:05 | 0 |
| transfer / fiction-counter-b | 09:12 counter received, 10:05 archive indexed | Non-clinical service counter; missing batch/index receipt. Retain D01/D02. Obtain owner-labelled receipt before creating amendment; verify current assignment | counter-received 09:12; archive-indexed 10:05 | 1 |
| correction / fiction-k81-c | 06:50 arrival, 07:10 earlier import entry | Revision-1 batch receipt withdrawn before D05; previous amendment becomes superseded. Retain D01/D02 and both earlier artifacts as history; revised batch receipt and amendment revision 2; replace bookmark | arrival 06:50; corrected upload 07:22 | 1 |

**Source success measure:** Count shifts that request a second explanation after receiving the corrected handoff.

The count is derived from the closed fictional observation window after a valid corrected-handoff receipt for the exact current amendment, assigned shift, date, visit and scope. Pre-handoff queries, foreign/stale events and repeated requests by the same shift do not inflate the count. Two follow-up requests in the transfer case count as one shift. Three independent fictional shifts are observed; two request a second explanation. Before handoff, without a matching receipt or without a closed observation window, the result is unknown, not zero. These are hand-authored hypothetical events and measured fixture results, not actual institutional quality or clinical performance statistics.

Missing evidence (transfer) is unavailable, not necessarily false or contradictory. A withdrawn receipt (correction) is explicitly no longer current; previous bytes and their labels are retained for traceability, not treated as a current amendment. No normalizing, averaging or reinterpretation of clinical time is undertaken.

### Reproduction

From repository root:

```sh
python library/packs/role-w021/0.1.0/check_replay.py
python -m orkestra validate
python -m orkestra preview library/packs/role-w021/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w021/0.1.0/assembly.json
python -m unittest discover -s tests -v
node --test tests/launchpad.test.js
```

Read replay.json in order: original entries, initial evidence, held-state snapshot and observed bookmark, current assignment recovery, revised evidence, closed observation events and expected results. The `fixtures/` files contain fictional dated administrative desk/batch receipts and private labelled amendment records, pinned by exact raw SHA-256. The inherited check_replay.py entry point is strengthened as a manually invoked **local fixture checker**, not an executor, clinical timestamp adjudicator, native schema or authorization service. It tests scope/date/principal and revision, exact receipt bytes, field roles, distinct source clocks, the current amendment, missing/withdrawn evidence, current bookmark, duplicate/early/foreign follow-ups and closed-window uncertainty. No owner API, network, mutation or actual publication is invoked.

For qualified owner review only, the provided Workflow snapshot contains `kOA-Workflow-Studio.html`, `docs/studio.md`, and `docs/contract.md`. Open the standalone local Studio, choose **100 roles**, select W021, inspect Brief and **Rehearse the interruption** (R1 before D05). Use displayed actors, fictional evidence notes and explicit confirmation where guarded; inspect Layout and History for independent branches and reopened steps. The owner documents role-aware plan/session tooling; replay.json is not its native format. No owner Studio run, native conversion or qualification was performed.

## Model and recipe matrix

| Model | Recipe | Candidate World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | One bounded documentation-review and incoming-worker handoff involving four collaborating actors |
| capability | review-context | lab (default), review | Independent instances of the same design. Review instance has its own case; only a proposed two-field owner/status receipt reference is possible, subject to separate authorization |

Both recipes require organization, territory and language. Assembly demonstrates the same design bytes in separate fictional healthcare-documentation and administrative service-counter organizations, separate contexts with no inherited permission or shared private records. A real native World is appropriate only when owner-approved data/authority/lifecycle boundaries justify it. A nurse and records clerk within the same operational context need not be separate Worlds.

Suggested future reuse: role-w026 for same-identifier registration verification, role-w097 for records revision, role-w036 for counter receipt preservation, role-w025 for separately scoped administrative coordination, R022/R023 for handoff and document provenance review if approved. R003/R007 have separate permission/administrative context lessons only; their candidates have not been merged. E038/E018 and P009/P022 may later review two-field receipt and scoped evidence boundaries. None is a required sibling dependency or grant.

## Privacy projection

**Source boundary:** Keep visit details in Klinik. The shared shift board shows the correction owner and review status only.

| Data | Assigned private documentation context | Registration / records clerks | Shared shift board | Public or other scope |
|---|---|---|---|---|
| Correction owner (fictional role alias) and review status | Yes | Only if separately assigned to board | Exactly these two fields | Nothing |
| Visit reference/date, shift ID/assignment, original entry refs, timestamp labels and values, receipts/digests, private bookmark/amendment | Assigned reviewer/incoming worker, current scoped evidence only | Only own verified desk or batch receipt and label, not other branch | **Never** | Nothing |
| Clinical notes, identity, visit purpose | Not included in this fixture; remain with owner in real system | No | Never | Nothing |

The mock board projection is exactly `correction_owner` and `review_status` with a non-identifying fictional role alias. Example: `{"correction_owner":"Fictional registered nurse","review_status":"amendment_reviewed_handoff_pending"}`. It contains no case reference, time, date, bookmark, receipt, count, visit ID, hidden data, or implicit native navigation link. The replay's two exclusion canaries are synthetic markers, not clinical information. Private assignment-based opening is deliberately **separate** from the board; recipients must already be assigned in the private context. The local allowlist tests exact fixture principal, scope, visit/date, shift, assignment revision, audience and enabled grant; role labels and same K81 identifier alone fail. Revoked, foreign and wrong-audience fixture requests return nothing. No actual user grants or release receipts.

## Owner selection and authority gaps

| Owner capability | Selection | Reason and unresolved gap |
|---|---|---|
| koa-workflow.role-rehearsal | required reference | Source decisions, guards and roles; no native Studio replacement or approved conversion |
| kontexte.mission-frames | optional reference | Conflicting schedule frame analogy, no adopted mission |
| klinik.clinical-simulation | required reference | Private documentation/observations remain with Klinik; engineering-only fictional design evidence, no clinical use, state mutation or actual patient data |
| konfid.policy-binding | required reference | Identity/policy/application-local authority; production bridge still requires explicit decision, no grant from reference |
| orgo.operational-work | required handoff proposal | Narrow proposed owner-reviewed fictional two-field status projection only. Orgo remains authoritative for its Cases/Tasks, tenant scoping and effects. Actual board contract, authorization, receipt and withdrawal unresolved |
| Pathos | excluded | Pathology knowledge is irrelevant to resolving two administrative clock labels; capture private, unqualified and read-only. No Pathos data or link used |

No actual Klinik/Orgo integration, case creation, task assignment, observation amendment, clinical review, owner reference publication, DaaT or IK connection is made. Source evidence establishes bytes, not current service capability or adoption. Owners must independently qualify actual private record access, source clock semantics, revision history, receipt integrity, role assignment, minimum board fields, revocation and publication boundaries.

See REVIEW.md, source-verification.json, test-results.json and digest-changes.json.
