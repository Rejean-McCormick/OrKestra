# W080: One scratch on table 17

**Assignment R080 | role-w080@0.1.0 | Candidate design only**

## Capability and roles
The inspector can limit the hold to a single numbered table and still require evidence for the exact spot that failed. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Quality inspector** (quality-inspector): checkpoint proposals: Record the scratch photo against tag 17 and exclude that tag from the packing list.; Match accepted table 01 with the 22 passing tags and authorize packing for those 23.; Match the tag and both photos to the same spot and record the in-person finish check.; Sign the separate release for 17 against plan B and the reinspection finding.. Receives prerequisite evidence for D02, D04, D05. Source references: workflow:W080. No role title confers owner permissions.
- **Shop lead** (shop-lead): checkpoint proposals: Attach the completed repair record and a second photo from the original angle.. Receives prerequisite evidence for D03. Source references: workflow:W080. No role title confers owner permissions.
- **Shipping clerk** (shipping-clerk): checkpoint proposals: Match the two releases to the 24 tags and check that each table appears just once.. Receives prerequisite evidence for D06. Source references: workflow:W080. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M41 | Quality inspector | step-01 | Requires fictional review evidence; not permission | none |
| D02 | M35 | Quality inspector | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M42 | Shop lead | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M32 | Quality inspector | step-04 | Requires fictional review evidence; not permission | D03 |
| D05 | M35 | Quality inspector | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M23 | Shipping clerk | step-06 | Requires fictional review evidence; not permission | D02, D05 |

Original exception before D04 (step-04), pattern M42, owner Shop lead: The second photo shows the opposite corner. Recovery: Request a replacement photo from the original angle, retain the first upload and resubmit the pair. Proof: Both images identify the same corner of table 17.

Source success measure: **Minutes the 23 cleared tables spend waiting for packing authorization after the defect is recorded.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | The library accepted table 01. Of the next 23 tables, 22 pass inspection and table 17 has a scratch. | Shipping can trace the separate release of table 17 to both inspections while the other 23 retain their earlier clearances. |
| Alternative context | A scratch observation must correspond to the exact surface of a display sample. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A second photo shows a different corner; mark comparison unresolved without inventing equivalence. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W080, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w080/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w080/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w080/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Authorize packing by tag only. The order still calls for one complete delivery and the library retains final acceptance.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `journal-exploration` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Orgo-Worlds (orgo-worlds.operational-simulation): no direct dependency required for local rehearsal; owner contract unresolved.; Mediatheque (mediatheque.evidence-custody): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
