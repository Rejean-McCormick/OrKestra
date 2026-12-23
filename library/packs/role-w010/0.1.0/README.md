# W010: The unfinished cuff at noon

**Assignment R010 | role-w010@0.1.0 | Candidate design only**

## Capability and roles
The outgoing volunteer can tell the next person which items are ready to return and where to resume the last repair. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Community volunteer** (community-volunteer): checkpoint proposals: Ask for coverage of the second hour at table B9 and give the handoff time.; Label the pinned cuff and list both completed bags by claim number.; Check the first hour against the takeover time and confirm the credit shown.. Receives prerequisite evidence for D03, D05. Source references: workflow:W010. No role title confers owner permissions.
- **Shift coordinator** (shift-coordinator): checkpoint proposals: Find an available volunteer and obtain acceptance of the noon slot.. Receives prerequisite evidence for D02. Source references: workflow:W010. No role title confers owner permissions.
- **Relief volunteer** (relief-volunteer): checkpoint proposals: Locate each item with the outgoing volunteer and accept the table at noon.. Receives prerequisite evidence for D04. Source references: workflow:W010. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M01 | Community volunteer | step-01 | False; normal fixture evidence still required | none |
| D02 | M11 | Shift coordinator | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M22 | Community volunteer | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M27 | Relief volunteer | step-04 | Requires fictional review evidence; not permission | D02, D03 |
| D05 | M23 | Community volunteer | step-05 | Requires fictional review evidence; not permission | D04 |

Original exception before D04 (step-04), pattern M29, owner Shift coordinator: The relief volunteer misses the bus. Recovery: Pause new repairs and move the labelled tray to the staffed desk for a recorded handoff. Proof: Named cover and a revised takeover time.

Source success measure: **Count unattended minutes at the table and items the relief volunteer has to identify by asking a patron.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A volunteer at the library mending table must leave at noon. One cuff is still pinned and two bags await collection. | The incoming volunteer can find all three items and the outgoing volunteer’s service record covers the hour worked. |
| Alternative context | A printmaking volunteer must hand off an unfinished poster at a shift change. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | The replacement cannot arrive; document the paused work and await explicit acceptance without completing it for them. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W010, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w010/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w010/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w010/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Use claim numbers on the table list. Keep the reason for leaving and patron contact details off the volunteer board.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `tuteurs-temporaires` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; konnaxion.civic-context. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Akor (akor.collaborative-mission): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
