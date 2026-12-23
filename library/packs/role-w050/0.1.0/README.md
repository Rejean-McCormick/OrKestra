# W050: The first Friday with a new supplier

**Assignment R050 | role-w050@0.1.0 | Candidate design only**

## Capability and roles
The owner can line up the last old delivery, the first new delivery and the customer’s print deadline. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Small business owner** (small-business-owner): checkpoint proposals: Record the sheet size, finish, weekly quantity and latest delivery time.; Set the first order after the last old delivery and reserve a sample print slot.; Confirm the series with the new supplier and check next Friday’s order list.. Receives prerequisite evidence for D04, D06. Source references: workflow:W050. No role title confers owner permissions.
- **Office coordinator** (office-coordinator): checkpoint proposals: Obtain the outgoing supplier’s last confirmed delivery date.. Receives prerequisite evidence for D02. Source references: workflow:W050. No role title confers owner permissions.
- **New supplier** (new-supplier): checkpoint proposals: Confirm the stock specification and the first Friday available for delivery.. Receives prerequisite evidence for D03. Source references: workflow:W050. No role title confers owner permissions.
- **Press operator** (press-operator): checkpoint proposals: Check the first shipment and compare a sample print with the approved menu.. Receives prerequisite evidence for D05. Source references: workflow:W050. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M08 | Small business owner | step-01 | False; normal fixture evidence still required | none |
| D02 | M38 | Office coordinator | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M13 | New supplier | step-03 | Requires fictional review evidence; not permission | D01 |
| D04 | M12 | Small business owner | step-04 | False; normal fixture evidence still required | D02, D03 |
| D05 | M32 | Press operator | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M29 | Small business owner | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D04 (step-04), pattern M44, owner Small business owner: The suppliers leave a Friday uncovered. Recovery: Move the final old date to cover the gap and recalculate the first new delivery. Proof: Written confirmation of the extra shipment.

Source success measure: **Number of missed or overlapping deliveries during the supplier change.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A small print shop must change its weekly paper supplier without missing a Friday run of café menus. | The first new shipment passes a sample print and only the new supplier has next Friday’s order. |
| Alternative context | Compare two suppliers' availability for a Friday workshop based on documented delivery schedules. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | One supplier cannot cover a date; decline that slot proposal, preserve other availability records. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W050, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w050/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w050/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w050/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Give suppliers the paper specification and delivery terms. Keep customer artwork and the other supplier’s correspondence private.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `stock-et-commande` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Katalyse (katalyse.research-return): no direct dependency required for local rehearsal; owner contract unresolved.; KeyFlow (keyflow.parameter-forms): no direct dependency required for local rehearsal; owner contract unresolved.; Konnaxion (konnaxion.civic-context): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
