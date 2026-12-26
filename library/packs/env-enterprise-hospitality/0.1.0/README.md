# E031 — Retail, restaurant and hospitality

Candidate design only. A reusable reception, inventory, service and recovery base, not a deployed World or a claim about a real institution. All guests, orders, receipts, permissions and timing are fictional; no actual booking, stock, payment, preparation, publication or dispatch.

## Model / role / authority map

| Model | Participants (verified W refs; role labels never grant rights) | Work boundary and receiver |
|---|---|---|
| customer-reception | W045 customer service representative, W048 hotel front desk clerk | Privately verify the request and retain contact; booking owner reviews the proposal, authorized inventory/service receivers acknowledge only the exact scoped revision. |
| order-and-inventory | W041 shopkeeper, W044 shelf stocker, W047 cook, W042 retail salesperson | Inventory owner verifies item, current count, menu reference and provisional hold; scheduling accepts exact hold reference. No stock decrement, menu authority or sale. |
| hospitality-scheduling | W046 server, W047 cook, W049 cleaner | Separate service roster, table turnover and ticket evidence; service owner and kitchen receiver verify same slot and ticket. Cleaner documents turnover; designated receiver reviews it, no key authority. |
| service-recovery | W042 salesperson, W045 customer service representative, W043 cashier | Owner-local customer decision and one successor order line. Cashier checks line identity only; designated price reviewer remains separate if needed. Customer alone supplies the choice; owner validates and accepts the candidate. |

The actual owner of inventory, menu, reservation and payment state must be identified by the adopting organization; Orgo owns its Work case/task lifecycle where adopted, not automatically those domain records. No direct state write or application mandate. Separate organization, instance, tenant, World/release and membership must be resolved by the actual owner. These models are work boundaries, not one native World per actor.

## Recipe matrix

| Recipe | Local models | Default | Purpose |
|---|---|---|---|
| lean-starter | reception + inventory | customer-reception | Small retail cooperative: verified request, stock reconciliation and pickup candidate. No menu/service scheduling required for pickup. |
| full-environment | all four | customer-reception | Inn with restaurant: reservation, provisional stock hold, service scheduling, exact customer acceptance and reviewed recovery. |

Both carry organization, territory and language. Typed local reference edges name desired receipt dependencies, not native reads. Assembly selects the inn in case-alpha and independent cooperative in case-beta; the latter requests French as a locale parameter only, not a translated dataset. Same recipe/model may be reused without copying private records. Cross-Universe consumption requires a future authorized publication reference, never a native relation. W041–W049 role labs can be reviewed for reuse after I001; no sibling pack dependencies.

## Dossier seeds

All six are fictional/not_applicable. Source references are design analogies, not assertions of current business facts.

| Model | Dossier | Review question |
|---|---|---|
| customer-reception | reservation | Does R17/r2 match the verified request and current availability, without transferring contact information? |
| order-and-inventory | stock | Is a zero count observed, stale, or missing? Are B units uniquely counted? |
| order-and-inventory | replacement | Which current menu/stock version, exact item, quantity and expiry support the provisional hold? |
| hospitality-scheduling | service-slot | Is the table available, turnover accepted and ticket destination aligned without disclosing keys or rosters? |
| service-recovery | customer-decision | Was the exact offer confirmed, refused, expired or unanswered? |
| service-recovery | exception-review | Which stale offer and consent are superseded, and which independent evidence remains valid? |

## Mandatory rehearsal: R17

Entry: fictional R17/r1 reservation for two at 18:00 remains unchanged in history. Request r2 is two at 18:30, item B in place of unavailable A. Source booking-v4 reports two places; stock-v7 reports A=0, B=5 uniquely counted; menu-v3 is the reviewed-to-offer reference, not a claim of food safety. Service-v5 records T7 ready and kitchen readback. Hold two units until fixture minute 20; at minute 10 it is available for candidate review.

1. Reception verifies the request in its private channel, checks booking-v4, assigns one contact owner and proposes the r2 slot. Missing or stale booking evidence holds the proposal, not the stock or turnover observations.
2. Inventory checks A and B independently and the reviewed menu version. It receives the exact booking receipt, provisionally holds two B and returns a scoped reference. A count of unknown is not zero; stale/duplicate/short counts prevent the hold.
3. Scheduling independently checks turnover and receives the booking and stock receipts. It matches T7, 18:30, two, B and the ticket readback; no ticket release. The cleaner submits turnover evidence, not booking acceptance.
4. Recovery consumes three scoped candidate receipts only if the recipient accepted each exact revision. It retrieves the customer's explicit decision through the private verified channel; checks one successor order-line identity, owner review and final acknowledgment. Missing, declined or scope-mismatched consent is a hold, not acceptance. No actual stock or booking changes.
5. Correction withdraws r2 while retaining history and independent valid observations. r3 proposes C under stock-v8/menu-v4 with four available; reissue exact receipts, require fresh r3 choice and review. Old r2 consent and stock receipt do not qualify r3.

Exit on success: fictional confirmed-candidate receipt for R17/r2, 18:30, B, quantity 2, no native effect. Correction success: r3/C instead. Baseline r1 and withdrawn r2 are not overwritten; refusal/missing evidence retains original reservation, no final receipt. Measures: one candidate per exact proposal, zero duplicate successor line, no private fields in handoff, zero native effects. The distinct P09 retail pickup case checks unique unit IDs, source revision, expiry and receiving acknowledgment.

### Review algorithm and data-only fixture

`rehearsal.json` contains complete independent fictional inputs and expected outputs, 24 reservation cases and four pickup cases. `validation.json` records actual local comparator results. No executable payload in this pack. A reviewer can reproduce the comparator using these rules (not a native owner executor):

- Booking proposal requires local synthetic scope permission, private identity check, contact assignment, exact current booking revision, requested slot and sufficient places.
- Stock evidence requires local synthetic permission, exact current stock/menu revisions, observed A=0 (not null), replacement item and sufficient distinct units, reviewed menu. Provisional hold additionally requires the booking proposal and exact accepted booking-stock receipt, quantity and unexpired hold. Independent stock evidence can remain true while hold is false.
- Turnover evidence requires local synthetic permission, current service revision, requested slot, sufficient places and turnover review. Service proposal additionally requires hold, exact accepted booking-service/stock-service receipts, ticket item/quantity and readback.
- A receipt is accepted in the fixture only if the entire closed record matches the expected issuer, recipient, scope, correlation, proposal revision, fictional flags, exact route payload and recipient review, with both local synthetic permissions. Booking payload: slot, quantity, booking_version. Stock: item, quantity, stock_version, menu_version, expiry_min. Service: slot, item, quantity, service_version, table. Reject extraneous fields and foreign scope before projection. These are proposed design-time fields, not owner wire contracts.
- Reviewable offer requires all three prior proposals, three exact accepted receipts to recovery and synthetic recovery permission. Customer choice must be accept, through verified private channel, matching scope, case, revision, item, slot and quantity. Final confirmation additionally requires no existing successor line, exact successor ID, owner review and final recipient ack. Otherwise no final receipt (internal diagnostic flags are not recipient projections). Successful candidate receipt contains only scope, case_ref, revision, slot, item, quantity, status and explicit false native_effect/authorization_granted. Inputs/history unchanged. Pickup: unique IDs equal requested quantity, current revision, now strictly before expiry, explicit acknowledgment.
- A role label, schema validation, reference or simulated consent grants no actual rights. Source unavailable or revoked is held, not fabricated or silently accepted.

## Exact source-to-local decision/pattern mapping

Source W records and IDs are verified in the pinned capture. These are *adaptations*, not native steps or actor grants. Several native decisions belong to a collaborator (e.g. W049 D05 organizer); the local role contributes evidence while actual designated reviewer retains decision authority. `source-mapping.json` includes original actor, guard, dependencies, W file hashes and local step links.

| Model / scenario | Local step | Source W / decision / pattern | Source actor → local role |
|---|---|---|---|
| customer-reception / reservation-change | identify | W045 D01 / pattern:M04 | Customer service representative → Customer service representative |
| customer-reception / reservation-change | capture-slot | W048 D01 / pattern:M01 | Hotel front desk clerk → Hotel front desk clerk |
| customer-reception / reservation-change | assigned-contact | W045 D02 / pattern:M11 | Customer service representative → Customer service representative |
| customer-reception / reservation-change | verify-slot | W048 D02 / pattern:M06 | Hotel front desk clerk → Hotel front desk clerk |
| customer-reception / reservation-change | prepare-booking | W048 D04 / pattern:M07 | Hotel front desk clerk → Hotel front desk clerk |
| order-and-inventory / replacement-stock | count-original | W044 D01 / pattern:M17 | Shelf stocker → Shelf stocker |
| order-and-inventory / replacement-stock | count-alternative | W044 D04 / pattern:M23 | Shelf stocker → Shelf stocker |
| order-and-inventory / replacement-stock | menu-review | W047 D03 / pattern:M13 | Cook → Cook |
| order-and-inventory / replacement-stock | offer-hold | W041 D05 / pattern:M10 | Carrier dispatcher → Shopkeeper |
| order-and-inventory / replacement-stock | verify-hold | W044 D06 / pattern:M32 | Stockroom clerk → Shelf stocker |
| order-and-inventory / retail-pickup | capture-item | W042 D01 / pattern:M01 | Retail salesperson → Retail salesperson |
| order-and-inventory / retail-pickup | verify-shelf | W044 D04 / pattern:M23 | Shelf stocker → Shelf stocker |
| order-and-inventory / retail-pickup | propose-pickup | W041 D05 / pattern:M10 | Carrier dispatcher → Shopkeeper |
| order-and-inventory / retail-pickup | readback | W042 D05 / pattern:M53 | Branch associate → Retail salesperson |
| hospitality-scheduling / service-slot | table-ready | W049 D05 / pattern:M36 | Choir organizer → Cleaner |
| hospitality-scheduling / service-slot | match-slot | W046 D01 / pattern:M01 | Restaurant server → Restaurant server |
| hospitality-scheduling / service-slot | verify-ticket | W047 D03 / pattern:M13 | Cook → Cook |
| hospitality-scheduling / service-slot | schedule-service | W046 D04 / pattern:M29 | Restaurant server → Restaurant server |
| hospitality-scheduling / service-slot | acknowledge | W047 D06 / pattern:M48 | Cook → Cook |
| service-recovery / confirm-recovery | compare-offer | W042 D02 / pattern:M17 | Branch associate → Retail salesperson |
| service-recovery / confirm-recovery | customer-decision | W045 D03 / pattern:M38 | Chat agent → Customer service representative |
| service-recovery / confirm-recovery | check-line | W043 D06 / pattern:M54 | Cashier → Cashier |
| service-recovery / confirm-recovery | review-confirmation | W045 D04 / pattern:M23 | Customer service representative → Customer service representative |
| service-recovery / confirm-recovery | acknowledge-result | W042 D05 / pattern:M53 | Branch associate → Retail salesperson |

Historical World inspiration: world:fakeplant/fp-vente-pr-marketing (version 1.0.0) and world:koali-scenario-mosaic/ksm-recipes (0.5.0), not imported or installed. Kontexte existing frame IDs: accueil-nouveaux, stock-et-commande, repas-partage, marche-des-creations (optional analogies, not approved missions).

## Owner binding matrix

| Model | Binding | Capability | Need / mode | Local dependencies |
|---|---|---|---|---|
| customer-reception | customer-reception-patterns | koa-workflow.role-rehearsal | required / reference | none |
| customer-reception | customer-reception-frames | kontexte.mission-frames | optional / reference | none |
| customer-reception | customer-reception-owner | orgo.operational-work | required / handoff_proposal | customer-reception-patterns |
| customer-reception | customer-reception-optional | keyflow.parameter-forms | optional / handoff_proposal | customer-reception-patterns |
| order-and-inventory | order-and-inventory-patterns | koa-workflow.role-rehearsal | required / reference | none |
| order-and-inventory | order-and-inventory-frames | kontexte.mission-frames | optional / reference | none |
| order-and-inventory | order-and-inventory-owner | orgo.operational-work | required / handoff_proposal | order-and-inventory-patterns |
| hospitality-scheduling | hospitality-scheduling-patterns | koa-workflow.role-rehearsal | required / reference | none |
| hospitality-scheduling | hospitality-scheduling-frames | kontexte.mission-frames | optional / reference | none |
| hospitality-scheduling | hospitality-scheduling-owner | orgo.operational-work | required / handoff_proposal | hospitality-scheduling-patterns |
| service-recovery | service-recovery-patterns | koa-workflow.role-rehearsal | required / reference | none |
| service-recovery | service-recovery-frames | kontexte.mission-frames | optional / reference | none |
| service-recovery | service-recovery-owner | orgo.operational-work | required / handoff_proposal | service-recovery-patterns |
| service-recovery | service-recovery-projection | kor.mobile-projection | optional / handoff_proposal | service-recovery-owner |

Required Orgo native handoffs block all selected models; optional KeyFlow form preview and Kor filtered status projection remain unavailable (Kor depends on service owner). Kompose is not bound: educational rehearsal is unnecessary for operational hospitality; its ADR 0008 preserves Orgo authority. No new form engine, inbox or runtime. Optional forms would use only fictional non-sensitive fields; Kor only owner-filtered status after receiver authorization. No automatic paid generation, source migration, credentials, network, DaaT connection or IK adoption.

| Capability | Evidence pointer | SHA-256 | Boundary |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | Native decision/pattern IDs; do not recreate Workflow Studio. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | Reference existing frames; no replacement mission bank. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | Reference existing frames; no replacement mission bank. |
| orgo.operational-work | Orgo_Code_snapshot.zip / README.md | 43b5050baa59d0a1068a43843bfa0e7e5065eded22b2158d142739ab37cc80cc | Orgo owns case/task/effect; no direct state write. |
| keyflow.parameter-forms | KeyFlow_Code_snapshot.zip / README.md | 0d1442e3e0de42a36d7951e96424be25d7ee1bb3f48844f807ba7bd529c806fe | Local form preview; no independent form engine or implicit grants. |
| kor.mobile-projection | Kor_Code_snapshot.zip / README.md | e9f5d638665360c81a18385f550b9a5806588f1a2736f906fde351c92323761f | Owner-filtered projection; no cross-tenant inbox. |
| kompose.educational-rehearsal | Kompose_Code_snapshot.zip / README.md | 27ecbc2e07d54df8b211c6d82df57702c0c643af1ab3968a47f09cea2aa2823b | Local educational rehearsal; Orgo owns operational Tandem. |



## Privacy, provenance and qualification

Guest contact, identity checks, transcripts, explanations, preferences and payment details stay at the respective owner. Inventory source counts and hold evidence stay inventory-local; staff roster, key custody and detailed turnover notes stay service-local. Only minimal proposed receipt fields travel between same-context model receivers; no actual publication or cross-context read. Denied requests expose no private content or metadata. No real guest, venue, payment or institution used.

Source bytes are capture evidence, not rights or live status. No external public-source candidate or reuse license asserted. Confirm local owner roles, booking rules, menu/stock schemas, availability, capacity, cancellation and correction policies, source freshness, access/retention, exact interface/profile and permissions, signed/verifiable receipt expectations, correlation/idempotency/expiry/revocation and rollback/unknown-effect rules before adoption. No native owner replay, actual acceptance, semantic modification or release qualification.

## Reproduce baseline checks
From repository root:
    python -m orkestra validate
    python -m unittest discover -s tests -v
    node --test tests/launchpad.test.js
    python -m orkestra preview library/packs/env-enterprise-hospitality/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-enterprise-hospitality/0.1.0/assembly-request.json

See REVIEW.md and validation.json for actual recorded results. Maintain frozen sources and review changed bytes before replacing any candidate.
