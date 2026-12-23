# W048: A room with the right clearances

**Assignment R048 | role-w048@0.1.0 | Candidate design only**

## Capability and roles
The front desk clerk can compare the guest’s actual needs with a room someone has checked in person. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Hotel front desk clerk** (hotel-front-desk-clerk): checkpoint proposals: Ask the guest which side of the bed needs clear space and how much.; Find an available room with the requested layout for the full stay.; Show the measurement, offer a viewing and record the guest’s decision.; Move the stay to the accepted room and confirm the issued key matches it.. Receives prerequisite evidence for D02, D04, D05. Source references: workflow:W048. No role title confers owner permissions.
- **Housekeeping lead** (housekeeping-lead): checkpoint proposals: Check the actual layout and measure the clear space on the requested side.. Receives prerequisite evidence for D03. Source references: workflow:W048. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M01 | Hotel front desk clerk | step-01 | False; normal fixture evidence still required | none |
| D02 | M06 | Hotel front desk clerk | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M17 | Housekeeping lead | step-03 | Requires fictional review evidence; not permission | D02 |
| D04 | M07 | Hotel front desk clerk | step-04 | Requires fictional review evidence; not permission | D03 |
| D05 | M49 | Hotel front desk clerk | step-05 | Requires fictional review evidence; not permission | D04 |

Original exception before D04 (step-04), pattern M42, owner Housekeeping lead: A rollaway changes the measured space. Recovery: Remove the unused rollaway if authorized and measure again, or request another room inspection. Proof: Updated room layout with verified clearance.

Source success measure: **Minutes from arrival to the guest’s acceptance of a suitable room.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | The booked room is unavailable on arrival. The guest needs room for a mobility device beside the bed. | The guest checks the replacement room, accepts it and receives a key for that room alone. |
| Alternative context | A room layout must match a guest's fictional accessibility preferences before a booking proposal. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A changed furniture arrangement invalidates prior measurement; hold the room proposal pending updated evidence. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W048, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w048/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w048/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w048/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Ask which features matter for this stay. Keep the guest’s explanation in a private conversation and share only the requested features.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `maquette-accessible` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: KeyFlow (keyflow.parameter-forms): no direct dependency required for local rehearsal; owner contract unresolved.; Konfid (konfid.policy-binding): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
