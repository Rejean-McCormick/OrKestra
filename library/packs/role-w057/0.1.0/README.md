# W057: A shared question about late rosters

**Assignment R057 | role-w057@0.1.0 | Candidate design only**

## Capability and roles
The steward can raise a common scheduling issue without exposing the person seeking individual support. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Union steward** (union-steward): checkpoint proposals: Record the shared timing concern and ask what members agree to raise together.; Open a restricted case for the member and agree on a private callback time.; Use the release dates to ask for a posting commitment and check for identifying details.; Post the commitment for members and verify the private callback remains separate.. Receives prerequisite evidence for D02, D04, D06. Source references: workflow:W057. No role title confers owner permissions.
- **Roster coordinator** (roster-coordinator): checkpoint proposals: Retrieve the release dates of the last two weekend rosters.; Confirm when and where the next weekend roster will appear.. Receives prerequisite evidence for D03, D05. Source references: workflow:W057. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M01 | Union steward | step-01 | False; normal fixture evidence still required | none |
| D02 | M14 | Union steward | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M38 | Roster coordinator | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M24 | Union steward | step-04 | Requires fictional review evidence; not permission | D02, D03 |
| D05 | M52 | Roster coordinator | step-05 | False; normal fixture evidence still required | D04 |
| D06 | M47 | Union steward | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D04 (step-04), pattern M32, owner Union steward: A date points to a single member. Recovery: Group the examples by posting week and ask the members to review the revised wording. Proof: Revised wording approved for collective use.

Source success measure: **Days between the promised posting date and the actual release of the next roster.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | Several members report that weekend rosters arrive too late to arrange transport. One also asks for private support. | Members can read the employer’s posting commitment and the individual follow-up remains in a separate private case. |
| Alternative context | Collect shared questions about short-notice schedule changes without identifying individuals. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A date narrows attribution to one participant; withhold that detail from the proposed aggregate. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W057, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w057/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w057/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w057/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **This exercise covers communications only. Individual accounts and representation choices stay in the private union workspace.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `photo-ou-pas` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; konnaxion.civic-context. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Orgo (orgo.operational-work): no direct dependency required for local rehearsal; owner contract unresolved.; Konfid (konfid.policy-binding): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
