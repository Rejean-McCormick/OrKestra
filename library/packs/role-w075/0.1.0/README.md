# W075 — A torn carton in transfer T9

R075 | role-w075@0.1.0 | candidate_design_only | English | entirely fictional

## Capability and material actors

A handler sees the individual carton label before a routine batch receipt can mask the exception. This capability coordinates documentation of the external packaging observation, carton hold, accepted follow-up, partial receipt and exact ID reconciliation. No inventory mutation, native task execution, contents inspection, movement authorization or release is implemented.

| Local role | Verified workflow source and mapping | Sees, receives, proposes, accepts or hands off in the rehearsal |
|---|---|---|
| warehouse-material-handler | W075 focal role, D01/D02/D05 exact actor | Sees transfer labels and external damage; records scoped arrival and proposes hold of 08; receives clerk receipt and supervisor assignment; compares exact IDs and documents balance. Does not approve contents or disposition. |
| warehouse-supervisor | W075 exact D03 actor; W058 supervisor analogy only | Receives hold evidence, requests review and records an explicit acceptance and due date. Cannot substitute their title for the designated reviewer's consent. |
| receiving-clerk | W075 exact D04 and M23 exception actor; W076 shipping and receiving role analogy only | Receives intact labels and transfer reference; signs fictional partial receipt, owns duplicate-scan correction and signed amendment; hands amended evidence to handler. |
| damage-reviewer | W080 quality inspector analogy only; no exact W role or disposition mandate established | Supporting recipient, not a new native decision actor. Accepts damage-case follow-up in the fixture. Contents and final disposition remain unassessed; actual qualifications, inspection and authority must be established by the owner. |

The W references above identify archive records verified against the frozen registry. They are not role grants, staff records or authorizations. The fourth role makes the D03 acceptance explicit without inventing an upstream decision.

## Native source coverage

Source: `kOA-Workflow_Code_snapshot.zip / data/roles/W075.json`, SHA-256 `540fdf813a3d3696a39242e34e5d0adc3d532774a04a7bc863c9256a277a4e04`. The replay mapping preserves native decision IDs, source place strings, patterns, actors, guards and prerequisites; local steps have distinct IDs. Scoped data objects in `replay.json#scenarios[*].evidence` are fixture evidence, not owner objects.

| Source decision | Pattern | Native actor | Local fixture ref and proof | Source guard / prerequisites |
|---|---|---|---|---|
| D01 | M17 | Warehouse material handler | step-01: twelve scoped labels, dated arrival, label illustration and packaging-only observation for 08 | false; no prerequisites; evidence checked locally |
| D02 | M41 | Warehouse material handler | step-02: one blocked carton 08, other IDs only in routine batch, same transfer | true; D01; exact batch exclusion |
| D03 | M11 | Warehouse supervisor | step-03: distinct accepting reviewer, held damage case, acceptance and review dates | true; D02; accepted assignment only |
| D04 | M36 | Receiving clerk | step-04: historical signed partial receipt, IDs 01–07 and 09–12 | true; D02; scope, signature marker, ID set |
| D05 | M23 | Warehouse material handler | step-05: pinned amended receipt and damage case, eleven received and one held, no missing/repeated IDs | true; D03 and D04; reconcile only after valid recovery |

Guard flags are preserved verbatim. Local checks are not native guard evaluation or real approvals. D03 and D04 are independent after D02. Before D05, M23 interruption (Receiving clerk): duplicate label scan. Preserve raw scan history, correct receipt count and sign an amended list; one verified receipt entry per intact carton. Do not revoke D03 or erase the D04 historical receipt. The unresolved draft becomes ineligible for reconciliation until the amendment is verified. Raw scans stay available for review.

## Fictional rehearsals and measures

**Source success measure: Number of carton IDs missing or counted twice across the receipt and damage case.** Count distinct expected IDs with multiplicity zero or greater than one over the receipt plus damage case. Foreign scope, transfer or unknown IDs fail evidence checks rather than being silently dropped. This is a local measure, not a warehouse KPI observed in production.

| Scenario key | Trigger and distinct source concern | Before amendment | After valid recovery |
|---|---|---|---|
| original | Fictional Alder Warehouse T9: 12 labels, 08 torn exterior corner; duplicate 06 on draft | 1 repeated ID, D05 blocked | 11 distinct received; 08 held, accepted follow-up, 0 discrepant IDs |
| transfer | Fictional Cedar Donation Cooperative DON-T17: 8 donated supply cartons, 05 dented edge; duplicate 06; independent DON-T18 also contains local 06 | 1 repeated ID, D05 blocked; DON-T18 unchanged | 7 distinct received; 05 held, 0 discrepancies; DON-T18 evidence not reused |
| correction | Fictional repair-workshop transfer WRK-T32: 10 cartons, 04 split exterior seam; draft has 9 rows but duplicate 03 replaces missing 07 | 2 discrepant IDs despite matching row count; D05 blocked | Added verification scan for 07, 9 distinct received; 04 held, 0 discrepancies |

Each scenario contains initial expected identities, staged fictional proofs, signed historical and amended lists, interruption, verification map from intact IDs to unique scans, raw history and expected states. The correction scenario cannot pass by simple deduplication: it requires additional evidence for the missing ID. Transfer identity is the triple (scope, transfer_id, carton_id), not carton number globally. Evidence versions use an explicit fixture marker; signatures are fictional booleans and digests are local canonical-JSON checks, not cryptographic signatures. PNG label cards in `fixtures/` are generated illustrations, not physical photos, OCR or inspection evidence. No actual carton, product, organization or staff is identified.

## Reproduce locally

From repository root:

```sh
python library/packs/role-w075/0.1.0/check_replay.py
python library/packs/role-w075/0.1.0/check_evidence.py /path/to/expanded-SmartDump.zip
python -m orkestra preview library/packs/role-w075/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w075/0.1.0/assembly.json
```

The first command checks the three positive replays and seventeen failure cases (identity, image hash, hold, reviewer acceptance, disposition, partial receipt, raw history, amendment and projection). For the original, inspect evidence steps 1–4, then `interruption.unverified_receipt` and `recovery_evidence`; compare the pre- and post-recovery results. Removing accepted review leaves independent D04; removing the partial receipt leaves D03. Wrong amendment or missing new scan blocks only the final reconciliation. Expected outcomes are asserted, not simply printed. A reviewer may run the source's standalone Workflow Studio locally if qualified, choose the 100 roles view, W075, Brief and Rehearse, and exercise the original interruption before D05. That is an owner-tooling inspection path, not a native replay/import adapter. No owner tool was executed here.

## Model and composition boundaries

| Local model | Recipe | World keys | Context and boundary |
|---|---|---|---|
| capability | focused | lab (default) | One multi-actor transfer documentation laboratory, no single-role native World |
| capability | review-context | lab (default), partner | Two independent candidate contexts, referencing only a separately authorized transfer-balance summary |

Both recipes use organization, territory and language parameters. `composition.json` selects focused in fictional Alder Warehouse. `assembly.json` reuses the same pinned pack in two independently scoped contexts; no cross-scope reads or grants. Real environments may keep inventory/receipt operations in the warehouse's Orgo context, separate from another warehouse or sending organization; any external handoff is an owner-authorized receipt/reference only. Proposed combinations: W076 receiving, W080 quality review, W072 courier handoff. These are source/role pack candidates, not runtime dependencies, role reassignment or evidence access. Neither recipe creates a global ledger or native World. Typed references in the recipe describe design only.

## Privacy and authority boundary

**Record packaging observations only. Leave any decision about the contents or final disposition to the authorized reviewer.** Each actual owner must review audience, purpose, record/version, data minimization, expiration/revocation, signer and receipt conditions before projection.

| Field classification | Examples / audience |
|---|---|
| Private fixture evidence | Exact carton IDs, label illustration, packaging observation, raw/preserved scans, damage case identity, reviewer assignment/date, item-level receipt, reconciliation evidence and signatures; only the appropriate scoped role in a real owner-controlled context |
| Provisional receiving-team summary | transfer_id, received_count, held_count, review_status; local fictional projection only after exact case/receipt digests, approved same-scope reviewer record and selected audience |
| Authorized public fields | None — no public release authorization or publication receipt exists |
| Not established | Contents quality, safety, disposition, real inventory balance, identity validation, rights and owner approval |

Unavailable evidence is not contradiction, and a signed fixture is not authority. Summary approval is only a demonstrable local condition, unrelated to real rights. Invalid or missing scope/approval/digest denies the projection while preserving valid local reconciliation. Dossiers (arrival, hold, transfer, reconciliation) are fictional/not_applicable questions and do not claim current facts or archive reuse rights.

## Owner bindings

See `bindings.json`, `validation/evidence.json` and REVIEW for exact locators, hashes and adopted-contract absence.

- Required reference: `koa-workflow.role-rehearsal`, native W/M source references; do not recreate Workflow Studio.
- Optional reference: `kontexte.mission-frames`, existing `colis-egare` frame is only an analogy for tracking/accounting. It is not a verified warehouse mission or replacement mission bank.
- Required handoff proposal: `orgo.operational-work`, depends on workflow-reference. Owner retains authoritative operations, case, assignments, receipts and changes. No supported exact API, rights, approval or receipt established; assembly remains blocked.
- Optional reference: `orgo-worlds.operational-simulation`, potential demonstration boundary only. Owner instructions limit fixture authority; no task/IdP change, simulation activation or copied owner implementation.
- Omitted: `kor.mobile-projection` is potentially useful for an owner-filtered mobile view, but not necessary to reconcile a transfer. No owner filtering or supported exact mode is established here. No generic event bus, new workflow engine, DaaT or IK coupling.

The frozen ecosystem catalogue is evidence of capabilities observed in archives, not an active connection catalogue. Shared changes, sibling integration, native imports, publication, permission and deployment remain outside this assignment.
