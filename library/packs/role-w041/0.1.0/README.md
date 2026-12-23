# W041: A truckload of pots on Market Lane

**Assignment R041 | role-w041@0.1.0 | Candidate design only**

## Capability and roles
The shopkeeper knows which entrance a truck can use and when staff can unload fragile goods. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Shopkeeper** (shopkeeper): checkpoint proposals: Match the loading entrance on the order to the affected block.; Compare staffed periods with restored access and propose the earliest full slot.; Check the booked entrance and times against the notice and the receiving roster.. Receives prerequisite evidence for D04, D06. Source references: workflow:W041. No role title confers owner permissions.
- **Street coordinator** (street-coordinator): checkpoint proposals: Check the crew’s reopening report and post the verified time for trucks.. Receives prerequisite evidence for D02. Source references: workflow:W041. No role title confers owner permissions.
- **Receiving clerk** (receiving-clerk): checkpoint proposals: List periods when two staff can unload the pots before closing.. Receives prerequisite evidence for D03. Source references: workflow:W041. No role title confers owner permissions.
- **Carrier dispatcher** (carrier-dispatcher): checkpoint proposals: Reserve the truck for the proposed slot and return the booking number.. Receives prerequisite evidence for D05. Source references: workflow:W041. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M04 | Shopkeeper | step-01 | Requires fictional review evidence; not permission | none |
| D02 | M13 | Street coordinator | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M17 | Receiving clerk | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M06 | Shopkeeper | step-04 | False; normal fixture evidence still required | D02, D03 |
| D05 | M10 | Carrier dispatcher | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M32 | Shopkeeper | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D04 (step-04), pattern M38, owner Street coordinator: A later notice mentions pedestrians only. Recovery: Keep the booking pending and obtain a truck access update from the crew. Proof: Current truck access entry with a timestamp.

Source success measure: **Minutes from the notice of restored access to the carrier’s booking receipt.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | Roadwork closes the garden shop’s loading lane on the day a truck is due with clay pots. | The carrier accepts a delivery slot that fits the confirmed reopening and the shop’s receiving hours. |
| Alternative context | A supplier delivery booking follows a changed market route notice; reconcile the correct window. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | An amended notice governs only foot traffic; do not infer permission for a delivery vehicle. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W041, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w041/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w041/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w041/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **The city confirms access. Keep the load, the driver’s contact details and the shop’s staffing schedule in the private booking.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `transport-commande` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: KeyFlow (keyflow.parameter-forms): no direct dependency required for local rehearsal; owner contract unresolved.; Kor (kor.mobile-projection): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
