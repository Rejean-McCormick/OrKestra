# W093: Table 13 was open on the screen

**Assignment R093 | role-w093@0.1.0 | Candidate design only**

## Capability and roles
A cabinetmaker can compare a physical piece with the shift record before an open screen turns into a false completion. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Cabinetmaker** (cabinetmaker): checkpoint proposals: Find table 12 on the cart and check its tag against the last physical piece recorded.; Accept 13–24 under plan B and tell the day lead which piece will come first.; Complete table 13 to plan B and attach a photo taken from the reader’s side.; Assign 13 for inspection and verify the build tally before opening table 14.. Receives prerequisite evidence for D03, D04, D05, D06. Source references: workflow:W093. No role title confers owner permissions.
- **Day shift lead** (day-shift-lead): checkpoint proposals: Mark 01–12 built, including the first piece, and identify 13 as a preview only.. Receives prerequisite evidence for initial report. Source references: workflow:W093. No role title confers owner permissions.
- **Drawing clerk** (drawing-clerk): checkpoint proposals: Trace the library’s approval to plan B and mark the reader’s side on the view.. Receives prerequisite evidence for D02. Source references: workflow:W093. No role title confers owner permissions.

- **Designated inspector** (designated-inspector): receives the proposed inspection submission and item-level evidence, never the entire shift log; only an independently designated inspector can accept a piece. W080 (Quality inspector, same furniture-pilot setting) is a verified role analogy, not a W093 source decision or proof of actual mandate. W080 separates packing authorization from library final acceptance. This rehearsal stops at awaiting inspection.
- Drawing clerk relays the library-approved drawing reference and orientation; does not create approval. Day shift lead supplies the tally and transition evidence; cabinetmaker proposes production evidence and inspection handoff, not acceptance. The W093 actor labels identify authored collaborators, not independently certified role IDs.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M22 | Day shift lead | step-01 | False; normal fixture evidence still required | none |
| D02 | M38 | Drawing clerk | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M17 | Cabinetmaker | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M27 | Cabinetmaker | step-04 | Requires fictional review evidence; not permission | D02, D03 |
| D05 | M19 | Cabinetmaker | step-05 | False; normal fixture evidence still required | D04 |
| D06 | M11 | Cabinetmaker | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D04 (step-04), pattern M60, owner Day shift lead: The handoff printout hides status. Recovery: Print a separate transition sheet with both rows and attach it to the shift record. Proof: The printed rows for 12 and 13 distinguish built from preview.

Source success measure: **Minutes needed at handoff to name the next unbuilt table and open the approved drawing.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | Fictional B24: 12 distinct built, table 13 preview only; hidden statuses. | Retain D01–D03; transition sheet distinguishes 12/13; 13 built, 13 awaiting inspection, 14 next. |
| Alternative context | Fictional cooperative exhibit EX6: 2 plinths built; plinth 03 shown as ready, borrowed sheet belongs to another workshop. | Reject foreign sheet; recover EX6-only rows; 3 built, 03 awaiting inspection, 04 next. |
| Correction/refusal | Fictional LIB8: 4 sample cabinets built; drawing D withdrawn before handoff. | Block drawing branch D02 and descendants, retain tally D01 and physical tag D03; replace with reviewed drawing E, 5 built, 05 awaiting inspection, 06 next. |

`replay.json` records fictional initial inventories, exact order and scope, drawing revisions, evidence payloads, actor, dependencies, guard confirmations, expected blocked/unblocked decisions and final state. Synthetic elapsed inputs yield 4, 7 and 7 minutes respectively (not observed performance). Each case tests distinct evidence; the correction changes the interruption point to D02 as an explicit local analogy. The source interruption remains before D04 in the original. Invalid notes, duplicate/preview counts, stale drawings, wrong scope, recipient and false inspection acceptance are rejected by the local checker. The checker performs no owner operation or actual authentication.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W093, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w093/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w093/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w093/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is the W080 quality-inspector role pack, subject to maintainer review, and an order-production environment for the same shop boundary. Neither is a current pack dependency. A full shop may have one production Work context with an inspection queue; a separate review organization is a different data/authority boundary, not a mandated extra World.

## Privacy and scope
Source-specific boundary: **Record production separately from inspection. Only the designated inspector may accept the finished piece. Keep shift notes inside the shop.** The only candidate projection permitted by the local checker after matching synthetic owner/requester scope and explicit synthetic grant is a fictional case reference and review state. Denied or foreign scopes receive no fields or metadata. Order ID, tally, drawing, photo reference, inspection details and shift notes remain private. No public release is authorized. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `stock-et-commande` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: required koa-workflow.role-rehearsal reference; optional kontexte.mission-frames analogy; required orgo.operational-work handoff proposal. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Katalyse (katalyse.research-return): no direct dependency required for local rehearsal; owner contract unresolved.; Iconik (iconik.visual-assets): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
