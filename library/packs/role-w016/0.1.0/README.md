# W016: The greenhouse log with a gap

**Assignment R016 | role-w016@0.1.0 | Candidate design only**

## Capability and roles
The teacher can assess how pupils handle uncertainty even when the class cannot recover the original reading. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Secondary school teacher** (secondary-school-teacher): checkpoint proposals: Ask each group to support each claim with a time, a value and any gap in the record.; Compare the display notes with the sample file and highlight the unobserved interval.; Apply the rubric to each report and ask each group to qualify its conclusion.; Check that both revisions describe what remains unknown during the pause.. Receives prerequisite evidence for D04, D05, D06. Source references: workflow:W016. No role title confers owner permissions.
- **First group** (first-group): checkpoint proposals: Identify which displayed values led the group to describe the light as constant.. Receives prerequisite evidence for D02. Source references: workflow:W016. No role title confers owner permissions.
- **Second group** (second-group): checkpoint proposals: Find the missing minute in the source file and mark the neighbouring samples.. Receives prerequisite evidence for D03. Source references: workflow:W016. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M08 | Secondary school teacher | step-01 | False; normal fixture evidence still required | none |
| D02 | M22 | First group | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M38 | Second group | step-03 | Requires fictional review evidence; not permission | D01 |
| D04 | M06 | Secondary school teacher | step-04 | False; normal fixture evidence still required | D02, D03 |
| D05 | M57 | Secondary school teacher | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M54 | Secondary school teacher | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D04 (step-04), pattern M42, owner Second group: The export fills empty cells with zeros. Recovery: Attach the original source view and mark the affected cell by hand if the export still changes it. Proof: Corrected extract preserving the missing sample.

Source success measure: **Count conclusions on the revised reports that still rely on the missing minute.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | One S6 lab report says the light stayed constant during a trial. Another shows a blank minute when the display paused. | Both groups receive feedback that separates a missing reading from a measured value that stayed the same. |
| Alternative context | A water-level observation log contains an empty cell; distinguish no sample from unchanged sample. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | The exported blank is replaced by zero; mark that reading unavailable and request correction before comparing. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W016, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w016/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w016/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w016/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Work from simulated readings. Keep group assessments private and use an anonymous extract for the class discussion.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `semis-compare` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; akor.collaborative-mission. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Ekole (ekole.learning-workspace): no direct dependency required for local rehearsal; owner contract unresolved.; Ekole-Quebec (ekole-quebec.quebec-curriculum): no direct dependency required for local rehearsal; owner contract unresolved.; Inkuisite (inkuisite.assessment): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
