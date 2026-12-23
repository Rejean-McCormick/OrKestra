# W040: The hearing that appears twice

**Assignment R040 | role-w040@0.1.0 | Candidate design only**

## Capability and roles
The judge can confirm exactly which sitting has moved so the registry can update one entry without disturbing the rest of the calendar. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Judge** (judge): checkpoint proposals: Match the affected sitting to its reference and original time in the draft calendar.; Confirm the revised room and time for H27 and identify the morning slot it replaces.; Compare the registry’s receipt summary and public entry with the confirmed schedule.. Receives prerequisite evidence for D04, D07. Source references: workflow:W040. No role title confers owner permissions.
- **Calendar clerk** (calendar-clerk): checkpoint proposals: Reserve the proposed room and confirm that the new afternoon slot is free.; Replace the morning entry and check the afternoon listing from the public calendar.. Receives prerequisite evidence for D02, D06. Source references: workflow:W040. No role title confers owner permissions.
- **Registry clerk** (registry-clerk): checkpoint proposals: Assemble the private distribution list and locate every public entry for H27.; Send the confirmed change to the listed recipients and track their replies privately.. Receives prerequisite evidence for D03, D05. Source references: workflow:W040. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M04 | Judge | step-01 | False; normal fixture evidence still required | none |
| D02 | M10 | Calendar clerk | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M09 | Registry clerk | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M35 | Judge | step-04 | Requires fictional review evidence; not permission | D02 |
| D05 | M47 | Registry clerk | step-05 | False; normal fixture evidence still required | D03, D04 |
| D06 | M48 | Calendar clerk | step-06 | Requires fictional review evidence; not permission | D03, D04 |
| D07 | M32 | Judge | step-07 | Requires fictional review evidence; not permission | D05, D06 |

Original exception before D07 (step-07), pattern M42, owner Calendar clerk: The printable calendar keeps the morning slot. Recovery: Remove the stale print link, rebuild the calendar copy and repeat the search. Proof: One matching H27 entry on screen and on paper.

Source success measure: **Minutes between confirmation of the revised schedule and verification of a single correct public entry.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A fictional hearing moves to the afternoon. The registry’s draft public calendar still includes the morning entry. | The private notices and public calendar agree on one afternoon slot. The registry records the replies and removes the stale listing. |
| Alternative context | A mock meeting appears twice in an internal and a display calendar; reconcile the exact appointment. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | The printable version keeps its old time; suspend that projection until owner review, not a real court decision. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W040, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w040/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w040/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w040/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Simulate scheduling only. The public listing uses a fictional reference, time and room. Recipient names and replies stay with the registry.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `horaires-contradictoires` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; mediatheque.evidence-custody. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Konfid (konfid.policy-binding): no direct dependency required for local rehearsal; owner contract unresolved.; Kristal-Manager (kristal-manager.federation-registry): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
