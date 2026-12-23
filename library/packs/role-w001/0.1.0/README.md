# W001: The crossing by the book return

**Assignment R001 | role-w001@0.1.0 | Candidate design only**

## Capability and roles
A resident who makes the trip daily can spot a stale landmark in an otherwise familiar detour. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Resident** (resident): checkpoint proposals: Flag the old crossing symbol beside the book return.; Mark the library exit and the bus stop on a copy of the map.; Compare the map with the signs and confirm the route all the way to the stop.. Receives prerequisite evidence for D03, D06. Source references: workflow:W001. No role title confers owner permissions.
- **Field inspector** (field-inspector): checkpoint proposals: Record the location of the posted crossing and its nearest street sign.. Receives prerequisite evidence for D02. Source references: workflow:W001. No role title confers owner permissions.
- **Map editor** (map-editor): checkpoint proposals: Move the symbol to the verified crossing and trace the route between both landmarks.; Check the draft against the site note and publish the revised map.. Receives prerequisite evidence for D04, D05. Source references: workflow:W001. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M40 | Resident | step-01 | False; normal fixture evidence still required | none |
| D02 | M17 | Field inspector | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M22 | Resident | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M42 | Map editor | step-04 | False; normal fixture evidence still required | D02, D03 |
| D05 | M48 | Map editor | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M54 | Resident | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D04 (step-04), pattern M04, owner Resident: Two stops share the library name. Recovery: Ask the inspector to check the shelter sign and amend the sketch before the map changes. Proof: Stop number attached to the sketch.

Source success measure: **Minutes from the resident’s report to confirmation that the map and signs agree.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | After the barriers move on Maple Street, the S17 map still points to the crossing by the book return. | The resident can trace the posted crossing from the library to the bus stop on the revised map. |
| Alternative context | A detour sign by the student entrance conflicts with the shuttle map; verify the correct shelter number. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A second shelter has the same name; retain the verified route but hold map release until its number is confirmed. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W001, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w001/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w001/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w001/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Keep the reporter’s name and contact details in the private ticket. Publish the crossing and the time of the check.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `carte-incomplete` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; konnaxion.civic-context. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Konnaxion-Worlds (konnaxion-worlds.world-pack): no direct dependency required for local rehearsal; owner contract unresolved.; kOA-Wormhole (koa-wormhole.context-navigation): no direct dependency required for local rehearsal; owner contract unresolved.; Kor (kor.mobile-projection): no direct dependency required for local rehearsal; owner contract unresolved.; Mediatheque (mediatheque.evidence-custody): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
