# W005: Do both quotes include the shelves?

**Assignment R005 | role-w005@0.1.0 | Candidate design only**

## Capability and roles
The homeowner knows which details would change how the finished alcove is used. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Homeowner** (homeowner): checkpoint proposals: List three shelves, a lower cupboard and removal of the existing bookcase.; Pair the replies by line number and flag any differences in finish or removal.; Verify every inclusion and exclusion against its source before saving the comparison.. Receives prerequisite evidence for D04, D05. Source references: workflow:W005. No role title confers owner permissions.
- **First contractor** (first-contractor): checkpoint proposals: Mark each line included or excluded and identify the shelf finish.. Receives prerequisite evidence for D02. Source references: workflow:W005. No role title confers owner permissions.
- **Second contractor** (second-contractor): checkpoint proposals: Break out the built-ins by line and state who removes the bookcase.. Receives prerequisite evidence for D03. Source references: workflow:W005. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M03 | Homeowner | step-01 | False; normal fixture evidence still required | none |
| D02 | M52 | First contractor | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M52 | Second contractor | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M23 | Homeowner | step-04 | False; normal fixture evidence still required | D02, D03 |
| D05 | M06 | Homeowner | step-05 | Requires fictional review evidence; not permission | D04 |

Original exception before D04 (step-04), pattern M42, owner First contractor: One reply uses the two-shelf sketch. Recovery: Ask for a fresh copy of the sketch and repeat the line review before comparing quotes. Proof: Replacement reply citing the current drawing.

Source success measure: **Count scope items that still need clarification after both replies arrive.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | Two contractors describe the same alcove renovation differently. One quote mentions shelving and the other says built-ins. | The homeowner has two dated replies against one drawing and can identify every inclusion and exclusion. |
| Alternative context | Two proposals for storage benches must use the same three-compartment drawing. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | One supplier revises its proposal after comparison; retain the original as archival and compare the current drawing only. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W005, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w005/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w005/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w005/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Compare the work described. Keep each firm’s quote private and leave any purchase decision outside this exercise.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `atelier-metal` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; konnaxion.civic-context. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Skope (skope.source-discovery): no direct dependency required for local rehearsal; owner contract unresolved.; Mediatheque (mediatheque.evidence-custody): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
