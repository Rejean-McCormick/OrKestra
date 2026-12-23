# W087: How many repairs can we book?

**Assignment R087 | role-w087@0.1.0 | Candidate design only**

## Capability and roles
The librarian can turn offers of help into appointments without promising a seat that the branch cannot provide. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Librarian** (librarian): checkpoint proposals: Set one half-hour slot per staffed table for a single hand-sewing repair.; Pair each half-hour of volunteer time with a free table and assign a slot number.; Book both tables at the same time in hour two and check the single-table limit in hour one.; Publish the six slots and confirm each public time opens its matching appointment.. Receives prerequisite evidence for D04, D05, D06. Source references: workflow:W087. No role title confers owner permissions.
- **Branch assistant** (branch-assistant): checkpoint proposals: Reserve the first table for both hours and the second for the final hour.. Receives prerequisite evidence for D02. Source references: workflow:W087. No role title confers owner permissions.
- **Volunteer lead** (volunteer-lead): checkpoint proposals: Confirm each volunteer’s hours and ability to handle the listed hand repairs.. Receives prerequisite evidence for D03. Source references: workflow:W087. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M08 | Librarian | step-01 | False; normal fixture evidence still required | none |
| D02 | M10 | Branch assistant | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M26 | Volunteer lead | step-03 | Requires fictional review evidence; not permission | D01 |
| D04 | M30 | Librarian | step-04 | False; normal fixture evidence still required | D02, D03 |
| D05 | M32 | Librarian | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M48 | Librarian | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D04 (step-04), pattern M34, owner Volunteer lead: A volunteer offers the same hour twice. Recovery: Keep the overlap unlisted until a replacement volunteer confirms the affected hour. Proof: One confirmed clinic hour and a separate plan for the other room.

Source success measure: **Count bookings that overlap another appointment for the same volunteer or table.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A library advertises a two-hour mending clinic. One volunteer offers both hours and another can cover only the second hour. | The calendar offers six half-hour appointments across three confirmed volunteer hours. Each booking has a table and a volunteer. |
| Alternative context | Determine available repair workshop slots while preserving volunteer commitments. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A volunteer offers the identical slot twice; count one commitment and seek another confirmed slot. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W087, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w087/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w087/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w087/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Use the public calendar for appointment times and broad repair types. Keep patron details and volunteer contact information private.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `reparer-pour-un-autre` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; mediatheque.evidence-custody. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: EncyKlopedia (encyklopedia.encyclopedic-read): no direct dependency required for local rehearsal; owner contract unresolved.; LattiK (lattik.knowledge-navigation): no direct dependency required for local rehearsal; owner contract unresolved.; Spek (spek.editorial-recipes): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
