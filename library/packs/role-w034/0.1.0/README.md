# W034: A meeting room everyone can reach

**Assignment R034 | role-w034@0.1.0 | Candidate design only**

## Capability and roles
The councillor can bring residents’ access needs into the meeting plan while making their connection to a venue visible. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Municipal councillor** (municipal-councillor): checkpoint proposals: Summarize the request for a step-free room and a contact for access questions.; Record the volunteer connection and pass the venue choice to the independent chair.; Add the chosen route and a private contact for access requests to the invitation.. Receives prerequisite evidence for D02, D05. Source references: workflow:W034. No role title confers owner permissions.
- **Access coordinator** (access-coordinator): checkpoint proposals: Walk the route at both venues and record the doorway, lift and room details.. Receives prerequisite evidence for D03. Source references: workflow:W034. No role title confers owner permissions.
- **Forum chair** (forum-chair): checkpoint proposals: Compare both routes with the brief and record the independent room choice and reasons.; Publish the invitation and check the route and contact from the public view.. Receives prerequisite evidence for D04, D06. Source references: workflow:W034. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M01 | Municipal councillor | step-01 | False; normal fixture evidence still required | none |
| D02 | M22 | Municipal councillor | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M17 | Access coordinator | step-03 | Requires fictional review evidence; not permission | D01 |
| D04 | M06 | Forum chair | step-04 | Requires fictional review evidence; not permission | D02, D03 |
| D05 | M24 | Municipal councillor | step-05 | False; normal fixture evidence still required | D04 |
| D06 | M48 | Forum chair | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D05 (step-05), pattern M14, owner Access coordinator: The route photo includes a sign-in sheet. Recovery: Replace the photo with a fresh view of the entrance and review the public preview. Proof: Reviewed entrance image with no attendee details.

Source success measure: **Count access questions left unanswered after a resident follows the invitation from the street entrance to the room.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | The neighbourhood forum needs step-free access. The councillor who organized it volunteers with one of the two proposed venues. | An independent chair records the room choice and the public invitation includes a verified step-free route and a contact for access requests. |
| Alternative context | Plan an accessible assembly venue with independently assigned facilitation. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A venue photo reveals unrelated attendance; hold the photo and provide a permission-reviewed crop proposal. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W034, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w034/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w034/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w034/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Use the fictional forum’s agreed division of roles. The chair chooses the venue. Individual access requests stay private.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `maquette-accessible` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; konnaxion.civic-context. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Konnaxion-Worlds (konnaxion-worlds.world-pack): no direct dependency required for local rehearsal; owner contract unresolved.; Skope (skope.source-discovery): no direct dependency required for local rehearsal; owner contract unresolved.; Mediatheque (mediatheque.evidence-custody): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
