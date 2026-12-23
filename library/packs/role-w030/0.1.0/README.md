# W030: The voice still says East

**Assignment R030 | role-w030@0.1.0 | Candidate design only**

## Capability and roles
The interpreter can catch a mismatch between the local way of describing a landmark and the words on a map. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Interpreter** (interpreter): checkpoint proposals: Flag the old East recording and pause its use while the pickup details are checked.; Record the revised time, door and landmark in the requested variety of Innu-aimun.; Ask the traveller to play P2 offline and describe where and when to meet the driver.. Receives prerequisite evidence for D04, D06. Source references: workflow:W030. No role title confers owner permissions.
- **Travel coordinator** (travel-coordinator): checkpoint proposals: Confirm West door O1 and 5 pm from the carrier’s dated reply.. Receives prerequisite evidence for D02. Source references: workflow:W030. No role title confers owner permissions.
- **Traveller** (traveller): checkpoint proposals: Specify the preferred language variety and a familiar landmark near the door.. Receives prerequisite evidence for D03. Source references: workflow:W030. No role title confers owner permissions.
- **Language reviewer** (language-reviewer): checkpoint proposals: Compare the full recording with P2 and confirm the door, time and landmark.. Receives prerequisite evidence for D05. Source references: workflow:W030. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M40 | Interpreter | step-01 | False; normal fixture evidence still required | none |
| D02 | M38 | Travel coordinator | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M01 | Traveller | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M24 | Interpreter | step-04 | False; normal fixture evidence still required | D02, D03 |
| D05 | M33 | Language reviewer | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M37 | Interpreter | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D06 (step-06), pattern M04, owner Interpreter: The phone stores two tracks called P2. Recovery: Replace the stale local copy and repeat the check without a connection. Proof: Saved track matches the reviewed P2 revision.

Source success measure: **Count replays and requests for help before the traveller can identify the revised pickup point.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | Trip V26 now leaves from West door O1 at 5 pm. The printed itinerary changed, but the saved Innu-aimun recording still says East. | The traveller plays the corrected audio offline and identifies the same door and time as the printed itinerary. |
| Alternative context | An audio direction differs from a current printed event route; compare language editions. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | Two cached audio tracks carry the same code; invalidate only the unresolved track and require a new reviewed copy. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W030, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w030/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w030/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w030/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Use simulated directions and the traveller’s preferred language variety. Keep the trip purpose out of the recording.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `invitation-multilingue` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; sentient.semantic-candidate. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: SemantiK-Architect (semantik-architect.language-realization): no direct dependency required for local rehearsal; owner contract unresolved.; diK (dik.lexical-alignment): no direct dependency required for local rehearsal; owner contract unresolved.; Konfid (konfid.policy-binding): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
