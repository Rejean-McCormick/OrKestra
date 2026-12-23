# W075: A torn carton in transfer T9

**Assignment R075 | role-w075@0.1.0 | Candidate design only**

## Capability and roles
The handler sees the physical label before a batch receipt can hide a one-carton exception. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Warehouse material handler** (warehouse-material-handler): checkpoint proposals: Record the 12 carton IDs and link the torn corner to the label on carton 08.; Block 08 on the receiving list and verify that a routine batch selection excludes it.; Reconcile the signed receipt and the damage case with the 12 original labels.. Receives prerequisite evidence for D02, D05. Source references: workflow:W075. No role title confers owner permissions.
- **Warehouse supervisor** (warehouse-supervisor): checkpoint proposals: Obtain a reviewer’s acceptance of the damage case and set the follow-up date.. Receives prerequisite evidence for D03. Source references: workflow:W075. No role title confers owner permissions.
- **Receiving clerk** (receiving-clerk): checkpoint proposals: Compare the remaining labels with T9 and sign for the 11 intact cartons.. Receives prerequisite evidence for D04. Source references: workflow:W075. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M17 | Warehouse material handler | step-01 | False; normal fixture evidence still required | none |
| D02 | M41 | Warehouse material handler | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M11 | Warehouse supervisor | step-03 | Requires fictional review evidence; not permission | D02 |
| D04 | M36 | Receiving clerk | step-04 | Requires fictional review evidence; not permission | D02 |
| D05 | M23 | Warehouse material handler | step-05 | Requires fictional review evidence; not permission | D03, D04 |

Original exception before D05 (step-05), pattern M23, owner Receiving clerk: A label scan appears twice. Recovery: Retain the scan history, correct the receipt count and sign the amended list before reconciliation. Proof: One verified receipt entry per intact carton.

Source success measure: **Number of carton IDs missing or counted twice across the receipt and damage case.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | One of 12 cartons on transfer T9 arrives with a torn corner. The receiving team needs to know which 11 it can count. | The receiving team acknowledges 11 intact cartons. Carton 08 has its own damage case and a named follow-up owner. |
| Alternative context | A transfer carton shows damaged packaging; record the item and request an owner review. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A duplicated scan inflates receipt count; retain the raw scans but count one verified unique label. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W075, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w075/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w075/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w075/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Record packaging observations only. Leave any decision about the contents or final disposition to the authorized reviewer.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `colis-egare` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Orgo-Worlds (orgo-worlds.operational-simulation): no direct dependency required for local rehearsal; owner contract unresolved.; Kor (kor.mobile-projection): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
