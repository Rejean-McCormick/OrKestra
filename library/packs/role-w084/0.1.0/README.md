# W084: Seven seconds without the request

**Assignment R084 | role-w084@0.1.0 | Candidate design only**

## Capability and roles
The artist can identify the missing exchange and decide how much of their account to share. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Artist** (artist): checkpoint proposals: Flag the cut and explain what was said just before the introduction.; Supply the preferred credit and define where the proposed edit may appear.; Watch the cut and confirm the exact wording, venue and extent of the artist’s consent.. Receives prerequisite evidence for D03, D05. Source references: workflow:W084. No role title confers owner permissions.
- **Videographer** (videographer): checkpoint proposals: Match the first frame to the original and locate the request immediately before it.. Receives prerequisite evidence for D02. Source references: workflow:W084. No role title confers owner permissions.
- **Video editor** (video-editor): checkpoint proposals: Prepare a preview with the exchange in order and the credit in view.; Verify contributor permission and post the agreed cut beside the short clip.. Receives prerequisite evidence for D04, D06. Source references: workflow:W084. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M46 | Artist | step-01 | False; normal fixture evidence still required | none |
| D02 | M38 | Videographer | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M03 | Artist | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M20 | Video editor | step-04 | False; normal fixture evidence still required | D02, D03 |
| D05 | M07 | Artist | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M48 | Video editor | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D05 (step-05), pattern M24, owner Video editor: The subtitles cover the speaker label. Recovery: Split the caption into shorter lines and send a new preview for review. Proof: Both the speaker and the request are legible throughout.

Source success measure: **Seconds a viewer needs to find who proposed the introduction when starting from the short clip.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A clip starts as an officer introduces a dance. The artist’s request for the introduction falls just outside the seven-second cut. | The public edit includes the artist’s request and agreed credit. The original recording stays with its contributor. |
| Alternative context | An excerpt proposal lacks consent for part of the recording; keep the private original separate. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | Captions obscure attribution; block excerpt sharing until a reviewed attribution and permission record exist. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W084, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w084/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w084/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w084/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Keep the full recording in the review space. Limit release to the agreed edit and credit. An introduction conveys no wider permission.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `photo-ou-pas` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; iconik.visual-assets. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Kolor (kolor.role-illustrations): no direct dependency required for local rehearsal; owner contract unresolved.; Karacter (karacter.fictional-characters): no direct dependency required for local rehearsal; owner contract unresolved.; Khorus (khorus.vocal-learning): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
