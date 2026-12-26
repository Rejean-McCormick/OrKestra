# R027 — Pharmacist: Two pickup alerts for one collection

**role-w027@0.1.0 · candidate_design_only · fictional notification-record review**

This capability reconciles a customer's two pickup alert references with a completed collection receipt, verifies both alert-event links, suppresses only the repeated reminder in a fictional queue snapshot, preserves original and unrelated records, and verifies one private clarification and acknowledgment. This is not a pharmacy or dispensing system, a clinical or product recommendation, a delivery engine, identity service or native notification integration. No products, medication names, patient information, actual collections, prescriptions or personal details are represented.

## Roles and responsibilities

| Role | Verified source / analogy | Sees / receives | Owns / proposes / accepts in rehearsal |
|---|---|---|---|
| Pharmacist (focal) | W027 D01/D04/D05 | Two supplied alert references, original receipt reference, independent counter and queue evidence, individual hold preview | Proposes notification-only review ticket; compares event to receipt; records mock individual repeat suppression; records one private clarification and asks for acknowledgment. Owner operations retain actual mutation authority. |
| Counter clerk | W027 D02; W036 service counter clerk and W076 shipping/receiving clerk contextual analogies only | Own scoped receipt reference, event and dated completion | Supplies one completed collection trace; pharmacist accepts as fixture evidence. No product or personal data exported. |
| Notification coordinator | W027 D03/M14; W058 team supervisor operational-coordination analogy only | Alert identifiers, queue entries, event and batch identifiers, current revision | Supplies same-event correlation, previews affected exact IDs and rebuilds individual hold if batch/revision invalid. Pharmacist reviews. No actual messaging service control or native grant. |
| Customer | W027 D06; W007 Patient is an analogy for scoped recipient preference/confirmation only | Own collection receipt and private clarification only | Acknowledges exact clarification and flags further duplicate alerts; cannot see another collection or queue. No real identity established. |

All roles use verified W references; analogies are not exact separate mandates. In the library-collection variant the roles map analogically to collection review lead, desk clerk, notification coordinator and patron; no clinical actors or products.

## Source-to-local decision coverage

Native source `kOA-Workflow_Code_snapshot.zip/data/roles/W027.json` SHA-256 `9bca99b987c7f4164426f6e29f1318a60c9dc0cd6ef6e91256fb549b59faa90b`. Source station strings identify owner responsibilities; local step IDs are not upstream native decision IDs.

| Decision | Pattern | Actor and source station | Local step / original fixture | Guard and prerequisites |
|---|---|---|---|---|
| D01 | M01 | Pharmacist; Orgo pharmacy counter alert review | step-01 / original-review-ticket.json | false; none; two alert IDs and P83 receipt ref |
| D02 | M38 | Counter clerk; Orgo collection log P83 | step-02 / original-counter-trace.json | false; D01; completed dated collection and event ref |
| D03 | M23 | Notification coordinator; Orgo reminder queue delivery log | step-03 / original-match-current.json | false; D01; current exact entries, two IDs linked to same event, independent of D02 |
| D04 | M41 | Pharmacist; Orgo duplicate hold | step-04 / original-suppression-receipt.json | true; D02 + D03; compare event/receipt, exact individual preview, only repeated alert suppressed, original and unrelated record retained |
| D05 | M52 | Pharmacist; Orgo private reply | step-05 / original-private-clarification.json | false; D04; one private fictional clarification cites exact collection receipt |
| D06 | M26 | Customer; Kor My messages | step-06 / original-acknowledgment.json | true; D05; exact clarification acknowledgment plus bounded delivery observation with no additional same-collection alert |
| Exception before D04 | M14 | Notification coordinator; Orgo batch preview | original-preview-batch.json → original-preview-current.json | Reject selection that includes unrelated P84; rebuild individual alert-ID hold, preserve D01–D03 and block D04–D06 until checked. |

False source guard still requires ordinary proof; true guard denotes explicit verification evidence, not owner permission. D02 and D03 independently depend on D01; failure of queue correlation/revision must not erase valid receipt trace. Exact W/M and owner catalogue pins in source-verification.json. Kontexte existing `colis-egare` frame is a collection analogy, not an adopted mission.

**Source success measure: Count additional alerts for the same collection after the reminder queue is corrected.** Count delivery occurrences, including another alert ID for the same receipt, strictly after the fictional correction minute through the observation cutoff. Earlier duplicate deliveries and private clarification are not additional post-correction pickup alerts. The checker injects one further delivery of the repeated ID and another new ID for the same receipt separately; both count as one and fail the expected review.

## Scenario matrix

| Scenario/scope | Trigger | Interruption and independent evidence | Expected synthetic result |
|---|---|---|---|
| Original / fiction-pharmacy-a / P83 | Two alert references for already completed P83, same batch also contains P84 | D04 preview incorrectly selects repeat and unrelated P84. Retain D01–D03; discard batch selection, rebuild exact individual preview. | Repeat only suppressed; original alert and both receipts preserved; one private clarification acknowledgment; **0 additional P83 alerts** during observation; unrelated alert still observed. |
| Alternative context / fiction-library-b / L17 | Fictional library desk collection complete; delivery export omits second alert's event link | D03 cannot complete with first link alone. Retain D01/D02, obtain exact second event link from current snapshot and match both before individual suppression. | L17 repeat only suppressed; L18 unchanged; one clarification acknowledged; **0 additional L17 alerts**, unrelated alert still observed. |
| Evidence revision / fiction-pharmacy-c / P83 | Separate fictional scope reuses P83/P84 labels; repeat queue record advances to revision 2 after D03 | Prior D03 and individual preview are stale. Invalidate only D03, retain D01/D02; verify latest queue/repeat revision, re-match, rebuild exact preview, then D04. | Only current repeat revision suppressed, original/unrelated alert pins unchanged; one clarification acknowledged, **0 additional P83 alerts**, unrelated alert still observed. |

The library workflow changes the context and tests missing evidence, not only names. The revision case retains complete prior queue/match and stale preview as historical evidence; current queue increments revision, repeated alert advances revision, original and other alert refs remain identical. Missing correlation is absence, a stale revision is conflicting evidence, and overbroad selection is an invalid proposal; none is permission.

Every fixture has a raw-byte-pinned original receipt and independent unrelated receipt, two referenced alerts (first delivered, second delivered once and retry queued) for same event, unrelated same-batch alert, current queue snapshot, verified counter trace and complete match. Correction uses individual repeat entry pin and new queue snapshot; only repeated record status, revision and minute change. First and unrelated alert raw pins and both receipt raw pins stay unchanged. Correction receipt at synthetic minute 15; one private clarification at minute 17; observe minute 15 exclusive through 30 inclusive. A separate unrelated alert delivery at minute 21 demonstrates that the simulation did not suppress the entire batch. Customer acknowledges exact clarification and no further repeat at minute 30. These times and observed events are authored fixtures, not actual notification telemetry or guarantees beyond that window.

## Local reproducibility

From repository root:

```sh
python library/packs/role-w027/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w027/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w027/0.1.0/assembly.json
```

Inspect replay.json for original state, native-to-local mapping, six per-step raw pins, interruption/retained/invalidated/blocked decisions, exact recovery artifact and expected observation. Inspect the original batch preview, current individual preview, before/after queue snapshots and receipt references. The Python checker is static evidence inspection, not real reminder execution. It checks closed notification fields, exact scope/receipt/queue correlation, two original alert deliveries, unique event occurrence IDs, targeted suppression with unchanged unrelated records, exact clarification and customer acknowledgment, count and bounded observation. It rejects wrong scope, missing event links, stale queue, batch or unrelated/original selection, changed receipt or unrelated entry, real effect flags, extra same-collection alerts, hidden unrelated delivery, product/private fields in reminder log and wrong customer acknowledgment. No genuine customer communication.

Authorized developers can inspect the supplied standalone native Workflow Studio `kOA-Workflow-Studio.html` (pinned docs/roles.md), choose **100 roles**, select W027, inspect Brief/Rehearse and M14 exception. Studio not executed here; no native adapter or actual owner execution.

## Recipes and reuse

| Model | Recipe | World model keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Four cooperating roles in one scoped notification reconciliation |
| capability | review-context | lab (default), review | Independent instances; typed candidate reference for separately owner-authorized minimum status receipt only; no shared queues, receipt data or customer records |

Both carry organization, territory and language. Composition selects focused; assembly reuses model in independent fictional pharmacy-notification and library-collection contexts. In a real World, collection owner owns receipt truth and lifecycle, Orgo owns operational review and queue-related effects only where supported, Kor owns owner-filtered customer message surface, and identity/policy are app-local. No clinical application required for notification-only review. Candidate reuse with W036 counter receipt, W076 collection/receipt review, W058 operational coordination or W007 private receipt acknowledgment remains design proposal only, never dependency or sibling admission. Any publication or handoff requires separately authorized owner receipt, not shared queue or cross-Universe edge.

## Privacy projection

| Information | Scope / fictional audience | Excluded from public/customer views |
|---|---|---|
| Review ticket, receipt and completed event, exact alert IDs, batch and queue revision, event timestamps and delivery occurrences | Scoped counter/notification review; only needed attribution | No other collection ref or queue/batch/alert detail for customer |
| Private clarification, acknowledgment and scoped participant tokens | Intended same-scope customer and reviewer only | No other receipt, customer, private review details |
| Minimal confirmed receipt status | Same-scope named fictional customer with explicit fixture permission | Only receipt_ref and status; foreign/default/public projection empty |
| Product names, medication, patient identity, contact or other personal information | Not collected or represented | None, reminder log expressly rejects private fields |

Internal raw pins are integrity metadata, not a grant to read source or other scopes. Caller projection strips any injected product or other-receipt fields and rejects other scope/principal or absent fixture permission. Duplicate display references P83 in two scopes deliberately exercise isolation. All files are readable synthetic review artifacts, not deployed policy enforcement.

## Owner binding and unresolved gaps

- Workflow and Kontexte references preserve existing source graph and frame; no replacement workflow studio or mission bank.
- Required Orgo notification-review handoff is a proposal because source W027 stations name Orgo: exact supported queue/receipt interface, adoption/version/digest, owner-granted scoped authorization, freshness, individual suppression semantics, actual effect and verifiable receipt unresolved. No actual queue change, direct state write, send or collection mutation.
- Optional Kor customer-view proposal aligns with D06 My messages, depends on Orgo and owner-filtered scope. Konfid app-local policy reference cannot grant universal access; production bridge unresolved.
- Klinik/Pathos private/unqualified references were inspected as catalogue candidates but intentionally not used: notification records only, no clinical data or pathology work. Mediatheque evidence-custody reference not necessary for private fixture. No custody/publication or clinical authority, IK adoption, DaaT or cross-Universe connection claimed.

See REVIEW.md and test-results.json for exact source and local check evidence, digest comparisons and remaining gaps.
