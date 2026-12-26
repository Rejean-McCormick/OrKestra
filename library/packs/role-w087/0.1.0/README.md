# R087 — Librarian: How many repairs can we book?

Version 0.1.0; candidate_design_only. Reusable multi-role capability to review appointment capacity from confirmed volunteer hours and reserved tables, resolve conflicts and propose a privacy-minimized calendar. All organizations, clinic dates, repair types, volunteer labels, commitments, handles, receipts and outcomes are fictional. No actual repair instructions, calendar publication, bookings, volunteer grants, identity, generic scheduler, or workflow runtime.

## Roles and accepting boundaries

The librarian sees the approved clinic constraints and aggregate availability, receives branch table reservations and scoped skill/availability replies, owns the local slot-numbered draft and review, proposes the calendar after capacity checks, and hands current time/type handles to an authorized calendar owner. The librarian may reject unsupported or conflicting proposals but cannot make a volunteer's commitment, reserve real tables, add a patron or publish in the owner application. All real effects require explicit owner authorization and verification.

| Local role | Verified W references and caveats | Contribution and acceptance |
|---|---|---|
| Librarian | W087 exact focal actor | D01/D04/D05/D06; proposes booking policy and roster, tests concurrency and reviews calendar routes; authorized branch and calendar owners must accept. |
| Branch assistant | W087 exact source actor, W069 Building superintendent analogy | D02: offers reservation proofs for table-hours; branch resource calendar owner retains the reservation authority. |
| Volunteer lead | W087 exact source actor, W010 Community volunteer analogy | D03/M34: receives volunteer confirmations and coordinates both room leads; confirms only current scoped reply, not identity or staffing mandate. |
| Volunteer | W010 exact focal role is an analogy; W087 names volunteers as collaborating resource | May accept or decline time/skill scope, never silently reassign. Lead verifies reply. |
| Other room lead | W087 M34 action identifies both room leads; W085 event coordinator analogy | Accepts a separate plan for competing room; no new native D or W ID. |
| Patron | W087 public appointment boundary, W052 visitor analogy | Sees offered time and broad type only, selects opaque handle; real reservation requires calendar-owner policy. |
| Independent calendar reviewer / patron | W087 and W052 | Reviews candidate route receipt and time/type fields; no private roster access. |

No exact independent W title for branch assistant, lead, other room lead or patron has been asserted; closest verified references and explicit source actor labels above are design analogies only. Role labels and translations do not confer credentials, identity or permissions.

## Model and recipe matrix

| Recipe | Local model(s) | Default | Use |
|---|---|---|---|
| focused | capability | lab | Multi-role clinic capacity rehearsal. |
| review-context | capability + calendar-review | lab | Separate context reviews an authorized public-field projection and exact opaque selection receipt; no private record share. |

Both accept organization, territory and language; English initial content and stable identifiers support offline review, no permission inheritance by locale. The capability model is not a single-role native World. A library branch World could compose clinic planning with owner-controlled room scheduling, volunteering and patron-calendar Worlds, or a theatre can reuse the same functional pattern with its own desks and skill constraints. Candidate references R010 (volunteers), R069 (venue constraints), R085 (event coordination), R052 (visitor reception) are proposed only; no sibling imports, assumed status or runtime access. Any real native World assembly/release remains with Worlds Manager and the authorized owners.

## Exact workflow coverage

Source: kOA-Workflow_Code_snapshot.zip / data/roles/W087.json, 1.2.1, SHA-256 87f5e994fdd2705ab061d862a29eaf51c8cec39a3ad3d3b1b3202d008b563675. The table maps source decisions, patterns and actors to local steps, not upstream-native IDs.

| Source decision | Pattern | Actor | Local step / fixture | Source guard and local review |
|---|---|---|---|---|
| D01 | M08 | Librarian | step-01 | false; one listed repair per half-hour, one staffed table and eligible volunteer. |
| D02 | M10 | Branch assistant | step-02 | false; first table two hours, second table final hour; three clinic table-hours. |
| D03 | M26 | Volunteer lead | step-03 | true; confirmed hours and skill scope, nonoverlap, current revision and both room leads' resolution. |
| D04 | M30 | Librarian | step-04 | false; pair volunteer and table intervals, unique slot handles, six in original. |
| D05 | M32 | Librarian | step-05 | true; simultaneous trial at each window; one concurrent first hour, two second hour; over-limit candidate refused. |
| D06 | M48 | Librarian | step-06 | true; public calendar time/type/handle and current same-scope appointment route; no private record. |
| Before D04 | M34 | Volunteer lead | interruption/replacements | Source duplicate hour across two room assignments: hold extra slots pending replacement confirmation; preserve other confirmed work and separate room plan. |

D01 precedes D02/D03 independently. D04 requires both; D05 requires D04, D06 requires D05. Source guard=false does not bypass evidence or real owner authorization. Original duplicate hour is detected before D04: D03 current evidence is held, four valid first-table time slots remain prepared but unlisted, D02 reservation stays complete, V2's separate-room plan is retained pending explicit resolution. Replacement V3 confirms the affected clinic hour; the old duplicate V2 clinic commitment is superseded, V2 remains assigned in the other room, and V1 remains unchanged. There is no implicit room reassignment. The two-hour clinic itself has exactly 180 confirmed volunteer minutes and 180 table minutes after recovery. Kontexte neutral frame reparer-pour-un-autre exists in the verified index; it is a candidate analogy, not a native mission or World.

## Rehearse three distinct cases and a receipt-only review

| Case | Concrete time / staffing constraints | Result after scoped recovery | Unsafe draft overlap count → final |
|---|---|---|---:|
| original | 120 min, 30 min/appointment; T1/V1 both hours; T2 second hour; V2 offers same second hour in clinic and separate room | V3 explicitly confirms second clinic hour, V2 retained in other room. Six clinic slots, concurrency 1/1/2/2. | 4 → 0 |
| transfer | Community theatre costume-help desk: 60 min, 20 min/appointment; extra desk after 20 min; props-only helper not eligible for costume checks | Keep unsupported desk unlisted until eligible helper confirms. Five appointments, concurrency 1/2/2. | 0 → 0 |
| correction | Different branch, 120 min, two tables; second-hour volunteer withdraws, no replacement | Retain T1 availability and V1 confirmation, explicitly reduce advertised capacity to four slots (1/1/1/1). Two former handles remain withheld. | 0 → 0 |
| calendar-only | Independent review receives stale route receipt for other branch | Reject, review only an exact same-scope current receipt. No calendar publication. | Not applicable |

**Original success measure: Count bookings that overlap another appointment for the same volunteer or table.** Count each affected booking once even if it overlaps both volunteer and table or several other bookings. Use integer minutes and half-open [start,end) intervals; adjacent slots do not overlap. The original unsafe diagnostic includes two candidate clinic appointments and two explicitly fixture-scoped appointments in the other room (four total affected); after correction, all six clinic and two separate-room appointments are nonoverlapping. Before recovery nothing is listed; measure of an actual published calendar is unavailable, not zero. An unsafe draft may have zero overlaps yet still be disallowed due to invalid skill or missing/withdrawn commitment. The checker tests these independently.

The local reviewer derives the per-window limit as min(unique available reserved tables, unique eligible confirmed volunteers) for this single-skill fixture, excludes conflicting commitments and validates each declared numbered booking against both resources. It tests full concurrency and refuses an injected extra appointment at each window. It verifies exact unique route handles against current revision and times. It does not optimize real schedules or prove general matching algorithms, booking transactions, calendar races, real skills, capacity/safety or identity. No network calls. The candidate descriptions are broad categories, not repair procedures.

## Privacy projection and isolation

| Data custody | Allowed candidate | Excluded |
|---|---|---|
| Volunteer lead and branch owner | Scoped fictional availability, skill, table reservation and conflict references to authorized librarian | Contact information, identities and competing-room details outside authorized scope. No real private details. |
| Librarian private rehearsal | Current roster, resource/confirmation IDs, current revision, held-vs-prepared status | No globally shared roster, patron contact details or real record. |
| Public calendar | Appointment start/end; broad repair type; opaque non-personal slot handle solely to open matching appointment after review | Volunteer/table assignment, volunteer or patron details, other-room plans, source/evidence references, private revision internals. |
| Calendar route receipt | Exact scope, opaque handle, underlying appointment ID and revision for authorized review only | Cannot be reused across scopes. Public list does not contain route internals. |
| Separate review context | Separately authorized public fields and exact receipt reference | No access by same role name, pack ID or translated label. |

Fictional fixtures intentionally omit actual contact values. Unavailable substitute evidence means a slot remains unlisted, while a withdrawn reply or duplicate hour contradicts an earlier candidate and requires re-review. The original complete D02 table reservations and unaffected D03 reply rows are retained. All dossiers classified fictional/not_applicable with null review date; no actual public-source candidate or external source-record claims.

## Owner proposals, selected and rejected

- Required Workflow Codex reference: exact W/M and guard graph. Required Kontexte reference: existing neutral repair frame, only analogy.
- Required Orgo operational work proposal: source D01–D05 stations refer to Orgo work. Consulted v3 Case/Task/Workflow contract, owner scoping, effect/receipt and versioning boundary. Propose review of scoped roster and reservation references, not a new booking engine or real task assignment; no adopted appointment API.
- Required Konnaxion civic-context proposal for D06 public library calendar and calendar-review model receipt, because source names Konnaxion station. Civic context owner retains domain decisions and application scope; no evidence of a native booking interface, authorized public calendar write or route receipt profile. No civic decision finalization or native state write.
- Médiathèque evidence custody omitted: archival source preservation is not reservations or volunteer time. No accepted archive source/snapshot required. EncyKlopedia read-only knowledge and LattiK knowledge navigation omitted: scheduling a repair clinic is not acquiring or adjudicating encyclopedic knowledge. Spek editorial recipe omitted: minimal appointment time/type fields need no new article/layout workflow, translation or publication claim. May be future reviewed references for educational material but not coupled here. All prompt owner archive/catalogue evidence pins verified in source-verification.json.
- Real branch calendar, volunteer identity/confirmation/skill policy, public booking owner, access/permissions, receipt semantics, revocation, rollback, concurrency/idempotency and actual scoped qualification remain unresolved. Konfid and native app ACLs are authoritative. No external DaaT connection and no adopted IK profile assumed.

## Reproducible local checks

From repository root:

    python -m orkestra validate
    python -m unittest discover -s tests -v
    node --test tests/launchpad.test.js
    python library/packs/role-w087/0.1.0/check_replay.py
    python -m orkestra preview library/packs/role-w087/0.1.0/composition.json
    python -m orkestra assembly library/packs/role-w087/0.1.0/assembly.json

Inspect replay.json for initial constraints, evidence by decision, explicit interruption, replacement rows, prepared vs held handles and expected results. The local checker uses Python stdlib on fixed fictional records; no native execution, generic scheduler or database. Composition selects two local models with exact pack pin. Assembly uses exact pack/overlay hashes and two independent fiction scopes with required unresolved owner handoffs blocked. No native effect/import or cross-scope data access. Test outputs and negative pin checks in test-results.json.

For an authorized copy of Workflow Codex 1.2.1, open kOA-Workflow-Studio.html offline, select 100 roles → W087 or #W087/D01. Follow actual source actor and guard review, and use native M34 interruption before D04; owner docs/contract.md documents session/recovery mechanics and retention of unaffected branches. Owner CLI node tools/cli.js plan W087 can inspect its actual plan, and actual koa.workflow/1.0 session replay is supported by that owner. This replay fixture is not a native session and must not be imported as one. Owner tooling not executed or qualified for this assignment.
