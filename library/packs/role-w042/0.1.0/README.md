# W042: The last pair of blue skates

**Assignment R042 | role-w042@0.1.0 | Candidate design only**

## Capability and roles
The salesperson can turn a stock estimate into a promise backed by a pair someone has actually found. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Retail salesperson** (retail-salesperson): checkpoint proposals: Capture size, colour, model and the latest time the shopper can collect.; Reserve that carton until the agreed pickup time and issue one code.; Send the shopper the branch address, desk hours, code and expiry.. Receives prerequisite evidence for D03, D04. Source references: workflow:W042. No role title confers owner permissions.
- **Branch associate** (branch-associate): checkpoint proposals: Find the carton and check the size and model on both skates.; Match the code to the carton, hand over the pair and mark the hold collected.. Receives prerequisite evidence for D02, D05. Source references: workflow:W042. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M01 | Retail salesperson | step-01 | False; normal fixture evidence still required | none |
| D02 | M17 | Branch associate | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M10 | Retail salesperson | step-03 | False; normal fixture evidence still required | D02 |
| D04 | M47 | Retail salesperson | step-04 | False; normal fixture evidence still required | D03 |
| D05 | M53 | Branch associate | step-05 | Requires fictional review evidence; not permission | D04 |

Original exception before D05 (step-05), pattern M43, owner Retail salesperson: The shopper needs a later pickup. Recovery: If the extension is declined, release the hold and agree on a fresh reservation before travel. Proof: Branch response with a new expiry if granted.

Source success measure: **Number of branch visits the shopper makes after receiving the pickup notice.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A shopper needs size six blue skates today. The store locator lists one pair across town. | The shopper collects the right pair at the second branch and the hold clears once. |
| Alternative context | The last pair of loan skates can be reserved from another branch; require its confirmed availability. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A requested pickup changes date; recheck the same item before offering a reservation proposal. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W042, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w042/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w042/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w042/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Give the pickup desk a reservation code and item details. Keep the shopper’s contact information in the original request.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `stock-et-commande` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: KeyFlow (keyflow.parameter-forms): no direct dependency required for local rehearsal; owner contract unresolved.; Kor (kor.mobile-projection): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
