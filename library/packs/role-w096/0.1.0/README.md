# W096 — The bus run counted twice

**R096 | role-w096@0.1.0 | Revised candidate, not an admitted immutable revision**

A reproducible, local aggregate boarding reconciliation lab. The analyst distinguishes a repeated record from another trip by the same vehicle, leaves unresolved rows visible, and supports a transit planner's independent tally. All rows, dates, vehicles, routes and review evidence are fictional. No live transit data, rider identities, operational case, knowledge registry or owner application is connected.

## Role and evidence boundaries

| Fictional role | Sees and receives | Owns or proposes in the lab | Hand-off or review |
|---|---|---|---|
| Data analyst (focal W096) | Agreed scope/rule, exact depot and relief log revisions, dispatch slip and takeover notes, planner report | D01 scope; D04 evidence-backed comparison/holds; D05 aggregate and row-by-row lineage, next-run check | Returns candidate count and reasons to planner; may not approve its own independent review, change source logs or publish |
| Depot clerk (W096 named actor; W076 shipping and receiving clerk analogy) | Own fictional signed run-sheet references, source totals, dispatch plan | D02 guarded source evidence; supplies the dated slip for M04 | Gives immutable depot evidence to analyst; no authority to alter relief log or accept final total |
| Relief dispatcher (W096 named actor; W074 transport dispatcher analogy) | Own relief log and phase of taking over each overlapping run, spare-label uncertainty | D03 relief evidence; M04 holds ambiguous row until depot slip; explicitly supplies reviewed relief revision for correction | Returns exact revision and correction rationale; no silent substitution of prior row |
| Transit planner (W096 named actor; W008 public transit rider workflow's Service planner analogy) | Agreed scope, permitted raw aggregate logs and normalization evidence; not relying on analyst result | D06 independently traverses dispatch plan, reconciles rows and agrees figure only if exact result and lineage agree | Provides fictional reviewed record bound to log/slip/note pins, not actual agency approval or publication |

No other separately authored role workflow is an exact match for these three collaborators. W076 concerns traceable signed counts; W074 concerns replacement of a transport leg without duplication; W008 contains a Service planner independently matching a transfer. These verified references are narrow analogies, not identity, role mandates, permission or assumptions about completed sibling packs.

## Source-to-local coverage

Native IDs below are source references. Steps and guard evidence are local only; see replay.json's decision_mapping and per-phase evidence. Every proof records fictional classification, scope and context digest, exact evidence body and the corresponding fictional review flag.

| Native decision | Pattern | Actor | Local step | Needs | Concrete proof and guard |
|---|---|---|---|---|---|
| D01 | M03 | Data analyst | step-01 | — | Agreed service day, route, boardings unit and count-once rule; source unguarded |
| D02 | M38 | Depot clerk | step-02 | D01 | **Guarded:** exact depot revision, source total, row IDs and fictional reviewed run-sheet references |
| D03 | M22 | Relief dispatcher | step-03 | D01 | Relief revision, row IDs, total and dated takeover note digest; unguarded |
| D04 | M23 | Data analyst | step-04 | D02, D03 | **Guarded:** dated dispatch slip resolves raw label, exact matching run rows and reviewed takeover notes, no held conflict |
| D05 | M21 | Data analyst | step-05 | D04 | Count each assigned run once, explain every exclusion, conserve raw sum, check next distinct relief run without falsely deduplicating the vehicle; unguarded |
| D06 | M36 | Transit planner | step-06 | D05 | **Guarded:** independent dispatch-plan tally and row lineage agree, exact pins and fictional reviewed result |

Source exception M04 **before D04**: “A spare bus kept its old run label” (Relief dispatcher). Required recovery: “Hold the row out of the comparison until the depot clerk supplies the dispatch slip.” Proof: “Dated link from the spare bus label to the assigned run.” D01–D03 remain complete while D04–D06 are blocked; a missing D02 guard leaves independent D03 intact, and a rejected D03 revision leaves D02 intact. After the slip binds the precise relief row, revision, old label, assigned run, scope/date/route, departure and vehicle to the fictional dispatch plan, D04 can proceed only if all remaining comparisons are resolved. The correction case explicitly demonstrates a slip alone is insufficient.

## Local reconciliation and reproducible results

The two raw logs are immutable JSON fixture snapshots with scope, service date, route, source ID, revision and aggregate rows (row ID, observed label, label status, departure, fictional vehicle ID, boardings and synthetic sheet reference). The explicit fictional dispatch plan records assigned run IDs and their departure/vehicle pairs. No raw row is changed, discarded or inferred to identify a rider. All input shapes are closed and bounded. Scope, dates, route, row fingerprints, revisions, note and slip identity are checked before use.

1. **Normalize run identity.** Match the observed assigned label to the dated plan; a marked spare label must have exactly one matching scoped reviewed slip. A repeated vehicle ID or raw display label is not sufficient to merge trips.
2. **Compare.** Bucket by assigned run within the exact service date, route and scope. Two source rows are duplicates only when both identify that run, both counts and their departure/vehicle agree, and a reviewed note pins both raw rows, active revisions and takeover time. Retain the depot row and exclude the duplicate relief row with explicit reason and linked kept row. Conflicting counts, missing proof, ambiguous row or extra matches are held, not guessed.
3. **Account.** Each active raw row maps to included, explained duplicate exclusion or held. Included contribution + excluded boardings + held boardings = raw reported sum. An unresolved row of zero boardings still blocks. A partial subtotal is diagnostic only, never a final aggregate.
4. **Rebuild independently.** The planner uses a different traversal of the fictional dispatch plan, finding all raw rows per assigned run and summing one verified count per run. Both implementations share scoped normalization/evidence validation but do not share the analyst's grouping or expected totals. The independent tally and complete lineage must match before D06. These are executable local calculations, not a native truth engine or proof that input counts are correct in reality.

| Scenario | Depot + relief reported | Explained duplicate boardings | Reviewed boardings | Raw active rows untraceable before → after |
|---|---:|---:|---:|---:|
| Original fictional Route 8, Monday 2027-01-04 | 120 + 75 = 195 | 20 (R4) | 175 | 1 → 0 (7 rows) |
| Museum shuttle F-ROUTE-M, Monday 2027-02-01 | 70 + 55 = 125 | 32 (R3:12, R4:20) | 93 | 1 → 0 (8 rows) |
| Training shuttle F-ROUTE-T, Monday 2027-03-01 (corrected active relief revision) | 95 + 60 = 155 | 20 (R4) | 135 | 3 → 0 (7 active rows) |

The original run contributions are R1=40, R2=25, R3=35, R4=20, R5=30, R6=25. Relief R5 carries old R2 label, resolved by its own dated departure; R4, R5 and R6 are multiple real-in-the-exercise trips of the same fictional vehicle. The museum analog has two separate overlaps and another later trip with obsolete R3 label, not merely the source example with renamed roles. In the correction analog the initial relief revision reports 22 on R4 versus depot 20; initial raw reported sum is 157, not 155. Even after the spare-label recovery, both R4 rows remain held (42 reported boardings across two conflicting rows), so D04–D06 remain blocked. Only the explicit reviewed correction, binding prior/revised log hashes and the fictional corrected run sheet, replaces 22 with 20 in the active relief snapshot. Retain the prior snapshot and revision lineage for all three historical relief rows; the changed row is explicitly superseded and the other two are identical carry-forwards. Neither old revision is counted again. Revalidate D03; stale review of revision 1 cannot accept revision 2.

**Source success measure:** Count the source rows a second analyst cannot trace to the total or an explained exclusion. The measure independently examines the active raw-source row identities, row/revision fingerprints, contribution or kept-row link and evidence/reason. Held/missing/mismatched rows count as untraceable; no credit for a guessed duplicate. In a final reviewed phase the planner's expected lineage is used to check exact explanations. The correction analog separately retains the historical snapshot and source revision links, rather than counting superseded rows as current observations. The checker demonstrates that deleting an exclusion or changing its kept-row pointer increases the metric to one. No measured operational throughput, real ridership or count of unique passengers is asserted.

## Replay locally

From repository root, Python 3.11+ standard library only:

```sh
python library/packs/role-w096/0.1.0/check_replay.py
python library/packs/role-w096/0.1.0/check_replay.py --scenario original
python library/packs/role-w096/0.1.0/check_replay.py --before original
python library/packs/role-w096/0.1.0/check_replay.py --trace original
python library/packs/role-w096/0.1.0/check_replay.py --planner original
python -m orkestra preview library/packs/role-w096/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w096/0.1.0/assembly.json
```

Use transfer or correction for other exercises. Scenario displays results after full test suite; before and trace print private fictional partial/final lineage for a reviewer, not a public projection. Planner computes independent output from exact source rows and reviewed normalization evidence, does not read precomputed analyst totals or expected fixture values, and checks revision correction. Inspect replay.json's initial_state, before, after and correction-only intermediate and historical_revision_lineage. The checker tests missing/wrong/duplicate dispatch slip, wrong takeover proof/time, unrelated slip/note, zero-count held row, absent review, cross-scope log, changed raw count, duplicate row ID, forbidden rider field, boolean count, mismatched independent total, missing lineage and stale revision/receipt. All fingerprints are local deterministic JSON SHA-256, not an owner signature, canonical Kristal hash or actual accepted source receipt.

Authorized owner developers may inspect the supplied archived kOA-Workflow standalone kOA-Workflow-Studio.html, choose 100 roles and W096, then Brief/Rehearse to locate M04 before D04. Archived docs/contract.md describes exercise contract 1.1. No native owner UI or code ran in this branch, and no actual owner adapter or permission is inferred.

## Model and scoped composition

| Model | Recipe | Model context keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Four fictional roles working on one scoped aggregate analysis |
| capability | review-context | lab (default), review | Separate preparation and independent review contexts; typed references relation proposes owner-authorized evidence pointer and scoped aggregate receipt only |

Organization, territory and language parameters support reuse. composition.json previews the richer recipe with exact pack hash, assembly.json previews focused in fictional transit depot A and review-context in fictional museum organization B, exact pack/sidecar hashes. Raw row and vehicle IDs intentionally repeat across independent scopes; an actual peer log is rejected, not joined. Model reuse does not create a native World or permit sharing private logs. Real operational source/task ownership belongs to the transit organization and its authorized owner application (Orgo source-place mapping is preserved); independent planner review is a separate owner-governed context. Candidate reviewed combinations may include W088 independent reproducibility, W074 transport reassignment, W076 source-sheet counts and W097 corrected revision evidence; not cross-pack runtime dependencies or verified sibling work.

## Privacy and owner composition

Source boundary: **Use aggregate counts by service date and run. Keep rider identities out of the exercise and label the result as boardings.** Raw aggregate rows, vehicle/departure, dispatch plan, slip, takeover notes, lineage, correction and reviewer report remain private fictional evidence. Rider identities and identifying records are excluded by fixture schema; no real data is accepted or ingested. A local candidate projection after full independent review and exact fictional permit allows only scope, service_date, route, unit, total, excluded_boardings, untraceable_rows, result_sha256 and status. Missing/wrong scope, result pin, premature state or alleged real public release yields no projection. Even these aggregate fields need actual owner-specific disclosure review for real use.

| Owner capability | Decision and boundary |
|---|---|
| koa-workflow.role-rehearsal | Required design reference to W096 and native M IDs; no Studio execution. |
| kontexte.mission-frames | Required design reference to documented journal-exploration frame, candidate analogy for maintaining observations; not a native mapping. |
| katalyse.research-return | Required unresolved handoff proposal for eventual owner-native authorized candidate research return. Keen Konnect remains canonical; exact owner-adopted profile/mode, scope and evidence receipt missing. No actual return or job. |
| mediatheque.evidence-custody | Optional unresolved proposal for custody of permitted exact aggregate snapshots/correction evidence. Durable source authority, not count truth or a grant. No receipt or locator issued. |
| skope.source-discovery | Omitted: no external acquisition or scans needed for supplied fictional logs. |
| kristal-manager.federation-registry | Omitted: no semantic identity merge or private federation needed for a scoped arithmetic task; no canon copy. |

Both independent assembly contexts remain blocked for the required native Katalyse handoff; optional custody remains unresolved. No actual owner approval, deployment, publication or native effect. See REVIEW.md for source pins, digest changes and actual tests.
