# W061: The pipe missing from plan P1

**Assignment R061 | role-w061@0.1.0 | Candidate design only**

## Capability and roles
The worker can tie a field observation to the exact task and plan in use when work stopped. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Road construction worker** (road-construction-worker): checkpoint proposals: Log the observed pipe against P1 and link the report to the stop already called.; Read back the revised plan number and explain why A13 must still wait.; Confirm the supervised restart time against P2 and check that A13 stays on hold.. Receives prerequisite evidence for D04, D06. Source references: workflow:W061. No role title confers owner permissions.
- **Construction foreperson** (construction-foreperson): checkpoint proposals: Record the holds on A12 and A13 with an owner and a review time for each.; Verify the signed restart clearance and record who will supervise A12 under P2.. Receives prerequisite evidence for D02, D05. Source references: workflow:W061, workflow:W062. No role title confers owner permissions.
- **Civil engineer** (civil-engineer): checkpoint proposals: Trace the approved revision P2 to the A12 report and list the tasks it covers.. Receives prerequisite evidence for D03. Source references: workflow:W061, workflow:W063. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M40 | Road construction worker | step-01 | Requires fictional review evidence; not permission | none |
| D02 | M39 | Construction foreperson | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M38 | Civil engineer | step-03 | Requires fictional review evidence; not permission | D01 |
| D04 | M37 | Road construction worker | step-04 | False; normal fixture evidence still required | D02, D03 |
| D05 | M35 | Construction foreperson | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M31 | Road construction worker | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D04 (step-04), pattern M15, owner Road construction worker: The shift link still opens P1. Recovery: Ask the foreperson to replace the old link and test it again from the worker view. Proof: Shift link opens the approved P2 sheet.

Source success measure: **Minutes from the first discrepancy report to the hold appearing on both task records.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | Work on A12 has stopped. The crew saw a pipe missing from P1, and a second task, A13, depends on A12. | The worker confirms the supervised return to A12 under P2. A13 still shows a hold and an owner. |
| Alternative context | A plan revision omits an existing service marker; document the discrepancy without construction advice. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A shift note links the superseded drawing; hold the affected planning handoff pending verified revision. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W061, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w061/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w061/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w061/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Keep the private refusal record separate. Only designated authorities can clear the work for a supervised return.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `carte-incomplete` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Kor (kor.mobile-projection): no direct dependency required for local rehearsal; owner contract unresolved.; Konnaxion (konnaxion.civic-context): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
