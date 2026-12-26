# W056 — A quieter place for the morning brief

Assignment R056 | role-w056@0.1.0 | Revised candidate, design only; maintainer review required.

## Capability and authority boundary

A reusable collaborative work boundary for confidential intake, employee-controlled scheduling wording and recipients, a neutral trial-room booking, private follow-up and audience visibility review. This is coordination of a fictional trial, not a clinical assessment, employment decision, accommodation ruling, general calendar application or permission engine. The requester need not disclose a diagnosis or any real personal details. No outward publication or native effect is authorized.

| Actor | Source reference and mapping | Receives/sees | Owns or proposes in the rehearsal | Accepts/handoff |
|---|---|---|---|---|
| Human resources adviser | W056 focal actor, exact | Private request, employee permission, neutral booking receipt, private feedback and restricted review evidence | Proposes practical room setup, scoped excerpt, containment and follow-up; checks exact audience view | Employee agrees to wording and recipients; room coordinator receives only agreed scheduling excerpt; adviser reviews trial, not an employment or legal determination |
| Employee | W056 exact authored actor D02/M07 and D05/M55, not a separate focal W role | Own request, proposed excerpt, trial booking and private assessment | May agree, refuse, withdraw or narrow message; reports whether trial meets request | Adviser receives exact permission and restricted assessment; no role label grants access |
| Room coordinator | W056 exact authored actor D04/M10; W051 also names room coordinator at D02/M10 as a verified booking analogy | Approved features, time, duration; neutral booking, not reason, feedback or incident | Proposes confirmation of a room capable of joining the briefing | Adviser and employee receive fictional booking receipt; actual calendar/room authority external |
| Colleagues / guest | Fictional passive audience, not a decision actor; no W role invented | Neutral calendar booking only | No review, consent or permission authority | No private handoff |

W056 is the exact source for all material decision actors. W051 is a supporting booking analogy only, not a separately adopted coordinator mandate. No grant is derived from role, title, translation, source place or pattern. Actual designated review group would be defined under owner policy and employee-approved scope; this fixture nominates only employee and adviser.

## Source-to-local decision coverage

Source file: kOA-Workflow_Code_snapshot.zip / data/roles/W056.json, SHA-256 480a53fa80f2b7eb55f8d4a63296c7a36e457ab20db169d1a73a722732c42311. Original native decision IDs retained in replay.json mapping only; local IDs are independent. W/M references are pinned to the frozen source registry. Source place references (Orgo/Kor) are documentary cues, not interfaces.

| Source | Pattern | Native actor | Local step and replay evidence | Guard review and prerequisites |
|---|---|---|---|---|
| D01 | M01 | Human resources adviser | step-01 — restricted request and designated review group | false; no predecessor; private intake still required |
| D02 | M07 | Employee | step-02 — dated agreement to exact proposal fingerprint, version and recipients | true; D01; current, unrevoked employee permission, never actual authorization |
| D03 | M14 | Human resources adviser | step-03 — exact approved features, start, duration and recipients, linked permission | true; D02; reject refused/stale version, extra recipients, or reason |
| D04 | M10 | Room coordinator | step-04 — scoped room booking confirmation and neutral title | false; D03; same approved proposal and case |
| D05 | M55 | Employee | step-05 — private assessment after the actual fictional trial time, same booking | false; D04; source interruption must be resolved before trial; no invented acceptance |
| D06 | M54 | Human resources adviser | step-06 — private assessment, clean team preview and restricted incident fingerprints | true; D05; current audience visibility and historical exposure reviewed separately |

Original interruption: **before D05**, M40, Human resources adviser. The calendar copied a private note. Restrict event, replace copied note with agreed title, follow up on prior exposure. Proof: clean team preview and restricted incident record. D01–D04 remain completed; the booking confirmation is retained while visibility is corrected, not repeated. A refusal/withdrawal before D03 in the correction variant instead invalidates the old D02 permission while preserving D01; only the replacement may proceed. Variant interruption is a local adaptation, not a second native M40 route.

Source success measure: **Number of people outside the designated review group who can see the reason for the request.**

## Rehearsal and variants

All identifiers, organizations, times, messages, evidence and readings below are fictional. Both observable potential visibility and separately stated confirmed viewing are not claims about an actual person. No private/identifiable data supplied.

| Scenario | Trigger and distinct exception | Expected outcome | Current visible outside group before → after | Historical potential / confirmed |
|---|---|---|---|---|
| original, fiction-a | Archive office daily briefing; calendar description copied private note, one duplicate notification | Restrict affected representations, neutral Room A1 booking, private trial response and incident follow-up | 3 → 0 | 3 / 1, two viewers unknown |
| transfer, fiction-b | Distributed community workshop hybrid briefing; neutral calendar but stale forwarded invitation copy exposes reason to external facilitator | Contain retained invitation channel, preserve connected Room B2 booking, verify clean team view | 1 → 0 | 1 / 0 confirmed, actual viewing unknown |
| correction, fiction-c | Service desk employee withdraws earlier scheduling permission naming an extra recipient before any send | Hold D02/D03; obtain narrower v2 approval, send to coordinator only, neutral Room C3, private trial | 0 → 0 | 0 / 0 in defined fixture |

The measure counts distinct outside readers across the provided fixture view channels, not the number of copies, calendar events or confirmed actual readers. Coordinator counts outside the designated private review group. It is calculated from the scoped roster and exact fictional reason in the exposed views; unknown audiences are rejected, not silently counted as zero. A neutral title alone does not establish absence of leakage. Current clean visibility does not erase possible past exposure; confirmed viewing is recorded separately and unobserved viewing remains unknown. No general text-classification, DLP, monitoring, external delivery, data revocation or real access enforcement is implemented.

### Inspect or run

From repository root:

    python library/packs/role-w056/0.1.0/check_replay.py
    python -m orkestra preview library/packs/role-w056/0.1.0/composition.json
    python -m orkestra assembly library/packs/role-w056/0.1.0/assembly.json

Read replay.json decision_mapping and source_exception; then each scenario's initial, evidence, exposure_views, recovery and expected_before/after. The initial state has no completed work or outgoing message. Evidence entries contain fictional flag, case, scope, scoped actor, timestamp and concrete payload. D02 fingerprints the exact proposed wording, time, duration and recipient list; D03 matches both proposal and permission; D04 matches proposal; D05 links booking and private review group; D06 checks the assessment, incident and preview fingerprints. For original/transfer, before recovery step-05 and step-06 are blocked, D01–D04 retained; after verified containment and follow-up all six are locally complete. In correction, check the withdrawn v1 and replacement current v2; before recovery only intake is retained. The checker rejects cross-scope actor/evidence, revoked or mismatched approval, extra recipients, copied note in clean view, missing follow-up and altered assessment/fingerprint. All checks operate on fixed local fixtures, not a workflow executor or production access-control system.

Owner-native inspection: with authorized access to the supplied kOA-Workflow snapshot, docs/studio.md (English edition 1.2) directs opening kOA-Workflow-Studio.html in an offline desktop browser. Select **100 roles**, search **W056**, open **Brief**, then **Open** and **Rehearse the interruption**. Review R1 before D05, sample evidence and scoped sign-off; inspect History for consequences. Use only fictional examples. Native owner tool was not executed or qualified here; no adapter or import format fabricated. The local checker is not a substitute for those owner semantics.

## Privacy projection and boundaries

| Data | Private review group (employee and adviser) | Coordinator | Team calendar / guest |
|---|---|---|---|
| Reason, personal context, preferred setup notes | Restricted request | No reason or notes | Never |
| Consent record, version, named recipients, withdrawal | Restricted review | Only exact approved scheduling excerpt to coordinator; no private consent log | Never |
| Room features, start and duration | Exact approved proposal | Allowed scoped excerpt only | Start/duration as booking, no reason/features explanation |
| Room, neutral title, time, duration | Booking confirmation | Booking confirmation | Only authorized neutral booking fields |
| Employee assessment and trial outcome | Restricted feedback | No assessment | Never |
| Incident, reader exposure/history and follow-up | Restricted reviewer evidence | No incident access inferred | Never |

Private logs do not belong in calendar metadata, descriptions, attendee notes or copied invitations. No public release is authorized. Fictional D02 agreement covers exact candidate scheduling message, not publication, private-record transfer or clinical disclosure. Separate actual owner authorization, retention and consent/revocation rules required; missing evidence is not proof of zero visibility. Distinct contexts never inherit recipients or private evidence.

## Model / recipe matrix

| Model | Recipe | Local keys | Reuse and boundary |
|---|---|---|---|
| capability | focused | lab (default) | One multi-role confidential trial coordination context; all three actors with scoped projections |
| capability | review-context | lab (default), review | Same model reused in independent candidate work boundaries; typed references edge may point only to a separately authorized neutral booking/review receipt, not private evidence |

Parameters: organization, territory, language. Example composition.json selects focused using exact pack bytes, fictional archive office; assembly.json additionally selects review-context for independent fictional workshop. Distinct scope keys protect independent organizations; shared blueprint ID is not shared record access. In a real environment the designated confidential review group and owner-administered room/calendar workspace may be distinct World/application contexts. A native World must be admitted by the Worlds owner based on real context and authority boundaries, not automatically built one per role. Multi-role reuse proposals only: W051 administrative assistant for calendar corrections, W052 office receptionist for neutral reception/room communication where materially applicable, W058 team supervisor for neutral briefing coordination; no sibling import, dependency or access grant. Private employee review must not be delegated to those roles. Example neutral receipt linkage would be reviewed by the scheduling owner; no actual receipt or publication claimed.

## Owner bindings

- kOA-Workflow koa-workflow.role-rehearsal: required documentary reference, exact W056/D/M graph and roles; no Studio duplication or adopted native converter.
- Kontexte kontexte.mission-frames: optional existing index frame photo-ou-pas (La photo et le choix — publishing or protecting a creation) as limited analogy for deliberate choice before disclosure. Not an HR mission bank, policy or native mapping; retain frame ID and catalogue file pointer.
- Orgo orgo.operational-work: required handoff proposal after documentary workflow reference. Owner owns cases, tasks and effects. Exact private request, approved scheduling excerpt, room/calendar operation, receipts, identity binding, supported version and adopted contract are unresolved. Both assembly contexts block. No state write.
- Konfid konfid.policy-binding: optional reference for scope, containment, revocation and app-local policy. Branch 08 is not a native universal grant or adopted production transport. Apps must enforce authorization; employee agreement is not an application credential.
- KeyFlow keyflow.parameter-forms: inspected, excluded because a fixed scoped scheduling excerpt and versioned approval are sufficient for this rehearsal. Future local forms require pinned owner definition and explicit grants; no independent form engine.
- Kor/Spaces/Wormhole, Worlds Manager, other ecosystem applications: source places or possible later composition only. No live connector, cross-Universe edge, publication authority, DaaT/IK activation or implicit grant.

REVIEW.md includes source hashes, check evidence and authority gaps. changes.json identifies the prior and revised candidate bytes; maintainer must review any replacement.
