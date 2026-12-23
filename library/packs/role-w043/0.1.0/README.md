# W043: The notebook with two prices

**Assignment R043 | role-w043@0.1.0 | Candidate design only**

## Capability and roles
The cashier can catch the mismatch while the item, the customer and the original scan are still together. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Cashier** (cashier): checkpoint proposals: Pause the notebook line and capture its barcode and scanned amount.; Apply the approved correction once and show the revised line to the customer.; Compare a fresh test scan with the revised receipt before closing the query.. Receives prerequisite evidence for D04, D06. Source references: workflow:W043. No role title confers owner permissions.
- **Floor associate** (floor-associate): checkpoint proposals: Match the barcode and offer dates to the label under the striped notebooks.. Receives prerequisite evidence for D02. Source references: workflow:W043. No role title confers owner permissions.
- **Shift lead** (shift-lead): checkpoint proposals: Review both amounts and record the approved price for this item.; Record the corresponding update to the store’s price file.. Receives prerequisite evidence for D03, D05. Source references: workflow:W043. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M40 | Cashier | step-01 | False; normal fixture evidence still required | none |
| D02 | M38 | Floor associate | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M35 | Shift lead | step-03 | Requires fictional review evidence; not permission | D02 |
| D04 | M42 | Cashier | step-04 | False; normal fixture evidence still required | D03 |
| D05 | M22 | Shift lead | step-05 | False; normal fixture evidence still required | D03 |
| D06 | M54 | Cashier | step-06 | Requires fictional review evidence; not permission | D04, D05 |

Original exception before D03 (step-03), pattern M04, owner Floor associate: Two editions share the cover. Recovery: Replace the mismatched image and submit the matching label for review. Proof: Photo of the correct edition and its label.

Source success measure: **Minutes from the customer’s question to a successful test scan.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A customer points out that a striped notebook rings up at a different price from the shelf label. | The corrected receipt shows the approved amount for one notebook and the next scan agrees. |
| Alternative context | A souvenir book's shelf tag and checkout mock price differ; identify the edition. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | Two book editions have an identical cover; withhold price correction until edition codes match. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W043, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w043/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w043/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w043/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Use the store’s designated reviewer for the price decision. Keep the customer’s payment details out of the shelf report.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `stock-et-commande` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: KeyFlow (keyflow.parameter-forms): no direct dependency required for local rehearsal; owner contract unresolved.; Konfid (konfid.policy-binding): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
