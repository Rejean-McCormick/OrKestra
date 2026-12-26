# R062 — Construction foreperson: Who has the noon shift?

**role-w062@0.1.0 | Revised candidate design only | Fictional documentation rehearsal**

Reusable multi-role handover capability, not a role-specific native World, scheduling engine, staffing authority, or construction procedure. Reconcile the last confirmed work record, remaining task/dependency, plan and available role coverage. Obtain acceptance against every open duty, replace invalid coverage before outgoing sign-off, keep the dependent hold, and rehearse a minimized status receipt with the reporting commitment. All people, evidence and durations in the fixtures are synthetic.

## Role boundaries

| Local role and verified source | Sees / receives | Owns or proposes in the fictional lab | Accepts / hands off to |
|---|---|---|---|
| construction-foreperson — exact focal W062 | Current plan, task hold, accepted coverage eligibility, verified cut-off | Dated offer; match duties to coverage, next update; propose scoped status receipt; no clearance or private staffing authority | Staffing coordinator, outgoing and incoming lead; recipient acknowledges minimized status |
| staffing-coordinator — W062 decision actor | Listed duties, scope, accepting lead availability and private staffing evidence | Original acceptance record; verify withdrawal, wrong scope or refusal; obtain replacement acceptance and amend coverage before sign-off | Foreperson and leads receive role-coverage status, not personal reasons |
| outgoing-crew-lead — W062 decision actor | Offer, completed entries, active plan and dependency | Confirm cut-off and first unfinished item; outgoing role stays responsible until accepted amended handover and recorded sign-off | Foreperson matches coverage; incoming lead acknowledges first open item |
| incoming-crew-lead — W062 decision actor | Correct plan, first open task, held dependent task, assigned duty scope and coverage window | Explicit agreement and read-back of every duty; may refuse/withdraw; no consent from roster label alone | Outgoing lead signs off after amendment and acknowledgement; recipient gets minimized status only |

All four actors occur exactly in W062, but only construction foreperson is an exact focal W entry. No separate focal W ID for staffing coordinator or either crew lead was found in the 100-role index. W058 (Team supervisor, absence and coverage) is the closest analogy for staffing and crew coordination; W056 (Human resources adviser, private scheduling request) is a privacy analogy. These are not verified mandates or exact role identities. The city liaison/source recipient is an external receipt port, not a fifth W062 decision actor; its real authority/contract is unresolved. No roster inference grants actual application policy.

## Verified source-to-local decision coverage

Source: kOA-Workflow_Code_snapshot.zip / data/roles/W062.json, source catalogue version 1.2.1. D keys belong to the upstream exercise graph, not native Task IDs. Local step identifiers remain within each scenario. Owner documentation defines guard as a manual confirmation flag; true requires simulated review evidence, false still requires valid scoped evidence.

| Decision | Pattern | Actor | Local step / evidence | Prerequisites | Guard |
|---|---|---|---|---|---|
| D01 | M22 | Construction foreperson | step-01 / dated offer, last entry, P2, A12 and A13 held | none | false |
| D02 | M11 | Staffing coordinator | step-02 / accepted initial lead, all duties and window | D01 | true |
| D03 | M32 | Outgoing crew lead | step-03 / checked cut-off, first unfinished A12, A13 dependency | D01 | true |
| D04 | M29 | Construction foreperson | step-04 / duty-to-coverage match, reporting commitment | D02, D03 | false |
| D05 | M27 | Incoming crew lead | step-05 / revised coverage acknowledgement, A12/A13/P2, outgoing sign-off | D04 | true |
| D06 | M47 | Construction foreperson | step-06 / scoped acknowledged city receipt, next update 3 pm | D05 | true |

Original exception: M11 before D05, staffing coordinator actor; the relief lead is called away. Obtain explicit replacement acceptance for every duty and revise coverage before outgoing sign-off. The prior D02 acceptance and D04 match are retained as historical, superseded records, not active assignment. Independent D03 cut-off remains valid. D05 and D06 are blocked until scoped replacement evidence is current, fully accepted and precedes acknowledgement/sign-off. Outgoing responsibility remains in place. A13 stays on hold regardless of handover outcome. No clearance implied.

Source success measure: **Minutes between the handover offer and the incoming lead’s acknowledgement of the first open task.** The fixture measures relative integer minutes from offer minute 0 to the incoming acknowledgement; not receipt time, sign-off or actual duration. Original outcome: incoming lead accepts A12/open work under P2; city acknowledges fictional next-update commitment at 3 pm (minute 180 of the noon-shift example).

Source crosswalk: the pinned case case:ksm-roadworks and related world:koali-scenario-mosaic/ksm-roadworks are reference-only, not imports. W061 records the earlier A12/P2 supervised-return rehearsal and A13 hold. W063 tests revision limits. Their independent candidate work is not merged or assumed admitted.

## Scenario comparison

| Scenario | Context and interruption | Before recovery | After recovery | Offer-to-ack minutes |
|---|---|---|---|---:|
| original | roadworks-a, A12/P2 in progress, A13 held; relief lead called away | D01–D04 historical evidence retained; D05–D06 blocked; outgoing role remains responsible | Current replacement accepts both duties; incoming acknowledges A12/A13/P2, outgoing sign-off follows; fictional city receipt at next update 3 pm | 14 |
| transfer | facilities-b, C17/C4 open maintenance record, C18 dependent booking held; forwarded relief acceptance is from another campus scope | Correct-looking foreign assignment rejected; independent cut-off kept | Replacement accepts two duties in facilities-b; facilities office receipt for 2 pm update | 17 |
| correction | contractor-c, R21/Q8 open record, R22 held; tentative coverage corrected by refusal of reporting duty | Partial agreement is not full coverage; no reassignment, no receipt; refusal private | Alternate lead accepts all three duties; client liaison receipt for 2:30 pm update | 20 |

The transfer and correction are analogies using the source D/M route, not imported native W062 variants. The finite documentary fixture includes separate scope, identity tokens, offer and cutoff refs, plan, coverage revisions, acceptance windows, per-duty status, typed recovery evidence, expected retained/blocked steps, role ownership, acknowledgement and receipt. All time/receipt values are invented solely for rehearsal. Clearly distinguish missing evidence (unknown/blocked) from explicit withdrawal/conflict; no silent acceptance.

## Model/recipe matrix and reuse

| Model | Recipe | Keys / default | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | One multi-role crew handover context; staffing file remains separate from work log |
| capability | review-context | lab (default), review | Separate local model instances; liaison review may reference only owner-authorized minimal status receipt, never personnel evidence |

Both recipes have organization, territory and language parameters. The pinned assembly request selects the same pack/overlay in distinct roadworks-a (English parameter) and facilities-b (French parameter) contexts. This exercises independent design reuse, not translated content or a real cross-Universe edge. A real World boundary follows independent tenant, workforce policy and lifecycle; do not create a World per worker or assume municipality and contractor share private records.

Possible future composition: R061's verified hold-status reference (earlier revised candidate is not automatically merged), R063 scoped revision metadata, W058 absence/coverage analogy, and starter-civic public-works/communications for approved status review. E032/E008/E009/E019/E013 may consider these at integration. No sibling packs are required local dependencies. A municipal liaison or other recipient may receive an approved receipt only after actual owner review; no civic decision or publication authority follows from a reference.

## Privacy projection

Source boundary: show coverage by role on shift board; keep personal reasons for change in staffing file.

| Projection | Data | Boundary |
|---|---|---|
| Restricted staffing file | fictional lead identifiers, private reason for absence/refusal, acceptance/withdrawal, exact availability window | Separate compartment; no board or public access; authentic staffing staff policy unresolved |
| Internal work record | scoped task/plan/cut-off, held dependency, coverage revision, handover acceptance and sign-off | Owner Work and local roles only; not a global record |
| Role-only shift board fixture | scope, case ref, duty, incoming role, accepted/unconfirmed status, responsible role, held dependency, update minute | Exact synthetic scope and board-reader identity only. Before replacement, role coverage marked replacement-unconfirmed and outgoing role remains responsible |
| Recipient receipt fixture | scope, case ref, open task, held status, plan, role coverage summary, update minute | Separate synthetic receipt reviewer, only after accepted D05 and acknowledged D06; no staffing reasons, names or lead identifiers |
| Public / unrelated context | none | No public release authorized; deny rather than disclose hidden metadata |

The fixture assertion harness builds finite projections from allowed vocabulary and rejects wrong reader/scope, private-reason free-text substitution, premature recipient receipts and public projection. It does not authenticate readers, enforce real retention or issue grants. Real owner policy and versions are unverified.

## Owner design references

| Reference | Selection / rationale |
|---|---|
| kOA-Workflow / koa-workflow.role-rehearsal | Required design reference: original graph, flags, decisions and M11. No substitute Studio. |
| Kontexte / kontexte.mission-frames | Optional analogue: horaires-contradictoires is present as group/workshop timetable frame. Not a verified staffing procedure or required dependency. |
| Orgo / orgo.operational-work | Required unresolved handoff: authoritative work records, shift assignments and operational effects. Owner organization, policy and accepted mutation contracts required; no direct Task/Case writes. |
| Konnaxion / konnaxion.civic-context | Optional unresolved handoff because source D06 names Konnaxion city liaison. Proposed minimized receipt under separate owner authorization; no finalized civic decision. Nonmunicipal variant recipients need their own reviewed boundary. |
| KeyFlow / keyflow.parameter-forms | Omitted: declarative multilingual local form preview could be reviewed for intake later, but the exact staffing/coverage form and rights contract are not adopted. No independent form engine. |
| Kor / kor.mobile-projection | Omitted: could project an already authorized role-only shift board, but source does not need a separate mobile surface. No cross-tenant inbox or owner permission inferred. |

Existing Worlds, Konfid, Konductor, Kristal/Manager/diK, acquisition/knowledge and navigation owners retain authority; none is needed to run these fictional fixtures. DaaT has no declared active connection in the supplied baseline; IK only when exact profile adopted. All native handoffs require supported operation/version, authorized scope, owner adoption and receipts. Reference labels are not native APIs.

## Reproduction

Run from repository root in an isolated review copy, with this candidate in the reserved namespace:

    python -m orkestra validate
    python -m unittest discover -s tests -v
    node --test tests/launchpad.test.js
    python library/packs/role-w062/0.1.0/check_replay.py
    python -m orkestra preview library/packs/role-w062/0.1.0/composition.json
    python -m orkestra assembly library/packs/role-w062/0.1.0/assembly.json

The checkpoint already includes the opt-in check_replay.py harness; it is revised for finite fictional documentary assertions, not owner execution. Review before running; do not auto-run untrusted pack files or feed it real employee data. In the actual kOA-Workflow snapshot an authorized reviewer can open the standalone kOA-Workflow-Studio.html offline, select 100 roles → W062 → Brief → Rehearse the interruption, or use the local HTML hash #W062/D05. Retain independent work via History, rehearse M11 with fictional replacement evidence. See owner docs/studio.md and docs/contract.md. Owner Studio was not executed and this pack is not an owner-native session/import format.

Read REVIEW.md and validation-evidence.json for test evidence, rights, source hashes, digest differences and unresolved qualification. Changed bytes remain candidates pending maintainer review.
