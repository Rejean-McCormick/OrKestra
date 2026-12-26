# R050 | Small business owner — The first Friday with a new supplier

Candidate `role-w050@0.1.0`, offline fictional simulation, no native deployment. A small print shop changes weekly paper supplier without losing a Friday menu run. The owner's value is reconciling the final old shipment, first new shipment and customer print deadline, rather than relying on an estimate. This pack is a composition foundation and local evidence review exercise, not an order management system.

## Role and context boundary

| Actor | Sees / receives | Owns, proposes or hands off in this rehearsal | Acceptance / source relationship |
|---|---|---|---|
| Small business owner | Private receiving criteria, separate written offers and notices, sample outcome, next-week order list | Records terms (D01), requests extra old shipment (M44), proposes recalculated trial (D04), fictional series review (D06) | Supplier confirms actual terms; press operator confirms sample; actual authorized owner would decide. Exact W050 focal role |
| Office coordinator | Existing order, written outgoing confirmations | Keeps original and revised notices separate, records outgoing confirmation and matching cancellation if needed | Owner reviews the updated dates; W050 authored collaborator, W051 administrative assistant / W060 procurement officer are analogies, not native role IDs or mandates |
| Outgoing supplier | Own paper specification and own delivery terms only | Written original notice, one or more explicitly requested extra shipment confirmations; confirms cancellation when relevant | Owner/office coordinator match request, supplier, date, stock and quantity; W050 mentions counterpart in its source exception, W091 allocation/availability analogy, no dedicated W050 decision actor |
| New supplier | Own paper specification and own delivery terms only | Current written stock offer, first available Friday, fictional series receipt | Owner matches current offer and receives attributable receipt; W050 authored collaborator, W091 supplier-side allocation analogy, no exact native W ID |
| Press operator | Receipt, counted stock, approved artwork revision and print slot within the private shop | Checks first delivery and compares sample to current approved print reference (D05) | Owner reviews accepted sample before series decision; W050 authored collaborator, W079 production machine operator first-label reference check and W080 quality inspector analogies, not mandates |

Actual procurement rights, supplier identities, signatures and acceptance authority are not derived from these labels. The source-native Orgo place labels are design references; no Orgo work record or operation is created.

## Models and recipes

| Model | Boundary | focused | review-context |
|---|---|---|---|
| `capability` | Private, multi-actor paper supply transition; requirements, written notices, gap coverage, trial, sample and series | lab (default) | lab (default) |
| `supplier-handoff` | Recipient-specific review of a separately prepared candidate projection; no access to private shop records | — | review |

Recipes are local only, with organization, territory and language parameters. `review-context` uses a typed `references` relation from review to lab for a proposed owner-reviewed reference, not a native edge or permission. The separate review subset uses M08/M13 for analogy rather than claiming an independent authored native route. The original W050 graph remains entirely in the main model. The fixture review demonstrates only the output of an explicit preparation and separate local scope check, not shared data access.

In a real composition the shop's private operations and each supplier's own organization/identity/permissions are separate scopes, potentially separate Universes. A reviewed receipt/reference may be separately transmitted after respective owner authorization; there is no common global supplier record. Match candidate worlds to the actual organizational boundaries, not one native World per role. Future composition candidates: W041/W044 for receiving and stock availability, W060 for changed-quantity procurement, W079/W080 for first-sample and scoped quality review, W091 for supplier-side quantity allocation, E031/E034 if integration selects appropriate models. These are conceptual proposals, not dependencies, native cross-Universe links, or claims of completed sibling work.

Example: select `focused` for Willow Print and `review-context` for Community Press with separate organizational/territorial parameters and language, as in `assembly.json`. Both reuse the same pinned pack and overlay; each receives a separate scoped model preview with required native handoffs blocked. Prefer English or a reviewed localized parameter set; no translation grants rights.

## Source-to-local coverage

Verified `kOA-Workflow_Code_snapshot.zip / data/roles/W050.json`, SHA-256 `1e002cfb74f39cfc8c0f15a267ee2522e1759d5971e465cea4e62ad7de6c8df8`. Source decision IDs preserved solely as mapping keys. Each full case in `replay.json` maps independently to local steps:

| Source decision | Pattern | Actor | Local step / fixture evidence | Source prerequisites | Source guard / local review |
|---|---|---|---|---|---|
| D01 | M08 | Small business owner | step-01; criteria, sheet size, finish, quantity, cutoff, sample and run times, private artwork revision | none | false; valid scoped criteria and consecutive Fridays |
| D02 | M38 | Office coordinator | step-02; old notice and historical receipt | D01 | false; written outgoing issuer and matching completed receipt |
| D03 | M13 | New supplier | step-03; current written offer | D01 | true; exact stock/quantity/date/cutoff, source attribution and current revision |
| D04 | M12 | Small business owner | step-04; recalculated dated trial and sample slot | D02, D03 | false; only after M44 written gap coverage and revised final old date |
| D05 | M32 | Press operator | step-05; receipt count, arrival, lot and accepted sample | D04 | true; exact order/lot/terms and approved artwork revision, no missed or duplicate actual receipts |
| D06 | M29 | Small business owner | step-06; written new-supplier series confirmation, next-Friday order list and cancellation when necessary | D05 | true; one active matching new order; no remaining old active next order |
| Before D04 | M44 | Small business owner | interruption; uncovered dates, extra requests and written confirmations, revised final-old notice | D02, D03 | source exception, not a seventh native decision; verify complete weekly coverage, preserve completed work |

A false source guard is not a bypass of prerequisites, policy or permissions. True source guards are tested by local semantic assertions only. The first old delivery receipt, independent outgoing notice and current new offer remain valid while D04–D06 are blocked. If D03 is withdrawn, D02 remains completed, and conversely. M44 requests extra shipment(s), accepts only correctly attributed full written confirmations and moves the final old date. Corrected offer history and rejected partial quantity are retained but excluded from the plan.

Existing Kontexte frame `stock-et-commande` (source-native title **Le stock insuffisant**, scenario **Les 24 invitations manquantes**) is a stock/commitment analogy, not a verified native W050 mapping or copied frame. Exact evidence: `docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md`, `docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md`. See evidence pins in replay.

## Compare the fictional cases

All organizations, times, stock codes, lot and receipt references, customer print references, communications and authorizations are fictional. Dates are consecutive Fridays in May 2031; cutoff is a local minute of day, not a real timetable.

| Scenario | Requirements | Interruption and recovery | Trial / next Friday | Measured outcome |
|---|---|---|---|---|
| original / willow-print | A4 matte, 500 sheets, 10:30 cutoff | May 9 missing; request and written old extra shipment; May 2 completed preserved | May 16 accepted menu sample / May 23 new only | 0 observed missed or overlapping deliveries through trial |
| transfer / community-press | A5 uncoated, 240 cards, 09:00 cutoff | May 9 partial 120-sheet extra declined, full 240 confirmed; earlier receiving deadline protects volunteer programme run | May 16 accepted programme-card sample / May 23 new only | 0 observed, partial offer excluded |
| correction / harbor-print | A3 satin, 800 sheets, 10:00 cutoff | Offer revision postpones trial from May 16 to May 23; May 9 and May 16 separately confirmed by outgoing supplier; superseded offer retained; stale old next order cancelled with matching written confirmation | May 23 accepted flyer sample / May 30 new only | 0 observed, current revision and single active new order |
| recipient-review / willow-print-review | Separately prepared specification and own delivery terms, no private artwork/source records | Recipient review missing; block review-offer until exact scope and recipient checked | Explicit fictional candidate only; not a delivery or order | no operational metric asserted |

**Source success measure: Number of missed or overlapping deliveries during the supplier change.** Local fixture convention: for each required Friday up through the first new shipment, count a missed qualifying on-time delivery if none is received; count each extra qualifying on-time delivery beyond one (overlap). The receipt checks separately reject mismatched quantity/spec/lot, late arrivals and duplicates. The same coverage formula on confirmed orders through the following Friday produces a *planned* coverage measure of zero, never a fabricated future receiving event. No real service performance or commercial result asserted.

## Privacy and rights projection

| Private in shop scope only | Candidate supplier-facing fields, after recipient-specific owner review | Public / unrelated context |
|---|---|---|
| Approved artwork content/version, customer identities or order details, print deadlines/production schedule, sample evidence, internal receipts, all supplier correspondence and other supplier's dates/order data | Exact paper specification (sheet size, finish, stock code); own delivery terms (weekly quantity, latest receiving minute, recipient dates). No other supplier schedule or correspondence, no artwork, no raw object forwarding | None; public release explicitly false, no cross-scope data reading, no native permission |

The fictional projection checks a same-scope, exact recipient and explicit local review marker; creates only the listed fields. Review context takes a pre-built fictional candidate, not a reference resolving private objects. It fails wrong scope/recipient, unexpected nested fields, altered dates, absent review, or an unfinished private evidence route. Issuer labels and review markers are not verified signatures or permissions. Real rights, identity, consent, policy and selective disclosure enforcement remain owner work.

## Owner binding decisions

- Required `koa-workflow.role-rehearsal` design references on both models; use native decision and pattern source references, no Studio clone.
- Required `orgo.operational-work` handoff proposals for each model depend on the corresponding local Workflow reference. Orgo owns WorkflowVersion, Signal, Case, Task, effects and reconciliation. No request/import, workflow engine, procurement state write, order creation or supplier message performed. Actual owner contracts, authorization, supported exact interface and receipts are unresolved; both assembly contexts must stay blocked.
- Optional `kontexte.mission-frames` design reference for source frame analogy. No dependency on an adopted mission.
- KeyFlow local parameter-form preview may become useful when a reviewed owner form is available; unnecessary for this fixture and not selected. Katalyse research return requires authorized context and reviewed return (Keen Konnect retains authority); no research or supplier sourcing needed here. Konnaxion civic decisions are unrelated; no finalized civic state. No coupling to Kor, Worlds Manager, Konductor, Konfid, Wormhole/Koali Spaces, Kristal Manager or other apps without specific evidence. DaaT external only (zero active connections declared 2026-12-12), IK not adopted. None is an active connection.

## Rehearse and inspect

From repository root:

```sh
D=library/packs/role-w050/0.1.0
python "$D/check_replay.py"
python -m orkestra validate
python -m unittest discover -s tests -v
node --test tests/launchpad.test.js
python -m orkestra preview "$D/composition.json"
python -m orkestra assembly "$D/assembly.json"
python "$D/check_assembly.py"
```

Read the three full cases in `replay.json`: initial old notice/receipt; D01–D03; M44 missing/declined or revised coverage; extra requests and attributable written confirmations; revised final date, current offer and trial; receiving count, accepted sample and series receipt; one new active next order. Run checker to see D04–D06 blocked before recovery and all six verified locally afterward, independent branches retained. Mutation tests challenge wrong scope/issuer/request, incomplete/duplicate confirmation, stale offer, incorrect dates, failure to receive, sample refusal, stale artwork, missing cancellation and privacy leakage. These tests inspect supplied fictional evidence only, not a native executor.

Native inspection path: from the verified kOA-Workflow owner archive, open saved `kOA-Workflow-Studio.html` locally, select **100 roles**, search W050, open the **Role brief**, inspect the ordinary route and use its supplied interruption exercise. Consult `docs/roles.md` and `docs/studio.md` for owner UI semantics. The local pack and replay have no verified native importer; manually compare source IDs/evidence and use only supported owner methods after qualification. Do not run any GitSink or deploy utilities. No owner Studio execution/import is claimed here.

See REVIEW.md and digest-changes.json for scope, actual tests, pin changes and admission limitations.
