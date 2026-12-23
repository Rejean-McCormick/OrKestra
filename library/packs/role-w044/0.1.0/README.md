# W044: Six mugs hiding at the end of the aisle

**Assignment R044 | role-w044@0.1.0 | Candidate design only**

## Capability and roles
The shelf stocker can see temporary displays that the permanent aisle map misses. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Shelf stocker** (shelf-stocker): checkpoint proposals: Scan the shelf tag and record the empty facing for the speckled mug.; Count the display and reconcile shelf, reserve and display totals with the slip.; Add the display location and its removal date while retaining the home shelf.. Receives prerequisite evidence for D04, D05. Source references: workflow:W044. No role title confers owner permissions.
- **Display coordinator** (display-coordinator): checkpoint proposals: Find the move slip for the weekend display near the tills.. Receives prerequisite evidence for D02. Source references: workflow:W044. No role title confers owner permissions.
- **Stockroom clerk** (stockroom-clerk): checkpoint proposals: Check reserve bins for the same mug code and record the count.; Start from the corrected record and find the six mugs without asking for directions.. Receives prerequisite evidence for D03, D06. Source references: workflow:W044. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M17 | Shelf stocker | step-01 | False; normal fixture evidence still required | none |
| D02 | M38 | Display coordinator | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M13 | Stockroom clerk | step-03 | Requires fictional review evidence; not permission | D01 |
| D04 | M23 | Shelf stocker | step-04 | Requires fictional review evidence; not permission | D02, D03 |
| D05 | M42 | Shelf stocker | step-05 | False; normal fixture evidence still required | D04 |
| D06 | M32 | Stockroom clerk | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D05 (step-05), pattern M31, owner Shelf stocker: The display moved again. Recovery: Recount at the new location and replace the stale location note before saving. Proof: Current display and latest count time.

Source success measure: **Time from opening the item record to finding the mugs on display.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | The stock screen shows six speckled mugs in aisle four. The shelf is bare. | A second stocker can locate all six mugs and the inventory still totals six. |
| Alternative context | A group of display objects moved from a shelf; reconcile recorded and observed location. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | The display shifts again mid-check; retain counts but mark the location uncertain. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W044, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w044/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w044/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w044/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **A location change leaves the quantity on hand unchanged. Send any actual shortfall to inventory control for review.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `stock-et-commande` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Orgo-Worlds (orgo-worlds.operational-simulation): no direct dependency required for local rehearsal; owner contract unresolved.; Kor (kor.mobile-projection): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
