# R042 — Retail salesperson: The last pair of blue skates

**role-w042@0.1.0 · revised candidate design only**

This laboratory composes a private customer request with a physically checked item, a branch-scoped hold, a delivered pickup notice, and exactly one collection receipt. It is not a retail inventory system, reservation engine, storefront, equipment-lending service or native World deployment. All records, organizations, addresses, codes, contacts and times are fictional; the fixture uses UTC for deterministic inspection.

## Roles and acceptance

| Actor | Verified W references and mapping | Sees/receives | Proposes or owns in the rehearsal | Accepting boundary |
|---|---|---|---|---|
| Retail salesperson | W042 focal role; D01/D03/D04/M43 | Private customer requirements and contact; locator estimate; scoped stock/branch response | Captures exact item and latest arrival, requests one hold, issues code and delivered notice, negotiates changed arrival and compensating release | Branch confirms physical availability and extension; customer agrees to fresh reservation; actual stock/hold owner accepts effects |
| Branch associate | W042 D02/D05 collaborator; W044 Shelf stocker and W076 Shipping and receiving clerk are verified analogies, not exact native job identities | Owner-filtered reservation code, carton and item requirements; physical stock; current hold state; no shopper contact | Inspects both sides, returns scope-bound carton match, accepts current code against unexpired hold, returns single collection receipt; branch supplies extension response | Shop receives scoped evidence and receipt; inventory and authorized pickup owners decide real availability, effects and collection |
| Shopper/member (external participant, not a modeled actor or permission) | W042 trigger and exception describe the participant, not an independent W actor | Privately delivered address, hours, code, expiry | Gives exact requirements, requests later arrival, assents to revised/new reservation and makes visit | Origin desk records agreement; branch receives only code/item evidence. No invented W ID or identity mandate |

W044 is a relevant physical-location/stock check analogy; W076 is a relevant item-specific receipt/handoff analogy. Their actual workflow file bytes match the frozen index. Neither establishes a branch job mandate or permissions. Loan-library roles are adapted local analogies, not verified assignments to W042 in another native app.

## Source-to-local decision coverage

| Source ID | Pattern | Actor | Local step / fictional evidence record | Source guard review | Needs |
|---|---|---|---|---|---|
| D01 | M01 | Retail salesperson | step-01: private request, item and latest arrival | false: scoped evidence still required | — |
| D02 | M17 | Branch associate | step-02: branch, carton and separately verified left/right size, colour and model | true: fictional branch review, not permission | D01 |
| D03 | M10 | Retail salesperson | step-03: one dated hold, carton, code, request and stock revisions | false: still requires current exact stock and valid interval | D02 |
| D04 | M47 | Retail salesperson | step-04: privately delivered notice with branch address, desk hours, code and expiry | false: scope, delivery status and matching hold required | D03 |
| D05 | M53 | Branch associate | step-05: one collection receipt, exact current hold revision, carton, code and terminal status | true: fictional branch review and no repeat collection | D04 |

Source exception before D05 is M43, Retail salesperson: shopper needs a later pickup. Source recovery is “If the extension is declined, release the hold and agree on a fresh reservation before travel.” Evidence: branch response with a new expiry if granted. The original authored route, actors, source places, prerequisite DAG and guard flags are preserved in replay.json. Local IDs are mapping identifiers, never native decision IDs.

After D04, a changed requested time puts travel and D05 on hold. The first request and its historical physical check, hold and delivered notice remain in history; they do not authorize collection after a conflicting change. Granted extension keeps the same hold/code/carton and advances its revision with a new branch expiry and delivered updated notice. Refusal explicitly releases the first hold, rechecks eligible physical stock, agrees a fresh reservation and issues a different code and notice before travel. A correction that contradicts a prior scan requires new evidence. No stock loss or true collection is invented from a locator count.

## Concrete scenarios

| Scenario | Trigger and exception | Evidence and expected final state | Success measure |
|---|---|---|---|
| original | Fictional Northline Skate Shop: blue size 6 Glide A pair estimated across town. Initial hold until Aug 4 15:00; shopper requests 17:00; branch grants extension at 13:10. | Both sides match; same carton and code, hold revision 2; notice at 13:15; visit to east branch 16:40; one receipt 16:45, no active hold. | 1 visit |
| transfer | Fictional Shared Gear Library: green size 5 Loop B pair for loan. Initial Aug 5 hold until noon; later 13:00 arrival refused because volunteer desk closes at noon. Member accepts next-day collection. | Old hold/code release after refusal; physically recheck same carton on Aug 6, new request revision 3 and hold/code; new delivered notice 09:15 before visit 10:30, collection 10:35. No purchase/payment or actual loan approval. | 1 visit |
| correction | Fictional Ice Trail Retail: blue size 6 Drift C pair. After pickup notice a changed arrival prompts inspection revision showing right skate size 7; river-branch extension refused. | Original released; new physical check at hill branch, new carton, scope, hold and code; new notice Aug 7 12:35; visit 16:20; receipt 16:25. Old code cannot collect. | 1 visit |

The source-specific measure is **Number of branch visits the shopper makes after receiving the pickup notice.** Count visits from the *first* delivered notice, including any unsuccessful branch visit; an extra visit fails the expected one-visit result. The fixture's old-code attempt occurs at desk-check rehearsal, not actual travel. Each expected result uses one physical pickup visit after the latest delivered notice. The returned figures are test values, not operational analytics.

Inspect replay.json:

1. Initial state: empty holds, receipts and visits; locator estimate explicitly unverified.
2. D01–D04 include timestamped scoped evidence; D02 checks both sides and carton independently. Missing evidence is unavailable, not contradictory; a different size/model is a contradiction, not authority to substitute.
3. Before D05, examine M43's changed request and exact branch response (hold, revision, carton, requested arrival). Before recovery, D01–D04 are retained as history, D05 is blocked; travel is held and no receipt exists.
4. Inspect release/recheck/new reservation or grant/revision, renewed customer agreement, and revised notice. Use independent organization and branch scopes. Old receipt references or obsolete codes cannot substitute for the current hold. 
5. Verify first-notice visit count, exact carton/current code and collected status, unique receipt and terminal hold list. Refusal/release is not collection. Repeat receipt and stale/foreign code are rejected by fixture checks.

The checker observes a *fixed sequence of fictional records*. It is not a general-purpose state machine, lock manager, transactional idempotency layer, access-control mechanism or native owner executor. Real concurrency, simultaneous reservations, cancellation and expiration require owner-authorized contracts and independent tests.

Native inspection, if separately authorized: the captured kOA-Workflow README and docs/contract.md describe the standalone kOA-Workflow-Studio.html, roles collection, plan/session and hash navigation. Open the supplied Studio locally, select 100 roles, find W042 (or documented #W042/D05 route), inspect Brief and rehearse the M43 interruption. No Studio or owner binary was executed here; no native adapter was invented.

## Model and recipe matrix

| Recipe | Models and default | Intended reusable boundary |
|---|---|---|
| focused | capability (lab, default) | Full source role rehearsal with origin private request and simulated branch response/physical check. |
| review-context | capability (lab, default) + pickup-desk (pickup) | Fuller multi-role context with pickup-specific checking and receipt model separate from origin private request. Typed reference proposes filtered code/item/carton handoff and receipt, not a shared database. |

The pickup-desk model's scenario adapts D02/M17 and D05/M53 with M43 recovery. Its fixture uses the correction case: obsolete code rejected, current code accepted before collection and rejected after receipt. It is a coherent sub-boundary, not another copy of the full workflow. Actual branches may share one business owner or belong to independently governed organizations. Independent Universe/World boundaries are determined by real work/data authority and lifecycle, not model or role names. Cross-Universe reference proposals require owner admission; do not materialize a native relation.

Both recipes use organization, territory and language parameters. composition.json selects the focused fictional shop; assembly.json uses this and the fuller library recipe in independent scopes. Suggested reuse after independent review: R044 stock location, R076 shipping/receiving, R045 customer service and R050 small-business operations; R041 teaches independently scoped owner evidence/time validation but is not merged or imported. No sibling requires or grants access to another pack, tenant, member, customer or store.

## Privacy and rights projection

| Field category | Pickup desk candidate view | Origin or appropriate owner |
|---|---|---|
| Current opaque code, carton code, size, colour, model, quantity, unit | Allowlisted only for exact organization, branch, active current revision and simulated reviewed scope | Private scoped branch handoff; not public |
| Shopper contact, original request/case ID, member note, origin scope, full request revision and history | Never projected to pickup desk | Origin desk only; independently authorized owner retains actual private records |
| Branch address, desk hours, code/expiry in pickup notice | Delivered privately to intended shopper; not blanket publication | Actual branch may independently publish address/hours under its policy; no release authorized here |
| Hold status/version, collection receipt and visit history | Only owner-approved minimum operational records; not included in code/item projection | Origin and branch owner review/receipt boundary |
| Denied, wrong or unknown scope/revision; already collected | Empty projection; no denied item metadata | Actual authorization/denial and expiry enforcement belongs to owners |

The projection check consumes the declared **current** hold supplied by a fictional owner port; it does not resolve currentness, validate real identity, or infer permission from a version string. It suppresses injected private fields including nested item contact; wrong organization/branch/version, unreviewed scope and completed collection deny the candidate view. No actual publication or grant.

## Capability selection

- Required design reference: koa-workflow.role-rehearsal, exact W042 decision/pattern and pickup boundary analogy. Owner Workflow Studio retains rehearsal.
- Optional design reference: kontexte.mission-frames, actual indexed frame stock-et-commande (insufficient stock / missing invitations). A useful analogy, not a deployed mission and not a prerequisite to reserve.
- Required unresolved Orgo operational handoff for private request coordination; separately required unresolved Orgo handoff for pickup desk and receipt model when selected. Each depends on the corresponding workflow design reference, not optional frame. Orgo owns case/task/effect, not necessarily the underlying authoritative inventory, retailer/loan reservations or checkout. Exact stock/hold owner contract is missing; no direct state write or new engine.
- KeyFlow parameter forms and Kor authorized mobile surfaces are considered but omitted: form and mobile preview could be useful later, not necessary to the source-specific scope. They cannot establish stock authority or convey private customer contact. Do not introduce replacement forms engine, mobile shell, universal identity, generic bus or publication service.
- The capture's adoption fields remain null, and no owner profile, runtime access, live service, bilateral contract, permission or receipt validation has been established.

## Reproduce checks

From repository root:

```sh
python -m orkestra validate
python -m unittest discover -s tests -v
node --test tests/launchpad.test.js
python library/packs/role-w042/0.1.0/check_replay.py
python library/packs/role-w042/0.1.0/check_assembly.py
python -m orkestra preview library/packs/role-w042/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w042/0.1.0/assembly.json
python workstreams/integration/role-admission/verify_roles.py PATH_TO_EXPANDED_SMARTDUMP.zip
```

The assembly check verifies blocked handoffs, independent scopes and rejected tampered pack/overlay pins and duplicate scope. See REVIEW.md and digest-changes.json for exact checks, source pins and admission gaps.
