# R044 — Shelf stocker: Six mugs hiding at the end of the aisle

**role-w044@0.1.0 · revised candidate design only**

A reusable work capability for locating stock physically moved to a temporary display without duplicating stock, correcting location metadata only after current disjoint counts reconcile, and escalating a real shortfall to inventory control. No inventory engine, stock ledger, warehouse application, native World, accounting update or real transaction is implemented. All businesses, SKUs, locations, item references, move slips, counts and timestamps are fictional. Unit references are synthetic disjoint-count witnesses, not a proposal to invent native item serial numbers.

## Actors and boundaries

| Actor | Source mapping | Sees or receives | Proposes or owns in the exercise | Accepting boundary |
|---|---|---|---|---|
| Shelf stocker | W044 exact focal role, D01/D04/D05/M31 | Home shelf tag, owner-recorded quantity, display moves, independent reserve count | Record empty facing; reconcile exact-item counts; recount after relocation and propose one location-only change if equal | Actual inventory owner accepts any location record; stocker cannot eliminate shortfall or alter stock quantity |
| Display coordinator | W044 D02 actor; W085 Event coordinator is a location-change/sign/reference analogy, not exact retail mandate | Scoped move slip, source/destination, count and removal date | Supplies current dated move evidence; no stock adjustment | Stocker receives and checks move; actual owner confirms movement |
| Stockroom clerk | W044 D03/D06 actor; W076 Shipping and receiving clerk is a scoped tag/location/handoff analogy, not exact clerk mandate | Own reserve bin and exact item, corrected owner-filtered location record | Counts reserve independently and performs timed lookup without directions | Inventory owner validates counts and lookup; no scope inheritance |
| Inventory control (external owner/review recipient) | W044 privacy/scope boundary, no fabricated focal W ID | Specific record SKU, current disjoint counts, actual observed shortfall and evidence revision | Receives pending review proposal; no fictional adjustment or approval | Only actual authorized stock owner decides discrepancies and mutations |

W085 and W076 exact role-source file bytes match the pinned upstream registry. They are analogies and do not confer mandates. No native job, identity, store policy or cross-tenant data access is established.

## Source-to-local decision coverage

| Source ID | Pattern | Actor | Local step / fixture proof | Guard review | Needs |
|---|---|---|---|---|---|
| D01 | M17 | Shelf stocker | step-01: exact SKU, home shelf and physical zero count | false: requires scoped observation | — |
| D02 | M38 | Display coordinator | step-02: dated move slip, exact SKU, source, destination, units and removal date | false: scope and time checked | D01 |
| D03 | M13 | Stockroom clerk | step-03: exact reserve bin, disjoint count, timestamp | true: fictional clerk confirmation only | D01 |
| D04 | M23 | Shelf stocker | step-04: display count and reconciliation against original quantity | true: fictional reviewed matching total | D02, D03 |
| D05 | M42 | Shelf stocker | step-05: one candidate stock record retaining home and current display with removal date, unchanged quantity | false: blocked on stale evidence or shortfall | D04 |
| D06 | M32 | Stockroom clerk | step-06: independent timed lookup from corrected revision to matching current display units | true: no directions and correct record/expiry | D05 |

Source exception before D05: M31, Shelf stocker, “The display moved again.” Source recovery: recount at the new location and replace the stale location note before saving. Proof: current display and latest count time. The original graph, actors, guard flags, source places, exact W/M references and exception are preserved in replay.json. The local step identifiers are not native decisions.

D02 and D03 are independent after D01. The move slip and reserve count can be retained separately; neither is authority to claim missing stock. After the initial D04 reconciliation, a second move invalidates the old display location/count as *current*, but preserves the historical evidence, home and reserve observations as independent records. The new move must reference the previous destination/revision, have a newer timestamp and include the same declared units. Independently recount zero at old display and current units at new display; do not count both positions twice. Reconciliation must use disjoint unit references. If the new observation is unavailable, do not label it a shortfall; if all relevant observations exist but total is short, request pending inventory-owner review.

## Concrete rehearsal cases

Fictional October 2031, UTC. All data is sample material.

| Scenario | Evidence and relocation | Expected result |
|---|---|---|
| original — Speckle Home Store | Owner stock record displays six speckled mugs at aisle four. Home=0, reserve=0; move slip and initial tills display=6. Latest move to entry endcap; old display=0, new display=6. | One record revision 2, home shelf retained, temporary endcap with removal date, recorded quantity still 6. Second stocker opens 09:11 and finds all six 09:14: **3 min**. |
| transfer — Riverside Craft Library | Ten teaching/loan weaving kits; eight moved from home shelf to workshop demo table, two in staff reserve. Workshop ends, table shifts to reception. Home=0, reserve=2 independently retained, old table=0, new display=8. | One location-only record: home, existing reserve and temporary reception display, recorded total still 10. Independent lookup opens 10:11 and finds eight display kits 10:15: **4 min**. No loan or member records. |
| correction — Market Cooperative | Six glazed mugs recorded, original seasonal display count six. Second window display move yields only five; old display and home/reserve zero. All relevant locations checked, absence of sixth remains unexplained. | Actual observed shortfall 1, recorded quantity remains 6; pending inventory control review specimen, D05/D06 blocked, no location write or quantity adjustment, **lookup measure unavailable**. |

Source success measure: **Time from opening the item record to finding the mugs on display.** The checker measures from independent lookup opening to found timestamp, not from first shelf scan. The library variant uses analogous display kits; correction has no successful lookup and therefore no invented duration. These computed values are fixture timings, not operational observations.

To inspect replay.json:

1. Initial owner record has one identity, recorded quantity and home location. Empty completion state and no effects.
2. D01 home count, D02 dated move slip, D03 independently checked reserve and D04 initial disjoint comparison. Original historical evidence is retained at interruption before D05; D05 and D06 are blocked.
3. M31 newer move plus old-display zero recount and current display count, each exact SKU/scope/revision/time. Quantity is never incremented from location evidence.
4. Positive cases emit one unchanged-quantity candidate location record: home retained, existing reserve where applicable, latest display only, explicit removal timestamp. Verify current independent lookup of exact display units without directions, after candidate save and before expiry.
5. Shortfall case sends a scoped fictional pending review specimen (expected six, observed five, current count timestamp, no adjustment). It intentionally remains unresolved. No stale location save, missing item fabrication or successful lookup.

Native inspection, if authorized: the captured kOA-Workflow README and docs/contract.md describe standalone kOA-Workflow-Studio.html with 100 roles, Brief, plan/session and hash navigation. Open the pinned owner file locally, select W044 (e.g. the documented #W044/D05 hash convention) and rehearse M31. No native owner Studio, application runtime or effect was executed here. check_replay.py validates fixed fictitious evidence only; it is not a general workflow/inventory, scanning, concurrency or authorization engine.

## Model and recipe matrix

| Recipe | Models and default | Design boundary |
|---|---|---|
| focused | capability (lab, default) | Minimal multi-actor shelf/stockroom/display rehearsal with location-only candidate |
| review-context | capability (lab, default) + inventory-review (review) | Fuller location search plus inventory control review boundary, typed candidate reference to current record/shortfall evidence, no shared inventory or native graph |

The separate inventory-review model uses D04/M23, M31 and D05/M42 as a scoped review analogy rather than claiming an independent inventory engine. Its scenario accepts the correction fixture's pending inventory-control evidence, not a native save. An actual store may keep home, reserve and displays within one owner scope; independent businesses or Worlds require owner-mediated references, never cross-Universe native relations. Recipe parameters organization, territory and language do not grant access. composition.json demonstrates focused and assembly.json selects focused and fuller recipes in independent fictional organizations using the exact pack/overlay pins.

Proposed design reuse after independent admission: R042 branch physical stock check, R043 shelf identity, R076 shipping/receiving, R085 location reference changes and R050 business coordination. None are required dependencies. R041–R043 are not merged into this branch. Real inventory policy, quantity/location mutation/version resolver and review-receipt semantics must be adopted separately.

## Privacy and scope projection

| Record category | Owner-filtered candidate locator view | Other owner/private data |
|---|---|---|
| SKU, home shelf, latest display location, removal time and record revision | Allowlist only for matching organization/record scope/revision, reviewed current unexpired candidate | Real public/sales-floor display policy belongs to owner |
| Quantity on hand, reserve counts and unit references, internal record/case IDs, supplier note | Never projected by locator | Inventory owner and authorized workers only |
| Observed discrepancy, shortfall review ID and pending decision | Never projected by locator | Inventory-control owner/review channel |
| Missing, stale, denied or expired scope/version | No candidate data or denied metadata | Owner controls actual access, freshness, expiry and revocation |

Location changes leave quantity on hand unchanged. Send any actual shortfall to inventory control for review. No public release authorized; shelf location data might be visible under actual owner rules, not because of this blueprint. The projection consumes a declared current fixture record rather than solving real currentness or authorization. No personal or customer data.

## Owner references

- Required design reference: koa-workflow.role-rehearsal for original W044 and review analogue.
- Optional Kontexte reference: verified existing stock-et-commande frame, an analogy for stock discrepancy, not a deployed mission.
- Required unresolved Orgo operational-work proposal for location query coordination and separate unresolved inventory-control-review evidence handoff when fuller model selected. Orgo owns Case/Task state, not necessarily actual store inventory; no direct state write. Both depend on their exact workflow references.
- Optional Orgo-Worlds operational-simulation reference for the fuller model; captured AGENTS.md describes simulation-only data, owner Orgo effects, no shared demo IdP authority. No copied native fixture or simulation execution.
- Kor mobile projection considered for later authorized locator surface, omitted from bindings because unnecessary to local rehearsal and no owner-filtered native path established.

No active adopted contracts, native permission, external interop or actual stock-adjustment authority implied. Owner-approved inventory source, policy, revisions, actual reconciliation/adjustment, location expiry, concurrency and review receipts remain unresolved.

## Reproduce from repository root

```sh
python -m orkestra validate
python -m unittest discover -s tests -v
node --test tests/launchpad.test.js
python library/packs/role-w044/0.1.0/check_replay.py
python library/packs/role-w044/0.1.0/check_assembly.py
python -m orkestra preview library/packs/role-w044/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w044/0.1.0/assembly.json
python workstreams/integration/role-admission/verify_roles.py PATH_TO_EXPANDED_SMARTDUMP.zip
```

See REVIEW.md for evidence, checks, remaining gaps and immutable-version admission.
