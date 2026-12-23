# W067: A service visit behind a locked door

**Assignment R067 | role-w067@0.1.0 | Candidate design only**

## Capability and roles
The electrician can catch a gap between a confirmed appointment and actual access before a visit is wasted. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Electrician** (electrician): checkpoint proposals: Confirm the room, rehearsal deadline and who will sign for the visit.; Reserve a 30-minute visit ending before rehearsal and send the proposed time.; Check that the host window covers the visit and confirm the time with the centre.; Log admission and departure times and attach the visit report to the appointment.. Receives prerequisite evidence for D02, D04, D05. Source references: workflow:W067. No role title confers owner permissions.
- **Caretaker** (caretaker): checkpoint proposals: Verify the room booking and record when an authorized host can meet the visitor.. Receives prerequisite evidence for D03. Source references: workflow:W067. No role title confers owner permissions.
- **Centre coordinator** (centre-coordinator): checkpoint proposals: Compare the attendance record with the booking and sign for the report received.. Receives prerequisite evidence for D06. Source references: workflow:W067. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M01 | Electrician | step-01 | False; normal fixture evidence still required | none |
| D02 | M10 | Electrician | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M13 | Caretaker | step-03 | Requires fictional review evidence; not permission | D01 |
| D04 | M29 | Electrician | step-04 | Requires fictional review evidence; not permission | D02, D03 |
| D05 | M22 | Electrician | step-05 | False; normal fixture evidence still required | D04 |
| D06 | M36 | Centre coordinator | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D05 (step-05), pattern M11, owner Centre coordinator: The caretaker calls in sick. Recovery: Obtain another host’s acceptance or move the appointment to a newly confirmed window. Proof: Named authorized replacement confirms the booking.

Source success measure: **Minutes between the scheduled appointment and confirmed admission to the booked room.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A community centre wants a service visit before rehearsal. Only the caretaker can admit the visitor to the booked room. | The centre signs the attendance record for the agreed room and receives the promised visit report. |
| Alternative context | A scheduled authorized service entry is blocked by a locked room; record and request new access receipt. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | The local access contact is absent; keep visit pending without bypassing the lock. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W067, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w067/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w067/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w067/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Coordinate access and receipt of the visit report only. Keep entry credentials out of the appointment and its attachments.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `salle-a-configurer` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: KeyFlow (keyflow.parameter-forms): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
