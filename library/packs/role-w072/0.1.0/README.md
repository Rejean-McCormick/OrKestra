# W072: The locked print shop

**Assignment R072 | role-w072@0.1.0 | Candidate design only**

## Capability and roles
The courier can document where the parcel went after the first attempt and which person finally accepted it. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Delivery courier** (delivery-courier): checkpoint proposals: Record the parcel ID, attempt time and closed counter in the delivery log.; Register the parcel at the depot and obtain a custody receipt for the next attempt.; Reserve the agreed window against the original parcel and send the booking to the shop.; Match the depot release to the held parcel and reopen the original delivery record.. Receives prerequisite evidence for D02, D04, D05. Source references: workflow:W072. No role title confers owner permissions.
- **Delivery coordinator** (delivery-coordinator): checkpoint proposals: Ask the shop to name an available receiving contact and a staffed delivery window.. Receives prerequisite evidence for D03. Source references: workflow:W072. No role title confers owner permissions.
- **Shop receiver** (shop-receiver): checkpoint proposals: Check the parcel ID and give the courier a signed, dated receipt for the second visit.. Receives prerequisite evidence for D06. Source references: workflow:W072. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M17 | Delivery courier | step-01 | False; normal fixture evidence still required | none |
| D02 | M39 | Delivery courier | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M01 | Delivery coordinator | step-03 | False; normal fixture evidence still required | D02 |
| D04 | M10 | Delivery courier | step-04 | Requires fictional review evidence; not permission | D03 |
| D05 | M31 | Delivery courier | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M53 | Shop receiver | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D06 (step-06), pattern M13, owner Delivery courier: The usual receiver has left for the day. Recovery: Ask the coordinator to verify the substitute with the shop or register a new hold and return appointment. Proof: Verified recipient recorded against the pending handoff.

Source success measure: **Minutes between the failed attempt and the shop’s acceptance of a second delivery window.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | The courier arrives during the listed delivery window. The print shop is locked and the parcel requires a signature. | The shop signs for the same parcel at a rescheduled visit. The tracking history accounts for it between attempts. |
| Alternative context | A delivery receiver is unavailable at a scheduled time; record the unaccepted handoff. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | An alternate contact lacks ownership confirmation; preserve the parcel and request authorized acceptance. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W072, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w072/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w072/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w072/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Keep the parcel in documented custody until handoff. Public tracking omits contact details and the recipient’s signature.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `parcours-livraison` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Kor (kor.mobile-projection): no direct dependency required for local rehearsal; owner contract unresolved.; KeyFlow (keyflow.parameter-forms): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
