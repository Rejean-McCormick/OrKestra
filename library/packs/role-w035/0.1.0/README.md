# W035: The permit says open but the gate is shut

**Assignment R035 | role-w035@0.1.0 | Candidate design only**

## Capability and roles
The coordinator can keep a permit decision, a field observation and a public update on distinct timelines. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Municipal project coordinator** (municipal-project-coordinator): checkpoint proposals: Flag the conflict and keep the entrance listed as closed pending a field report.; Check both gate labels and retain the authorization and actual opening times separately.; Publish the observed opening time and check the notice in the vendor view.. Receives prerequisite evidence for D04, D05. Source references: workflow:W035. No role title confers owner permissions.
- **Permit clerk** (permit-clerk): checkpoint proposals: Confirm the authorization time and which gate the decision covers.. Receives prerequisite evidence for D02. Source references: workflow:W035. No role title confers owner permissions.
- **Site supervisor** (site-supervisor): checkpoint proposals: Check the gate label and record when the site team confirms access is restored.. Receives prerequisite evidence for D03. Source references: workflow:W035. No role title confers owner permissions.
- **Vendor** (vendor): checkpoint proposals: Compare the notice with the gate and confirm the delivery route is usable.. Receives prerequisite evidence for D06. Source references: workflow:W035. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M40 | Municipal project coordinator | step-01 | False; normal fixture evidence still required | none |
| D02 | M38 | Permit clerk | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M17 | Site supervisor | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M23 | Municipal project coordinator | step-04 | Requires fictional review evidence; not permission | D02, D03 |
| D05 | M48 | Municipal project coordinator | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M36 | Vendor | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D05 (step-05), pattern M42, owner Municipal project coordinator: The map pin sits on the pedestrian entrance. Recovery: Request a corrected location from the site supervisor and rebuild the map preview. Proof: Delivery marker matches the gate on the site record.

Source success measure: **Minutes between verified gate access and the corrected notice appearing in the vendor’s view.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | The city authorized reopening the Mill Lane market entrance. A vendor reports that the delivery gate is still locked. | A dated field confirmation and a public notice agree on the gate and reopening time. The vendor confirms the delivery route is usable. |
| Alternative context | A reopening note differs from the observed venue status; collect site evidence before notice revision. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | An observation points to the wrong entrance; require a corrected locator before the affected announcement. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W035, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w035/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w035/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w035/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Use a fictional market entrance. Keep the vendor’s contact information in the private ticket and publish only confirmed access details.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `carte-incomplete` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; konnaxion.civic-context. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Orgo (orgo.operational-work): no direct dependency required for local rehearsal; owner contract unresolved.; Katalyse (katalyse.research-return): no direct dependency required for local rehearsal; owner contract unresolved.; KeyFlow (keyflow.parameter-forms): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
