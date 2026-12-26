# R049 — Cleaner: The hall key is missing

`role-w049@0.1.0` · Candidate design only · Offline fictional rehearsal

## Role-centered capability and responsibilities

The cleaner separates preparation that can start outside the hall from work requiring authorized entry. The capability coordinates the exact event/room assignment, attendant-controlled temporary-key evidence, independent reset preparation, current layout, found-property receipt, organizer's acceptance and signed handover with matching key return. OrKestra owns only this design and local evidence rehearsal; it does not implement access control, custody, cleaning procedures, event calendar, property disposal or owner workflow execution.

| Actor | Verified W references / authority caveat | Sees / receives | Owns or proposes in rehearsal | Handoff / accepts |
|---|---|---|---|---|
| Cleaner | W049 exact focal workflow | Event deadline, reset plan, corridor prep, attendant-issued scoped receipt, organizer decision | Reports missing key, prepares cart/plan independently, documents reset/chair count, tags found-property evidence, proposes return and signed turnover | Attendant accepts access/property/return request; organizer reviews current room layout. No authority to obtain or issue keys independently, bypass entry, discard property or publish. |
| Building attendant | W049 authored collaborator; W048 Hotel front desk clerk analogy for matching issued key receipt; W069 Building superintendent analogy for scoped room/access records; W052 Office receptionist analogy for package receipt and private internal reference | Exact assigned cleaner, booking/hall, issue/return and property tag in private custody scope | Proposes owner-authorized-in-fixture verification, temporary issue, collection of exact found property, matching receipt/return | Cleaner receives scoped issue receipt, not real credential; attendant remains the key/property custodian. No real authority inferred from role. |
| Choir organizer | W049 authored collaborator; W085 Event coordinator analogy for venue confirmation; W069 Building superintendent/Club organizer analogy for matching room/time and group needs | Current seating plan, documented reset, exact cleared-area recheck | Reviews layout/chair count/clear area, explicitly accepts or declines handover | Cleaner receives exact scoped acceptance before return/signed turnover. Organizer does not operate the key desk. |

W048/W069/W052/W085 are verified analogies, not standalone exact Building attendant or Choir organizer workflows. W049 authors both collaborators. In transfer, the reading-group organizer is modeled by the source Choir organizer role as an explicit pattern analogy, not actual authority by role translation. Property owner and vendor are fictional parties, not invented W roles. No actual key, key code, access credential, physical property, cleaning instructions, entry tactics or real contact details.

## Source decision mapping

Verified original: `kOA-Workflow_Code_snapshot.zip/data/roles/W049.json`. Native IDs below are source mappings; local IDs are not native decision/task IDs. Source true guards require scoped reviewed evidence, not real authority. False guards still require proof and prerequisites.

| Source | Pattern | Actor | Local fixture | Source prerequisites | Guard / proof |
|---|---|---|---|---|---|
| D01 | M40 | Cleaner | step-01 / access_request | none | false; empty hook, exact booking and deadline |
| D02 | M35 | Building attendant | step-02 / assignment, key_issue | D01 | true; current hall/booking/assigned cleaner match and recorded temporary issue by attendant |
| D03 | M15 | Cleaner | step-03 / seating_plan, corridor_prep | D01 | false; prepared cart and exact current plan **outside** the hall, independent of D02 |
| D04 | M19 | Cleaner | step-04 / reset | D02, D03 | false; recorded reset items and chair rows/count, after issue and preparation |
| D05 | M36 | Choir organizer | step-05 / joint_recheck, organizer_acceptance | D04 | true; current layout, clear area, exact organizer acceptance after receipt/recheck |
| D06 | M59 | Cleaner | step-06 / key_returns, signed_handover | D05 | true; one matching return receipt and signed accepted turnover |
| Before D05 | M41 | Cleaner | interruption | found item after reset | Tag box with hall and event ref for attendant; attendant collects exact item, cleaner/organizer recheck area. Proof: found-property receipt. |

D02 and D03 can proceed independently after D01: denial or absence of key issue still leaves corridor preparation completed. D04 cannot proceed until both proofs exist. When the found-property interruption occurs after D04, retain D01–D04 as historical work; the area is not yet eligible for acceptance. D05/D06 remain blocked until exact collection receipt and joint recheck, not merely a generic item-removed note. No new claims about previously completed work.

Scoped `custody-handoff` subset maps `review-reset` to D04/M19 plus M41, `accept-current-turnover` to D05/M36, `verify-private-return` to D06/M59. It checks the correction fixture subset, not a second key issue or actual owner task.

## Fictional replay scenarios

Every hall, organization, booking, assignment, custodian, item, chair count, key ref, receipt and clock value is fictional. The initial key hook is empty. Key refs are opaque fictional receipt references only (not key codes, lock IDs, credentials or actual custody), and owner contacts are synthetic private markers. Chair counts verify the requested plan; no claim of physical safety or capacity standards.

| Scenario | Trigger and affected evidence | Scoped recovery | Expected result |
|---|---|---|---|
| original / willow-hall | Craft fair ends, choir needs hall at minute 45. Empty key hook; prepared corridor cart, four rows of six chairs. Vendor box remains at risers. | Attendant verifies exact booking/assigned cleaner and records issue; completed reset retained. Tag box, matching collection receipt, joint organizer recheck of risers, explicit acceptance, matching return. | 24 chair records, cleared riser-area evidence, signed handover at minute 35; one return. |
| transfer / campus-room | Campus arts exhibition ends before reading group at minute 55. Initial assignment points to another hall; attendant refuses issue. Organizer's three rows of five chairs needed; portfolio remains by presentation area. | Prepare cart/plan independently; obtain current matching assignment/issue through attendant, never bypass entry. Exact portfolio tag, collection and recheck precede organizer acceptance, then return. | 15 chair records, accepted presentation-area turnover at minute 43; one return. |
| correction / harbor-hall | Choir rehearsal at minute 55, three rows of eight chairs. Wrong-tag receipt for a different box; organizer declines first walkthrough. | Keep incorrect receipt/refusal history, reject it as evidence of clearing this area; exact matching collection receipt from attendant and current joint recheck, then new explicit acceptance and matching return. | 24 chair records, signed handover at minute 44; one return. |
| custody-review | Scoped subset of correction | Review current reset, correct property/recheck, acceptance and matching return receipt. | Three local checkpoints; no separate access/return operation. |

**Source success measure:** Minutes between the access request and handover of the reset hall.

The metric is computed from fictional access-request minute to the D06 signed hall handover minute (which includes the matching returned-key evidence), not just the D05 walkthrough/acceptance time. Positive scenarios measure 35, 43 and 44 minutes. Before access, during interruption, or with rejected acceptance/return, the measure is null, not zero. Booking deadlines are scenario inputs, not standards or actual performance metrics.

### Reproduce from repository root

```sh
python library/packs/role-w049/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w049/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w049/0.1.0/assembly.json
python library/packs/role-w049/0.1.0/check_assembly.py
```

1. Inspect replay.json: initial.event, access_request, assignment, key_issue, seating_plan and corridor_prep. The missing key does not authorize entry. Evaluate before issue: D01/D03 retained, D02/D04/D05/D06 blocked. In transfer, explicit initial wrong-hall refusal and later verified current assignment are separate records.
2. Verify issue and assignment identity/scope, event/booked hall and cleaner match; only then is D04's documented reset eligible, with exact chair-row count and prerequisite corridor prep. Independent preparation/plan/reset evidence remains unaltered.
3. Inspect interruption.tagged_property, collection_receipt and joint_recheck: exact tag/hall/booking and attendant, after item tagging; organizer and cleaner recheck the current plan and affected area. Before recovery D01–D04 retained, D05/D06 blocked. Correction retains candidate_wrong_receipt and declined_walkthrough separately, not substituted or erased.
4. Validate exact organizer acceptance after recheck, one matching key return to original attendant following acceptance, signed handover links accepted reset and return. No other key returned or credential present. Metric becomes available only after signed handover. Candidate calendar shows ready only after successful evidence chain.
5. Run checker; rejects wrong issue/assignment/role/scope, entry-dependent prep, stale plan, premature reset, receipt for another tag, wrong collector, missing/false recheck, refusal, duplicate or mismatched return, credential injection, premature or unauthorized calendar projection. It is a deterministic fixture verifier only.

Native inspection if qualified: use owner archive `kOA-Workflow-Studio.html`, select **100 roles**, W049, Brief and Rehearse M41 before D05. Consult its `docs/roles.md` and `docs/contract.md`. Owner replay/import not performed; no native endpoint or executor supplied by this pack.

## Privacy projection and custody boundary

Source boundary: **The building attendant controls replacement keys. Keep key identifiers and custody details out of the event calendar.**

| Context | Private / owner-scoped | Candidate shared fields |
|---|---|---|
| Custody | Assignment, request/issue/return refs, key reference, cleaner/attendant identity, property tags/collection receipts, owner contact | None to calendar; exact receipt reference only to permitted receiving actor |
| Turnover and organizer | Booking ref, seating revision, reset/acceptance/recheck/handover refs, private notes | Requested layout/clear-area evidence under scoped owner review, no key identifiers or individual custody details |
| Candidate calendar | All linked private data, event-organizer contact and other contexts | `hall_label`, `event_title`, `event_start_minute`, `turnover_status` only |
| Public / other contexts | All private records, actual credentials and receipts | None; no public release authorized |

`project_calendar` uses an exact scope, same booking, active reviewed fictional access and verified final handover. Closed four-field allowlist; no metadata inherited or public key/custody data. Wrong scope, role or record, absent review, premature readiness or invalid return is denied. The ready status is a fictional candidate after local checks, not actual owner calendar publication, room availability, safe premises, permission or key return.

## Reusable models, dossiers and recipes

| Model | Dossiers | Scenarios | Boundary |
|---|---|---|---|
| capability | intake, review, revision | original, transfer, correction | Multi-actor hall turnover, independent prep and owner-controlled issue/return evidence |
| custody-handoff | receipt-review | custody-review | Separate found-property and accepted turnover/custody evidence review, minimal calendar candidate status |

All four dossiers classified fictional/not_applicable with scoped questions; missing receipt/permission is unavailable evidence, wrong tag or stale layout a contradiction. No actual public facts or external source records.

| Recipe | Selected local model(s) / default | Relation |
|---|---|---|
| focused | lab = capability (default) | No relation; bounded multi-role lab |
| review-context | lab = capability (default), review = custody-handoff | review references lab: candidate owner-mediated accepted turnover/receipt and filtered event status; no shared custody records. |

Both accept organization/territory/language parameters. Composition previews focused; assembly reuses identical pinned pack/overlay in independent willow-hall and campus-room contexts. Actual property, event, facility and custodial boundaries remain owner-chosen. Candidate composition with R048/W048 hotel room/turnover, W069 building coordination, W085 venue coordination or R046/W046 service layout may be useful after separate review; no sibling pack loaded/integrated, permission or cross-Universe relationship. No isolated native World solely for the cleaner.

## Candidate ecosystem bindings

- `koa-workflow.role-rehearsal`: required design references for both models; no replacement rehearsal engine.
- `kontexte.mission-frames`: optional observed `salle-a-configurer` room preparation frame analogy; no created or adopted mission.
- `orgo.operational-work`: required scoped task/effect handoff proposals for both models; Orgo owns work lifecycle, no key, property, building or event-calendar state writes.
- `kor.mobile-projection`: optional owner-filtered projection reference for fuller custody model; event status only, not cross-tenant inbox, direct calendar API, access control or permission. No live projection required for local replay.
- `keyflow.parameter-forms`: omitted; potential future local form preview but no form engine needed; no adopted submission grant.
- Actual building key/entry permission, property collection, venue acceptance, calendar publication and receipt interfaces remain unresolved. No competing custody, identity, workflow or navigation application, native World activation, IK or DaaT connection.

See REVIEW.md for exact pins, test evidence, rights and qualification gaps.
