# W047: A pear trial for the recipe atlas

**Assignment R047 | role-w047@0.1.0 | Candidate design only**

## Capability and roles
The cook can keep the portions and bowls alike so tasters can describe the effect of changing the fruit. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Cook** (cook): checkpoint proposals: Link a trial to the current recipe and fix equal fruit weights and serving sizes.; Confirm the fruit on hand and the kitchen’s clearance for both samples.; Make one bowl with each fruit and record the weights and serving time.; Post the approved excerpt and verify the links to both samples and the source.. Receives prerequisite evidence for D03, D04, D06. Source references: workflow:W047. No role title confers owner permissions.
- **Kitchen assistant** (kitchen-assistant): checkpoint proposals: Set out matching bowls with separate labels for apple and pear.. Receives prerequisite evidence for D02. Source references: workflow:W047. No role title confers owner permissions.
- **Taster** (taster): checkpoint proposals: Compare the crunch of both samples and approve one observation for sharing.. Receives prerequisite evidence for D05. Source references: workflow:W047. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M16 | Cook | step-01 | False; normal fixture evidence still required | none |
| D02 | M15 | Kitchen assistant | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M13 | Cook | step-03 | Requires fictional review evidence; not permission | D01 |
| D04 | M20 | Cook | step-04 | False; normal fixture evidence still required | D02, D03 |
| D05 | M55 | Taster | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M48 | Cook | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D05 (step-05), pattern M32, owner Cook: One bowl sat longer before tasting. Recovery: Prepare a new pair together and set the earlier samples aside from this comparison. Proof: Matched waiting times on the replacement pair.

Source success measure: **Number of sample details a second cook must ask for before repeating the comparison.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | The recipe atlas has an apple slaw and no notes on pears. The kitchen has enough fruit for a side-by-side trial. | A reader can trace one attributed texture observation to both samples and the unchanged original recipe. |
| Alternative context | Compare documented trial batches of a fictional fruit recipe without safety or dietary advice. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | One sample log lacks equal comparison conditions; report as unavailable rather than claiming a result. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W047, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w047/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w047/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w047/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Share the approved tasting excerpt and trial conditions. Keep personal restrictions private and limit claims to this comparison.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `repas-partage` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Orgo-Worlds (orgo-worlds.operational-simulation): no direct dependency required for local rehearsal; owner contract unresolved.; KeyFlow (keyflow.parameter-forms): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
