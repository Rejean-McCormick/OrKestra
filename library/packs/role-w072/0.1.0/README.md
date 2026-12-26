# R072 — Delivery courier: The locked print shop

Candidate design only · `role-w072@0.1.0` · W072 source rehearsal. This revised reserved-version candidate is not admitted. All organizations, parcel IDs, tracking aliases, custody records, receiving contacts, dates, signatures and receipts are fictional. No actual delivery, authority, access, publication or native effect is asserted.

## Capability and collaboration boundary

Use this capability when a signature-required parcel cannot be handed over at the original staffed window. Preserve one parcel and tracking identity, document every custody transfer, obtain the receiving organization's accepted replacement window, and release only against the matching depot hold. If the named receiver is absent, the courier may not infer authorization from familiarity or a claimed title. The coordinator verifies the substitute with the receiving owner; if explicitly refused, a new hold, new accepted appointment, and matching release are required before the same parcel can be handed over. This is a multi-role capability within an existing collaboration context, not a native World for every courier.

| Local actor | Receives or sees | Candidate responsibility / handoff | Source and acceptance boundary |
|---|---|---|---|
| delivery-courier | Original tracking record, failed attempt, held parcel, accepted appointment, exact release and recipient evidence | Records the failed attempt; retains custody until dated depot receipt; proposes second booking; matches release; checks substitute or returns parcel; correlates dated signature | W072 focal actor D01/D02/D04/D05 and M13 recovery; coordinator/receiving/depot accept their own evidence, not the courier alone |
| delivery-coordinator | Failed delivery, receiving availability and proposed recipient | Requests staffed hours and confirmation of authorized recipient; verifies substitute or refusal with shop | W072 D03 collaborator; W074 transport dispatcher is a replacement-appointment analogy, not an exact separate coordinator mandate |
| shop-receiver | Authorized recipient list, appointment and same parcel identity | Confirms staffed window, contact and substitute eligibility; checks parcel and supplies fictional dated receipt | W072 D06 collaborator and receiving confirmation source; W076 shipping/receiving clerk is a receipt-completeness analogy, not independent shop identity or entitlement |
| depot-custodian | Target parcel, original tracking, outstanding hold and accepted appointment | Issues fictional custody/release receipts for exact parcel and hold | Supporting issuer inferred from source D02/D05 proof requirements, not an authored W072 decision actor. W075 warehouse material handler is a verified custody-accounting analogy; no exact depot-custodian focal match or real mandate is asserted. |

All roles are candidate functions; the business owners retain authority over real custody, appointments, recipient identity/policy, signatures and effects. Evidence is a claim; a fixture approval or signature marker is not a real approval or signature.

## Verified source-to-local decision coverage

Source: `kOA-Workflow_Code_snapshot.zip/data/roles/W072.json`, SHA-256 `e6e5e75014356435e8710272445bd982ebf0cc3cea0a96c93c71f6185924978f`. The read-only `check_evidence.py` compares the actual archive member and all six source IDs, patterns, actors, place references, prerequisites, guards, exception, measure and privacy boundary. Local steps are not native executable decision IDs.

| Source decision | Pattern | Source actor | Local fixture | Prerequisites | Source guard / concrete fictional review |
|---|---|---|---|---|---|
| D01 | M17 | Delivery courier | step-01 | none | false; dated failed attempt within listed window, exact parcel/tracking, signature outstanding, courier retains custody |
| D02 | M39 | Delivery courier | step-02 | D01 | true; scoped custody receipt issued by depot, dated transfer courier → depot |
| D03 | M01 | Delivery coordinator | step-03 | D02 | false; confirmed staffed hours and named authorized contact from receiving organization |
| D04 | M10 | Delivery courier | step-04 | D03 | true; accepted second window by receiving, exact same parcel/tracking and offered window, elapsed minutes computed from D01 |
| D05 | M31 | Delivery courier | step-05 | D04 | true; exact outstanding hold, same parcel/tracking, accepted window and dated depot release; depot → courier |
| D06 | M53 | Shop receiver | step-06 | D05 | true; verified recipient, current appointment, exact parcel/tracking/window/release and dated fictional signature; courier → receiver |

M13, before D06, courier: the usual receiver has left for the day. The courier checks whether a substitute is authorized with the coordinator and receiving owner; absent verification, no handoff. The source explicitly permits a new hold and return appointment. The original and transfer cases demonstrate the verified-substitute branch; correction demonstrates explicit refusal and the fresh hold/return branch. D01–D05 and the original accepted second window remain historical evidence in all three. The source graph is sequential, so there are no parallel source decisions to fabricate; independent parcel records in the transfer case remain untouched.

**Source success measure: Minutes between the failed attempt and the shop’s acceptance of a second delivery window.** The checker computes D04 acceptance timestamp minus D01 failed-attempt timestamp; the third appointment in the correction variant does not reset or substitute the original metric. An invalid D04 has no measured acceptance. Valid D04 remains measured when subsequent release or recipient verification is blocked.

## Three populated fictional scenarios

| Scenario | Failed attempt and accepted second window | Interruption / verified outcome | Elapsed minutes |
|---|---|---|---:|
| Original: locked print shop (fiction-a) | P72, Apr 12 09:15, depot hold 09:35, accepted window 10:00 for 13:00–14:00 | Release 12:45; usual receiver absent 13:10; coordinator verifies substitute at 13:15; signed fictional handoff visit 2 at 13:22 | 45 |
| Transfer: library returns (fiction-b) | LIB-17, Jun 8 10:05, depot hold 10:20, accepted 10:51 for 14:00–15:00 | Duty receiver verified specifically for LIB-17; signed visit 2 at 14:26; independent LIB-18 remains in its original depot hold | 46 |
| Correction: refused substitute (fiction-c) | WRK-32, Sep 3 08:50, depot hold 09:05, accepted 09:34 for 11:00–12:00 | Refused substitute at 11:18; new hold 11:40, third window accepted 12:10 for 15:00–16:00; release 14:45, verified new receiver 15:05, signed visit 3 at 15:15 | 44 |

All timestamps use invented local dates in 2030. These are not logistical recommendations or service performance observations. The transfer changes the organization, explicitly distinguishes a separately held parcel, and tests cross-parcel release refusal. The correction differs substantively: a denied substitute cannot receive the parcel; if new acceptance or release is missing, custody remains at the documented depot hold; only a subsequent verified recipient permits completion. An unknown authorization, explicit refusal and accepted substitute are different evidence states.

Run from repository root with this candidate staged in its reserved namespace:

```sh
python library/packs/role-w072/0.1.0/check_replay.py
python library/packs/role-w072/0.1.0/check_evidence.py PATH_TO_EXPANDED_SMARTDUMP.zip
python -m orkestra preview library/packs/role-w072/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w072/0.1.0/assembly.json
```

`replay.json` shows the initial holder, exact parcel/tracking/scope, per-step receipts, accepted window, absence, verification/refusal and new hold/appointment/release. `replay-result.json` records computed latency and ordered custody history before and after recovery. The checker rejects premature or mismatched receipt, wrong parcel/scope/tracking/window/hold, unapproved contact, false acceptance, unverified substitute, incorrect issuer, wrong/empty fictional signature and out-of-context projection. It also tests that a failed new appointment or release leaves the parcel at the documented depot, and that a receipt-status sharing denial does not undo an otherwise valid local delivery. The checker is a static evidence test for these fixtures, not a workflow, route, depot, identity or permission engine.

For actual source-tool inspection, an authorized reviewer may open the supplied kOA-Workflow `kOA-Workflow-Studio.html`, choose **100 roles**, search W072, select **Brief** then **Rehearse the interruption**. Source docs describe the R1 checkpoint preceding an interrupted decision. Owner tooling was not executed; no native conversion or adapter is implemented.

## Model and recipe matrix

| Model | Recipe | Candidate design boundary |
|---|---|---|
| capability | focused | lab (default): one carrier-delivery collaboration with courier, coordinator, receiving and depot issuer roles |
| capability | review-context | lab (default) and partner: independently managed contexts reuse the same capability; reference only a separately reviewed minimal tracking status, not a shared business record |

Both recipes require organization, territory and language. A real carrier retains tracking/custody records and its depot owner retains custody authority; receiving organization owns its recipient eligibility and receipt. Only where independent data/authority/lifecycles warrant isolation should a separate World be proposed. The partner reference is a conceptual within-recipe design edge, not a cross-Universe native relationship, data join or entitlement.

Potential future design reuse: W071 exact original-load amendment, W074 replacement appointment, W075 held-item accounting and W076 receipt completeness (corresponding R071/R074/R075/R076 candidate packs). These are verified source references/analogies, not admitted sibling dependencies. A logistics environment can combine the capability with carrier planning and receiving models after maintainer review. No earlier revised contribution is merged or assumed complete.

## Privacy and scope projection

Source privacy boundary: **Keep the parcel in documented custody until handoff. Public tracking omits contact details and the recipient’s signature.**

| Restricted to owning context | Candidate tracking projection |
|---|---|
| Full contact and address details, recipient identity, signature value, private custody history, specific appointments, raw hold/release receipts and recipient verification | tracking_id (fictional public alias) and status (delivered) only |
| Independent parcel records, private artifacts and identity/permission context | No payload without exact scope, parcel, tracking alias, receipt digest and approved fictional tracking-reader audience |

`tracking_projection` is an explicit allowlist for a *candidate* status view, not a real published tracking page. The checker computes status only after a valid signed fictional handoff; a denied or cross-scope projection returns null. Contact details, private address and signature remain in fabricated owner-private fixtures, not the candidate view. A real publication requires separate authorization, provenance, policy, retention and verified receipt. Actual public release is always false.

## Owner capability bindings

| Capability | Decision | Authority boundary |
|---|---|---|
| koa-workflow.role-rehearsal | Required reference | Exact W/M source and owner Studio reference; no competing execution engine |
| kontexte.mission-frames | Optional reference | Exact existing frame `parcours-livraison` in `docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md`, analogy only |
| orgo.operational-work | Required native handoff proposal | Owner operation for failed attempt, hold/release, booking, receipt; no Case/Task mutation from OrKestra. Exact owner contract, native version/mode, tenant authorization and receipt qualification unresolved |
| kor.mobile-projection | Optional native handoff proposal | W072 source has Kor route/second attempt places; Kor owns filtered authorized surface and stale-safe interactions. Snapshot README describes 0.7 and accepted surface grammar 1.0/1.1/1.2, but no adopted W072 operation or policy; depends on Orgo handoff and remains unresolved. No mobile app recreation |
| keyflow.parameter-forms | Not selected | Static evidence needs no separate form engine; local 0.1.0 preview does not prove an adopted receipt form or signature contract |

Exact pack/catalogue/overlay digest pins are enforced in the composition and assembly requests. The two scopes are independently blocked on the required Orgo handoff; optional Kor projection is unresolved separately. No permission or native effect is inferred. All pinned owner evidence bytes verified, but capture is partial and owner contracts remain unadopted. No IK profile assumed; DaaT external only and baseline states zero active connections. Real owner-side authorization, receipt validation and operations require evidence beyond this local qualification-free rehearsal.

See REVIEW.md, REVISION.json and validation/ for observed test results and digest changes.
