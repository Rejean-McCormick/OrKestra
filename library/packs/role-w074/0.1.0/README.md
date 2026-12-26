# R074 — Transport dispatcher: The return leg of V26

Candidate design only · `role-w074@0.1.0` · W074 source rehearsal. Revised reserved-version candidate, not admitted. All trips, appointments, times, places, bookings, receipts, identities and semantic descriptors are fictional. No real transport, language translation, rendered audio, appointment information, access grant or owner effect.

## Capability and roles

Use this capability when a completed outbound leg must be preserved while a missed return leg is replaced. Bind the delay to the original return, hold one replacement pending the traveller's agreement, confirm it with the carrier and retire the old return with exact receipt. Review the notice for the current booking and reject stale cached versions before acknowledgement. Keep the original outbound receipt and replacement arrival correlated under the original trip. This is a multi-role capability in a bounded collaboration, not a separate native World per dispatcher.

| Local role | Receives / sees | Candidate responsibility | Source and acceptance boundary |
|---|---|---|---|
| transport-dispatcher | Trip legs, outbound receipt, missed return, held option, dated agreement, cancellation, notice acknowledgement and arrival evidence | Links delay to return, presents option, correlates carrier confirmation and cancellation, closes original trip with exact arrival | W074 focal D01/D03/D04/D07; traveller agrees, carrier verifies own booking and cancellation; native owner alone executes |
| carrier-coordinator | Exact return leg and pickup constraints | Holds provisional vehicle/pickup with deadline, confirms accepted replacement and provides cancellation receipt | Authored W074 D02 collaborator; W071 booking-amendment exercise is a verified analogy, not a separate exact carrier-coordinator focal mandate |
| language-liaison | Confirmed pickup door/time, language preference, notice versions and stale cache | Arranges actual language/media review (unavailable here); fixture compares reviewed semantic slots and replaces stale descriptor; asks traveller to replay | Authored W074 D05 and M45 recovery; W030 interpreter is directly relevant analogous V26 stale-audio source, not an automatic qualification or identity |
| traveller | Offered choice, confirmed pickup notice in requested language, own trip | Provides dated option agreement, confirms refreshed pickup and confirms home arrival | Authored W074 D06; W007 patient is a directly related V26 offline pickup analogy, not a medical mandate or actual personal record |

Appointment details are intentionally omitted; only participants arranging the specific trip may receive pickup times, points and language preference. Actual translation, identity, local permissions, carrier operations, receipts and lifecycle authority remain with owners.

## Verified source-to-local decision map

Exact source: `kOA-Workflow_Code_snapshot.zip/data/roles/W074.json` SHA-256 `7bb541eca28d9a748f10d8058dae648951238bc369df4624c0e35c43c7276fca`. The read-only source audit compares actual bytes with pinned records and checks all seven source decisions, pattern IDs, actors, places, guards, prerequisites, exception/recovery, source outcome measure and boundary. Step names are local references, not executable native IDs.

| Decision | Pattern | Actor | Local step | Prerequisites | Source guard / concrete simulated evidence |
|---|---|---|---|---|---|
| D01 | M04 | Transport dispatcher | step-01 | none | true; delay points to open return booking, exact original outbound receipt remains complete |
| D02 | M10 | Carrier coordinator | step-02 | D01 | false; scoped held replacement, different pickup/time, reply deadline and hold owner |
| D03 | M07 | Transport dispatcher | step-03 | D02 | true; dated traveller agreement on exact held pickup before deadline |
| D04 | M43 | Transport dispatcher | step-04 | D03 | true; carrier confirmation, old cancellation receipt, exactly one active replacement and unchanged outbound/other bookings |
| D05 | M24 | Language liaison | step-05 | D04 | true; reviewed fictional semantic descriptors for paired text/audio on exact notice revision, door/time, intended language and booking; actual linguistic/media review unqualified |
| D06 | M37 | Traveller | step-06 | D05 | true; deny stale cached copy, refresh exact descriptor pins, simulated offline semantic readback and dated traveller acknowledgement on same version, door/time |
| D07 | M59 | Transport dispatcher | step-07 | D06 | true; matching fictional arrival receipt and close, preserved outbound plus one completed return |

Source M45 interruption before D06: saved recording still says E2. Compare cached recording to reviewed P2 notice, replace with reviewed copy and ask traveller to replay offline. In this fixture, cached text descriptor at revision 2 with audio descriptor at revision 1 is rejected; both must match the current reviewed notice. D01–D05 remain locally rehearsed, including completed outbound and the single active replacement, while D06/D07 remain blocked. The source graph is sequential; the transfer variant adds a separately held independent trip and preserves it intact.

**Source success measure: Minutes from the missed connection report to the traveller’s confirmation of the replacement pickup.** The endpoint is D06 acknowledgement after simulated offline replay of the corrected notice, not D03 provisional agreement nor D07 arrival. No D06 confirmation means no measured latency; missing D07 does not erase an already recorded D06 acknowledgement. All computed intervals are synthetic, not performance measurements.

## Three populated fictional scenarios

| Scenario | Missed return and held replacement | Stale notice / result | Report → final pickup acknowledgement |
|---|---|---|---:|
| Original V26 (fiction-a) | Apr 12 14:20 report; 15:00 East Pavilion E2 retired, 17:00 West Pavilion O1 held then accepted | Stale E2 audio descriptor denied, reviewed P2 slot metadata for intended Innu-aimun retained; simulated offline confirmation 14:55 and arrival 17:42 | 35 min |
| Transfer ART-17 (fiction-b) | Jun 8 13:05 report for community arts cooperative; 14:00 A2 retired, 16:00 C1 held and accepted; independent ART-18 remains unchanged | Refresh only ART-17 cached descriptors; English intended preference, confirmation 13:47, arrival 16:38 | 42 min |
| Correction VIS-32 (fiction-c) | Sep 3 10:50 report; same B2 door but time changes 11:30 → 13:15 | Cache has current door but obsolete time; deny mixed revision, simulate exact current French-intended semantic slots, acknowledgement 11:31, arrival 13:48 | 41 min |

Fictional dates in 2030; no real sites, routes, appointments, vehicles or people. Original source identifiers V26, E2, O1, P2 and the pickup times are preserved as authored design references. Transfer differs by communal trip organization and independent booking; correction tests a stale *time* despite unchanged door and wrong/mixed version. These adaptations are not verified independent native workflows.

## Offline descriptor fixture, not media

`offline-media-descriptors.json` contains English machine-readable **fictional semantic descriptors**, both text and audio kinds, each with exact notice ID, revision, scope, booking, pickup time/place/door and requested language. Canonical local JSON descriptor SHA-256 pins are checked against the fixture manifest. This file contains no Innu-aimun or French translation, no audio waveform, no speech, no actual language review, and no playback. The source snapshot exposed W074/W030/W007 decision records but no corresponding playable audio asset was found in the Workflow archive. A qualified liaison and owner-approved actual text/audio remain required for native D05/D06 approval.

The local `check_replay.py` reads the descriptors offline from the reserved directory, verifies their exact digest, semantic fields, kind and scoped version, and exercises a simulated replay acknowledgement. Wrong digest, altered fields, stale same-door time, foreign trip, mixed versions or any asserted actual playback/linguistic-review claim are rejected. This concretely checks the metadata/revision boundary but cannot certify language accuracy, comprehension or actual offline audio. No translated content or real review receipt was fabricated.

Run from repository root:

```sh
python library/packs/role-w074/0.1.0/check_replay.py
python library/packs/role-w074/0.1.0/check_evidence.py PATH_TO_EXPANDED_SMARTDUMP.zip
python -m orkestra preview library/packs/role-w074/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w074/0.1.0/assembly.json
```

Inspect initial/evidence/recovery records in replay.json, descriptor pins in offline-media-descriptors.json, and computed blocked/retained steps and metrics in replay-result.json. The checker tests wrong trip/scope/booking, missed-connection mismatch, changed outbound receipt, late/refused agreement, cancelled/duplicated active returns, changed independent booking, stale or altered offline descriptor, wrong acknowledgement/arrival and denied projection. It checks static fictional data only; it is not a general workflow engine, carrier scheduler, translation tool, media player or authorization service.

Authorized reviewers can open actual supplied `kOA-Workflow-Studio.html`, select **100 roles**, search W074, select **Brief** then **Rehearse the interruption**; source docs identify R1 before interrupted decisions. Inspect W030/W007 for source analogies as appropriate. No owner Studio/native scenario execution or media conversion was performed.

## Model and recipe matrix

| Model | Recipe | Candidate boundary |
|---|---|---|
| capability | focused | lab (default): one bounded trip coordination model including dispatcher, carrier, liaison and traveller |
| capability | review-context | lab (default) and partner: independent trip coordination scopes reuse the same complete model; candidate reference to owner-reviewed pickup projection only for participants arranging exact trip |

Both require organization, territory and language. Real carrier retains authoritative bookings, traveller information remains with authorized trip owner, and qualified linguists retain review responsibility. A partner may only receive an explicitly authorized scoped projection. No direct data join, shared private trip registry or cross-Universe native edge. Use a single existing collaboration World where possible; a separate World only if authority/lifecycle warrants it. Propose reuse of W071 load/booking replacement, W030 interpreter stale audio, W007 traveller offline confirmation and W073 shuttle matching as source-verified analogies, with corresponding R candidates subject to review. No sibling pack dependency, import or earlier revised contribution merged.

## Privacy and scoped projection

Source: **Share times, pickup points and language preferences only with the people arranging the trip. Omit appointment details.**

| Restricted owner context | Candidate scoped projection |
|---|---|
| Appointment details (not collected; inert omission placeholder only), traveller contact, traveller reference, outbound receipt, internal trip/return IDs, booking and arrival history, private notice descriptors | Pickup time, pickup place, door and language preference only |
| Independent travel records and foreign scope | No payload without same trip/return identity, exact notice revision/digest, fictional reviewed approval and eligible participant role |

The allowlist is only a static projection for transport dispatcher, carrier coordinator, liaison or traveller arranging the specific trip. Role labels alone do not grant rights. Foreign scope, wrong notice or unknown audience yields null. Denying sharing does not erase a separately valid local trip acknowledgment. No public projection or publication or actual permission. Real owner authorization and policy, no leakage of appointment details, data retention and rights remain to be qualified.

## Owner-capability decisions

| Capability | Decision and gap |
|---|---|
| koa-workflow.role-rehearsal | Required reference, exact W/M source, no replacement Studio |
| kontexte.mission-frames | Optional reference to existing `transport-commande` in pinned frame index, coordination analogy only |
| orgo.operational-work | Required handoff proposal for owner-reviewed trip leg, booking hold/confirmation/cancellation and arrival; no adopted operation/receipt, grants, tenant policy or native state mutation |
| kor.mobile-projection | Optional handoff proposal dependent on Orgo. Owner-filtered offline notice is materially relevant to D03/D05/D06/M45. Capture README describes 0.7 and accepted surface 1.0/1.1/1.2, not a W074 adopted pickup/media contract. No executed projection, actual rendered media or grant |
| keyflow.parameter-forms | Rejected; no independent form engine needed for fixed evidence. Captured local 0.1.0 preview is not an adopted booking or approval contract |

The assembly request pins actual pack, overlay and catalogue bytes, with two independent scopes. Both Orgo handoffs are blocked; optional Kor projection unresolved. No active service, permission, native effect, importability or cross-scope data access. All selected and considered owner archive/member bytes verified; catalogue adoption null and partial capture. Real media, multilingual review, exact supported mode, bilateral owner contracts, authorization, receipt and qualification remain unavailable. No IK profile assumed; DaaT external only, with zero active connections declared in baseline.
