# W069: The elevator notice and the library booking

**Assignment R069 | role-w069@0.1.0 | Candidate design only**

## Capability and roles
The superintendent can connect a building-wide outage notice to the specific room bookings it affects. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Building superintendent** (building-superintendent): checkpoint proposals: Link the two private requests to the club booking and note the access needed.; Verify the recorded step-free route and room booking for the entire outage overlap.; Post the new room and outage window and check the notice in the tenant view.; Send each tenant a private update and record both replies to the new arrangements.. Receives prerequisite evidence for D04, D05, D06. Source references: workflow:W069. No role title confers owner permissions.
- **Building manager** (building-manager): checkpoint proposals: Match the confirmed outage window to the meeting time and affected floor.. Receives prerequisite evidence for D02. Source references: workflow:W069. No role title confers owner permissions.
- **Club organizer** (club-organizer): checkpoint proposals: Reserve the available ground-floor room for the same time and group size.. Receives prerequisite evidence for D03. Source references: workflow:W069. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M01 | Building superintendent | step-01 | False; normal fixture evidence still required | none |
| D02 | M38 | Building manager | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M10 | Club organizer | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M13 | Building superintendent | step-04 | Requires fictional review evidence; not permission | D02, D03 |
| D05 | M48 | Building superintendent | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M47 | Building superintendent | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D04 (step-04), pattern M44, owner Building manager: The room calendar shows another event. Recovery: Resolve the conflict with the organizer or book another suitable room and repeat the access check. Proof: A confirmed room reservation with no overlap.

Source success measure: **Minutes from the first access request to confirmation of an accessible meeting location.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | An elevator outage overlaps a book club meeting upstairs. Two tenants privately ask for a step-free way to attend. | The club confirms a ground-floor room and both tenants acknowledge the revised meeting details privately. |
| Alternative context | A temporary facilities notice affects a separate room booking; align notices and calendar candidates. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | The calendar entry identifies another activity; retain that booking privately and verify the correct affected reservation. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W069, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w069/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w069/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w069/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Publish the location and outage period only. Keep individual requests and replies in private tenant records.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `salle-a-configurer` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; konnaxion.civic-context. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Orgo (orgo.operational-work): no direct dependency required for local rehearsal; owner contract unresolved.; KeyFlow (keyflow.parameter-forms): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
