# W053: One carton, two invoice copies

**Assignment R053 | role-w053@0.1.0 | Candidate design only**

## Capability and roles
The bookkeeper can connect two different submission routes to the same physical delivery. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Bookkeeper** (bookkeeper): checkpoint proposals: Compare supplier names, invoice numbers and order lines on both files.; Trace each attachment to its source email or supplier portal submission.; Match both copies to the receipt by supplier, order line and quantity.; Set the duplicate aside, preserve its link and count active review items.. Receives prerequisite evidence for D03, D04, D06. Source references: workflow:W053. No role title confers owner permissions.
- **Receiving clerk** (receiving-clerk): checkpoint proposals: Find the signed record for the carton and check for a second delivery.. Receives prerequisite evidence for D02. Source references: workflow:W053. No role title confers owner permissions.
- **Review lead** (review-lead): checkpoint proposals: Independently check the match and confirm which copy to retain in the queue.. Receives prerequisite evidence for D05. Source references: workflow:W053. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M04 | Bookkeeper | step-01 | False; normal fixture evidence still required | none |
| D02 | M17 | Receiving clerk | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M38 | Bookkeeper | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M23 | Bookkeeper | step-04 | Requires fictional review evidence; not permission | D02, D03 |
| D05 | M33 | Review lead | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M41 | Bookkeeper | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D05 (step-05), pattern M28, owner Bookkeeper: One file carries a revision mark. Recovery: If the content changed, separate the versions and send them for a fresh review before any duplicate finding. Proof: Issuer’s written explanation of the revision.

Source success measure: **Number of review items left for the same invoice and receiving reference.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | Two invoices for a carton of book cloth appear in the review queue. The bindery recalls a single delivery. | The reviewer can trace both invoice copies to one receipt and find a single item pending review. |
| Alternative context | Two invoice-like records refer to one fictional delivery; reconcile references without financial advice. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | One document is a revised version; archive both but count only the reviewed candidate once. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W053, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w053/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w053/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w053/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Use sample records for this exercise. The duplicate review leaves payments and accounting entries untouched.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `budget-marche` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Mediatheque (mediatheque.evidence-custody): no direct dependency required for local rehearsal; owner contract unresolved.; KeyFlow (keyflow.parameter-forms): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
