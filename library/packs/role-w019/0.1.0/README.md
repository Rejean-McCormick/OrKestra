# W019: Who drew the cafeteria map?

**Assignment R019 | role-w019@0.1.0 | Candidate design only**

## Capability and roles
The professor can trace a student’s work across drafts and apply the course rubric to contributions made away from the podium. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **University professor** (university-professor): checkpoint proposals: Record the disputed design criterion and ask which map version shows the student’s work.; Match the student’s sketch and draft to the submitted legend and document the credit.; Reassess the design criterion and send the student the reasons for the outcome.; Verify delivery of the private decision and check the caption for assessment details.. Receives prerequisite evidence for D04, D05, D07. Source references: workflow:W019. No role title confers owner permissions.
- **Student** (student): checkpoint proposals: Attach the dated legend sketch and the draft sent to the team before the presentation.. Receives prerequisite evidence for D02. Source references: workflow:W019. No role title confers owner permissions.
- **Course assistant** (course-assistant): checkpoint proposals: Find the team’s submitted map and the version history of its legend.; Confirm the credit wording with the team and update the map caption.. Receives prerequisite evidence for D03, D06. Source references: workflow:W019. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M46 | University professor | step-01 | False; normal fixture evidence still required | none |
| D02 | M09 | Student | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M38 | Course assistant | step-03 | Requires fictional review evidence; not permission | D01 |
| D04 | M23 | University professor | step-04 | False; normal fixture evidence still required | D02, D03 |
| D05 | M43 | University professor | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M42 | Course assistant | step-06 | Requires fictional review evidence; not permission | D04 |
| D07 | M59 | University professor | step-07 | Requires fictional review evidence; not permission | D05, D06 |

Original exception before D04 (step-04), pattern M33, owner Course assistant: The legend was saved under a shared login. Recovery: Ask for the original handoff message and mark any unsupported attribution as unresolved. Proof: Corroborated draft history or an explicit gap.

Source success measure: **Count disputed assessment criteria that still lack an explanation linked to a versioned contribution.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A student challenges the design portion of a C4 project assessment. The submitted campus map lists only the presenter. | The student receives a reasoned review tied to the design evidence, and the team can see the agreed contributor credits. |
| Alternative context | Two contributors claim distinct layers of a neighborhood exhibit; preserve attribution evidence. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A shared account obscures authorship; do not assign sole credit until individual contribution review. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W019, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w019/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w019/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w019/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Keep the appeal and individual assessment private. Share only contributor credits agreed by the team.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `photo-ou-pas` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; uckk.academic-site. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: UCKK-Assets (uckk-assets.academic-content): no direct dependency required for local rehearsal; owner contract unresolved.; Skope (skope.source-discovery): no direct dependency required for local rehearsal; owner contract unresolved.; Inkuisite (inkuisite.assessment): no direct dependency required for local rehearsal; owner contract unresolved.; LattiK (lattik.knowledge-navigation): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
