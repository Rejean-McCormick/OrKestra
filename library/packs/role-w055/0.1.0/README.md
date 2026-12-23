# W055: The hour missing from a split shift

**Assignment R055 | role-w055@0.1.0 | Candidate design only**

## Capability and roles
The payroll clerk can preserve the original record while making a corrected shift easy for the employee to verify. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Payroll clerk** (payroll-clerk): checkpoint proposals: Capture the shift date, omitted interval and original receipt number.; Use the submission receipt to locate the exact split shift and both segments.; Enter the missing interval once and link the draft to the original and the shift log.; Send the dated correction receipt and confirm the employee acknowledges the revision.. Receives prerequisite evidence for D03, D04, D06. Source references: workflow:W055. No role title confers owner permissions.
- **Shift supervisor** (shift-supervisor): checkpoint proposals: Check the recorded handover time against the interval the employee reported.; Check both segments and approve the revised record for the time register.. Receives prerequisite evidence for D02, D05. Source references: workflow:W055. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M01 | Payroll clerk | step-01 | False; normal fixture evidence still required | none |
| D02 | M38 | Shift supervisor | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M04 | Payroll clerk | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M42 | Payroll clerk | step-04 | False; normal fixture evidence still required | D02, D03 |
| D05 | M35 | Shift supervisor | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M52 | Payroll clerk | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D05 (step-05), pattern M23, owner Payroll clerk: A second request covers the same hour. Recovery: Link the second request to the existing draft and check that the hour appears once. Proof: One interval linked to two requests.

Source success measure: **Minutes from receipt of the correction request to the employee’s acknowledgement.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | An employee’s time record omits the final hour of a split shift. The employee has the original submission receipt. | The employee opens a dated receipt for the revised time record and can trace it to the original submission. |
| Alternative context | A timesheet has one missing hour; reconcile records and prevent overlap without payroll calculation. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A second candidate correction covers the same interval; preserve both proposals while blocking double acceptance. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W055, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w055/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w055/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w055/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **This exercise follows a sample time record through review. It excludes pay calculations and keeps individual hours in private views.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `horaires-contradictoires` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Konfid (konfid.policy-binding): no direct dependency required for local rehearsal; owner contract unresolved.; KeyFlow (keyflow.parameter-forms): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
