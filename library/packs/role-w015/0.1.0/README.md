# W015: Twelve rolls, two packing plans

**Assignment R015 | role-w015@0.1.0 | Candidate design only**

## Capability and roles
The teacher can hear whether a pupil understands equal groups even when two drawings look quite different. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Primary school teacher** (primary-school-teacher): checkpoint proposals: Ask for equal bags, twelve rolls in total and a spoken or drawn explanation.; Check both attempts against the criteria and record what each pupil explained.; Ask each pupil to point out the bag count and say how many rolls go in one bag.. Receives prerequisite evidence for D04, D05. Source references: workflow:W015. No role title confers owner permissions.
- **First pupil** (first-pupil): checkpoint proposals: Put four paper rolls in each of three bags and show the count.. Receives prerequisite evidence for D02. Source references: workflow:W015. No role title confers owner permissions.
- **Second pupil** (second-pupil): checkpoint proposals: Draw four bags and circle three rolls in each bag.. Receives prerequisite evidence for D03. Source references: workflow:W015. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M08 | Primary school teacher | step-01 | False; normal fixture evidence still required | none |
| D02 | M20 | First pupil | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M20 | Second pupil | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M57 | Primary school teacher | step-04 | Requires fictional review evidence; not permission | D02, D03 |
| D05 | M24 | Primary school teacher | step-05 | Requires fictional review evidence; not permission | D04 |

Original exception before D04 (step-04), pattern M37, owner Second pupil: A roll sits on the line between bags. Recovery: Redraw the bag outline and recount all twelve rolls with the teacher. Proof: One clear group for the disputed roll.

Source success measure: **Count pupils who can name both the number of bags and the rolls per bag after feedback.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | One pupil packs twelve paper rolls into three bags. Another uses four bags. Both say their groups are equal. | Each pupil receives feedback on their own grouping and can explain how the bags account for all twelve rolls. |
| Alternative context | Distribute twelve fictional paper tokens among two sets of bags and explain both plans. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | One token is counted in both plans; hold comparison until the grouping is reconciled. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W015, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w015/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w015/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w015/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Share anonymous packing diagrams with the class. Give each pupil their assessment privately.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `repas-partage` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; ekole.learning-workspace. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Akor (akor.collaborative-mission): no direct dependency required for local rehearsal; owner contract unresolved.; Kompose (kompose.educational-rehearsal): no direct dependency required for local rehearsal; owner contract unresolved.; Inkuisite (inkuisite.assessment): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
