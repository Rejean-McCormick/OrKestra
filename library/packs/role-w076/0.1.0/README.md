# W076: The blank line on packing slip B24

**Assignment R076 | role-w076@0.1.0 | Candidate design only**

## Capability and roles
The clerk can keep a packing slip useful while one line is open and catch a room mix-up before dispatch. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Shipping and receiving clerk** (shipping-and-receiving-clerk): checkpoint proposals: Gather the room list, packing records and release status under the library order.; List 16 packed tables for the hall and seven for the mezzanine. Leave line 17 open.; Add 17, match every tag to its room and assign both groups to the one booking.; Obtain the library’s signed counts by room and verify tag 17 on the mezzanine list.. Receives prerequisite evidence for D02, D05, D06. Source references: workflow:W076. No role title confers owner permissions.
- **Library coordinator** (library-coordinator): checkpoint proposals: Confirm one dock appointment for both rooms against the complete order.. Receives prerequisite evidence for D03. Source references: workflow:W076. No role title confers owner permissions.
- **Quality inspector** (quality-inspector): checkpoint proposals: Check the signed reinspection result and send the release for tag 17 to shipping.. Receives prerequisite evidence for D04. Source references: workflow:W076, workflow:W080. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M09 | Shipping and receiving clerk | step-01 | False; normal fixture evidence still required | none |
| D02 | M22 | Shipping and receiving clerk | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M10 | Library coordinator | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M35 | Quality inspector | step-04 | Requires fictional review evidence; not permission | D01 |
| D05 | M23 | Shipping and receiving clerk | step-05 | Requires fictional review evidence; not permission | D02, D03, D04 |
| D06 | M53 | Shipping and receiving clerk | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D06 (step-06), pattern M42, owner Shipping and receiving clerk: A hall label appears on table 17. Recovery: Replace the wrong label and repeat both room counts with the library coordinator before signing. Proof: Corrected label for 17 matches the mezzanine entry.

Source success measure: **Number of missing, repeated or misrouted tags when the 24 entries are checked by room.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | The library expects 24 tables in one delivery. The shop can pack 23 while table 17 awaits its release. | A signed receipt accounts for tags 01–16 in the main hall and 17–24 on the mezzanine, including table 17. |
| Alternative context | A packing slip lacks one display-table reference; reconcile receipt and label. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A label belongs to another room; hold the affected entry and preserve other verified receipt lines. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W076, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w076/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w076/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w076/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Keep the slip in draft until all 24 tags are cleared. Share room assignments with the library and keep repair photos at the shop.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `colis-egare` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Orgo-Worlds (orgo-worlds.operational-simulation): no direct dependency required for local rehearsal; owner contract unresolved.; KeyFlow (keyflow.parameter-forms): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
