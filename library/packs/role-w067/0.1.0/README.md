# R067 — Electrician: A service visit behind a locked door

**role-w067@0.1.0 — candidate_design_only.** Multi-role, local documentary rehearsal of confirming a booked-room visit, verifying a designated host, recovering from unavailable coverage and acknowledging attendance/report receipt. This package never authorizes admission or work, handles electrical procedures, reveals entry credentials or supplies technical findings. All participants, rooms, dates, minutes and records are fictional.

## Capability and collaborators

| Role (local ID) | Verified W references | Work boundary and handoff |
|---|---|---|
| Electrician (electrician) | W067 exact focal | Sees request, room, deadline, signing-contact alias, booking and host availability. Records request and provisional visit; compares coverage, proposes appointment and reconfirmation, records host-confirmed attendance and attaches nontechnical report metadata. Centre receives/signs exact receipt. Never grants room access, supplies credentials, approves technical work or signs for centre. |
| Caretaker (caretaker) | W067 exact authored actor; W069 Building superintendent and W085 Hall attendant within Event coordinator route are analogies only | Receives room booking and facility designation; records host availability, agreed meeting-point reference and replacement acceptance. The designated host independently confirms admission. No authority derived from role label. |
| Centre coordinator (centre-coordinator) | W067 exact authored actor; W085 Event coordinator and W072 Delivery coordinator/shop receiver within Delivery courier route are analogies only | Receives booking, accepted appointment, attendance and report metadata. Withdraws stale host/appointment acceptance, obtains valid coverage or rescheduling, refuses undesignated substitute, confirms exact report receipt. No technical acceptance or automatic entry grant. |

All three decision actors are verified W067 actors; collaborating labels are not standalone exact W focal roles. W067 origins is empty, not a native task crosswalk. Facility owner, replacement host and signing recipient appear as explicit fictional confirmation ports; no invented W ID or actual designation. The actual facility owner decides admission policy and who is authorized, not OrKestra or a role title. A proposed time is not room access.

## Source-to-local decision coverage

Source kOA-Workflow_Code_snapshot.zip / data/roles/W067.json SHA-256 412df293a4a7da4a7936629e63d7a927fff49eff077ff34e6e168247b837f913. The original W/M graph is source evidence; local step IDs are not native operations. Source guards are authoring confirmation flags, not real grants; false guard still requires documentary fixture evidence.

| Source decision | Pattern | Actor | Local step/fixture evidence | Guard; prerequisites |
|---|---|---|---|---|
| D01 | M01 | Electrician | step-01: request number, exact room, deadline, signing-contact reference | false; none |
| D02 | M10 | Electrician | step-02: provisional 30-minute visit and request/booking/date, revision if rescheduled | false; D01 |
| D03 | M13 | Caretaker | step-03: room booking, named fictional host, designation, covered window, meeting-point reference | true; D01 |
| D04 | M29 | Electrician | step-04: accepted appointment linking proposal, booking, host and centre acceptance | true; D02 + D03 |
| D05 | M22 | Electrician | step-05: host admission observation, departure, exact appointment revision and nontechnical report metadata digest | false; D04 |
| D06 | M36 | Centre coordinator | step-06: exact attendance/report/booking match and dated fictional centre receipt | true; D05 |

Source places are recorded in replay.json decision_mapping, including Kor My visits D02 and Orgo for the remaining decisions. Source exception before D05: M11, Centre coordinator, “The caretaker calls in sick.” Recovery: obtain another host's acceptance or newly confirmed window. Required proof: named authorized replacement confirms booking. Fixture records only coverage unavailable, not illness or personal reasons. Withdrawal marks old acceptance inactive; D03 and D04 must be reconfirmed and D05/D06 stay held until recovery. D01 and D02 stay valid for the same slot. If booking/window changes, D02 also needs revision; independent D01 retained. No admission by a stale confirmation.

**Original success measure:** Minutes between the scheduled appointment and confirmed admission to the booked room.

## Three concrete fictional scenarios

Times are minutes after midnight on explicitly fictional same-day dates. They are documentary schedule values, not live appointments. Deadline is the scheduled room-use cutoff; entire proposed 30-minute visit must end before it, and both room booking and host window must cover the slot. Admission observation must match the active appointment, room, host, date and designation. None of these documentary checks constitutes access rights.

| Scenario | Trigger and interruption | Original → confirmed slot | Admission delay against final / original appointment | Independent evidence and outcome |
|---|---|---|---|---|
| original CC21, community centre rehearsal room | Caretaker unavailable after accepted booking; named replacement confirms same time | 540–570 → 540–570 | 6 / 6 min | D01/D02 retained; D03/D04 reconfirmed; attendance and report receipt linked |
| transfer AR05, campus archive work room | Prior booking/window superseded when scheduled archive session extends; newly confirmed booking/time needed | 600–630 → 650–680 | 4 / 54 min | D01 retained; affected D02/D03/D04 revised, old appointment inactive; receipt on new window |
| correction AW09, arts workshop room | Prior host unavailable, offered substitute lacks matching facility designation; coordinator refuses before admission | 780–810 → 780–810 | 9 / 9 min | D01/D02 retained; refusal recorded with no admission; separately designated replacement confirms, receipt on new appointment revision |

In all scenarios, admission delay is unavailable while held. After recovery, the metric uses latest mutually accepted appointment start; additionally retain original-slot delay so a reschedule cannot conceal its impact. No success is asserted from a proposed time alone. Transfer and correction are adapted W067 rehearsals rather than additional verified native workflows. All end with exact fictional attendance and report receipt; technical acceptance always false. Report metadata contains no engineering findings, testing, work instruction, credentials or approval.

## Rehearsal instructions

1. Open replay.json, inspect classification, source map, exact original M11 exception and scenario initial booking, designation and recipient records. Compare D01 request with D02 proposed slot; verify date, exact booking and a 30-minute window before deadline. Compare D03 host-window proof and facility designation.
2. D04 accepts only the matching request, room, proposal, host and centre acknowledgment. D02 and D03 remain independent until D04. Inspect interruption and withdrawal records: D05/D06 cannot proceed, old appointment stays inactive, no access inferred. A missing acceptance is unavailable evidence, not a denial; the named refusal in correction is a contradiction to proposed authority.
3. Original: inspect withdrawal, replacement designation, replacement host acceptance, revised D03/D04, centre and visitor reconfirmation for same slot. Transfer: inspect newly confirmed room booking/slot, distinct proposal and host-window revision, new accepted appointment; old slot and old acceptance cannot authorize admission. Correction: inspect explicit refusal of unapproved substitute before the facility-designated replacement accepts. No personal absence reason recorded.
4. Confirm admission observation is from the designated host, not an arrival estimate; matches active appointment version, booked room/date, request and host designation. Verify attendance/departure inside agreed slot. Inspect attached report metadata, canonical local JSON SHA-256 and exact receipt. Digest is fixture integrity comparison only, not signer authenticity or actual report evidence.
5. Compute delay from latest accepted start and from original start; compare expected before/after, exact attendance and report receipt. Neither signature reference nor receipt implies real authority, work acceptance or clearance.
6. Execute the finite checker. It rejects unknown fields in both appointment revisions and report attachment, stale appointment admission, wrong room/host/scope, missing acceptance, insufficient host coverage, unresolved refusal, mismatched report digest, missing receipt and incorrect projection. Negative tests use harmless marker strings only, not credential examples.

## Privacy projection and scope isolation

Source boundary: **Coordinate access and receipt of the visit report only. Keep entry credentials out of the appointment and its attachments.**

| Private / restricted information | Candidate minimum scoped review projection |
|---|---|
| Facility booking, room, meeting-point reference, host alias and designation, exact appointment and signing-contact reference, attendance/report references and digest, refusal record, signature reference | scope, fictional case reference, receipt state, delay from accepted slot, delay from original slot, technical_acceptance=false |
| Personal reasons for absence, real contact information, entry credentials or access tokens | Never included in appointment, report, fixture content or review projection. Credential custody stays with facility's own authorized systems. |
| Other context or unauthorized recipient | Denied by finite fixture projection check; no inferred access or public distribution. |

Closed exact field sets are checked for the synthetic appointment and report, as well as linked evidence messages; no user-supplied arbitrary report or credential content is accepted by this exercise. The checker is not a generalized secret scanner, field policy, access controller or authentication system. Do not pass real data to it. Actual recipient roles, source custody, allowlists, policy and permissions must be verified by owners independently. No reason for absence displayed, and no private state transferred between contexts.

## Reusable model and recipes

| Model | Recipe | Candidate World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Minimal bounded three-role rehearsal of request, coverage and receipt. |
| capability | review-context | lab (default), review | Fuller multi-role context with independently scoped review and typed references relation: owner-authorized minimum receipt only. |

Both recipes use only this local model and organization, territory and language parameters. Assembly reuses it under independent community centre and campus archive scopes, English/French language parameters only; no translated content or shared identity. Real World boundaries: facility booking/host policy stays in local facility context, service case and visit records in its authorized operational context, report receipt only to permitted centre recipient. No native World per electrician; no native cross-Universe read, global scheduling, shared private dataset or publication authority.

Candidate reuse: W069 facility booking and outage/access coordination, W085 room/event availability, W072 retry of locked-counter delivery and exact recipient receipt, W062 role coverage handoff. These are source analogies or proposed companion packs, not dependencies or assumed implementations. Example proposed composition: facility service visit with reviewed W069 room coordination and W067 appointment/report receipt; separate owner authorization for every handoff. Integration later selects reviewed components.

## Owner references and binding decisions

| Capability | Decision |
|---|---|
| koa-workflow.role-rehearsal | Required reference to verified W/M graph and owner Studio tooling. |
| kontexte.mission-frames | Optional reference to existing salle-a-configurer (room-to-prepare) frame in pinned index. Contextual analogy only, not a qualified service or access procedure. |
| orgo.operational-work | Required unresolved handoff proposal: request/case, appointment, documentary host coverage, attendance and report receipt. Orgo owns operational case/task/effects; no direct state write, authorization or deployment. Facility owner retains admission decisions. |
| kor.mobile-projection | Optional reference because source D02 names Kor My visits. Owner-filtered accepted visit status projection only, no cross-tenant inbox or global schedule. No supported adopted project projection in capture. |
| keyflow.parameter-forms | Omitted: future declarative form preview could be useful after exact field/policy review, but this finite evidence exercise does not require a form engine. Do not copy KeyFlow or infer grants. |

No fabricated native contract or permission. Facility access/booking owner, authorized host and report recipient, application owner version, exact interface semantics, actual permissions, field policy and signed receipts remain unresolved. Catalogue entries are design evidence, not permission. DaaT external only; no active declared connection; IK only by exact owner adoption.

## Reproduction

From repository root in an isolated review copy:

    python -m orkestra validate
    python -m unittest discover -s tests -v
    node --test tests/launchpad.test.js
    python library/packs/role-w067/0.1.0/check_replay.py
    python -m orkestra preview library/packs/role-w067/0.1.0/composition.json
    python -m orkestra assembly library/packs/role-w067/0.1.0/assembly.json

The checker is read-only, finite and opt-in; no owner runtime, access control, electrical safety assessment, signature/authenticity check, credential management or actual appointment. In supplied kOA-Workflow 1.2.1, authorized reviewers can open kOA-Workflow-Studio.html offline, choose 100 roles → W067 → Brief → Rehearse the interruption; inspect recovery and History (docs/studio.md, docs/contract.md). No native session, import or owner qualification was performed. REVIEW.md and validation-evidence.json contain actual validation, digest and isolation evidence and admission limits.
