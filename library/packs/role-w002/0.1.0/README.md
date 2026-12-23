# W002: A day away from the B12 bakery

**Assignment R002 | role-w002@0.1.0 | Candidate design only**

## Capability and roles
A parent can check which materials the child can actually open at home. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Parent or guardian** (parent-or-guardian): checkpoint proposals: Send the date privately and ask for the revised bakery plan and one catch-up task.; Check that the class preview shows only the task status.; Open the link with the child and record where the child will start the route.. Receives prerequisite evidence for D03, D05. Source references: workflow:W002. No role title confers owner permissions.
- **Class teacher** (class-teacher): checkpoint proposals: Mark the moved door and save the drawing used by the class.; Share Plan B and a prompt to trace the route from the square to the new door.. Receives prerequisite evidence for D02, D04. Source references: workflow:W002. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M01 | Parent or guardian | step-01 | False; normal fixture evidence still required | none |
| D02 | M16 | Class teacher | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M14 | Parent or guardian | step-03 | Requires fictional review evidence; not permission | D01 |
| D04 | M49 | Class teacher | step-04 | Requires fictional review evidence; not permission | D02, D03 |
| D05 | M37 | Parent or guardian | step-05 | Requires fictional review evidence; not permission | D04 |

Original exception before D05 (step-05), pattern M24, owner Class teacher: The family link opens a blank page. Recovery: Send the checked sheet through the family folder and confirm it reached home. Proof: Readable one-page copy of Plan B.

Source success measure: **Count how many times the family has to ask for the current drawing or the next task.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A pupil misses the day the class moves the bakery door. The family needs the new B12 drawing for catch-up. | The family opens the current plan and the pupil can point to the first task on returning to class. |
| Alternative context | A member returns after missing a ceramics session; prepare a permitted catch-up card. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A withdrawn family-link token still opens the activity card; hold sharing and issue a fresh scoped reference. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W002, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w002/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w002/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w002/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **The teacher receives the date and learning request. Keep family circumstances out of the class feed and shared plan.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `accueil-nouveaux` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; ekole.learning-workspace. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Akor (akor.collaborative-mission): no direct dependency required for local rehearsal; owner contract unresolved.; kOA-Wormhole (koa-wormhole.context-navigation): no direct dependency required for local rehearsal; owner contract unresolved.; Konfid (konfid.policy-binding): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
