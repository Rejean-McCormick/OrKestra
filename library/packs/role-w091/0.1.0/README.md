# W091: Two buyers for one apple harvest

**Assignment R091 | role-w091@0.1.0 | Candidate design only**

## Capability and roles
The farmer can connect a change in the truck schedule to the promises made for each part of the harvest. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Farmer** (farmer): checkpoint proposals: Record the noon pickup and assign crates 01–12 to the school and 13–20 to the shop.; Send each buyer its own crate range and obtain a reply about the revised timing.; Compare the two replies with the labelled groups and give the driver separate manifests.; Trace the receipts back to the load plan and close both orders when every crate matches.. Receives prerequisite evidence for D02, D04, D06. Source references: workflow:W091. No role title confers owner permissions.
- **Packing lead** (packing-lead): checkpoint proposals: Group the crates by order and match each physical label to the H7 list.. Receives prerequisite evidence for D03. Source references: workflow:W091. No role title confers owner permissions.
- **Driver** (driver): checkpoint proposals: Obtain a receipt from each buyer listing the crate numbers actually received.. Receives prerequisite evidence for D05. Source references: workflow:W091, workflow:W006. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M12 | Farmer | step-01 | False; normal fixture evidence still required | none |
| D02 | M47 | Farmer | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M21 | Packing lead | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M23 | Farmer | step-04 | Requires fictional review evidence; not permission | D02, D03 |
| D05 | M53 | Driver | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M59 | Farmer | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D04 (step-04), pattern M41, owner Packing lead: The rain smudges a crate number. Recovery: Keep the crate aside until the farmer can verify its packing record and issue a legible tag. Proof: The replacement label identifies one H7 crate and its order.

Source success measure: **Minutes needed to identify the buyer and pickup receipt for a crate selected at random.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | The carrier moves Friday’s pickup to noon. The school has ordered 12 crates from harvest H7 and the farm shop has ordered eight. | Both buyers confirm the new arrangements and their own crate numbers. The farm can trace all 20 crates to H7. |
| Alternative context | Two recipients request the same fictional harvest lot; reconcile the documented allocation. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A lot label is unreadable; keep that allocation pending while preserving distinct verified lots. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W091, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w091/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w091/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w091/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Use a simulated pickup. Share each buyer’s own crate list and timing only. Keep other orders and contact details in the farm register.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `stock-et-commande` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Skope (skope.source-discovery): no direct dependency required for local rehearsal; owner contract unresolved.; Mediatheque (mediatheque.evidence-custody): no direct dependency required for local rehearsal; owner contract unresolved.; Katalyse (katalyse.research-return): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
