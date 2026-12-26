# R071 — Truck driver: Dock 4 replaces Dock 2

Candidate design only · `role-w071@0.1.0` · W071 source rehearsal. Revised reserved-version candidate, not admitted. All loads, docks, carriers, bookings, dates, notes, confirmations and receipts are fictional. This is evidence review of a stationary scheduled-stop scenario, not operational driving, route guidance, dispatch, access authorization or native execution.

## Capability and collaboration boundary

Use this model when a changed delivery booking reaches a driver but does not agree with the original manifest. The driver raises a scoped discrepancy while stopped; receiving confirms the replacement, dispatch reconciles the original reservation and issues one amended trip revision, the driver verifies the current copy and readback, and receiving supplies a dated receipt. The original load identity and earlier notes survive; the old reservation does not remain active. This is a multi-role collaboration, not an independent native World for every driver.

| Local actor | Sees / receives | Candidate responsibility and handoff | Acceptance / verified W mapping |
|---|---|---|---|
| truck-driver | Own trip sheet, unconfirmed message, dispatch amendment and receipt for the assigned load | Reports conflict only while stationary at an already scheduled stop; requests confirmation; checks fresh sheet; reads back the same load/dock/time; matches dated receipt | Dispatch acknowledges exact readback; receiving is receipt issuer; W071 focal role, D01/D05/D06 and M45 recovery |
| receiving-clerk | Load reference, scoped receiving register and appointment | Confirms current replacement via register, explicitly resolves message-time discrepancy, supplies fictional receipt | Dispatcher relies on verified receiving confirmation; W071 collaborator D02 and D06 receipt issuer; W076 shipping and receiving clerk is a receipt-correlation analogy, not an exact separate role or access grant |
| transport-dispatcher | Driver query, receiving confirmation and original load-booking reference | Links original booking, proposes withdrawal and replacement, issues exact amended sheet and acknowledges readback; reconciles completed booking | Operational carrier and receiving owners accept separately in real-world use; W071 D03/D04/D05 acknowledger and W074 focal dispatcher; W074 is a separate shuttle-replacement exercise, not automatic interoperability |

Driver does not independently approve a dock change or issue an authoritative receipt. Receiving confirms its register; dispatch owns its relevant work and booking proposals; in native use each owner resolves exact authority, authorization, policy and effects. The synthetic confirmation flags are not real grants or signatures.

## Source-to-local decision coverage

Exact source: `kOA-Workflow_Code_snapshot.zip/data/roles/W071.json`, SHA-256 `687b77130425f0de9871a7ca23423e3ba7e0fece940200d2f676b8317f21d4da`. The source mapping table and `replay.json` preserve native IDs as references, never as native executable identifiers. `check_evidence.py` verifies every decision, pattern, actor, place, prerequisite, guard, exception, measure and privacy boundary against the actual archive member.

| Decision | Pattern | Source actor | Local step | Needs | Source guard / concrete fictional review evidence |
|---|---|---|---|---|---|
| D01 | M40 | Truck driver | step-01 | none | true; stationary scheduled stop, original trip manifest and conflicting unconfirmed message both tied to same load and scope |
| D02 | M38 | Receiving clerk | step-02 | D01 | true; current register entry, replacement booking/dock/time, explicit receiving review and message disposition |
| D03 | M23 | Transport dispatcher | step-03 | D01 | false; independently matched exact old booking reference and same load |
| D04 | M43 | Transport dispatcher | step-04 | D02, D03 | true; one withdrawn old booking and one active replacement, unrelated bookings unchanged, exact revised sheet and computed digest |
| D05 | M37 | Truck driver | step-05 | D04 | false; recovery required when copy stale, exact sheet revision, retained notes, verified new booking and dispatch acknowledgement of same scope/load/dock/time/digest |
| D06 | M53 | Truck driver | step-06 | D05 | true; fictional receiving signature, dated receipt, same load/dock/booking/trip/appointment/revision/digest, exactly one completed booking |

Original interruption before D05, M45, truck driver: mobile copy still shows Dock 2. Compare its revision to dispatch's confirmed amendment; refresh from dispatch, retain earlier trip notes and verify the new booking. D01–D04 remain completed when the interruption is scoped solely to the mobile copy; readback and receipt steps remain blocked. D02 and D03 are independent after D01. Receiving register review failing does not erase the dispatcher's independently matched original booking. An unconfirmed message or stale copy cannot establish a booking.

**Source success measure: Minutes from the driver’s query to a confirmed replacement dock and appointment.** The local fixture defines its endpoint as the D04 dispatch-confirmed replacement appointment because that incorporates receiving's D02 register confirmation and D03 original booking correlation. For transparency it separately reports query-to-D02 receiving-confirmation latency. This operational interpretation is a design decision for review, not a change to the source metric. A blocked D04 has no confirmed-amendment metric; mobile recovery does not reset the time already recorded. Timestamps are invented local times; no real schedule or performance claim.

## Fictional rehearsal scenarios

| Context | Trigger and changed booking | Interruption and result | D02 / D04 elapsed minutes |
|---|---|---|---:|
| Original, fiction-a | L71 at Apr 12 09:00, manifest Dock 2 10:00 vs unconfirmed Dock 4 10:30 | Old mobile Dock 2 held; correct revision 2 verified; signed fictional receipt for Dock 4 at 10:36; one completed L71 booking | 7 / 11 |
| Transfer, fiction-b | Nonprofit donation cooperative, DON-17 at Jun 8 13:00, Dock A 14:00 vs Dock C 14:40; separate DON-18 booking remains unchanged | Refresh DON-17 only, retain earlier notes and independent DON-18; one completed DON-17 booking and receipt at 14:47 | 12 / 18 |
| Correction, fiction-c | SUP-32 at Sep 3 10:00, Dock 1 11:00 vs proposed Dock 5 11:20; receiving explicitly corrects appointment to 11:45 | Cached draft shows correct dock but obsolete time. Exact revision and current time required; wrong appointment or stale receipt rejected; one completed booking and receipt at 11:51 | 14 / 19 |

All dates are fictional in 2030. Different organization and multi-load separation distinguish the transfer context; a corrected receiving-register time plus a same-dock stale draft distinguishes the correction variant. The source route remains an analogy for adaptations, not new native W records.

Run from the repository root with the candidate installed in its reserved namespace:

```sh
python library/packs/role-w071/0.1.0/check_replay.py
python library/packs/role-w071/0.1.0/check_evidence.py PATH_TO_EXPANDED_SMARTDUMP.zip
python -m orkestra preview library/packs/role-w071/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w071/0.1.0/assembly.json
```

Inspect `replay.json` for complete static fictional snapshots: initial bookings and trip, scope-specific evidence at each step, stale copy, recovery, expected before/after state. `replay-result.json` records computed latency, blocked/retained steps, projections and final original-load booking status. The checker validates chronology, exact identifiers, scoped author role and fixture revision, packet digests, one active/completed target booking, note preservation and independent bookings. Negative tests include non-stationary query, foreign scope/load, unreviewed register, unmatched old reservation, duplicate active bookings, amended wrong load, changed unrelated booking, stale mobile revision or appointment, missing exact note history, denied projection, misread appointment, unacknowledged readback, wrong-scope, unsigned or premature receipt, and denied receipt sharing. This is an offline evidence checker for these fixtures, neither a general dispatch engine nor owner-side access enforcement.

Authorized developers can inspect the actual supplied Workflow Studio by opening its `kOA-Workflow-Studio.html`, choosing **100 roles**, W071, **Brief**, then **Rehearse the interruption** (source docs describe the R1 checkpoint preceding the interrupted decision). Owner tooling was not executed; no conversion or native connector is implemented.

## Model and recipe matrix

| Model | Recipe | Candidate local worlds and boundary |
|---|---|---|
| capability | focused | lab (default) includes all three actors within one carrier trip/coordination context |
| capability | review-context | lab (default) and partner use the same complete role model independently for genuinely separate carrier/receiving coordination contexts; reference only an independently reviewed completion-status receipt |

Both recipes use organization, territory and language. A real deployment should retain carrier trip records within the carrier's authority, receiving calendar and receipts with the receiving owner, and the authorized projection boundary between them. Prefer one bounded collaboration where independent authority/lifecycle does not require another World; neither model creates a native World automatically. The partner reference is a design proposal, not a native cross-Universe edge or entitlement; no private record access is inferred.

Potential source-verified reuse proposals: W074 dispatcher replacement trip, W076 receipt completeness, W072 failed delivery retry, W075 scoped damage follow-up. Corresponding R074, R076, R072 and R075 candidates could complement this capability after review. No sibling namespace is imported, required or assumed complete. A logistics environment may combine this capability with a receiving coordination model; preserve independent booking, shipment and receipt authority.

## Privacy and projections

Source boundary: handle the change at the scheduled stop; keep movement instructions with the carrier and dock access details in the trip file. The fixture includes only inert placeholders, never real instructions or access credentials.

| Private fields | Candidate authorized projection |
|---|---|
| Carrier movement instructions, dock access details, notes, raw manifest/message, booking history and dispatch evidence | Stationary assigned driver, exact scope/load/trip and reviewed current revision: load, dock, appointment, revision only; stale or mismatched copy denied |
| Full trip, receipt body/signature, exact dock and appointment, unrelated loads | Reviewed receiving/dispatch participant only: load, receipt reference and completed status |
| All trip and owner data | Public projection: none |

The checker verifies scope/load/trip and exact sheet or receipt digest, revision and explicitly fictional approval/audience; no audience inheritance. The authorized date/dock projection is confined to the carrier trip, not public or cross-context data. A valid completed booking can still have a denied receipt-status projection. Unauthorized/foreign requests yield no payload. Fixture approvals never authenticate real users. Production authorization, receipt provenance, stale revocation, encryption, storage and recipient policy belong to owners; no credentials, identity engine or access grants are introduced.

## Owner bindings

| Capability | Use | Boundary / unresolved contract |
|---|---|---|
| koa-workflow.role-rehearsal | Required reference | Exact W/M decision and source rehearsal reference, no replicated Workflow Studio |
| kontexte.mission-frames | Optional reference | Exact existing `parcours-livraison` frame in `docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md`; delivery-journey analogy, not an admitted mission |
| orgo.operational-work | Required handoff proposal | Native booking/task/amendment/receipt correlation requires adopted owner operation, version, tenant and policy, authorization and independent receipt/qualification; unresolved |
| kor.mobile-projection | Optional native handoff proposal | Materially relevant to stale-trip display; Kor provides owner-filtered mobile projection and fail-closed sensitive actions. Capture README describes 0.7 and accepted surface 1.0/1.1/1.2 but no adopted W071 surface/operation. It depends on Orgo owner handoff and remains unresolved; no parallel mobile engine or live connector |
| keyflow.parameter-forms | Rejected | A form engine is not necessary to compare these fixed fixture records. Captured 0.1.0 local declarative preview does not confer an adopted dispatch or receipt form contract; no native/public form use |

The pins in `bindings.json` and `assembly.json` bind exact pack, overlay and catalogue bytes. Assembly selects two independent fictional scopes. Both are blocked on required Orgo handoff, with optional Kor projection unresolved; no native permission, native effect, importability or cross-context data access is inferred. Neither an existing source schema nor a capability label proves native adoption. Native identity/policy, exact supported mode, operational version, interface digest, bilateral acceptance, owner receipts and qualification remain missing. No IK profile assumed; DaaT is external only, with zero active connections declared in the supplied architecture baseline.

See `REVIEW.md`, `REVISION.json` and `validation/` for actual test results and evidence.
