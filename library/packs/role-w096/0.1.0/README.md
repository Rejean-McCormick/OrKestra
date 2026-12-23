# W096: The bus run counted twice

**Assignment R096 | role-w096@0.1.0 | Candidate design only**

## Capability and roles
The analyst can tell a repeated record from a second trip by the same bus. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Data analyst** (data-analyst): checkpoint proposals: Agree with the planner to count each run once for Monday’s service day.; Match the date and run IDs, then compare the two R4 entries with the takeover note.; Count R4 once, retain the excluded row and check the next run against its log.. Receives prerequisite evidence for D04, D05. Source references: workflow:W096. No role title confers owner permissions.
- **Depot clerk** (depot-clerk): checkpoint proposals: Trace the depot total back to the signed run sheets and list the run IDs.. Receives prerequisite evidence for D02. Source references: workflow:W096. No role title confers owner permissions.
- **Relief dispatcher** (relief-dispatcher): checkpoint proposals: Attach the relief crew’s run list and mark when it took over the bus.. Receives prerequisite evidence for D03. Source references: workflow:W096. No role title confers owner permissions.
- **Transit planner** (transit-planner): checkpoint proposals: Rebuild the count from the two logs and accept the figure only if it agrees.. Receives prerequisite evidence for D06. Source references: workflow:W096. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M03 | Data analyst | step-01 | False; normal fixture evidence still required | none |
| D02 | M38 | Depot clerk | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M22 | Relief dispatcher | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M23 | Data analyst | step-04 | Requires fictional review evidence; not permission | D02, D03 |
| D05 | M21 | Data analyst | step-05 | False; normal fixture evidence still required | D04 |
| D06 | M36 | Transit planner | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D04 (step-04), pattern M04, owner Relief dispatcher: A spare bus kept its old run label. Recovery: Hold the row out of the comparison until the depot clerk supplies the dispatch slip. Proof: Dated link from the spare bus label to the assigned run.

Source success measure: **Count the source rows a second analyst cannot trace to the total or an explained exclusion.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | Route 8 shows 120 boardings in the depot log and 75 in a relief crew’s file. One run may appear in both. | The planner can reproduce the total of 175 boardings and trace the 20 counted twice in the raw files. |
| Alternative context | One run appears twice in a fixture export; reconcile event IDs before reporting. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A replacement vehicle retains its old run label; retain raw events and flag uncertain duplicates for review. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W096, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w096/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w096/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w096/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Use aggregate counts by service date and run. Keep rider identities out of the exercise and label the result as boardings.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `journal-exploration` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; katalyse.research-return. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Skope (skope.source-discovery): no direct dependency required for local rehearsal; owner contract unresolved.; Mediatheque (mediatheque.evidence-custody): no direct dependency required for local rehearsal; owner contract unresolved.; Kristal-Manager (kristal-manager.federation-registry): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
