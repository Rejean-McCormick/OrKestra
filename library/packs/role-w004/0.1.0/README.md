# W004: A kitchen drawer that sticks

**Assignment R004 | role-w004@0.1.0 | Candidate design only**

## Capability and roles
The tenant can repeat the everyday movement that exposed the problem. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Tenant** (tenant): checkpoint proposals: Identify the drawer with the cutlery tray and offer a time to meet in person.; Confirm the time and agree to meet the worker at the lobby desk.; Try the same drawer with the tray in place and accept the work if it moves freely.. Receives prerequisite evidence for D03, D05. Source references: workflow:W004. No role title confers owner permissions.
- **Building coordinator** (building-coordinator): checkpoint proposals: Reserve a Thursday appointment with the assigned worker.. Receives prerequisite evidence for D02. Source references: workflow:W004. No role title confers owner permissions.
- **Repair worker** (repair-worker): checkpoint proposals: Record the completed work and the result of opening the drawer fully.. Receives prerequisite evidence for D04. Source references: workflow:W004. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M01 | Tenant | step-01 | False; normal fixture evidence still required | none |
| D02 | M10 | Building coordinator | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M26 | Tenant | step-03 | Requires fictional review evidence; not permission | D02 |
| D04 | M22 | Repair worker | step-04 | False; normal fixture evidence still required | D03 |
| D05 | M36 | Tenant | step-05 | Requires fictional review evidence; not permission | D04 |

Original exception before D05 (step-05), pattern M04, owner Repair worker: The work note names the pantry drawer. Recovery: Revisit the cutlery drawer with the tenant and submit a corrected work note. Proof: Correct drawer identified on both records.

Source success measure: **Count visits between the first appointment and the tenant’s successful drawer check.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | The cutlery drawer sticks halfway out. The tenant can meet a repair worker on Thursday evening. | The tenant opens and closes the drawer through its full travel and confirms the repair on the original ticket. |
| Alternative context | A repaired cupboard hinge is recorded against the wrong unit room; verify the correct item before closing. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A reopened ticket references an older photograph; keep closure blocked until unit-room pairing is reviewed. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W004, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w004/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w004/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w004/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Arrange a meeting through the private ticket. Keep door codes and entry instructions out of the repair log.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `reparer-pour-un-autre` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; konnaxion.civic-context. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: KeyFlow (keyflow.parameter-forms): no direct dependency required for local rehearsal; owner contract unresolved.; Mediatheque (mediatheque.evidence-custody): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
