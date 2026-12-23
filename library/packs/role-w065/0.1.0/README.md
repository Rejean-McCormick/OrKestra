# W065: Six boxes short on the third floor

**Assignment R065 | role-w065@0.1.0 | Candidate design only**

## Capability and roles
The labourer sees the actual count in the assigned room before a delivery slip turns into a schedule promise. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Construction labourer** (construction-labourer): checkpoint proposals: Record the box labels, room and count against the morning delivery.; Match the 12 labels to the order for 18 and list the missing numbers.; Compare the arriving labels with the missing numbers and sign for the six boxes.; Recount the 18 distinct labels, close the shortage and notify the foreperson.. Receives prerequisite evidence for D02, D05, D06. Source references: workflow:W065. No role title confers owner permissions.
- **Receiving clerk** (receiving-clerk): checkpoint proposals: Find the unloading record for the six labels and check their recorded destination.. Receives prerequisite evidence for D03. Source references: workflow:W065. No role title confers owner permissions.
- **Construction foreperson** (construction-foreperson): checkpoint proposals: Arrange the transfer with both floor teams and adjust the room handover time.. Receives prerequisite evidence for D04. Source references: workflow:W065, workflow:W062. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M17 | Construction labourer | step-01 | False; normal fixture evidence still required | none |
| D02 | M23 | Construction labourer | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M38 | Receiving clerk | step-03 | Requires fictional review evidence; not permission | D02 |
| D04 | M29 | Construction foreperson | step-04 | False; normal fixture evidence still required | D03 |
| D05 | M36 | Construction labourer | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M59 | Construction labourer | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D05 (step-05), pattern M41, owner Receiving clerk: Two boxes carry the same label. Recovery: Check the original packing list, correct the duplicate with the sender and rescan both boxes. Proof: Two disputed entries linked to one label conflict.

Source success measure: **Hours between the first count of 12 and receipt of the six outstanding boxes.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | The renovation list calls for 18 boxes of floor tiles for level three. The delivery count shows only 12. | All 18 boxes are accounted for on level three and the foreperson sees the revised room schedule. |
| Alternative context | A set of cartons is short on the destination floor; count labels and transfer records. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | Two cartons carry a duplicated label; hold that count and ask the custodian to distinguish them. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W065, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w065/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w065/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w065/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Record quantities and destinations. Leave substitutions and changes to the renovation schedule to the foreperson.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `colis-egare` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Kor (kor.mobile-projection): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
