# W012: Two suns at the same minute

**Assignment R012 | role-w012@0.1.0 | Candidate design only**

## Capability and roles
The student who reads both logs can show how one symbol came to stand for two events. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Secondary school student** (secondary-school-student): checkpoint proposals: Flag the noon entries and ask what each yellow sun represents.; Copy the measured value, unit and sample time from the second log.; Align both entries by time and write a separate caption for each event.; Give each event its own word and symbol and prepare four new examples.. Receives prerequisite evidence for D03, D04, D05. Source references: workflow:W012. No role title confers owner permissions.
- **Lab partner** (lab-partner): checkpoint proposals: Trace the first sun to the model’s lighting request field.. Receives prerequisite evidence for D02. Source references: workflow:W012. No role title confers owner permissions.
- **Peer reviewer** (peer-reviewer): checkpoint proposals: Use the new key on the four entries and check each answer against the source.. Receives prerequisite evidence for D06. Source references: workflow:W012. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M40 | Secondary school student | step-01 | False; normal fixture evidence still required | none |
| D02 | M38 | Lab partner | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M17 | Secondary school student | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M23 | Secondary school student | step-04 | False; normal fixture evidence still required | D02, D03 |
| D05 | M18 | Secondary school student | step-05 | False; normal fixture evidence still required | D04 |
| D06 | M54 | Peer reviewer | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D04 (step-04), pattern M23, owner Lab partner: One clock starts at zero. Recovery: Repeat the simulated trial with a shared start marker if the original time is missing. Proof: Common time reference for the two logs.

Source success measure: **Count how many of four unseen log entries a classmate labels correctly without prompting.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | At noon the S6 greenhouse model shows a yellow sun in the control log and a low reading in the light log. | A classmate can tell a request to switch on the light from a measured light level using the student’s revised key. |
| Alternative context | Two brightness observations were logged against mismatched timers; preserve the distinction between setting and observation. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | One timer export restarts halfway through; keep the unmatched interval unknown instead of interpolating it. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W012, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w012/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w012/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w012/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Use the fictional S6 logs in the classroom model. Keep the placement host’s equipment and access details out of the demo.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `lumiere-et-couleurs` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; akor.collaborative-mission. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Ekole (ekole.learning-workspace): no direct dependency required for local rehearsal; owner contract unresolved.; Ekole-Quebec (ekole-quebec.quebec-curriculum): no direct dependency required for local rehearsal; owner contract unresolved.; Inkuisite (inkuisite.assessment): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
