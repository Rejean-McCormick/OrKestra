# W021: Two times on the shift board

**Assignment R021 | role-w021@0.1.0 | Candidate design only**

## Capability and roles
The nurse knows which timestamp the next shift will use to reconstruct the visit. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Registered nurse** (registered-nurse): checkpoint proposals: Flag both entries and ask what each clock records before passing on a time.; Label arrival and upload separately and link both receipts to the amended note.. Receives prerequisite evidence for D04. Source references: workflow:W021. No role title confers owner permissions.
- **Registration clerk** (registration-clerk): checkpoint proposals: Check the desk receipt against the visit number and date.. Receives prerequisite evidence for D02. Source references: workflow:W021. No role title confers owner permissions.
- **Records clerk** (records-clerk): checkpoint proposals: Find the import event for K81 and read the timestamp label.. Receives prerequisite evidence for D03. Source references: workflow:W021. No role title confers owner permissions.
- **Incoming nurse** (incoming-nurse): checkpoint proposals: Open the amendment in Klinik and repeat which time records arrival.. Receives prerequisite evidence for D05. Source references: workflow:W021. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M40 | Registered nurse | step-01 | False; normal fixture evidence still required | none |
| D02 | M38 | Registration clerk | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M38 | Records clerk | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M23 | Registered nurse | step-04 | Requires fictional review evidence; not permission | D02, D03 |
| D05 | M27 | Incoming nurse | step-05 | Requires fictional review evidence; not permission | D04 |

Original exception before D05 (step-05), pattern M04, owner Incoming nurse: The bookmark opens yesterday’s shift. Recovery: Open K81 from the current assignment and replace the outdated bookmark. Proof: Bookmark verified for the current K81 handoff.

Source success measure: **Count shifts that request a second explanation after receiving the corrected handoff.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | At shift change, Klinik shows a check-in at 7.40 am and a second entry at 8.05 am for visit K81. | The incoming nurse can explain both times and find the original entries from the corrected handoff. |
| Alternative context | Two administrative shift-board times differ; reconcile version and acknowledgement without clinical data. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A saved link opens an expired shift; reject the stale copy and request current administrative notes. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W021, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w021/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w021/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w021/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Keep visit details in Klinik. The shared shift board shows the correction owner and review status only.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `horaires-contradictoires` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Konfid (konfid.policy-binding): no direct dependency required for local rehearsal; owner contract unresolved.; Klinik (klinik.clinical-simulation): no direct dependency required for local rehearsal; owner contract unresolved.; Pathos (pathos.pathology-reference): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
