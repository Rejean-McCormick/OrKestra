# W099 — The empty third photo slot

Assignment R099 | role-w099@0.1.0 | Revised candidate design only; maintainer review required.

## Capability and roles

Reusable multi-actor work boundary for private evidence receipt/readability only: identify missing expected view, verify original upload receipt, request just absent image, preserve originals, reconcile actual upload and review-copy preview, independently open each image, and acknowledge exact reviewed file references. No actual insurance claim, policy/coverage interpretation, medical/legal/financial advice, fault determination, repair decision, payout, publication or deployment. All case identifiers, actors, receipts, uploads, timestamps, acknowledgements and image bytes are fictional. The included PNGs are original simple synthetic cabinet/display-case drawings, not photographs or evidence of real damage.

| Actor | Verified source / caveat | Sees / receives | Owns or proposes locally | Accepts / handoff |
|---|---|---|---|---|
| Insurance claims adjuster | W099 exact focal actor | Expected views, readable originals, missing slot, upload receipt, review checklist | Holds third-view completeness; requests only missing view under original reference, asks intake to relink preview; proposes receipt list | Intake verifies receipt/source link, reviewer checks full images/preview, sender acknowledges list |
| Intake clerk | W099 exact authored D02/M38 actor and explicitly named M23 recovery collaborator | Original upload history and exact slot receipts, private image refs | Verifies failed upload, preserves original receipt, relinks original accepted full image and rebuilds preview; preserves mistaken upload in correction | Adjuster receives scoped relink evidence, reviewer independently checks |
| Claimant | W099 exact authored D04/M42 actor | Own file slots/received views/narrow request and receipt | Supplies missing view and opens sender preview; may supply targeted correction only if requested view truly absent | Intake accepts fictional receipt only; reviewer checks actual view |
| File reviewer | W099 exact authored D05/M32 actor | Authorized review copy, matched source/preview/receipt and original two views | Opens all three files, records view/readability and dated checklist; no coverage/fault/payment judgment | Adjuster sends scoped list and obtains sender acknowledgement |

All material actors are explicitly authored in W099; no additional focal role IDs or native mandates invented. Each actor's title, source place, file hash or fictional receipt is not actual authority or permission. The alternative organizational context is a local documentation analogy using the same pattern graph, not a separate verified native W route.

## Source decision coverage

kOA-Workflow_Code_snapshot.zip / data/roles/W099.json, SHA-256 d866f00092f20526f82008584de9e4991458814638c1dcfe32fa57f5a04de85e. Exact source IDs, actors, source places, guards, prerequisites and native M refs documented in replay.json. Local step IDs are independent.

| Source decision | Pattern | Actor | Local step / fixture evidence | Source guard and prerequisites |
|---|---|---|---|---|
| D01 | M40 | Insurance claims adjuster | step-01 — two readable original slots, expected third view missing | false; none; hold completeness |
| D02 | M38 | Intake clerk | step-02 — original receipt with exact files/hashes and failed slot 3 | true; D01; check source receipt, not presumed file count |
| D03 | M52 | Insurance claims adjuster | step-03 — private exact missing-view request with present views, recipient and original receipt hash | false; D02; no request for already present views |
| D04 | M42 | Claimant | step-04 — third-slot upload receipt, source and preview bytes, observed sender view | false; D03; receipt only, wrong view not approved |
| D05 | M32 | File reviewer | step-05 — decoded full and preview per slot, exact view, dated checklist linked to receipt | true; D04 plus M23 scoped recovery |
| D06 | M53 | Insurance claims adjuster | step-06 — exact reviewed file references and private sender acknowledgement | true; D05; no claim decision |

Original M23 interruption before D05: thumbnail opens side view. Compare slot-three attachment with original hinge upload receipt and full image; ask intake to relink original hinge upload and rebuild preview before review. Proof: full hinge image and preview both match receipt. In original, third link points to the existing side file; relink original hinge upload without requesting another image. Transfer keeps correct full label image but replaces stale front-view preview; no extra upload. Correction preserves receipt for misfiled duplicate side upload, demonstrates hinge view is genuinely absent at the request point, obtains only a scoped replacement hinge receipt, then relinks and reviews. That second request is not a repeat for an image present. Independent front/side receipts, image bytes and review links survive all three interruptions. D01–D04 remain historical completed proof (D04 receipt of bytes only, not acceptance of intended view); D05/D06 blocked pending correct review copy. No fabricated successful review of wrong view.

**Source success measure: Count repeat requests for images already present in the file.** Compute for each targeted request from the actually readable view set in the declared stage (not all fixture assets physically bundled for future stages). A request to send a previously present readable view counts as repeat; an explicitly absent intended view after a wrong upload does not. Unknown before completed private review/acknowledgement; final local measure computed from request history. No measure for actual senders or actual queues.

## Fictional replays

| Scenario | Distinct trigger | Recovery and final reviewed views | Requests / repeat requests |
|---|---|---|---|
| original / fiction-a | Cabinet front and side present, hinge failed; sender submits hinge, third review link/thumbnail incorrectly opens side | Relink same hinge upload receipt and its correct derived preview, no new request. Front, side, hinge | 1 / 0 |
| transfer / fiction-b | Museum display-case documentation, label slot failed; correct label full file linked but cached preview shows front | Rebuild only stale preview from existing label full image and receipt; front, side, label | 1 / 0 |
| correction / fiction-c | Equipment-return record, missing hinge; submitted third file duplicates side content and has readable side preview | Preserve incorrect receipt/history, request genuinely missing hinge only, replacement receipt v3; front, side, hinge | 2 / 0 |

Each result includes three distinct readable full images and corresponding previews, exact private checklist/list acknowledgement, no claim decision. Unknown/missing or misfiled image is not evidence of damage, coverage or fault.

## Image fixture evidence and local checker

Inside images/original, images/transfer, images/correction: 3 full PNGs (96×64, RGB) and 3 previews (48×32, RGB) per case, 18 files total. Simple original synthetic geometry represents front, side, hinge/label, with colored view and scope markers in top-left corner. They are illustrations for testing file/view linkage, not realistic photos. No external assets, camera/avatar, metadata, actual premises or real claimant details. Preview uses exact nearest-neighbor sampling (every second pixel/row) of corresponding full image. Files exist in the archive for repeatable testing, but the replay stage receipts determine availability; future-stage assets do not mean they were already submitted at intake.

From repository root:

    python library/packs/role-w099/0.1.0/check_replay.py
    python -m orkestra preview library/packs/role-w099/0.1.0/composition.json
    python -m orkestra assembly library/packs/role-w099/0.1.0/assembly.json

Inspect replay.json decision_mapping, source_exception, each case's initial, evidence, interruption, retained_links, recovered_review_links, expected_before/expected_after. Every evidence envelope has scope, case, actor and fictional flag. Read step-02 original receipt and step-03 exact request; D04 receipt hashes both full and preview source files. Before M23 recovery D05/D06 held. The checker actually opens bytes from the restricted pack-relative file path, validates digest, PNG signature/chunks/CRC, bounded decompression and dimensions, reads artificial view/scope markers and compares preview pixels to full. Rejects wrong link, stale preview, missing assets or wrong hash, path traversal, other context, repeated request for an already readable view, incorrect replacement receipt, widened readers, mistyped checklist and incorrect or broadened receipt. Reviewer reopens all three full images and rebuilt previews after recovery, derives the exact checklist and verifies the private list/acknowledgement. Actual PNG assets independently opened using Pillow in the review environment; portable checker uses Python standard library only. Fixed narrow fixture decoder supports only this deliberately simple PNG format, not general user image handling, photo forensics or semantic recognition. Hash and artificial marker do not establish real photo authenticity, actual timestamp, damage, content meaning or authority.

If separately authorized, real owner tooling docs/studio.md in kOA-Workflow snapshot (English edition 1.2) directs opening kOA-Workflow-Studio.html in recent desktop browser offline, choosing 100 roles, searching W099, opening Brief/Open and Rehearse the interruption (R1 before D05). Inspect native sample evidence and History with fictional data. Native owner rehearsal/converter not run or qualified here, no adapter invented, and this package does not implement a native workflow or storage system.

## Scope and privacy projection

| Record | Claimant / sender | Designated adjuster, intake and reviewer | Other contexts / public |
|---|---|---|---|
| Synthetic original full images and previews, slot and receipt | Own private case | Only scoped receipt/readability work | Never |
| Targeted request | Own missing-view request, present-view names | Restricted original receipt and request evidence | Never |
| Wrong/stale review link, superseded receipt in correction | Own upload/receipt and missing-view status | Restricted internal recovery evidence; retained independently of other original links | Never |
| Reviewed references and readability checklist | Private exact returned list and acknowledgement | Exact review/readability record | Never |
| Personal data, coverage, fault, payment, bank/insurance/medical details | Absent or undecided | Absent or undecided | None |

Only fictional role/readers declared. No public fields authorized; no transfer of private image files outside the scoped case. A file hash or app role is not a permission. Real owner policies, retention, file scanning, data classification, consent, authorization and operational effects remain owner responsibilities.

## Models and recipes

| Model | Recipe | Candidate keys / default | Boundary |
|---|---|---|---|
| capability | focused | lab default | One multi-role private receipt and readability case; separate sender, intake, review tasks |
| capability | review-context | lab default, review | Same blueprint reused independently; typed references edge for separately authorized receipt/readability reference only, no implied image access |

Both use organization, territory, language. composition.json pins focused and fictional cabinet desk; assembly.json exact pack and overlay pin with independent fiction-b museum context. Real Worlds follow data and authority boundaries (sender, owner-managed private intake, authorized review workspace) rather than one role per World. Candidate reuse with W060 separate source/version review, W098 private receipt reconciliation, W052 handover evidence where relevant; no sibling dependency, shared claim record, cross-Universe data edge or permission. Only owner-authorized receipt reference proposed.

## Owner capability choices

- kOA-Workflow koa-workflow.role-rehearsal: required documentary reference preserving exact W099/D/M source route, no replacement Studio or owner-native import.
- Kontexte kontexte.mission-frames: optional existing journal-exploration (Le carnet d’exploration) evidence/documentation analogy only; not claim authority or adopted mission.
- Orgo orgo.operational-work: required scoped handoff proposal for case, missing-view request, review, sender acknowledgement and receipts; Orgo owns case/task/effect. Actual approved receipt/readability interface, accepted contracts, version, authorization, owner qualification and effect receipts unadopted. Depends on required source custody proposal to prevent pretend custody.
- Médiathèque mediatheque.evidence-custody: required handoff proposal because exact source versions and representations/preview receipts materially matter. Owner README engine 0.5.1 covers source/snapshot/representation/custody and integrity, instance owns private data/rights; not semantic, coverage or publication authority. Actual owner-supported scoped upload/relink/representation operation, version, identity, integrity receipt and policy unresolved. Snapshot PS7 target and pinned Kristal/IK export reference not an adopted W099 interface. No source import or actual file custody.
- Konfid konfid.policy-binding: optional reference to owner-local private read scope and policy. Branch 08 not universal app grants or qualified transport.
- KeyFlow keyflow.parameter-forms: inspected but excluded; fixed fixture slot/receipt evidence needs no form runtime. Kor D04 source place documentary, no actual projected sender upload authorized. No DaaT/IK activation or new generic identity, storage, workflow or claims engine.

Both required handoffs remain blocked in each independent assembly scope; no native effect, import, approval or cross-scope access. REVIEW.md contains actual tests, source provenance and limitations; changes.json records per-file checkpoint/revision digest changes. Maintainer review required, no admitted immutable version.
