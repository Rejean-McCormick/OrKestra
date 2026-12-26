# R038 — Firefighter

**Candidate design only · fictional simulation · version 0.1.0.**

“Cedar Room on the listing, Studio 3 at the door” is a role-centred, reusable capability for ordinary workshop calendar-name reconciliation. Record dated evidence of the mismatch, verify the booking, give the host and manager a narrow calendar follow-up, compare the revised event listing and display, measure fictional wrong-room stops from reception, and ask the host to confirm the calendar correction. The role is a visiting participant who documents what a first-time workshop attendee might misunderstand. No firefighting operations, incident response, emergency routes, inspection or safety certification. No physical maps, real buildings, real visitors or actual public release.

## Models and recipes

| Model | Functional boundary and roles | Scenarios | Dossiers | Recipes |
|---|---|---|---|---|
| `capability` | Private visit/booking reconciliation, calendar issue, candidate listing, display comparison, volunteer observation and host confirmation; firefighter, centre manager, volunteer, workshop host | original, transfer, correction | label-mismatch, booking-and-followup, display-cycle, transfer, booking-revision, walkthrough | focused, review-context |
| `event-listing-review` | Exact minimized public-candidate event listing and separate owner-filtered volunteer preview; manager and volunteer | projection-review | listing-projection | review-context |

Both recipes default to `lab` and take organization, territory and language parameters. Focused uses one multi-role laboratory, rather than a native World per role. Review-context adds `review` with candidate dependency and proposed publication-reference relations; these are neither permission nor transfer of private source data. Real work would remain in independently owned organizational contexts: private calendar issue/booking, host's event listing authority, and an authorized reader projection. No native cross-Universe relationship or shared records.

## Role scope and source associations

| Actor | Sees / receives | Owns or proposes in rehearsal | Acceptance boundary | Verified W references |
|---|---|---|---|---|
| Firefighter | Ordinary event listing, observed door label, booking confirmation and volunteer record | Records mismatch, proposes narrow calendar issue, compares final label and walkthrough and asks host to confirm | Manager reviews booking/listing and host accepts calendar fix; no authority over publication, room booking, safety or emergency work | W038 focal role |
| Centre manager | Scoped booking and event-listing reference; assigned calendar issue and display candidate | Verify booking, review exact listing correction, replace stale versioned feed link and watch full cycle | Venue/event owner decides real publication and operational effects, not firefighter | W038 named collaborator; W085 Event coordinator is a venue/listing coordination analogy, not exact mandate |
| Volunteer | Only own scoped revised listing candidate and ordinary room labels | Records reception-start walkthrough and each wrong-room stop; no private booking data | Firefighter and host review the observation, not a route or venue guarantee | W038 named collaborator; W010 Community volunteer is an analogy, not exact role identity |
| Workshop host | Exact calendar issue, agreed review date, matched labels and scoped result | Agreement to review, independent confirmation of narrow fix and any residual confusion | Manager retains actual event-listing responsibility, organization owns acceptance and disclosure | Material W038 collaborator (not native decision actor); W089 Community activity leader is analogy, not a grant |

No distinct exact focal role ID for the centre manager, generic volunteer or workshop host was present in the 100-role capture. W038 collaboration and host's acceptance are explicit. The W analogies do not invent IDs or transfer mandates; D03 and D06 remain firefighter decisions, with separate fictional host evidence.

## Verified native decision mapping

W038 exact source `kOA-Workflow_Code_snapshot.zip / data/roles/W038.json`, SHA-256 `49453320a8d681e91b90b3205d0d9c5e7c85c3fdb14d2e32140875b449d5d704`. Native IDs are mapping references, not local executable IDs. `salle-a-configurer` is the existing Kontexte frame verified in pinned frame index and catalogue; analogy only, not an adopted mission. Source place names Orgo, Kristal, Konnaxion and Kor refer to candidate owner boundaries, not installed services.

| Native decision | Pattern | Source actor | Local step / needs | Source guard and reviewed evidence |
|---|---|---|---|---|
| D01 | M17 | Firefighter | step-01 / none | false: dated Cedar Room calendar vs Studio 3 door and synthetic room number |
| D02 | M38 | Centre manager | step-02 / step-01 | false: current dated booking exactly identifies event and room |
| D03 | M22 | Firefighter | step-03 / step-02 | false: narrow calendar mismatch linked to record, manager assignment and agreed host review date |
| D04 | M42 | Centre manager | step-04 / step-03 | true: revised minimized listing and exact candidate link/read request for visitor team; no release |
| D05 | M19 | Volunteer | step-05 / step-04 | false: revised listing, matching surface, complete reception-start stop record ending at correct room |
| D06 | M59 | Firefighter | step-06 / step-05 | true: final observed sign/listing comparison, host's independent calendar-fix confirmation with metric and retained residual issue if any |

Original interruption **before D05, M50, Centre manager**: lobby display still shows Cedar Room. Replace the old feed link and watch a full cycle to confirm the updated slide. Proof: lobby slide and public listing both show Studio 3. Before recovery D01–D04 remain completed; D05/D06 held. The fictional feed reference remains stable while revision/link digest advances from stale listing v1 to current v2. Record old cycle and replacement cycle separately. Full cycle requires all three abstract fixture slots (welcome, workshop, reminder) and repeated first slot, exact ordered timestamps consistent with fixture durations (10/12/8 seconds), same feed digest, current workshop event/label and no unexpected fields. One current-looking slide, partial cycle or old version is not enough. No real display, feed connection, hardware, timing guarantee or deployment.

## Rehearse the cases

| Case | Trigger and interruption | Evidence and expected result | Synthetic metric |
|---|---|---|---:|
| original — Fictional Birch Community Centre, 2031-08-05 | Cedar Room listing vs Studio 3 door; lobby slide stale after candidate correction, before D05 | Retain visit, booking, issue and revised listing, replace version-specific feed link, compare one complete cycle, volunteer reaches Studio 3 and host confirms narrow calendar fix | 0 |
| transfer — Fictional Cedar Library, 2031-09-09 | Willow Room listing vs Reading Studio; preview addressed to unrelated organization before D04 | Refuse wrong scope without returning payload, preserve booking and follow-up; current library candidate and bulletin comparison (not a live lobby feed). Volunteer mistakenly stops at similarly named Reading Studio Annex then reaches intended room. Host confirms label fix only and retains separate directions-clarity follow-up | 1 |
| correction — Fictional Quarry Arts Hall, 2031-10-11 | Gallery Room calendar vs Art Studio sign; first booking snapshot superseded and names another room before D02 | Refuse old booking row as inapplicable; preserve original observation, obtain newer same-event current booking, compare corrected listing/display, volunteer reaches intended room and host confirms narrow calendar issue | 0 |
| projection-review | Private note in public candidate; unrelated preview request | Reject excessive fields, wrong scope, stale version or wrong digest; compare exact eligible candidate only | No new walkthrough |

**Source success measure: Count wrong-room stops when a volunteer follows the revised event listing from reception.**

The fixture records an ordered, complete stop log with stable distinct stop IDs; first entry must be reception and later entries abstract room-stop observations. Count every occurrence whose room reference differs from the current verified target room; a different later stop at the same wrong room still counts. Reception excluded. The final stop must match exact target room identity and current door label. Duplicate stop IDs, missing reception, incomplete log, mismatched listing or target invalidates the local result (undefined). A completed walkthrough supports its measure even if the host refuses to confirm closure. The source does not specify a zero threshold: in transfer, one residual stop is preserved and followed up while the calendar name alone can be confirmed. The values 0/1/0 reflect only these fictional traces, not real visitor behaviour or actual facility directions.

From the repository root:

```sh
python library/packs/role-w038/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w038/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w038/0.1.0/assembly.json
```

Review replay.json decision_mapping, initial records, source-specific step evidence, interrupted/retained and final expectations. D01–D04 have concrete date, refs, digest, observed labels and role scope. Check original old/new feed objects, all observations of the full cycle, then matching walkthrough and separate host evidence. The other cases isolate scope refusal and stale booking revision. An unavailable current booking is unknown, not contradiction; explicit superseded evidence is retained privately, not treated as current. No actual maps, directions, venue coordinates, access paths, safety assessment, printer, poster or display. Abstract stop identifiers are synthetic observations only; this checker is a finite worksheet, not an independent workflow, publication, navigation or display engine.

Authorized owner developers may inspect the source exercise with captured `kOA-Workflow-Studio.html`, 100 roles → W038 → Brief / role rehearsal → R1 interruption before D05. Compare native graph, guards and recovery. No native Studio run, executor, integration or proof of owner adoption provided.

## Privacy and handoff

| Scope | Eligible fictional projection | Restricted or excluded |
|---|---|---|
| Public-candidate ordinary event listing | Fictional label, listing reference/revision, event reference/title, venue label, current room label, candidate status | Private visit note, room ID/number, booking/ref/history, calendar issue, manager/workshop-host agreement, volunteer identity, wrong-room/stop log, source digests, display history and acceptance |
| Owner-filtered volunteer preview | Same exact event listing candidate, same context/audience and exact revision/digest verified locally | Other organization's record, private booking and internal issues; no actual navigation or access |
| Private operational/calendar review | Scoped visit, booking, assigned calendar issue and agreed date, display comparison, stop log, host confirmation; only material role evidence | Unrelated visitor details or premises information; no emergency or safety report |

Everything is fictional. Candidate publication and access remain false. A matching role, source label, translated name, context or digest does not confer authorization. Current real event data, authority, directory, actual publication and reader receipts are unavailable. No safety or emergency claims can be inferred from an ordinary calendar issue.

## Binding plan and reuse

`composition.json` previews focused pinned to exact pack bytes. `assembly.json` reuses the pack in two independent Birch Community Centre and Cedar Library scopes with two recipes and exact pack/overlay/ecosystem digests. Distinct world keys, both owner handoff states blocked; no permission, cross-scope access or native effect.

Workflow and Kontexte retain source definitions. Orgo retains actual work, assignment and case lifecycle; Konfid owner's app-local policy controls access and effects. Konnaxion's civic context is a candidate design reference for the owner-reviewed event surface, not finalized civic action or an assumed publication interface; venue owner retains actual listing authority. Kor projects only authorized owner surfaces, not independent navigation or shared inboxes. KeyFlow optional reference is local form preview only. Kristal Integration Pack optional private derived-read proposal requires exact graph, registry, reader and owner contract; no actual booking directory or authority was supplied. DaaT, IK, Worlds activation, native workflow and actual venue/publication effects are not invoked.

Future composition candidates: R034 meeting-room accessibility documentation (not approval), R035 discrepancy reconciliation, R036 counter status, W085 event coordination and relevant institutional environments. References only; no sibling dependency, native edge or automatic data access. See REVIEW.md for exact source pins, tests and qualification gaps.
