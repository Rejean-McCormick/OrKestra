# R018 — School principal: Two classes leave the east wing

**Candidate design only.** Authored fictional room tokens, abstract route references, time slots and delivery observations. No real school, building layout, student record, individual accommodation, operational directions, accessibility certification, actual booking, delivery or safety decision.

## Purpose and role boundaries

W018 demonstrates how a principal compares competing requests for two accessible rooms during the same period, preserves independent evidence when one hold conflicts, checks separate teacher acknowledgements, and prepares class-specific notices. Private individual accommodation information and reasons never appear in the class notice.

| Local role | Sees / receives | Owns or proposes in this fictional lab | Handoff / acceptance boundary |
|---|---|---|---|
| school-principal | Class-level sizes/slot and requirement, scoped holds, dated access indicators, acknowledgements | Proposes matches, conflict review and class-specific notice; does not certify an actual room or grant access | Clerk renews affected fictional hold, teachers acknowledge, intended audience inspects notice |
| timetable-clerk | Requested sizes/slot, candidate rooms and independent reservations | Fictional hold records and replacement revision | Principal compares holds and facility evidence; actual booking owner unresolved |
| facilities-coordinator | Abstract room observation records and class-level requirement | Dated synthetic access evidence, current/withdrawn status | Principal reviews evidence, teacher checks assigned room and opaque route label; no facility certification |
| teaching-team | Own class assignment and route reference | Two distinct fictional teacher acknowledgements, one per class | Principal prepares scoped notice and compares delivery evidence |
| family-recipient | Only own class room and route label | Receives/inspects intended class notice in fixture | No inspection of other class or individual accommodations; real delivery must be owner-authorized |

First four are exact authored W018 actors. Family recipient is a material audience in W018's trigger/outcome but not a native step actor. W002 Parent or guardian is a verified closest family communication analogy, not a W018 actor ID or authority. The two teacher records are instances of the authored teaching team, not independent native roles. Transfer roles are analogies for adult workshop groups. No role label or translation confers membership or permissions.

## Source-to-local coverage

W018: `kOA-Workflow_Code_snapshot.zip / data/roles/W018.json` (1.2.1), SHA-256 `0f06d5dadf9541365e3a3bbf29067b9c14e6e707ea10dca0061bfd643f867c1f`. W002 verified separately. Source identifiers here are mapping annotations; local steps use separate IDs. Pattern records and guards checked against source and frozen upstream index.

| Source decision | Pattern | Actor | Local step / replay evidence | Guard and prerequisites |
|---|---|---|---|---|
| D01 | M03 | School principal | step-01 / initial_state.requests | false; two scoped class sizes/slot/requirement |
| D02 | M10 | Timetable clerk | step-02 / holds_before, holds_after, other_holds | false; needs D01; distinct room holds and capacities |
| D03 | M17 | Facilities coordinator | step-03 / route_checks | true; needs D01; dated abstract observation and explicit fictional confirmation |
| D04 | M30 | School principal | step-04 / recovery, assignments, refused_candidate | true; needs D02/D03; compare no-conflict current hold, size and current route indicator |
| D05 | M26 | Teaching team | step-05 / acknowledgements | true; needs D04; separate teacher confirmations linked to exact assignment and route reference |
| D06 | M47 | School principal | step-06 / notices, fixture_receipts, events | true; needs D05; two exact class audience projections and synthetic delivery markers; count authored event observations |
| Exception before D04 | M34 | School principal | interruption / recovery | Choir also holds room 12. Renew affected hold to checked replacement before assigning either class; no overlap. |

D01/D02/D03 can complete before conflict discovered. During interruption D02 affected class-A hold is held, D04–D06 blocked; D01 and independent D03 route evidence, class-B hold and other bookings retained unchanged. After reviewed replacement D02 complete, D04 available, D05–D06 still blocked. Both assignments must be checked before separate acknowledgements and notices. Missing or withdrawn route evidence is unavailable, not proof of suitability; changed room, inadequate seats or overlapping hold is conflicting evidence. No inferred approval/reassignment or actual room operation.

**Source success measure:** Count wrong-room arrivals and requests for new directions on the morning of the move.

## Concrete fictional rehearsals

All room identifiers, relative slots, group counts, route labels and dates are artificial. There is no real floorplan, route geometry, physical instruction or actual safety statement. Numeric slots use half-open intervals: a fixture reservation ending when another begins is nonoverlapping in this model, but that is not a real booking policy.

| Case | Requests / conflict | Scoped recovery | Expected fictional measure |
|---|---|---|---|
| original / school-a | 20 and 24 participants, slot [0,3). Choir also holds room-token 12. | Replace A's 12 with 14 (capacity 26), B retains 16 (28); insufficient 18 refused; valid dated abstract route observations retained. Adjacent slot on 14 is not overlapping. | 0 wrong-room arrivals, 0 new-direction requests. |
| transfer / community-b | Adult paper-craft and reading workshops, 12 and 18 participants, slot [1,4). Display conflicts with L2, L9 insufficient. | Replace A with L7 (16), B retains L5 (22), separate group notice analogy. | 0 wrong-room arrivals, 1 request for new directions; follow-up retained. |
| correction / school-c | 18 and 22 participants, slot [0,3); music club conflicts with 32, alternate 34 route observation explicitly withdrawn. | Refuse 34; renew A to currently checked 36 (24), B retains 38 (26). Reject stale notice, current assignment and teacher acknowledgement separately linked. | 1 wrong-room arrival, 2 new-direction requests, total 3 observations; further communication review proposed. |
| notice-review / school-c | Draft contains synthetic private reason and obsolete room token. | Reject; reconstruct exact current class-only payload, no real release. | Local clean projection accepted as fixture only. |

The two counts come from explicit uniquely identified authored observation events, not predictions or causal claims. The correction has nonzero fictional outcomes despite coherent final documentation; a valid notice fixture does not prove real receipt or successful arrival. No actual directions, routes, accommodations or safety advice are generated. All route references are opaque fabricated tokens.

### Inspect and replay

`replay.json` contains shared initial time slot, requests, original/current holds, conflicting and adjacent bookings, dated abstract route observations, guards, scoped exception, refused candidate and evidence digests, assignments, acknowledgements, notice envelopes and delivery markers, authored observation events, expected pre-interruption/blocked/unblocked statuses and counts, independent adult training reflections and class notice projection. Run:

```sh
python library/packs/role-w018/0.1.0/check_replay.py
python -m orkestra validate
python -m unittest discover -s tests -v
node --test tests/launchpad.test.js
python -m orkestra preview library/packs/role-w018/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w018/0.1.0/assembly.json
# Expected rejection, exit 2:
python -m orkestra assembly library/packs/role-w018/0.1.0/negative-binding-pin.json
```

The checker is specific to the authored example, not a room solver, accessibility assessment, messaging system, real scheduler, arrival tracker, policy engine, authentication or workflow runtime. It checks interval conflicts, capacity, current explicit fictional access markers, matching record revisions and scope, exact acknowledgement and receipt markers, class notice allowlist and duplicate-event refusal.

Owner-native rehearsal inspection (not executed): authorized developers may open the pinned `kOA-Workflow-Studio.html` offline, choose 100 roles → W018 → Brief → Rehearse the interruption. Source README and `wiki/Command-Line.md` document Node.js 24: `node tools/cli.js rules W018`, `node tools/cli.js plan W018 R1`, `node tools/cli.js session W018 R1 > W018-session.json`, then Studio Files → Open a saved session or `node tools/cli.js replay W018-session.json`. Confirm R1 using owner rules; use owner-format fictional sessions, never this local replay as a native import. No adapter, import compatibility or native execution qualification asserted.

## Model and recipe matrix

| Recipe | Models and keys | Default | Boundary |
|---|---|---|---|
| focused | capability / lab | lab | Four authored actors plus family audience, private matching evidence and class notice rehearsal |
| review-context | capability / lab; class-notice-review / review | lab | Independent class-scoped presentation boundary, typed references only; no private accommodation transfer |

Both recipes accept organization, territory and language. Assembly reuses the same pinned pack/overlay in school-a, community-b and school-c; only school-c selects the fuller recipe. `composition.json` previews fuller two-model context. No native World is created because one focal role exists. A real context would remain within the owner's institution, timetable/booking/facilities and case/task authority (actual domain contract unresolved), and a controlled class-audience presentation context. Ekole learning state/class record is owner-scoped; no cross-context role permission or global accommodation record. Integration candidates: W016 private group feedback, W017 temporary schedule and handoff documentation, W002 private family communications and E036/E037 reviewed education recipes. No dependency on independent/sibling work, no native relation or transfer.

## Privacy and learning projection

| Evidence | Restricted review | Intended class view | Other class/context |
|---|---|---|---|
| Class size, requirement, holds, capacity, observed route evidence and private reason placeholder | Principal/clerk/facilities according to their separate owner policy; actual permissions not modeled | Never expose private reason, individual accommodation, class size, booking history or internal IDs | Denied |
| Assignment and teacher acknowledgement | Class-specific teacher review, principal restricted review | Only room and abstract route reference by intended class | Denied |
| Notice/fixture delivery evidence | Restricted notice envelope and scoped delivery marker | Exact `class_id`, `room`, `route_ref` fields only | Denied even for same class labels |
| Arrival/direction observations | Fictional aggregate evidence review | No event IDs, personal records or comparative count | Denied |
| Adult training reflections/feedback | Separate fictional facilitator training role, not operational principal or facilities authority | Own adult trainee reflection and feedback only in separate training scope | Denied |

No individual student record or real grade. The training scope contains two authored adult trainee attempts/feedback with distinct learner tokens; no child, participant identity or actual teacher/learner permission is established. Exact class payload and scope checks are fixture checks only, not authorization. Real owner must assess privacy/re-identification, audience approval, verified room and route suitability, rights and receipt before any release. No real route is supplied.

## Source owner bindings and gaps

Candidate Kontexte neutral catalogue `data/trames/catalogue-neutral-v0.2.json` verified frames `salle-a-configurer` (room arrangement; suggested primary-3) and `horaires-contradictoires` (calendar overlap; suggested primary-4). Narrow fictional analogies, not actual room reservation, facilities policy, safety or approved course. Fictional school and community adult training context only; no actual institution/content release or official curriculum alignment.

- Workflow and Kontexte required references maintain source provenance; no Studio/mission bank replacement.
- Orgo required handoff proposal: W018 original stations identify Orgo for timetable, room holds, facilities and comparison. Orgo owns its case/task/effect and organization/RBAC. Exact actual facility/booking/route authority and supported mode, contracts, permissions and receipts unresolved; no direct state mutation.
- Ekole required handoff proposal: scoped class/teacher learning workspace and training attempt/feedback, no actual student record. Ekole notice owner review plus separate notice handoff proposal requires audience and verifiable delivery contract; no real delivery here.
- Konfid required policy handoff proposal: observed bridge specifically requires owner spec decision; Konfid and kOA native envelopes incompatible, no silent ALLOW, short expiry and app-local enforcement required by actual owner policy. No policy call or universal grant.
- Kompose optional fictional educational rehearsal reference only; operational Tandem remains Orgo, no task or dispatch.
- Class notice model has Ekole reference and required handoff proposal; class audience rights, current room/route safety verification and actual receipt missing.

All six owner archives and every selected catalogue evidence byte verified; `source-verification.json` identifies exact pins/documents and null adopted contracts. DaaT external only (zero active connections declared), IK only with exact owner-adopted profile. Required handoffs remain blocked. No native data access, real operations, publication, grade, physical route instructions or deployment.
