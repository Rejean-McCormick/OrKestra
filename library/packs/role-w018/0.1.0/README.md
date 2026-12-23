# W018: Two classes leave the east wing

**Assignment R018 | role-w018@0.1.0 | Candidate design only**

## Capability and roles
The principal can see competing room requests across classes and resolve conflicts before families set out. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **School principal** (school-principal): checkpoint proposals: List the two class sizes, shared time period and access requirements for each room.; Match both holds to the route list and assign one suitable room to each class.; Send each class its room and route and verify delivery to both class lists.. Receives prerequisite evidence for D04, D06. Source references: workflow:W018. No role title confers owner permissions.
- **Timetable clerk** (timetable-clerk): checkpoint proposals: Hold two distinct rooms with enough seats for the requested period.. Receives prerequisite evidence for D02. Source references: workflow:W018. No role title confers owner permissions.
- **Facilities coordinator** (facilities-coordinator): checkpoint proposals: Check which alternate rooms have an available step-free route from the main entrance.. Receives prerequisite evidence for D03. Source references: workflow:W018. No role title confers owner permissions.
- **Teaching team** (teaching-team): checkpoint proposals: Have each teacher confirm the assigned room and the route from the main entrance.. Receives prerequisite evidence for D05. Source references: workflow:W018. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M03 | School principal | step-01 | False; normal fixture evidence still required | none |
| D02 | M10 | Timetable clerk | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M17 | Facilities coordinator | step-03 | Requires fictional review evidence; not permission | D01 |
| D04 | M30 | School principal | step-04 | Requires fictional review evidence; not permission | D02, D03 |
| D05 | M26 | Teaching team | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M47 | School principal | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D04 (step-04), pattern M34, owner School principal: The choir also holds room 12. Recovery: Choose a replacement from the checked room list and renew the hold before assigning either class. Proof: Revised bookings with no overlap.

Source success measure: **Count wrong-room arrivals and requests for new directions on the morning of the move.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | The east wing closes for a morning exhibition. Two classes need separate accessible rooms for the same period. | Both teachers confirm a suitable room and route, and families receive the correct destination for their class. |
| Alternative context | Two learner groups need substitute rooms preserving their requested access arrangements. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | An independently booked activity occupies one room; preserve the available reservation and replan only the conflict. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W018, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w018/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w018/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w018/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Share room numbers and routes by class. Keep individual accommodation records and the reasons for them private.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `salle-a-configurer` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Ekole (ekole.learning-workspace): no direct dependency required for local rehearsal; owner contract unresolved.; Konfid (konfid.policy-binding): no direct dependency required for local rehearsal; owner contract unresolved.; Kompose (kompose.educational-rehearsal): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
