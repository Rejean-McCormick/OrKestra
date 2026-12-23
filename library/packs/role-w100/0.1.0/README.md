# W100: A viewing after the move

**Assignment R100 | role-w100@0.1.0 | Candidate design only**

## Capability and roles
The broker brings the owner’s access limits and the visitor’s availability together before issuing a replacement invitation. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Real estate broker** (real-estate-broker): checkpoint proposals: Suspend Friday’s invitation and set a follow-up for a time both parties accept.; Ask both parties to confirm a main-floor tour from eleven to eleven thirty.; Issue the timed Saturday invitation and test the retired Friday link as a visitor.. Receives prerequisite evidence for D04, D05. Source references: workflow:W100. No role title confers owner permissions.
- **Owner** (owner): checkpoint proposals: Record the hours the apartment is available and which rooms can be shown.. Receives prerequisite evidence for D02. Source references: workflow:W100. No role title confers owner permissions.
- **Visitor** (visitor): checkpoint proposals: Offer two half-hour windows that fit the Saturday train schedule.; Open the replacement and tell the broker when to arrive and which rooms are included.. Receives prerequisite evidence for D03, D06. Source references: workflow:W100. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M39 | Real estate broker | step-01 | Requires fictional review evidence; not permission | none |
| D02 | M17 | Owner | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M18 | Visitor | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M07 | Real estate broker | step-04 | Requires fictional review evidence; not permission | D02, D03 |
| D05 | M49 | Real estate broker | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M37 | Visitor | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D05 (step-05), pattern M14, owner Real estate broker: The calendar includes a previous guest. Recovery: Discard the copied guest list and build a fresh invitation from the confirmed reply. Proof: Visitor copy addressed only to the confirmed visitor.

Source success measure: **Count obsolete invitations that still reveal visit details after the change.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | The owner needs the apartment on Friday for a move. The visitor still has Friday’s invitation and asks for a Saturday tour. | Both parties confirm one Saturday viewing. Friday’s invitation no longer opens the private visit details. |
| Alternative context | A viewing changes location; reconcile the candidate invitation and availability without real brokerage activity. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A calendar copy includes a previous visitor's private note; withhold that projection and propose a scoped correction. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W100, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w100/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w100/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w100/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Use a fictional listing. Share visit details only with the confirmed visitor for the agreed period. Keep entry codes out of the calendar.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `salle-a-configurer` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; mediatheque.evidence-custody. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Skope (skope.source-discovery): no direct dependency required for local rehearsal; owner contract unresolved.; KeyFlow (keyflow.parameter-forms): no direct dependency required for local rehearsal; owner contract unresolved.; Konfid (konfid.policy-binding): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
