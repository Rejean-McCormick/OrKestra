# R022 — The referral with no return call

**role-w022@0.1.0 · revised candidate design only · fictional administrative referral coordination**

W022 describes a patient who has a hearing-clinic referral receipt H62 but does not know which office will call. The reusable capability connects a verified receipt to the receiving desk's acknowledgment, the patient's private callback choice, an agreed call date, a named fallback contact, and patient read-back. Confirmation is a commitment to a next coordination step, **not proof that a call, booking, consultation, diagnosis or clinical procedure occurred**. Nothing here creates a native World per physician or handles actual patient data.

## Roles and acceptance boundaries

| Local role | Verified source mapping | Sees / receives | Owns or proposes | Acceptance |
|---|---|---|---|---|
| family-physician | W022 focal D01/D04 | Scoped receipt, current intake acknowledgement, chosen permitted channel and agreed date | Matches referral and receipt, proposes call plan, names the missed-call follow-up contact | Intake explicitly agrees desk/date; patient confirms read-back; practice contact accepts assigned fictional follow-up. Klinik retains private record authority |
| intake-coordinator | W022 authored D02 and M38 exception; W026/W036 limited intake analogies | Exact referral number, necessary scheduling fields and current desk route | Confirms receipt and expected callback date, verifies moved-desk extension token | Family physician reviews scope and plan; no actual carrier, operator or clinical assignment accepted |
| patient | W022 authored D03/D05; W007 and W028 limited analogies for preference and privacy | Own accepted call plan, booking desk, expected date, fallback contact | Chooses private callback route and whether a generic message may be left; may withdraw or replace choice; confirms read-back | Intake and physician receive only necessary permission/scheduling fields; no one grants consent for the patient |
| practice-contact | W022 named D04/D05 fallback participant, not separate source decision actor; W026 receptionist is limited analogy | Referral number, next expected date and assigned follow-up label only | Accepts fictional responsibility if expected call is missed; does not claim actual call or booking | Patient sees fallback label; actual assignment requires the domain owner and separate authorization |

W026 describes disambiguating similar bookings, W036 counter receipts, W007 patient preference, and W028 privacy-preserving referral intake. They are verified source references for limited analogies; no exact W role is claimed for intake coordinator or named practice contact. The community-service transfer uses administrative requester/worker equivalents as a pattern analogy, not a professional medical role. No role label, translation or reference confers real authority.

## Source-to-local coverage

Original file: kOA-Workflow snapshot, `data/roles/W022.json`. All local step IDs are draft references, not actual upstream decision IDs. Source guard denotes explicit Workflow Studio confirmation; it is not identity or policy authorization.

| Native decision | Pattern | Actor | Local step / evidence | Source prerequisites | Guard |
|---|---|---|---|---|---|
| D01 | M04 | Family physician | step-01: exact scoped original receipt, date and destination | none | false, evidence still required |
| D02 | M26 | Intake coordinator | step-02: current receiving-desk acknowledgment linked to receipt, office, extension token, next call date | D01 | false, availability must be established |
| D03 | M07 | Patient | step-03: patient-chosen private callback and explicit allow-message/no-message choice, exact current revision | D01 | true, explicit fictional patient confirmation |
| D04 | M29 | Family physician | step-04: agreed call plan, current desk verification, matching choice and explicit named fallback acceptance | D02, D03 | false, specific evidence still required |
| D05 | M37 | Patient | step-05: patient read-back of both contacts, expected call date, permitted channel and confirmation date | D04 | true, explicit fictional read-back |
| Exception before D04 | M38 | Intake coordinator | Current desk extension verified in scoped synthetic evidence; supersede retired route | D02/D03 review | no D04 accepted on stale evidence |

Original recovery: the booking desk moved. Check the extension on the receipt against the current desk directory; request the current extension and replace the old one on the call plan. The role lab preserves the independently completed patient choice (D03) when D02 is withdrawn or absent. When the patient withdraws a callback choice, it instead keeps the independently confirmed D02 and holds D03–D05 until the patient expressly provides a new choice. Do not treat silence, an original receipt, a role name or a previously accepted channel as present authorization.

Kontexte's pinned index contains frame `messagers-en-mouvement`, an optional analogy for the non-clinical communication transfer. No mission is created or adopted. Workflow source locations name Klinik, Orgo and Kor, retained as historical design references, not usable native routes.

## Concrete fictional scenarios and measurement

All dates, labels, channels, extension tokens and follow-up owner names are wholly fictional/non-dialable samples; no personal contact detail, clinical reason or real patient record is included. Two unrelated organizations deliberately reuse label H62.

| Scenario / scope | Receipt / next call plan | Interruption and recovery | Confirmation day | Calendar days |
|---|---|---|---|---:|
| original / fiction-h62-a | 2030-01-02 / 2030-01-08 | Former booking desk retired. Hold D02/D04/D05, preserve private callback and no-message choice. Verify current fictitious booking desk B token and practice contact A | 2030-01-05 | 3 |
| transfer / fiction-community-b | 2030-02-10 / 2030-02-18 | Non-clinical community service counter: receiving acknowledgment absent, not evidence of refusal. Hold D02/D04/D05, keep private channel and generic-message-only choice, obtain scoped acknowledgment and service contact B | 2030-02-15 | 5 |
| correction / fiction-h62-c | 2030-03-01 / 2030-03-10 | Callback choice and message permission withdrawn. Keep current intake confirmation; hold D03/D04/D05. New explicit private channel plus no-message choice, now link to practice contact C | 2030-03-07 | 6 |

**Source success measure:** Days from the referral receipt to the patient confirming who will call and when.

The checker subtracts validated fictional ISO calendar dates; it does not measure real elapsed time, waiting-list performance, urgency, actual access, or time to a clinical service. Before a current D05 read-back, the result is unavailable, not zero. The date of the expected next call remains distinct from the confirmation date. No actual call, generic message, task assignment, appointment, service admission or medical referral is made. The initial receipt does not establish that another owner has accepted a request. Missing intake evidence remains unavailable; a withdrawn route/consent is known not current, and earlier artifacts remain inspectable historical records.

### Reproduction

From repository root:

```sh
python library/packs/role-w022/0.1.0/check_replay.py
python -m orkestra validate
python -m orkestra preview library/packs/role-w022/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w022/0.1.0/assembly.json
python -m unittest discover -s tests -v
node --test tests/launchpad.test.js
```

Read replay.json in order: independent source receipt, intake and choice evidence; interruption's historical/current/blocked steps; current desk verification, callback revision, fallback acceptance and plan; read-back and expected date difference. The `fixtures/` files are mock administrative receipts, acknowledgments, callback choices and call plans with raw SHA-256 pins. The inherited check_replay.py is a manual test for this recorded fixture route, not a Workflow engine, actual consent service, call system, appointment system or authorization mechanism. It exercises exact bytes, scope/referral number, revisions, independent branches, current desk/fallback, withdrawn choice, guard checks, dates, private field allowlists and neutral message-preview rules. No network or owner service is used.

For qualified owner replay only, open the captured standalone `kOA-Workflow-Studio.html`, choose **100 roles**, select W022, inspect Brief and **Rehearse the interruption** (R1 before D04); record fictional evidence, inspect Layout and History for independent D02/D03 branches and confirm guarded D03/D05 as displayed. Snapshot docs/studio.md and docs/contract.md describe role-aware plan/session tooling. OrKestra replay.json is not a native Studio session. No native Studio trial or conversion was performed.

## Recipes and scope

| Model | Recipe | Candidate World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | One scoped follow-up collaboration including the patient, physician, intake and designated fallback participant |
| capability | review-context | lab (default), review | Independent instances of the design with their own example records; only a proposed minimized status receipt subject to owner review |

Both recipes carry organization, territory and language. Assembly demonstrates distinct fictional practice and community-service scopes using exact same design bytes, without shared referral data or grants. One actual World may contain all actors; separately owned organization/data/lifecycle scopes justify separate Worlds only after explicit owner decisions. Relation/reference is not native permission, publication, data join or execution.

Candidate reuse after maintainer review: R007 for patient-selected format and authorized personal projection; R021 for private source documentation versus a minimized shared status; R026 for registration receipt disambiguation; R028 for patient-specific contact choice and privacy; R036 for counter intake acknowledgment. R003/R007/R021 are separately prepared candidates, not presumed admitted or dependencies. E018/E038 and P008/P009/P022 may review the scope/receipt/permission boundary independently. No sibling pack is a local required dependency.

## Privacy projection

**Source boundary:** Use the referral number for scheduling. Keep the reason for referral in the restricted record.

| Field group | Patient / assigned practice | Assigned intake | Named missed-call contact | Public / other scope |
|---|---|---|---|---|
| Scoped referral number and next date | Yes | Yes | Yes | No |
| Booking desk, non-dialable extension token and callback choice/message rule | Own agreed plan | Minimum necessary only with current permission | No callback route | No |
| Fallback follow-up contact | Own agreed plan | Not required by this projection | Own responsibility | No |
| Referral reason, appointment/clinical details, actual names/phones, restricted record, consent source file | Not exposed by scheduling projector; actual owner retains restricted record | Never | Never | Never |

The exclusion canary is a synthetic marker, not a clinical reason. Exact fixture principal, scope, referral ref, plan revision, enabled grant and matching audience are required; neither same H62 label nor translated role names grant access. Held or revoked permission prevents projection of a call plan or a generic message. The no-message choice prevents even a generic preview; explicit generic-message permission only allows synthetic neutral text with no referral, condition, destination, contact or identifier, never actual sending. A named fallback does not inherit callback permission. Authorization for actual notification, booking and record access remains with real owner and app-local policy; the fixture is neither an actual consent nor a real data-release receipt.

## Owner references, selected boundaries and gaps

| Owner capability | Selection | Purpose and limits |
|---|---|---|
| koa-workflow.role-rehearsal | required reference | Exact W022 graph and guards; related W refs for documented analogy, no native executor |
| kontexte.mission-frames | optional reference | Existing message-relay frame analogy; no adopted mission |
| klinik.clinical-simulation | required reference | Respect owner-private record/clinical-documentation boundary. Fictional engineering context only; no actual patient record or clinical functionality |
| konfid.policy-binding | required reference | App-local authorization and separate scope; observed bridge still requires production decision, no universal grants |
| orgo.operational-work | required handoff proposal | W022 source intake station. Owner-reviewed fictional callback coordination only, minimized referral-number scheduling and explicit choice. No actual Case/Task mutation, booking, notification, or reason; current supported interface/adoption/receipt unresolved |
| Pathos | not selected | Pathology reference knowledge irrelevant to the administrative callback; private/unqualified, no use |
| Mediatheque | not selected | Source preservation/integrity responsibility verified, but no need to move private referral receipt into a corpus or source-custody service; no accession/permission/semantic authority assumed |
| Kor | not selected | Source locations retained, but no native mobile delivery needed in this fixture; a future separately authorized owner-filtered view could be reviewed. No global shell or inferred route |

No native owner is contacted, modified or activated. No DaaT connection, IK adoption, actual recording, external factual claim, or real authorization is assumed. Review owner contracts for exact versions and modes, independently qualify minimal field projection and receipt/consent revision, and obtain explicit scope authorization before real use.

See REVIEW.md, source-verification.json, test-results.json and digest-changes.json.
