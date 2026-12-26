# W098 — One branch visit, two reminders

Assignment R098 | role-w098@0.1.0 | Revised candidate design only; maintainer review required.

## Capability and work boundary

Reusable multi-actor appointment scheduling coordination: record intended visit count, link two reminders to one rescheduling request, obtain the customer's explicit private choice, hold conflicting offline entries, reconfirm latest choice after reconnecting, release exactly one unwanted slot, reconcile reminder queue, and receive customer acknowledgement of one retained appointment. This is scheduling only, not bank account access, financial advice, product recommendation, authentication or business decisions. No financial fields, credentials, real customer data or live calendar/notification actions are included. All examples, dates, actors, identifiers, branches, confirmations and receipts are fictional.

| Actor | Verified W reference / caveat | Sees or receives | Owns or proposes locally | Accepts or handoff |
|---|---|---|---|---|
| Bank customer adviser | W098 exact focal actor | Appointment references/times, same-request change evidence, private customer reply, scoped queue status, acknowledgement | Records visit count, solicits and reconfirms exact choice; proposes reminder reconciliation and checks customer-visible result | Booking clerk confirms link/slot release; customer independently confirms retained visit |
| Booking clerk | W098 exact authored D02/M04 and D04/M19 actor; W036 D05/M26 names Booking clerk in a scheduling context, analogy only | Original appointment references, versioned change history, exact latest confirmed choice, reconnect snapshot | Quarantines conflict, proposes exactly one release after reconfirmation, preserves kept booking and receipt | Adviser reviews scoped release receipt before reminder cleanup |
| Customer | W098 exact authored D06/M26 actor and source D01/D03 respondent; W068 D04/M07 names Customer, consent analogy only | Their own requested visit, references/branch/time and private choice | May confirm, refuse or reverse latest choice; acknowledges only current retained booking | Adviser receives private decision; clerk acts only on current owner-authorized release |

All material decision actors occur in W098. W036 and W068 corroborate actor analogies, not verified separate mandates in this scenario. Role label, source place, translation, digest or fictional receipt do not confer banking, scheduling or account permission. No actual customer or bank identities.

## Source coverage

kOA-Workflow_Code_snapshot.zip / data/roles/W098.json, SHA-256 1cf9a3560cca1fb932ca80c644da964b93ef15c4a4be14c52e44ca0053dbf78b. Exact documentary W/M source graph mapping in replay.json, local IDs independent of native decisions.

| Source | Pattern | Actor | Local step / fixture evidence | Guard review and prerequisites |
|---|---|---|---|---|
| D01 | M01 | Bank customer adviser | step-01 — one intended visit, exact booking and reported notice refs | false; none; don't infer duplication from time similarity |
| D02 | M04 | Booking clerk | step-02 — exact same rescheduling history and both booking version hashes | true; D01; same case/customer and current source |
| D03 | M07 | Bank customer adviser | step-03 — private reply v1 naming keep/release references and version pins | true; D02; explicit choice, not automatic slot release |
| D04 | M19 | Booking clerk | step-04 — scoped release receipt and both resulting booking versions | false; D03 plus M45 reconciliation with latest reply, no release while offline |
| D05 | M32 | Bank customer adviser | step-05 — queue retains one correct active notice, unwanted notices cancelled with history | true; D04; exact release receipt and branch/time match |
| D06 | M26 | Customer | step-06 — private acknowledgement of one projected kept visit | true; D05; exact current choice and queue observation |

Original interruption before D04: M45, Booking clerk, booking desk goes offline. Compare offline change log with reconnected calendar; set aside conflicting entry and have adviser reconfirm latest choice before release. Required proof: one pending release for Tuesday and no later change to Thursday. Retain D01 intention, D02 immutable change history, and D03 earlier reply as historical evidence. D03 must be reconfirmed at version 2 before D04 is allowed; an earlier confirmation is never enough by itself after conflict. In original no later change to Thursday; correction variant preserves Tuesday instead because customer explicitly changes their mind. Both bookings remain reserved through the offline hold. No offline entry applied, no duplicate pending releases. D04 preserves history and keeps the selected booking exact. Unrelated booking/notice control is carried unchanged without reading any unrelated customer details; no global access inferred.

**Source success measure: Count unwanted reminders still queued after the customer confirms the appointment.** For scoped fixture queue, count distinct queued notices beyond one exact matching retained appointment (wrong reference, branch or time, or duplicate correct notices are unwanted). Missing correct queue notice is blocked, not successful zero. Before final customer acknowledgement measure unknown (null); after verified current customer schedule/queue acknowledgement compute current unwanted count. Cancelled entries remain historical, not queued. No claim about previously delivered notifications or unseen queues.

## Rehearsal and variants

All appointment times are fictional timezone-offset local dates. Evidence times are illustrative UTC timestamps for intake/confirmation, offline interruption, reconnect, release and verification.

| Scenario | Distinct trigger / issue | Kept and released slot | Unwanted scoped notices before cleanup / after confirmation |
|---|---|---|---:|
| original, fiction-a | Bank branch Tuesday/Thursday reminders for one rescheduled visit; conflicting offline record targets Thursday | Keep Thu Jan 15 14:00; release Tue Jan 13 09:00 | 1 / 0 |
| transfer, fiction-b | Municipal records-counter service location change; replay duplicated old-location reminder | Keep Fri Feb 6 13:15 counter-b; release Wed Feb 4 10:30 counter-a; cancel both obsolete notices | 2 / 0 |
| correction, fiction-c | Satellite branch initially confirmed Thursday, customer reverses choice during hold; stale v1 would release now-wanted Tuesday | Keep Tue Mar 10 09:30; release Thu Mar 12 14:30 only after exact v2 choice | 1 / 0 |

Initial history includes exactly two distinct reserved booking versions and known queued reminders. D01–D03 evidence retained and D04–D06 blocked before recovery. Reconnect reads unchanged booking bytes and original history; exact conflicting entry quarantined; adviser records explicit v2 reply after reconnect, including both current booking hashes. Pending list contains exactly one release keyed to current reply and request. Receipt changes only unwanted slot from reserved v1 to available v2, kept slot remains unchanged, and independent control remains unchanged. D05 verifies exact queue with one queued retained notice, cancelled obsolete entries retained historically. D06 customer projection consists only of retained reference, branch and time, acknowledged against latest reply and queue fingerprint. All scenarios have one current notice and zero unwanted within declared fixture queue. No actual reminder sent or deleted.

### Local inspection and owner tooling

From repository root:

    python library/packs/role-w098/0.1.0/check_replay.py
    python -m orkestra preview library/packs/role-w098/0.1.0/composition.json
    python -m orkestra assembly library/packs/role-w098/0.1.0/assembly.json

Inspect replay.json decision_mapping, source_exception, per-scenario initial/bookings/queue/independent control and concrete evidence/interruptions/expected_before/after. Each evidence envelope explicitly fictional with scope, case, actor. Private reply includes current booking and change references, exact booking hashes, version, timestamp, confirmation and scoped readers. M45 recovery includes offline entry, reconnect snapshot, latest reply, one pending release and kept-booking pin. Release and queue observations retain exact receipt/version links. Local checker rejects unrelated request, multiple visits, wrong scope/actor, conflicting entry applied, stale reply or post-reconnect version changed, early/duplicate or wrong release, missing correct notification, stale/duplicate notice, changed unrelated control, refused acknowledgement or widened projection. Counts distinct unwanted notices including extra correct duplicates; no acknowledgement means no successful measure. Static fixture-local hashes do not authenticate a customer or enforce real policy. This is not a live booking or reminder engine.

Native inspection if separately authorized and owner-qualified: kOA-Workflow docs/studio.md (English edition 1.2) directs opening kOA-Workflow-Studio.html offline in a recent desktop browser; select 100 roles, find W098, open Brief/Open then Rehearse the interruption (R1 before D04); inspect evidence and History, review affected checkpoint with fictional input. Native owner rehearsal/conversion not executed or qualified; this pack provides no adapter.

## Privacy projection

| Information | Customer | Adviser / booking clerk | Public / other contexts |
|---|---|---|---|
| Appointment references, branch, day/time | Own current visit; private choice refers to both | Exact scoped scheduling task only | None |
| Same change record, versions, hashes and offline conflict | Own choice, no internal conflict log required | Restricted case history and release evidence | Never |
| Choice reply and reconfirmation | Own private reply | Both see only relevant scoped choice; clerk gets release instruction | Never |
| Reminder queue and receipt | Own one current notice/schedule | Scoped queue/release proof, no unrelated customer data | Never |
| Customer acknowledgement | Own acknowledgement | Adviser only as fictional designated recipient | Never |
| Bank account, balance, transaction, credentials, products or financial decisions | Not included | Not collected or used | None |

Projection is intentionally closed: reference, branch, time. No actual permission or publication implied. Fixture separate case/scope identifiers, readers and unrelated control demonstrate boundaries; actual bank privacy, identity, consent or authorization enforced exclusively by owner, not by OrKestra. No public release allowed.

## Model / recipes and reuse

| Model | Recipe | Candidate keys and default | Boundary |
|---|---|---|---|
| capability | focused | lab default | Single multi-actor scheduling case with private customer reply and exact scoped booking/queue evidence |
| capability | review-context | lab default, review | Independent context instances; typed references edge limited to separately authorized scheduling receipt only |

Each recipe accepts organization, territory and language. composition.json selects focused for fictional branch service; assembly.json reuses design in independent fiction-b municipal service. No shared customer state, appointment authority or native cross-Universe edge. Real Worlds/context boundaries follow actual bank/branch or service-office data owners and independently authorized personal schedule view, not one deployed World per role. Candidate future reuse with W051 administrative assistant for non-private invitation correction, W052 office receptionist for appointment coordination, W056 HR adviser for exact-scope scheduling consent, W036 service counter booking analogy. No sibling runtime imports, dependencies or grants; no shared account/employee/private data.

## Owner capabilities

- kOA-Workflow koa-workflow.role-rehearsal: required documentary reference; actual W098 source IDs, guard and patterns; no Studio duplication or adopted native converter.
- Kontexte kontexte.mission-frames: optional existing horaires-contradictoires (Le calendrier des groupes) scheduling analogy only, not a banking mission or service agreement.
- Orgo orgo.operational-work: required handoff proposal for same-request history, slot release, reminders and customer confirmation as operational tasks. Owner retains case/task/effect; actual appointment/calendar/notification domain owner interface, exact authority, supported operation, policy, version and receipts unresolved. Both assembly contexts correctly blocked; no state writes.
- Konfid konfid.policy-binding: optional app-local scoped scheduling authority, identity, revocation/containment design reference; Branch 08 not universal grants or adopted transport. Customer choice is not a credential.
- KeyFlow keyflow.parameter-forms: inspected, not selected for fixed narrow schedule projection; future form needs owner-pinned definition and authorization. Kor source D06 place only, no qualified projection contract or mobile endpoint asserted; no additional app coupling needed for local evidence. No DaaT/IK activation, no new navigation/identity/booking engine.

REVIEW.md contains source verification, actual tests and gaps. changes.json lists prior vs revised file hashes. Maintainer approval required before replacing reserved version; not admitted immutable bytes.
