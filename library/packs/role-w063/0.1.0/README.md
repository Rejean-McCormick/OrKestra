# W063: The line at Market Street

**Assignment R063 | role-w063@0.1.0 | Candidate design only**

## Capability and roles
The engineer can trace a revision to both its approved limits and the assignments that refer to it. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Civil engineer** (civil-engineer): checkpoint proposals: Match the street name and project number to the request for P2.; Collect the approved sheets and their task references on both sides of the boundary.; Compare the index with D17 and list the assignments inside and outside the revision.; Save the reviewed scope with P2 and test the links with both sector teams.. Receives prerequisite evidence for D03, D04, D06. Source references: workflow:W063. No role title confers owner permissions.
- **City project officer** (city-project-officer): checkpoint proposals: Locate the signed decision and identify where the approved sector ends.. Receives prerequisite evidence for D02. Source references: workflow:W063. No role title confers owner permissions.
- **Review engineer** (review-engineer): checkpoint proposals: Independently match each listed assignment to D17 and countersign the scope note.. Receives prerequisite evidence for D05. Source references: workflow:W063. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M04 | Civil engineer | step-01 | False; normal fixture evidence still required | none |
| D02 | M38 | City project officer | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M09 | Civil engineer | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M03 | Civil engineer | step-04 | Requires fictional review evidence; not permission | D02, D03 |
| D05 | M33 | Review engineer | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M16 | Civil engineer | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D04 (step-04), pattern M38, owner Civil engineer: A sheet has no sector code. Recovery: Obtain a corrected index from document control and repeat the match before including the sheet. Proof: Sector code verified against the source title block.

Source success measure: **Number of assignments outside sector A that inherit P2 in a test of the revised register.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A request to apply revision P2 to all of Maple Street reaches the engineer. The city decision names only sector A. | The revision register shows A12 and A13 under P2 in sector A. The sector B team confirms its existing plan is unchanged. |
| Alternative context | A drawing crosses two labeled areas; reconcile independent area scopes and references. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A page omits its area reference; hold it separately, retain reviewed pages. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W063, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w063/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w063/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w063/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **This exercise records the scope of an approved revision. Any expansion needs a separate decision from the authorized reviewer.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `carte-incomplete` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Katalyse (katalyse.research-return): no direct dependency required for local rehearsal; owner contract unresolved.; Skope (skope.source-discovery): no direct dependency required for local rehearsal; owner contract unresolved.; Mediatheque (mediatheque.evidence-custody): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
