# R030 · Interpreter — The voice still says East

`role-w030@0.1.0` · revised candidate design only. A local documentation and rehearsal capability, not a standalone native World, speech engine, dictionary, clinical service, trip planner or owner workflow.

## Capability and source roles

The interpreter catches a discrepancy between the local way of describing a landmark and wording on a map. The work item is an exact scoped itinerary revision and its preferred-language audio counterpart, not the traveller or trip purpose.

| Role | Sees / receives | Owns or proposes in this fictional lab | Review / acceptance boundary | Verified references |
|---|---|---|---|---|
| Interpreter | Stale and current itinerary, traveller-selected landmark/variety, review receipt | Flags stale audio; proposes revised recording; compares saved track; facilitates teach-back | Independent language reviewer reviews exact draft; traveller supplies actual understanding in a qualified exercise. No carrier, linguistic canon or release authority. | W030 focal; W007 Interpreter actor (D03) |
| Travel coordinator | Dated carrier reply and trip code only | Confirms fictional departure and door; owns local evidence of confirmation, not actual carrier booking | Interpreter uses confirmed fields; any booking or update remains with responsible carrier/owner | W030 D02; W007 exact Travel coordinator actor D02/D04 |
| Traveller | Revised directions, preferred language/format, reviewed track and printed backup | Expresses or declines language/landmark choice; identifies pickup point and requests help | Traveller's response is not approval of a booking or translation; never infer preference | W030 D03; W007 Patient focal is a travel-context analogy, not an identical role ID or mandate |
| Language reviewer | Current draft, printed itinerary and minimum preference | Independent full-field comparison, explicit refusal or fixture review of exact revision | Can refuse draft; real linguistic competence, consent, owner review and publication policy remain unresolved | W030 D05 exact authored actor, no separate focal W ID asserted |

W030 authored source stations: Kor Trip V26/Audio review; HospitalOps V26/Carrier reply; Kor V26/Listening preferences; Kor Itinerary P2/Audio draft; Orgo Language review/P2; Kor V26/Saved itinerary. They are source-native labels, not adopted ports. W007 additional verified references are analogies only; no sibling pack selected or imported.

## Source coverage

| Native decision | Pattern | Actor | Local step / evidence suffix | Source prerequisite | Source guard and review |
|---|---|---|---|---|---|
| D01 | M40 | Interpreter | step-01 / flag | — | false; exact stale flagged track required |
| D02 | M38 | Travel coordinator | step-02 / carrier | D01 | true; scoped dated fictional carrier reply matched to printed P2 |
| D03 | M01 | Traveller | step-03 / preference-current | D01 | false; voluntary preference; independent of carrier reply |
| D04 | M24 | Interpreter | step-04 / audio-current | D02, D03 | false; current print and preference pins, semantic fields and test WAV |
| D05 | M33 | Language reviewer | step-05 / review-current | D04 | true; independent exact draft comparison, all four fields |
| D06 | M37 | Interpreter | step-06 / offline-check | D05 | true; unique reviewed cached track, exact teach-back event, offline |
| R1 before D06 (source exception) | M04 | Interpreter | cache-before / cache-recovery / cache-after | D05 | hold D06 on duplicate display title; match revision, digest, duration, retain D01–D05 |

All IDs above map source decisions/patterns, not native IDs assigned to local operations. A true source guard is a review checkpoint, never an actual permission; a false guard still needs evidence. Source-verified W030 file digest and catalogue file-byte evidence are in `source-verification.json`. Source exception: replace stale local copy and repeat check without a connection; saved track matches reviewed P2 revision.

## Three fictional scenarios

| Scenario / scope | Trigger and exception | Recovery / resulting pickup | Simulated replays / help requests |
|---|---|---|---|
| original / fiction-transit-a | V26 audio says East; dated print P2 now says West door O1, 17:00. Two tracks carry P2 title. | Compare both tracks' distinct revisions/durations/digests; only reviewed P2 remains active; archived stale fixture remains; D01–D05 retained. West door O1, 17:00, MOCK-BLUE-SIGN. | 2 / 1 |
| transfer / fiction-community-b | Library outreach shuttle C14 moves to Library door B 14:15; proposed colour-only landmark refused. | Keep D01 and independently confirmed D02; obtain voluntary preference (plain-language English, tactile post); draft, review and verify offline. MOCK-TACTILE-POST. | 1 / 0 |
| correction / fiction-transit-c | Separate V26/P2 reuses display IDs; confirmed time 18:10 while draft says 17:00. Explicit reviewer refusal. | Retain D01–D03, invalidate provisional D04 and hold D05/D06. Redraft, new independent review and offline response. West door O1, 18:10, MOCK-ROUND-POST. | 3 / 2 |

**Source success measure:** Count replays and requests for help before the traveller can identify the revised pickup point. Counts are calculated from explicit fictional event sequences ending at first correct door, time and landmark. They are not observed human performance, elapsed time, real accessibility testing or evidence of linguistic quality.

### Local inspection

From repository root run:

```sh
python library/packs/role-w030/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w030/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w030/0.1.0/assembly.json
```

Inspect `replay.json`: per-step exact raw byte pins, scoped actor principals, prerequisites, guard mapping, exception held/retained/invalidated sets, and measurement expectations. In `fixtures/`, review the carrier and preference, printed projection, each track manifest, WAV bytes, independent refusal/review, cache manifests and hypothetical traveller responses. The Python inspector validates WAV frame length, exact media digest and unique active track, closed semantic fields and scope, and computes the counts. It is not a device cache manager, native executor, real audio playback test or authorization service. The test-only semantic mutation port makes negative tests independent of hash failures.

**Audio limitation:** Each WAV is a short locally generated nonlinguistic test tone. It intentionally contains no voice, translation, culturally specific wording or actual directions. Metadata models the intended fields and a fictitious requested language variety; no Innu-aimun realization, linguistic review or human offline identification is claimed. The correct speech audio is unavailable and requires appropriately authorized speakers, language resources, rights and independent reviewer qualification. To review the byte/duration mechanism manually one may open the fixture WAV offline; it is not guidance and cannot teach the traveller the pickup. Never replace a reviewed recording in a real device from this lab.

For native source inspection, use the supplied kOA-Workflow owner's `kOA-Workflow-Studio.html` locally: choose **100 roles**, search W030, select Brief, rehearse ordinary route then **Rehearse the interruption** before D06. The authored R1 is distinct from local proof records. Conversion, invocation and native replay have not been qualified or executed; no adapter is included.

## Model and recipes

| Model | Recipe | Candidate World keys | Scope |
|---|---|---|---|
| capability | focused | lab (default) | Four roles, one bounded lab, own carrier/preference/audio/review evidence |
| capability | review-context | lab (default), review | Independent instances, candidate reference to minimum separately authorized review-status receipt only |

The requests supply organization, territory and language; the language parameter controls composition context, not proof of an adopted language profile. Two contexts reuse the same exact pack and binding pins with distinct scoped principals and no shared private state. The correction uses the same trip/itinerary display IDs as the original but is a different scope. A genuine trip Work World could compose a reviewed W007 travel-access capability and this language-review capability, with a narrowly scoped itinerary proposal and separately owner-approved receipt. Kontexte's existing `itineraire-sur` frame is an optional route clarity analogy, not a created mission. More complex language-review, coordination or accessibility models may be proposed later. No actual dependency, native import, booking, publication, cross-Universe edge or authority is created.

## Privacy projection

| Record / field | Fixture recipient or boundary |
|---|---|
| Trip purpose, personal identity, clinical reason, itinerary history | Private scoped context; trip purpose and identity only as withheld fictional markers; never in print or audio. No clinical record collected. |
| Traveller preference, language variety, chosen landmark | Minimum local interpreter and reviewer task scope; traveller explicitly chooses; no inference, reusable identity or canon entry. |
| Door, departure, chosen simulated landmark, selected variety | Closed intended traveller-only projection (exact scoped principal plus test grant); never published. The actual tone contains no semantic fields. |
| Carrier reply, comparison, full draft, WAV/digest, cache and event log | Scoped evidence for responsible collaborators only; no cross-context reads. |
| Cross-context/public projection | Empty by default, including same role name, reused codes, missing grant and foreign scope. Only a future separately authorized minimum review-status receipt could cross an owner-reviewed reference. |

No actual publication approval, patient record, transport confirmation, device change or grant. Role labels, language and matching digests confer no authority.

## Selected owner boundaries

| Binding | Need / mode | Evidence and unresolved boundary |
|---|---|---|
| koa-workflow.role-rehearsal | required reference | W/M graph and owner Studio; not Orgo execution or native permission |
| kontexte.mission-frames | optional reference | `itineraire-sur` analogy; frames are ideas, not operational Worlds |
| konfid.policy-binding | required reference | Owner-local rights; Branch 08 transport mismatch and policy adapter decision unresolved. No global grants. |
| semantik-architect.language-realization | required handoff proposal | For planned owner-mediated faithful realization, the exact supported CommunicationRequest/profile/runtime and rights must be reviewed. No evidence of qualified requested Innu-aimun variety, speech output or adopted connector. Human interpretation may be an independent alternative, not a fabricated successful native handoff. |
| sentient.semantic-candidate | optional reference | Potential understanding of landmark wording, candidate only; no automatic normalization, canon or dictionary. Existing target not end-to-end qualified. |
| dik.lexical-alignment | optional reference | Potential lexical evidence alignment, no identity merge/exact match or reused lexicon rights; proposed contracts not ratified by this pack. |

No gratuitous coupling to a clinical application, voice synthesis engine, shared bus or native workflow engine. Source stations Kor, HospitalOps and Orgo are deliberately not connected: matching native owner interface, policy, version and receipts not established and not needed for local fixture inspection. Both assembly contexts must stay blocked on the required handoff. DaaT remains external, no active connections; IK not adopted here. See REVIEW.md for test and digest evidence.
