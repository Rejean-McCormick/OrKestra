# W026: Two bookings under the same surname

**Assignment R026 | role-w026@0.1.0 | Candidate design only**

## Capability and roles
The receptionist can keep a rescheduling request attached to one appointment through every calendar change. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Medical receptionist** (medical-receptionist): checkpoint proposals: Record the preferred afternoon and the booking reference supplied by the caller.; Match the booking code and original date before selecting a calendar entry.; Apply the move and ask the scheduling desk to check the adjacent entry.. Receives prerequisite evidence for D02, D05. Source references: workflow:W026. No role title confers owner permissions.
- **Scheduling clerk** (scheduling-clerk): checkpoint proposals: Hold an afternoon opening while keeping the original booking reserved.; Compare both calendar entries and verify the caller’s receipt against the new time.. Receives prerequisite evidence for D03, D06. Source references: workflow:W026. No role title confers owner permissions.
- **Caller** (caller): checkpoint proposals: Check the proposed time and agree to move the appointment.. Receives prerequisite evidence for D04. Source references: workflow:W026. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M01 | Medical receptionist | step-01 | False; normal fixture evidence still required | none |
| D02 | M04 | Medical receptionist | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M10 | Scheduling clerk | step-03 | False; normal fixture evidence still required | D02 |
| D04 | M07 | Caller | step-04 | Requires fictional review evidence; not permission | D03 |
| D05 | M42 | Medical receptionist | step-05 | False; normal fixture evidence still required | D04 |
| D06 | M32 | Scheduling clerk | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D03 (step-03), pattern M13, owner Scheduling clerk: The afternoon spans two sites. Recovery: Release the wrong-site hold and find an opening at the requested site. Proof: Proposed slot and original booking share a site code.

Source success measure: **Count returns to the full appointment list after the clerk identifies the right booking.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A caller wants to move a morning appointment. Two people with the same surname have bookings ten minutes apart. | The caller confirms the new appointment and a second check shows the neighbouring booking is unchanged. |
| Alternative context | Two placeholder bookings share a surname; match a booking token before proposing a move. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | The same booking token appears in both locations; stop changes and ask the owner for a resolved ID. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W026, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w026/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w026/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w026/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Use invented booking codes and dates. Keep the other person’s name and time out of the caller’s view.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `horaires-contradictoires` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: KeyFlow (keyflow.parameter-forms): no direct dependency required for local rehearsal; owner contract unresolved.; Konfid (konfid.policy-binding): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
