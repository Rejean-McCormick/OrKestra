# R007 — The return shuttle after three

**role-w007@0.1.0 · revised candidate design only · fictional travel coordination**

This capability helps a traveler request a later ride, choose a language and format, obtain a verified itinerary, retain an independent printed backup and find the revised departure and pickup door without a connection. The original W007 exercise describes an Innu patient on trip V26 learning that the three-o'clock shuttle leaves before the visit ends. The traveler chooses Innu-aimun audio and a printed backup. No language is inferred from identity or origin. This is permission- and documentation-oriented rehearsal, not clinical care, a travel booking service, a new offline player, or a separate native World for a patient.

## Role and acceptance boundary

| Local role | Verified workflow references | Sees / receives | Owns or proposes | Acceptance and handoff |
|---|---|---|---|---|
| patient | W007 focal D01/D05/D06 and M45 interruption | Own trip reference, confirmed pickup details, chosen language/format, checked saved audio reference, card | Chooses preferred language and backup; requests later ride; reports actual lookup; refuses or requests correction | Travel coordinator receives request and confirms booking; patient confirms comprehension and offline result, not carrier execution or clinical status |
| travel-coordinator | W007 authored D02/D04 actor; W074 Transport dispatcher **related analogy**, also uses V26 | Necessary trip reference, time, door, language preference, request; current interpreter evidence | Confirms synthetic later seat, creates dated pocket-card reference, resends exact checked copy | Interpreter consumes confirmed itinerary; patient receives current copy and checks it. Only owner/carrier can accept or perform actual booking |
| interpreter | W007 authored D03 actor; W030 Interpreter **verified related exercise** | Only trip reference, exact itinerary revision, time, door and selected language variety | Reviews mock audio representation and flags withdrawn/mismatched material; cannot choose language for patient | Traveler can refuse and verify pickup details; real recording requires authorized language review and qualified owner delivery |

W074 and W030 are separate source exercises related to V26; the former deals with return-leg replacement and preservation of outbound history, the latter with a mismatched saved audio and a verified language review. Their role identities are not automatically equivalent to local actors. There is no separate exact W lead role named Travel coordinator in the observed role list; W074 is a limited closest analogy. No clinical authority, group membership or permission follows from any label. W007 source stations are design references; no HospitalOps, Kor or diK native endpoint is assumed.

## Source-to-local decision coverage

Verified source: kOA-Workflow snapshot, data/roles/W007.json. Native decision IDs are W007 exercise-local refs only, not actual OrKestra steps, domain commands or grants. Source guard means explicit manual confirmation in Workflow Studio. All local steps require specific fictional scoped evidence.

| Source decision | Pattern | Actor | Local step / evidence | Prerequisites | Source guard |
|---|---|---|---|---|---|
| D01 | M01 | Patient | step-01: trip-specific language choice and backup request | none | false; evidence still required |
| D02 | M10 | Travel coordinator | step-02: confirmed booking reference, itinerary revision, time, door | D01 | true; coordinator's fictional confirmation |
| D03 | M24 | Interpreter | step-03: checked audio **metadata** file, exact bytes digest, current itinerary, language | D02 | true; review marker, not proof of linguistic quality |
| D04 | M22 | Travel coordinator | step-04: dated pocket-card mock metadata, exact bytes digest, current itinerary | D02 | false; dated current card evidence |
| D05 | M37 | Patient | step-05: patient identifies matching time and door, current media/card refs and accepted language | D03, D04 | true; explicit patient confirmation |
| D06 | M54 | Patient | step-06: synthetic offline-only attempt trace and first correct response time | D05 | true; checked fixture result, no actual playback |
| Exception before D05 | M45 | Patient | interruption, held evidence, resend receipt, saved copy, recovery trace | D03, D04 | requires scoped current reference and recheck |

Original exception: phone still plays first recording. Source recovery: compare saved trip reference with the revised card, ask coordinator to resend the checked recording, try offline again. D03 and D04 are separate branches. For stale/missing local copy, both completed branches remain current; only D05/D06 are blocked. For a refused recording, its earlier completion remains history; D03 loses current status, D04 remains current, and D05/D06 are blocked. No forced language substitution or silent reassignment.

Kontexte frame `transport-commande` is a verified existing index entry (also referenced by `pique-nique-des-saisons.json`). It is an optional design analogy for resource/route coordination in the community variant, not a new or adopted mission. W030 and W074 both describe a fictional 17:00 pickup at West door O1 for V26; the R007 original fixture chooses the compatible synthetic 17:00 / West Pavilion O1 details, not a claim that W007 itself supplies them or any real schedule.

## Concrete fictional scenarios

Each record, time and route in this pack is fictional. No person, appointment, carrier, identity credential, actual clinical fact, or actual audio translation is present.

| Scenario and scope | Initial / revised departure | Failure and recovery | Expected first correct offline lookup |
|---|---|---|---:|
| original / fiction-v26-a | 15:00 / 17:00, East Pavilion E2 → West Pavilion O1; Innu-aimun, pocket card | Stale saved rev 1; keep booking rev 2 and both current audio/card branches; resend checked exact bytes and retry offline | 12.5 synthetic seconds |
| transfer / fiction-recreation-b | 16:10 / 18:20, Hall A → Hall R; English, large-print card | Community-event return instead of care; only online pointer exists, no local media; keep valid paper and booking, explicitly save checked copy before offline test | 8.3 synthetic seconds |
| correction / fiction-trip-c | 14:00 / 16:40, Door C1 → Door C4; French, pocket card | Patient refuses mismatched language; withdraw formerly checked evidence while retaining correct card and booking; fresh audio artifact rev 2, new interpreter review, explicit patient recheck; no default English substitution | 18.6 synthetic seconds |

**Source success measure:** Time the patient’s first successful lookup of the new door and departure without a connection.

The values above are fixture expectations computed from invented integer millisecond event traces, not stopwatch readings, user research, actual language comprehension, clinical evidence or a real-world performance benchmark. The timer starts at the post-recovery offline-only test, not at initial booking, resend or interpreter work. An incorrect recollection, stale or unsaved reference cannot succeed; a connected event invalidates the offline-only run and requires a new trial. Missing offline media is unavailable evidence; a stale time/door or refused language is incompatible evidence. We do not report a successful lookup while a required checkpoint is blocked.

The files in `fixtures/` are local mock media manifests and dated machine-readable card records. Their raw bytes are pinned individually. Mock audio manifests contain **metadata only**, not sound files or Innu-aimun/French/English voice or translations. Metadata can demonstrate revision/scope/format agreement but cannot establish linguistic accuracy, real audio quality, or listening accessibility. A real recording would need an authorized interpreter (including the traveler's chosen variety), exact owner-controlled audio byte pin, validated printed backup, accessible delivery and an actual device/offline test. No such work is represented as completed here.

### Reproduce the local rehearsal

From repository root:

```sh
python library/packs/role-w007/0.1.0/check_replay.py
python -m orkestra validate
python -m orkestra preview library/packs/role-w007/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w007/0.1.0/assembly.json
python -m unittest discover -s tests -v
node --test tests/launchpad.test.js
```

Read replay.json in order: initial preferences and prior booking; source-to-local map; step-specific evidence before interruption; observed failure, historical/current/blocked sets; exact resend receipt; revised evidence; offline-only recorded attempts; expected final result. In the refusal case, compare the initially checked manifest, the distinct wrong-language manifest representing the reported refusal, and the new rechecked manifest; the card digest is unchanged. A previous check is not proof of spoken content: the refusal withdraws D03 until fresh review. `check_replay.py` is the inherited test entry point, strengthened into a manually invoked checker for these bounded records. It checks raw local file hash, exact scope/trip/itinerary and artifact revision, language choice, independent dependencies, designated fictional principal, guard checks, exact resend evidence and computed timing. It is not a general workflow engine, actual player, media renderer, clinical system or authorization mechanism. Network access is not used.

For qualified native-owner review only, the Workflow snapshot includes `kOA-Workflow-Studio.html`, `docs/studio.md` and `docs/contract.md`. Open the self-contained Studio offline, choose **100 roles**, select W007, inspect Brief, then **Rehearse the interruption** (R1). Record fictional evidence with the displayed actor and required guard confirmation; inspect Layout and History for D03/D04 and D05. The owner documents CLI plan/session support for role exercises. No Studio session/import or owner test was executed for this candidate; replay.json is not a native owner session format.

## Model and recipe matrix

| Model | Recipe | Candidate World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | One travel coordination context with patient, travel coordinator and interpreter; no World per person |
| capability | review-context | lab (default), review | Independent local instances, each with its own trip data. A reference relation proposes only a possible minimal approved status receipt, not actual access to another trip |

Each recipe uses organization, territory and language parameters. Assembly demonstrates the same immutable design bytes for fictional clinic-related trip and unrelated recreation travel team, distinct context keys, independent parameters, no cross-scope access and required native delivery blocked. The organization-level language parameter is presentation context only; the patient's language choice in each trip must be explicit. In a real deployment, owner-approved context identity, data/lifecycle and authorization boundaries govern whether separate Worlds are appropriate. Do not separate a person's interactions into a patient-only World merely by role or merge private contexts based on the same trip label.

Proposed reuse (not dependencies): role-w030 for interpreter correction/linguistic review, role-w074 for return-leg coordination, R003 only where separately consented family assistance is relevant, starter-personal/personal-followup for a status pointer in an authorized personal context. R003's prior revised candidate is not installed or presumed admitted. E038/E018 integration may inspect these references only after independent review. Owners decide actual itinerary/card delivery and receipt; no cross-Universe native relationship or publication implied.

## Privacy projection

| Data | Traveler | Travel coordinator | Interpreter | Independent review / public |
|---|---|---|---|---|
| Exact scoped trip reference, revision, departure, door | Own trip | Assigned trip only | Assigned trip only, for review | None |
| Chosen language and paper format | Own preference | Necessary travel coordination | Chosen audio language only; no backup format required | None |
| Booking/evidence details, saved copy references and refusal history | Own necessary evidence | Minimum to arrange/resend | Minimum to review/replace | No default access |
| Identity inference, appointment details, clinical material, visit purpose | Not included in itinerary or recording | Not projected | Not projected | None |

Two synthetic exclusion canaries stand in for prohibited fields; they are **not clinical information**. The fixture projector requires the explicitly assigned fictional principal plus exact scope/trip/revision and a local enabled allowlist. A translated role label alone, stale revision, unassigned actor, other trip/context, forged scope or widened grant returns no fields (not even metadata). A revoked synthetic grant returns no fields. No public release is authorized. Real cached material requires app-local authorization, privacy and retention policy, media integrity and expiry/revocation semantics, not merely a cached file or reference. The receipt here is fictional and cannot grant a real permission or prove actual delivery.

## Owner selection and authority gaps

| Capability | Selection | Reason / unresolved issue |
|---|---|---|
| koa-workflow.role-rehearsal | required reference | Pin W007 route and W030/W074 evidence; no Studio replacement, native conversion or accepted owner session |
| kontexte.mission-frames | optional reference | Existing transport-commande analogy; no adopted mission |
| keyflow.parameter-forms | optional reference | Potential local multilingual preference-form preview using existing definitions; no actual submission, print, offline audio or form generation contract assumed |
| konfid.policy-binding | required reference | App-local scoped access authority; production bridge decision not adopted; no permission granted |
| kor.mobile-projection | required handoff proposal | Directly relevant to source's saved audio and offline trip view; owner-filtered navigation/content remains Kor/domain owner responsibility. Exact native content profile, retention/revocation, language evidence, grants and receipts unresolved |
| diK | not selected | Source station is retained but lexical identity evidence is not proof of Innu-aimun translation, audio production or a supported workflow adapter; linguistic owner review required if used |
| Klinik / Pathos | not selected | Neither clinical reasoning nor pathology knowledge is useful to a travel itinerary. Captured engineering/private evidence only; explicitly excluded from these artifacts and assembly |
| Orgo/HospitalOps or other transport domain owner | not selected | Real booking and travel-team authority must be resolved with actual owner; no current owner contract evidenced for this specific V26 proposal |

Kor snapshot README describes owner-filtered surfaces and revision-aware/offline Android storage; this is evidence of the product responsibility, not proof of an approved itinerary adapter or playback feature for this exact capability. KeyFlow's captured form preview is local and experimental, not a printed-card publication API. No new implementation of either was introduced. DaaT and IK are not connected.

See REVIEW.md, source-verification.json and test-results.json for byte-level provenance, tests, limits and digest changes.
