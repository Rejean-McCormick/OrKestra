# W092: The wrong run on the carton

**Assignment R092 | role-w092@0.1.0 | Candidate design only**

## Capability and roles
The worker at the station can identify which cart received the disputed cartons before it moves to the next team. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Food processing worker** (food-processing-worker): checkpoint proposals: Flag the P8 carton against order P9 and alert the shift lead with the cart number.; Record the visible carton labels, count and location against the hold reference.; Attach the observations and issued label example without changing either reference.; Show the incoming lead the cart reference and get confirmation that the hold is visible.. Receives prerequisite evidence for D03, D05, D07. Source references: workflow:W092. No role title confers owner permissions.
- **Shift lead** (shift-lead): checkpoint proposals: Mark the cart and related transfer entries on hold for a quality review.. Receives prerequisite evidence for D02. Source references: workflow:W092. No role title confers owner permissions.
- **Order clerk** (order-clerk): checkpoint proposals: Retrieve the issued P9 order and identify the label example supplied for that run.. Receives prerequisite evidence for D04. Source references: workflow:W092. No role title confers owner permissions.
- **Quality reviewer** (quality-reviewer): checkpoint proposals: Accept the review, record the follow-up contact and leave the hold active.. Receives prerequisite evidence for D06. Source references: workflow:W092. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M40 | Food processing worker | step-01 | False; normal fixture evidence still required | none |
| D02 | M39 | Shift lead | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M17 | Food processing worker | step-03 | False; normal fixture evidence still required | D02 |
| D04 | M38 | Order clerk | step-04 | Requires fictional review evidence; not permission | D02 |
| D05 | M09 | Food processing worker | step-05 | False; normal fixture evidence still required | D03, D04 |
| D06 | M26 | Quality reviewer | step-06 | Requires fictional review evidence; not permission | D05 |
| D07 | M25 | Food processing worker | step-07 | Requires fictional review evidence; not permission | D06 |

Original exception before D06 (step-06), pattern M44, owner Shift lead: The quality queue has no assignee. Recovery: Keep the hold active and request an assigned reviewer from the site lead before handoff. Proof: A duty contact confirms who will receive the packet.

Source success measure: **Minutes from the first mismatch to a named quality reviewer accepting the hold record.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | At a simulated packing station, a carton reads P8 while the work order shows P9. Several cartons are already on the transfer cart. | The affected cartons remain on hold. Quality staff acknowledge the discrepancy and the next shift can locate the review record. |
| Alternative context | A carton carries a wrong mock production-run label; reconcile lot IDs without production procedures. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | The review queue lacks a responsible owner; block disposition until it is explicitly assigned. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W092, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w092/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w092/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w092/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Simulate records and handoffs only. Quality staff decide the scope and disposition under site procedures. This exercise grants no release.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `stock-et-commande` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Orgo-Worlds (orgo-worlds.operational-simulation): no direct dependency required for local rehearsal; owner contract unresolved.; Mediatheque (mediatheque.evidence-custody): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
