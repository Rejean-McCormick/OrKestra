# W054: The cartons that crossed month-end

**Assignment R054 | role-w054@0.1.0 | Candidate design only**

## Capability and roles
The accountant can connect a change in a report’s date rule to the specific rows it affects. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Accountant** (accountant): checkpoint proposals: Save each export with its run date, row count and original column headings.; Compare carton counts under each date rule and isolate the rows that move.; Trace one carton through both reports and show how the affected rows explain the gap.. Receives prerequisite evidence for D04, D05. Source references: workflow:W054. No role title confers owner permissions.
- **Reporting analyst** (reporting-analyst): checkpoint proposals: Find which export used packing dates and which used carrier pickup dates.; Repeat the comparison from the saved extracts and verify the explanation.. Receives prerequisite evidence for D02, D06. Source references: workflow:W054. No role title confers owner permissions.
- **Dispatch clerk** (dispatch-clerk): checkpoint proposals: List cartons packed in April and collected by the carrier in May.. Receives prerequisite evidence for D03. Source references: workflow:W054. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M16 | Accountant | step-01 | False; normal fixture evidence still required | none |
| D02 | M38 | Reporting analyst | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M17 | Dispatch clerk | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M23 | Accountant | step-04 | Requires fictional review evidence; not permission | D02, D03 |
| D05 | M56 | Accountant | step-05 | False; normal fixture evidence still required | D04 |
| D06 | M33 | Reporting analyst | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D04 (step-04), pattern M04, owner Dispatch clerk: A carton number was reused. Recovery: Pair each row with its depot and carrier record, then repeat the carton comparison. Proof: Two distinct shipment references.

Source success measure: **Number of cartons in the original gap still unexplained after comparing both periods.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A warehouse report shows a jump in May dispatches. April and May exports label their date columns differently. | The reporting lead can reproduce the gap and trace it to cartons counted by different dates. |
| Alternative context | Delivery documents cross a simulated reporting-period boundary; link evidence by receipt. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A reused carton ID makes the evidence ambiguous; hold only that reconciliation pending independent identity review. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W054, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w054/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w054/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w054/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Work with sample reporting extracts. Keep the two original close reports intact and leave any formal adjustment to a separate review.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `stock-et-commande` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Mediatheque (mediatheque.evidence-custody): no direct dependency required for local rehearsal; owner contract unresolved.; Konfid (konfid.policy-binding): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
