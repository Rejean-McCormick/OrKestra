# W008: An empty bay at the interchange

**Assignment R008 | role-w008@0.1.0 | Candidate design only**

## Capability and roles
The rider can account for the time spent waiting for the lift between platforms. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Public transit rider** (public-transit-rider): checkpoint proposals: Report the two bus numbers and the arrival time at the empty bay.; Record the time off bus 6, the lift wait and the time at the second bay.; Check the bay against the notice and confirm boarding the replacement bus.. Receives prerequisite evidence for D03, D04. Source references: workflow:W008. No role title confers owner permissions.
- **Transit dispatcher** (transit-dispatcher): checkpoint proposals: Confirm accessible space on the next service and send the rider the bay number.. Receives prerequisite evidence for D02. Source references: workflow:W008. No role title confers owner permissions.
- **Service planner** (service-planner): checkpoint proposals: Match the observed transfer and replacement boarding to the scheduled connection.. Receives prerequisite evidence for D05. Source references: workflow:W008. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M40 | Public transit rider | step-01 | False; normal fixture evidence still required | none |
| D02 | M10 | Transit dispatcher | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M17 | Public transit rider | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M26 | Public transit rider | step-04 | Requires fictional review evidence; not permission | D02 |
| D05 | M23 | Service planner | step-05 | Requires fictional review evidence; not permission | D03, D04 |

Original exception before D04 (step-04), pattern M47, owner Transit dispatcher: The connecting bus changes bays. Recovery: If the rider cannot reach the new bay in time, confirm another departure together. Proof: Current bay notice acknowledged by the rider.

Source success measure: **Compare the scheduled transfer allowance with the rider’s elapsed time between the two bays.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A rider follows the step-free transfer route from bus 6. Bus 18 has left by the time the rider reaches its bay. | The rider completes the next accessible connection and the planner receives the observed transfer time. |
| Alternative context | A platform change affects an accessible transfer; reconcile the route card and signs. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | The alternate platform changes again; preserve earlier observations but hold the transfer card for a new review. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W008, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w008/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w008/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w008/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Use stop numbers and trip times in the planning note. Keep the rider’s contact details and travel history private.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `itineraire-sur` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; kor.mobile-projection. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Konnaxion (konnaxion.civic-context): no direct dependency required for local rehearsal; owner contract unresolved.; kOA-Wormhole (koa-wormhole.context-navigation): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
