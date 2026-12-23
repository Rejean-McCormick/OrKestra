# W094: The filter that forgot page two

**Assignment R094 | role-w094@0.1.0 | Candidate design only**

## Capability and roles
The developer can preserve the exact search and sample data that made a fleeting defect visible. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Software developer** (software-developer): checkpoint proposals: Reopen the interrupted change and match its revision to the last recorded failing search.; Prepare three sample pages with two branches and save a fixed title order.; Carry the branch into page links, preserve the reset option and submit a numbered build.; Save the starting revision, reviewed build, query, sample and reviewer’s result together.. Receives prerequisite evidence for D03, D04, D06. Source references: workflow:W094. No role title confers owner permissions.
- **Product lead** (product-lead): checkpoint proposals: Specify how the branch should persist between pages and when clearing it restores all results.. Receives prerequisite evidence for D02. Source references: workflow:W094. No role title confers owner permissions.
- **Reviewer** (reviewer): checkpoint proposals: Try the saved search, page forward and back, then clear the branch and check all results.. Receives prerequisite evidence for D05. Source references: workflow:W094. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M31 | Software developer | step-01 | False; normal fixture evidence still required | none |
| D02 | M08 | Product lead | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M15 | Software developer | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M42 | Software developer | step-04 | False; normal fixture evidence still required | D02, D03 |
| D05 | M32 | Reviewer | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M58 | Software developer | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D04 (step-04), pattern M55, owner Product lead: Readers use the back button too. Recovery: Repeat the walk-through on the sample catalogue and agree on a return example with the reviewer. Proof: The page change test includes the reader’s return path.

Source success measure: **Minutes a reviewer needs to repeat the search from the saved work note without asking the developer for details.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A reviewer cannot repeat a catalogue test after a work break. The selected library branch vanishes on page two of a search. | A reviewer repeats the same two-page search on the saved version and confirms that both pages show only the selected branch. |
| Alternative context | A filter loses its state on the second page; replay query and paging state against fixture results. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | Back navigation restores an old selection; keep root query evidence and test the restored state before accepting. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W094, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w094/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w094/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w094/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Work on a local sample catalogue with fictional entries. Keep patron searches and live library records out of the review.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `notice-ambigue` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; konductor.agent-run. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Katalyse (katalyse.research-return): no direct dependency required for local rehearsal; owner contract unresolved.; Interaction-Kernel (interaction-kernel.adopted-profile): no direct dependency required for local rehearsal; owner contract unresolved.; kOA-Graph (koa-graph.architecture-view): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
