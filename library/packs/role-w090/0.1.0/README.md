# R090 — Sports coach: Practice moves to the east field

Version 0.1.0; candidate_design_only. Reusable team coordination laboratory for a changed practice/meeting occurrence, confirmed replacement venue/time, adult availability, fresh private responses and arrival review. All locations, dates, family-unit labels, adult labels, responses, reservations, arrivals and receipts are fictional. No real minors, adults, family contact information, travel plans, identity, venue booking, attendance or publication. This is not a scheduling, supervision, notification, health/sports advice, or attendance authority.

## Roles and accepting boundaries

The sports coach sees scoped closure, replacement booking and assigned-adult availability proofs; receives current private family responses and the assistant's private arrival sheet; owns the local revision and rehearsal review, proposes a corrected occurrence and restricted team notice only after matching booking/staff evidence, and reviews unresolved attendance discrepancies privately. The coach cannot make real bookings, promise adult safety coverage, act for a family, infer consent, or send a real notice. Venue owner accepts its reservation, adult roster owner verifies qualification/coverage, team owner and family representatives supply permissions and responses, calendar owner accepts only the approved occurrence update.

| Local role | Verified W references and caveats | Responsibility and recipient |
|---|---|---|
| Sports coach | W090 exact focal actor | D01/D04/D05/D07 and M42; retire old plan/replies, reconcile revised plan, review privately; respective owners accept actual effects. |
| Field scheduler | W090 exact source actor; W069 Building superintendent and W085 Event coordinator analogies | D02: supplies exact replacement reservation and entrance to coach; venue owner retains authority. |
| Assistant coach | W090 exact source actor; W010 Community volunteer analogy | D03/D06: obtains adult coverage replies and records private arrivals; actual staff owner verifies qualification. |
| Family representative | W090 explicitly references participating families; W002 Parent or guardian analogy | Accepts, declines or does not respond to changed arrangements, separately; no inferred promise or authority. In adult variant equivalent private participant response. |
| Participant | W090 source participation outcome; W085 arrival-rehearsal analogy | Arrives at agreed gate, no treatment of arrival as acceptance, no invented participant role ID. |
| Team calendar steward | W090 M42 source calendar context; W085 Event coordinator analogy | Receives exact occurrence amendment proposal, preserves separate booking, authorized calendar owner accepts. |
| Independent notice reviewer | W090/W085 | Reviews exact occurrence and team-facing time/venue candidate and receipt, no family data or independent effect. |

All W references outside W090 are closest design analogies only, not upstream actor maps or authority. Role labels, translations and access to a source file are not identity or permissions.

## Model and recipe matrix

| Recipe | Local model(s) | Default | Use |
|---|---|---|---|
| focused | capability | lab | Multi-role practice change and private attendance rehearsal. |
| review-context | capability + notice-review | lab | Separately controlled notice receipt review, only authorized venue/time and opaque occurrence reference; no individual records. |

Both take organization, territory and language; stable IDs and timing fields support offline review, not locale-dependent authority. A sports club could combine this reusable capability with a venue reservation World and independently governed family communication context; an adult recreation club can reuse it with its own venue and membership context without sharing attendance or identities. Proposed sibling references R085 event coordination, R069 facility availability, R002 family response, R010 volunteer scheduling are design-only, no sibling imports or implied readiness. Native World/Universe release and context boundaries stay with Worlds and owner apps. The local model is not a native one-role World.

## Exact W090 source decision coverage

Source: kOA-Workflow_Code_snapshot.zip / data/roles/W090.json, version 1.2.1, SHA-256 84d6af5cb366f26da05e72f135149287b8c55a661e0f755dfc8f3b5df43be64b. Original D/M IDs and station labels are mapped to local steps, not claimed as native local decision IDs.

| Source | Pattern | Actor | Local step / evidence | Source guard and review |
|---|---|---|---|---|
| D01 | M39 | Sports coach | step-01 | false; closure, old occurrence suspended and all old replies invalidated. |
| D02 | M10 | Field scheduler | step-02 | true; scoped later reservation, entrance, time interval. |
| D03 | M13 | Assistant coach | step-03 | true; assigned adult replies at exact revised venue/occurrence cover full hour, not real supervision certification. |
| D04 | M43 | Sports coach | step-04 | true; match reservation, staff refs and dated revision. |
| D05 | M07 | Sports coach | step-05 | true; corrected occurrence, next week intact, exact scoped receipt, fresh private requests and accept/decline/pending statuses. |
| D06 | M17 | Assistant coach | step-06 | false; private dated arrival sheet at current gate/occurrence/revision. |
| D07 | M23 | Sports coach | step-07 | true; reconcile current reply and arrival for each participating family unit; private reviewed gaps, no old reply. |
| Before D05 | M42 | Sports coach | interruption/calendar_replacement | Source old west-field occurrence: replace exact occurrence linked to later reservation; preserve next week's own booking. |

D01 precedes parallel D02 and D03; D04 needs both. D05 depends on D04 plus scoped occurrence recovery; D06/D07 follow. In every case D01–D04 retained while D05–D07 are held on the stale calendar. D02 and D03 are independently retained on the other's withheld confirmation when their own evidence stays valid. Source guard=false does not waive evidence or actual permission. The verified Kontexte neutral frame horaires-contradictoires (group calendar conflict) is an analogy, not a native mission or operating World.

## Rehearsal cases and measure

| Fixture | Trigger and recovery | Expected reviewed fixture result |
|---|---|---|
| original | Youth practice west field closed 10:00; east gate 11:00–12:00. Stale old occurrence replaced against exact new booking, next week unchanged. | Four old acceptances set aside. Two fresh accepts with arrivals, one decline, one pending; zero old replies carried over. |
| transfer | Adult recreation club upper gym 13:00 replaced by community room 15:00–16:00. Accidental whole-series edit corrupted following-week reference; restore its independent original record and correct only selected occurrence. | Three old accepts set aside; two fresh accepts/arrivals, one decline; zero old replies carried over. |
| correction | Another fictional youth team moves north field 09:00 to south gate 10:00–11:00. Recover exact calendar occurrence, then one pending family arrives and one current confirmed family is absent. | Hold unexpected arrival until fresh private accept and review before participating; record absence independently. Two participants, one decline, one privately reviewed no-show; zero old replies carried over. |
| notice-only | Independent reviewer receives receipt from next week and older reservation. | Reject stale receipt, accept exact scope/occurrence/revision/reservation/notice hash only in fixture; no private data or actual dispatch. |

**Original success measure: Number of old attendance replies that carried over without fresh confirmation.** The old accepted response references are explicitly invalidated. An old draft would contain 4, 3, and 4 stale acceptances respectively (diagnostic only, all blocked prior to recovery); final participating records require an exact current private reply and matching arrival, and measured old-reference count is 0 in all full rehearsals. Before recovery no participating list is validated, so the final measure is unavailable, not falsely zero. Counts are fictional family/participant units, not actual individuals. Pending status is not a fabricated response or permission; no answer is no confirmation. A private decline contradicts participation on that plan, not authorization to publish details. Correction case follow-up for an unexpected arrival requires a fresh same-revision reply after arrival but before fixture participation; accepted absence remains privately reviewed and is never recorded as arrival. Existing permission is not reused based on a similar time or venue.

The checker compares exact current occurrence/reservation, preserved next-week record, time coverage, notice digest, request/reply and arrival timestamps, current revision, private channel, unique reference, pending/decline, private follow-up and final participating records. SHA-256 of fictional JSON plan/notice is a local comparison pin, not a signature or owner receipt. Actual staff adequacy, safety, family consent and travel feasibility require authoritative review; no sports or transport procedures or advice.

## Privacy projection and isolation

| Custody | Authorized candidate | Private / excluded |
|---|---|---|
| Venue scheduler / assigned adult roster | Exact scoped reservation and availability proof to authorized coach | Calendar internals, staff contacts, qualification and unrelated bookings. |
| Coach / assistant private review | Exact current request/reply status, opaque family or adult unit, private arrival and gap review as needed | Real family names, contacts, travel plans, home locations, age, health and attendance details; no actual private values supplied. |
| Team notice candidate | Confirmed venue with entrance, start and end only, after both confirmations and exact occurrence recovery | No names, replies, travel plans, attendance, staffing details, booking refs or separate future occurrence. |
| Separately authorized receipt review | Venue/time and opaque scoped occurrence/revision/reservation/notice digest receipt | No private response roster or unrelated team calendar. |
| Other activity context | Its own independent schedule and role labels | No grant from same family-unit token or pack/recipe ID. |

All fictional dossiers not_applicable freshness with null review dates; no actual public-source candidate or external source-record claim. Unavailable reply or missing receipt does not imply contradiction or consent; a decline or stale revision is a specific conflicting/noncurrent record. No real family communication, public sharing, operational bookings or safety certification.

## Owner binding selection and unresolved handoffs

- Required Workflow source reference and Kontexte neutral frame reference; design metadata only.
- Required Orgo operational review proposal (source W090 operational stations). Consulted v3 Work/Case/Task and version/effect contracts, organization authority, actual owner services and receipts; no adopted W090 reservation, recurrence or attendance request profile established. No state write, scheduling engine or actual assignment.
- Optional Kor mobile projection proposal for D05 private replies, because source names Kor team message surface. Kor 0.7.0 projection and local/offline UX retain owner-filtered access; no transport confers permission, no owner identity/grants, no cross-tenant inbox or hidden notification service. Fuller notice-review recipe requires a Kor projection-review proposal; real receipt remains unresolved. Source "send" is a fictional handoff only.
- Akor learning participation omitted: sports/recreation practice is not an authenticated learning mission. Integration guide describes draft contracts, not live teacher/student authority; no automatic classroom role or grant.
- Real venue/field scheduler, team calendar/recurrence owner, messaging/attendance owner, family identity/authorization, data protection, access policy, receipt semantics, idempotency and operational qualification all unresolved. Konfid/local app ACLs remain authoritative. No DaaT or IK adoption implied; no native effect or operational deployment.

## Reproduce

From OrKestra root:

    python -m orkestra validate
    python -m unittest discover -s tests -v
    node --test tests/launchpad.test.js
    python library/packs/role-w090/0.1.0/check_replay.py
    python -m orkestra preview library/packs/role-w090/0.1.0/composition.json
    python -m orkestra assembly library/packs/role-w090/0.1.0/assembly.json

Inspect replay.json for initial old plan, scoped independent reservation and availability records, decision proofs, entire target and next-week occurrence records, M42 replacement, requests, responses, arrivals, expected statuses and private recovery. The Python checker is confined to these fixture shapes, no actual workflow executor. Exact composition and binding pins verified. Assembly has independent fictional contexts; required proposals remain blocked, no native effect/import or cross-scope data access. See test-results.json for command outcomes.

For an authorized supplied Workflow Codex 1.2.1 snapshot, open kOA-Workflow-Studio.html offline and choose 100 roles → W090 (or #W090/D01). Review M42 interruption before D05 via owner Studio, exact actors and guard evidence. Owner docs/contract.md documents local sessions, manual review and retention of unaffected branches; owner CLI node tools/cli.js plan W090 can inspect actual plan. The supplied fixture is not a koa.workflow/1.0 session; do not import it as one. No owner tools executed or qualified in this assignment.
