# W070: Two room numbers for one doorway

**Assignment R070 | role-w070@0.1.0 | Candidate design only**

## Capability and roles
The architect can trace a single naming decision through sheets maintained by different teams. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Architect** (architect): checkpoint proposals: Flag the plan and door schedule together and suspend their release.; Match the archive doorway across sheets and list every occurrence of 204 and 204A.; Reconcile the sheets against the signed list and resubmit them together for review.; Publish the approved set and open both sheets from the team’s distribution link.. Receives prerequisite evidence for D03, D04, D06. Source references: workflow:W070. No role title confers owner permissions.
- **Document coordinator** (document-coordinator): checkpoint proposals: Find the signed room list and confirm the archive entry and issue date.. Receives prerequisite evidence for D02. Source references: workflow:W070. No role title confers owner permissions.
- **Review architect** (review-architect): checkpoint proposals: Check both references and sign the release for the exact set reviewed.. Receives prerequisite evidence for D05. Source references: workflow:W070. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M40 | Architect | step-01 | Requires fictional review evidence; not permission | none |
| D02 | M38 | Document coordinator | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M23 | Architect | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M42 | Architect | step-04 | False; normal fixture evidence still required | D02, D03 |
| D05 | M35 | Review architect | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M48 | Architect | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D06 (step-06), pattern M33, owner Review architect: Another edit arrives after sign-off. Recovery: Remove the late draft from the issue queue and send it through a separate review. Proof: Release signature covers the exact files in the queue.

Source success measure: **Number of conflicting room references per issued set during the final cross-check.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | The floor plan calls the archive room 204. The door schedule calls it 204A, and both sheets are in the issue queue. | The project team opens one approved drawing set with the same room number on the plan and the door schedule. |
| Alternative context | Two room labels identify one doorway in revised drawings; reconcile versioned references. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A new edit appears after review; preserve the approved revision and require a fresh decision on the new one. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W070, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w070/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w070/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w070/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Use approved project records for this document exercise. Issuing a drawing set requires the designated reviewer’s sign-off.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `carte-incomplete` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Katalyse (katalyse.research-return): no direct dependency required for local rehearsal; owner contract unresolved.; Iconik (iconik.visual-assets): no direct dependency required for local rehearsal; owner contract unresolved.; Mediatheque (mediatheque.evidence-custody): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
