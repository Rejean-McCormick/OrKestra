# W079: A missing accent on the first label

**Assignment R079 | role-w079@0.1.0 | Candidate design only**

## Capability and roles
The operator can catch a one-character difference in the first example before the batch repeats it. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Production machine operator** (production-machine-operator): checkpoint proposals: Record the missing accent on sample 01 and place the remaining order on hold.; Record the sample ID and check the number of labels logged before the hold.; Compare the supplied second sample with the corrected proof and attach a close-up.. Receives prerequisite evidence for D03, D05. Source references: workflow:W079. No role title confers owner permissions.
- **Content editor** (content-editor): checkpoint proposals: Verify the spelling and issue date on the signed exhibit reference.; Link the corrected proof to sample 01 and the signed wording for another review.. Receives prerequisite evidence for D02, D04. Source references: workflow:W079. No role title confers owner permissions.
- **Quality inspector** (quality-inspector): checkpoint proposals: Approve sample 02 for this order and verify the reference in the production queue.. Receives prerequisite evidence for D06. Source references: workflow:W079, workflow:W080. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M40 | Production machine operator | step-01 | Requires fictional review evidence; not permission | none |
| D02 | M38 | Content editor | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M22 | Production machine operator | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M42 | Content editor | step-04 | False; normal fixture evidence still required | D02, D03 |
| D05 | M32 | Production machine operator | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M35 | Quality inspector | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D06 (step-06), pattern M15, owner Production machine operator: The proof link opens the first sample. Recovery: Replace the outdated attachment, preserve the first sample in history and request review again. Proof: Review link opens sample 02 and its matching close-up.

Source success measure: **Number of additional labels recorded as produced before the corrected sample receives approval.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | The first sample for a run of exhibit labels reads “Ecole”. The approved reference for the exhibit reads “École”. | The reviewer accepts the corrected first sample and the production queue links the run to that exact sample. |
| Alternative context | A printed proof loses an accent from the reviewed copy; reconcile language version. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A cached proof references an old sample; reject it and request a new version for review. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W079, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w079/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w079/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w079/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **This exercise records a production hold and sample approval. Equipment settings and machine operation stay outside the workflow.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `invitation-multilingue` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Orgo-Worlds (orgo-worlds.operational-simulation): no direct dependency required for local rehearsal; owner contract unresolved.; Kor (kor.mobile-projection): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
