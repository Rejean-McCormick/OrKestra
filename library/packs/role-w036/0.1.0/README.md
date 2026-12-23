# W036: A receipt for two of three attachments

**Assignment R036 | role-w036@0.1.0 | Candidate design only**

## Capability and roles
The clerk can give the group credit for what it delivered today and make tomorrow’s submission easy to match. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Public service counter clerk** (public-service-counter-clerk): checkpoint proposals: Open B18 and list the request form and date list as received.; Give the group a receipt naming the missing sketch and where to send it.; Match the sketch to B18 and confirm the original two entries remain intact.; Deliver the revised receipt and confirm the group can find all three items and review status.. Receives prerequisite evidence for D02, D04, D06. Source references: workflow:W036. No role title confers owner permissions.
- **Group representative** (group-representative): checkpoint proposals: Send the seating sketch through the return link with the receipt reference.. Receives prerequisite evidence for D03. Source references: workflow:W036. No role title confers owner permissions.
- **Booking clerk** (booking-clerk): checkpoint proposals: Accept the complete file into the review queue and return its tracking number.. Receives prerequisite evidence for D05. Source references: workflow:W036. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M09 | Public service counter clerk | step-01 | False; normal fixture evidence still required | none |
| D02 | M26 | Public service counter clerk | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M25 | Group representative | step-03 | False; normal fixture evidence still required | D02 |
| D04 | M23 | Public service counter clerk | step-04 | Requires fictional review evidence; not permission | D03 |
| D05 | M26 | Booking clerk | step-05 | False; normal fixture evidence still required | D04 |
| D06 | M53 | Public service counter clerk | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D04 (step-04), pattern M32, owner Public service counter clerk: The sketch arrives as a blank thumbnail. Recovery: Request a readable replacement through B18 and retain the original submission date. Proof: Readable seating sketch matched to the return reference.

Source success measure: **Count repeat visits caused by unclear instructions on the first receipt.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A neighbourhood group brings a room request and a date list to the service counter. Its seating sketch will arrive tomorrow. | The group holds one updated receipt for all three items. The room request is queued for review without a booking promise. |
| Alternative context | A receipt confirms only two attachments for a membership renewal; preserve a single correlation record. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | The third upload has unreadable preview; keep the intake incomplete until the attachment is verified. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W036, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w036/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w036/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w036/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Use a fictional booking checklist. The public queue shows the ticket number and status. Contact details stay with the counter desk.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `message-fragmente` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; kor.mobile-projection. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Konnaxion (konnaxion.civic-context): no direct dependency required for local rehearsal; owner contract unresolved.; KeyFlow (keyflow.parameter-forms): no direct dependency required for local rehearsal; owner contract unresolved.; Konfid (konfid.policy-binding): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
