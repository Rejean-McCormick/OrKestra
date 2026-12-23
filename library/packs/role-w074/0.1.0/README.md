# W074: The return leg of V26

**Assignment R074 | role-w074@0.1.0 | Candidate design only**

## Capability and roles
The dispatcher can replace one leg without losing the outbound record or leaving two return bookings active. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Transport dispatcher** (transport-dispatcher): checkpoint proposals: Match the delay notice to the open return leg and retain the outbound receipt.; Present the held option and obtain the traveller’s agreement to change the pickup.; Confirm the car with the carrier and retire the 3 pm shuttle booking for V26.; Match the traveller’s arrival confirmation to the replacement leg and close V26.. Receives prerequisite evidence for D03, D04, D07. Source references: workflow:W074. No role title confers owner permissions.
- **Carrier coordinator** (carrier-coordinator): checkpoint proposals: Hold the available 5 pm car at West Pavilion door O1 pending the traveller’s reply.. Receives prerequisite evidence for D02. Source references: workflow:W074. No role title confers owner permissions.
- **Language liaison** (language-liaison): checkpoint proposals: Arrange review of the new Innu-aimun text and audio and check the time and door in both.. Receives prerequisite evidence for D05. Source references: workflow:W074. No role title confers owner permissions.
- **Traveller** (traveller): checkpoint proposals: Replay P2 and confirm the pickup details with the dispatcher.. Receives prerequisite evidence for D06. Source references: workflow:W074. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M04 | Transport dispatcher | step-01 | Requires fictional review evidence; not permission | none |
| D02 | M10 | Carrier coordinator | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M07 | Transport dispatcher | step-03 | Requires fictional review evidence; not permission | D02 |
| D04 | M43 | Transport dispatcher | step-04 | Requires fictional review evidence; not permission | D03 |
| D05 | M24 | Language liaison | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M37 | Traveller | step-06 | Requires fictional review evidence; not permission | D05 |
| D07 | M59 | Transport dispatcher | step-07 | Requires fictional review evidence; not permission | D06 |

Original exception before D06 (step-06), pattern M45, owner Language liaison: The saved recording still says E2. Recovery: Replace the older recording with the reviewed copy and ask the traveller to replay it offline. Proof: Offline playback and text both identify O1 at 5 pm.

Source success measure: **Minutes from the missed connection report to the traveller’s confirmation of the replacement pickup.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | The outbound leg of V26 is complete. A delay rules out the 3 pm return shuttle from East Pavilion door E2. | The traveller confirms arrival home after the replacement trip from West Pavilion door O1. V26 retains both legs. |
| Alternative context | A service return leg changes its location; reconcile audio and schedule projections. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A saved audio directions file retains the old destination; mark it stale and request a current reviewed reference. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W074, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w074/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w074/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w074/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Share times, pickup points and language preferences only with the people arranging the trip. Omit appointment details.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `transport-commande` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: KeyFlow (keyflow.parameter-forms): no direct dependency required for local rehearsal; owner contract unresolved.; Kor (kor.mobile-projection): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
