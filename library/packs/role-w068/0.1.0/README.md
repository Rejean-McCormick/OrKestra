# W068: The part on the quote has changed

**Assignment R068 | role-w068@0.1.0 | Candidate design only**

## Capability and roles
The plumber can identify which line changed during the visit and make that change visible before the customer decides. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Plumber** (plumber): checkpoint proposals: Record both part references and flag the original quote for review.; Draft Q2 with the changed line, revised total and earliest return date.; Book a return slot after the confirmed availability date and send the Q2 link.. Receives prerequisite evidence for D03, D05. Source references: workflow:W068. No role title confers owner permissions.
- **Parts coordinator** (parts-coordinator): checkpoint proposals: Verify the service team’s corrected reference against the supplier confirmation.. Receives prerequisite evidence for D02. Source references: workflow:W068. No role title confers owner permissions.
- **Customer** (customer): checkpoint proposals: Review the revised line and terms and record the choice to proceed with Q2.; Read back the appointment date and the accepted quote number to the plumber.. Receives prerequisite evidence for D04, D06. Source references: workflow:W068. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M40 | Plumber | step-01 | Requires fictional review evidence; not permission | none |
| D02 | M38 | Parts coordinator | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M18 | Plumber | step-03 | False; normal fixture evidence still required | D02 |
| D04 | M07 | Customer | step-04 | Requires fictional review evidence; not permission | D03 |
| D05 | M10 | Plumber | step-05 | False; normal fixture evidence still required | D04 |
| D06 | M37 | Customer | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D05 (step-05), pattern M43, owner Plumber: The supplier moves the delivery date. Recovery: Send the revised timing for fresh agreement and keep the return slot open until the customer replies. Proof: Customer decision on the changed appointment window.

Source success measure: **Number of return appointments booked before both the revised quote and part availability are confirmed.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | At a scheduled repair visit, the part reference on the supplier slip differs from the one the customer approved. | The customer accepts the revised quote and confirms a return visit tied to the corrected part reference. |
| Alternative context | A revised part reference differs from a quote; document the mismatch without installation advice. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | The provider revises the delivery schedule; hold dependent bookings for review. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W068, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w068/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w068/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w068/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **The exercise covers the quote and appointment. Leave part selection and any repair decisions to the qualified service team.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `stock-et-commande` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: KeyFlow (keyflow.parameter-forms): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
