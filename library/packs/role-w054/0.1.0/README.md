# R054 — Accountant: The cartons that crossed month-end

**role-w054@0.1.0 | Revised candidate design only | Fictional offline proof rehearsal**

## Capability and accountability

Preserve the original month-end extracts and dated report definitions; distinguish carton label from shipment identity, reconcile date-rule movements and ask an independent reporting analyst to reproduce the gap. This multi-role capability models a reporting explanation, not an accounting close engine, carrier system, World per role, or authority to alter reports or ledger entries.

| Actor | Sees / receives | Owns or proposes in this exercise | Handoff / recipient |
|---|---|---|---|
| Accountant | Two private extracts with recorded metadata; definitions, supporting dispatch log and scoped pairing evidence | Preserves originals, calculates fictional side-by-side counts and works one trace; proposes explanation, does not adjust accounts or approve reports | Full comparison and source refs to reporting analyst |
| Reporting analyst | Exact saved report versions and headings, dated definition records and scoped evidence for repeat | Checks definitions and independently reproduces full comparison; fictional review, no authority over formal adjustment | Reproduced comparison to accountant/reporting lead |
| Dispatch clerk | Private carton refs, depot and carrier records and both dates | Lists April-packed/May-picked shipments, resolves reused labels using distinct carrier/depot records; corrects withdrawn pairing explicitly | Scoped corrected mapping and immutable log proof to accountant |

W054 directly names all three decision actors; accountant is the only exact lead W054 role. No exact reporting analyst or dispatch clerk lead-role W ID was found in the source 100-role index; W096 (Data analyst, D02/M38 source trace, D04/M23 date/run-ID match and D06 independent reconstruction) is an analogous reference for reporting analyst. W076 (Shipping and receiving clerk, D05/M23 matching item tags and D06 signed count) is an analogy for dispatch clerk, not an identity/mandate. No new upstream W role ID or permission is claimed.

## Source-to-local coverage

W054 source `kOA-Workflow_Code_snapshot.zip/data/roles/W054.json`, SHA-256 `e73ec3c3e73f3e786837f4adb9f7f6b262f1c15c37fbe14eca0fe67af3976d0a`. Native decision and station labels are documentary references, not actual Orgo/Kristal IDs or API routes.

| Source | Pattern | Actor | Local step / concrete proof | Source guard | Prerequisites |
|---|---|---|---|---|---|
| D01 | M16 | Accountant | step-01: original read-only extract, run date, exact column headings, row count, fixture SHA-256 | false; evidence required | none |
| D02 | M38 | Reporting analyst | step-02: dated definitions tied to exact report versions/fingerprints and actual date column | true: reviewed definition proof | D01 |
| D03 | M17 | Dispatch clerk | step-03: explicit April-to-May shipment IDs, both dates, complete synthetic dispatch log pin | false | D01 |
| D04 | M23 | Accountant | step-04: one-to-one depot/carrier pairing, exact row coverage, four totals, movements and gap | true: reviewed comparison | D02, D03 |
| D05 | M56 | Accountant | step-05: specific crossing shipment traced through both original rows, linked to entire comparison fingerprint | false | D04 |
| D06 | M33 | Reporting analyst | step-06: independent reviewer fixture, full reproduction from exact extracts/log, untouched reports/adjustment/accounting | true: reviewed reproduction with no remaining unexplained gap | D05 |
| R1 before D04 | M04 | Dispatch clerk | interruption.recovery_evidence: pair each label occurrence with depot/carrier record and distinct shipment refs | reviewed replacement mapping | D02, D03 |

D02 and D03 independently remain complete if the other is blocked. The exact source interruption is a reused carton number. Retain D01–D03 and require two distinct shipment refs before D04, then rerun the entire comparison. The correction variant explicitly withdraws an old mapping and requires a corrected carrier record revision; no original source row is overwritten.

## Concrete fictional comparison

All dates (2040), names, carton/depot/carrier IDs, reports and review records are fictional. The two report versions are filtered extracts: April uses **Packed on** and May uses **Collected on**. A fingerprint covers the structured fixture body (canonical local JSON), not an external signed file. Each preserves run date, original column headings, row count and version.

Two filtered extracts alone are insufficient to compare four combinations of period and date rule; a distinct complete fictional dispatch log with both dates and exact shipment keys supplies that supporting evidence. D04 and D06 reconcile every row of the original reports to this pinned log, reject missing/extra or duplicated rows, and recompute both period counts. This is not a claim that real owner systems expose such a log.

| Scenario | April packed | April picked up | May packed | May picked up | Original gap (May picked up – April packed) |
|---|---:|---:|---:|---:|---:|
| original — warehouse | 3 | 1 | 3 | 5 | +2 |
| transfer — library supply | 3 | 1 | 3 | 4 | +1 |
| correction — equipment depot | 3 | 1 | 3 | 5 | +2 |

- **Original (fiction-a):** label C-07 is reused at north and south depots. Two distinct April-packed shipments are picked up in May; three other May-packed shipments are picked up in May. Pair C-07 occurrences with their exact carrier records. Date-rule inflow +2, outflow 0.
- **Transfer (fiction-b):** two moved shipments enter May, but one May-packed carton is collected in June. Both boundaries must be counted: +2 − 1 = +1, not +2. Reused depot label resolved using exact references. The fictional library transfer illustrates outgoing as well as incoming movements, not only renaming the original organization.
- **Correction (fiction-c):** the second C-07 depot record was wrongly paired to the first shipment in a proposed mapping. The explicit v1 withdrawal and separately reviewed v2 carrier record restore one-to-one identities before comparison. Original report rows remain intact; stale/missing revision fails closed.

**Original success measure: Number of cartons in the original gap still unexplained after comparing both periods.** The observed gap is the difference of the original saved report row counts. May date-rule delta is May pickup count minus May packing count, checked independently against inflows minus outflows from actual shipment movements. The checker also computes May packing count minus April packing count. A changed underlying volume cannot be attributed to the date rule by arithmetic coincidence. For these fixed equal-volume fixtures, unexplained count before independent reproduction is absolute observed gap (2, 1, 2); after successful independent reproduction it is absolute observed gap minus the date-rule explanation (0, 0, 0, calculated as absolute value of the difference). A negative test adds a genuine extra May shipment and shows residual 1 rather than falsely explain it by date rules; D06 only accepts complete date-rule reconciliation. No gaps are asserted for real operations.

## Replay and reproducibility

From repository root:
```sh
python library/packs/role-w054/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w054/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w054/0.1.0/assembly.json
```

Each scenario has initial report objects, dated definitions, dispatch log and carrier records, structured proof envelopes, held interruption, corrected mapping, expected checkpoint states and counts. `check_fixture(f)` confirms the hold; `check_fixture(f, recovered=True)` validates the mapping, recomputation, example and independently reviewed reproduction. It only verifies immutable sample evidence, never changes a report, ledger, carrier or owner state. Negative tests check wrong date rules, changed/missing rows, stale/mispaired carrier refs, duplicate shipment identity, wrong scope/actor/version, missing movements, omitted worked row, self-review/revocation and invalid adjustment/accounting changes. The checker withholds detailed aggregate totals until D06; it never emits raw source rows.

Actual owner-native source inspection (authorized workspace only): `kOA-Workflow/docs/contract.md` and `docs/studio.md` document standalone `kOA-Workflow-Studio.html`. Open offline, choose **100 roles**, locate W054, inspect **Brief**, ordinary path, then **Rehearse the interruption** for R1 before D04. Use **History** to inspect the surviving branches. Native Studio execution/import is not performed here, and the local fixture format is not a native session. Source station mentions Kristal definitions; in reality verify the adopted definition owner and exact supported version rather than infer an API.

## Model/recipe matrix and context reuse

| Model | Recipe | Candidate worlds | Appropriate boundary |
|---|---|---|---|
| capability | focused | lab (default) | Coherent accountant/reporting analyst/dispatch work context with restricted source evidence |
| capability | review-context | lab (default), review | Separate independent review only where authority or lifecycle actually warrants; typed references relation to owner-authorized aggregate review receipt |

Both use organization, territory and language. The assembly request reuses exact design bytes in unrelated fiction-a and fiction-b scopes; no shared tenant data, inferred permission or native cross-Universe edge. Separate worlds are not required simply because there are three roles. Candidate future reuse from W053/R053 evidence preservation, W076/R076 receiving, W096/R096 reconciliation may be evaluated by maintainer; no sibling package dependencies or native connection. Actual close report and dispatch log stay under owner custody. A separate review context may receive only the explicitly authorized aggregate receipt/reference after owner review.

## Privacy and authority

| Restricted working evidence | Candidate review summary |
|---|---|
| Original close report rows, exact run/source refs, dated definitions, private depot/carrier records, carton IDs, contacts and worked example | Synthetic observed gap, unexplained count, side-by-side period totals and aggregate movement count after reviewed reproduction |
| Analyst identity and scoped review evidence | Proof checkpoint status, no identity details |
| Formal adjustment or accounting records | No change, no raw projection |

Original close reports are read-only fixture snapshots verified against exact fingerprints and unchanged output evidence. Formal adjustment and ledger entries have separate sample sentinels verified unchanged; no actual adjustment, accounting or publication action is possible. Review identity is a fictional non-revoked, same-scope fixture and not authorization. Output is local rehearsal summary, not public release or a real business statistic. Raw fixture access is not protected by the checker; do not include real private data. Any formal adjustment must remain a separate owner-qualified review, independent from this explanation.

## Owner selection and unresolved contracts

- **kOA-Workflow** `koa-workflow.role-rehearsal`: required source reference to W054, W076/W096 analogies and exact M patterns. No duplicate Studio.
- **Kontexte** `kontexte.mission-frames`: optional existing neutral frame `stock-et-commande` (insufficient stock) is broad inventory analogy, not the same mission/report rule or native deployment.
- **Orgo** `orgo.operational-work`: required handoff proposal for reporting review/task coordination. Orgo owns operational work and effects; no evidence of adopted closing-report/definition, dispatch or analyst reproduction interfaces. Actual supported operation/profile, policy/grant and owner receipt unresolved. No formal adjustment.
- **Médiathèque** `mediatheque.evidence-custody`: optional documentary reference for accepted source/snapshot custody, exact representation integrity and owner receipts. Does not replace report owner or semantic authority; no actual custody or access assumed.
- Konfid scope/policy is relevant at owner level but not selected as a binding: the sole fixture proof does not need a policy service. The captured Branch 08 bridge has an unresolved production transport/specification decision. Actual owner-local enforcement remains necessary; no automatic app grant, policy transport or DaaT/IK connection assumed.

Both assembly scopes deliberately block owner-native handoff. See REVIEW.md and changes.json for pin and test evidence.
