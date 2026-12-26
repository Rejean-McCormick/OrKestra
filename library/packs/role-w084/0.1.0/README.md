# R084 · Artist — consent-bound context restoration

**Pack:** role-w084@0.1.0 · **Status:** revised design candidate only. All participants, excerpts, labels, media references, words, credits, venues and viewer events are fictional. No footage, image or audio is supplied, generated, rendered or published.

A seven-second clip starts as an officer introduces a dance. The artist's request for that introduction falls just before the cut. The capability restores the missing exchange in its original sequence, makes attribution readable, records approval of one exact cut and venue, and keeps the full recording with its contributor. It supports a coherent creative review team without becoming a media editor, footage archive, generation system or publication authority.

## Actors and scope

| Role | Verified source relation | Sees / receives | Owns, proposes or accepts in the rehearsal |
|---|---|---|---|
| Artist | W084 focal D01/D03/D05 | Short clip, context request, restricted preview and exact credit/venue scope | Proposes missing request, specifies credit and permitted excerpt range/venue, reviews or refuses exact corrected cut. Does not grant rights in contributor recording or anyone else's participation. |
| Videographer / recording contributor | W084 D02 actor; W081 journalist/source-custody analogy, not exact standalone videographer W role | Full source under contributor review authority; clip first-frame reference and exact timeline | Matches short start to preceding request, provides limited continuous excerpt reference; independently accepts or refuses exact cut and venue; retains full source. |
| Video editor | W084 D04/D06 and M24 recovery actor; W082 editorial correction analogue | Authorized excerpt reference, scoped credit/venue and exact approval records | Proposes numbered edit and corrected captions; verifies separate artist and contributor agreement before candidate release; no real publication. |
| Introducer | W084 party in source exchange, not decision actor; W085 event-coordinator analogy only | Own participation in introduction | Real participant rights require separate owner review; introducing a work is not permission to reuse it or attribute proposal to introducer. |
| Venue reviewer | W082 editorial and W085 venue analogue; not an exact native publication role or grant | Approved excerpt reference, exact cut/credit/venue scope only | Checks venue release reference and refusal state; actual venue application retains independent authorization, publication and receipt. |

Source W081/W082/W085 analogies are verified references, not adopted identities. W084 source place labels (e.g. Kreative, Kor and Konnaxion) remain documentary context; no native adapter or portal invented. No earlier revised pack is imported as a dependency.

## Native-to-local mapping

Source: kOA-Workflow_Code_snapshot.zip/data/roles/W084.json, SHA-256 3d95c3bd4ac200f8eb8a9b4d41273ed14d47ecd21df54e72f265813d0e07c575. Source decision IDs remain reference keys; local step IDs are not native decision IDs.

| Native decision | Pattern | Actor | Local step and fixture evidence | Prerequisites | Source guard / local review |
|---|---|---|---|---|---|
| D01 | M46 | Artist | step-01 context_request, short_clip | none | false; exact seven-second clip reference and missing request |
| D02 | M38 | Videographer | step-02 source_match and recording | D01 | true; symbolic first-frame reference and contiguous source interval |
| D03 | M03 | Artist | step-03 credit_scope | D01 | false; exact credit, one proposed venue, allowed interval, no wider rights |
| D04 | M20 | Video editor | step-04 preview_v1, recovery, preview_v2 | D02, D03 | false; numbered preview, source sequence and credit; do not skip artist review |
| D05 | M07 | Artist | step-05 refusal and artist_consent | D04 | true; new exact cut digest, wording, credit, interval and venue |
| D06 | M48 | Video editor | step-06 contributor_permission, release_preview, viewer_trace | D05 | true; independent contributor verification, exact candidate, correct context link and credit; no native publication |
| Before D05 | M24 | Video editor | defect + recovery + new preview_v2 | D02/D03 independent | Split subtitle lines, separate speaker/caption/credit boxes and re-review new cut; source and credit work retained |

Source measure: **Seconds a viewer needs to find who proposed the introduction when starting from the short clip.** The local fixture computes seconds between a synthetic open-short event and an identify-requester event after following the context reference and reaching the request cue. It verifies the visible speaker and credit, exact words and cue playback position. This is timing arithmetic over explicitly invented viewer traces, not observation of actual viewers or a usability benchmark.

## Rehearse the original and two variants

| Scenario | Trigger and interruption | Retained before D05 | Recovery and scope | Fixture findability |
|---|---|---|---|---:|
| Original dance (fiction-a) | Seven-second intro cut spans source 7000–14000 ms; request at 4000–7000 ms omitted. First preview reinstates context but subtitle covers speaker label. | D01, D02, D03 and initial D04 preview; D05–D06 held | Split caption into short lines and move below speaker/credit boxes; submit revision 2 for artist and contributor review. Exact agreed exchange spans 4000–14000 ms in the fictional community-screen venue only. | 3.0 s |
| Gallery guide (fiction-b) | 14000–21000 ms facilitator introduction excludes artist's 10000–14000 ms request. Earlier preview includes unrelated setup conversation. | D01, D02, D03; out-of-scope D04 cut held | New preview trims all pre-request content, only 10000–21000 ms, exact gallery-guide venue. Never release setup/tail. | 4.5 s |
| Performance recap/refusal (fiction-c) | 9000–16000 ms clip omits 6000–9000 ms request; proposed sponsor repost conflicts with original recap-only credit/scope. | D01, D02, D03; invalid venue draft held; artist refusal retained | Revised exact 6000–16000 ms cut targets recap only; artist agrees to version 2, contributor separately agrees to same cut and venue. Sponsor reuse remains refused. | 5.0 s |

Variants are fictional pattern adaptations, not original upstream workflows. Source timeline comprises four contiguous fictional segments: restricted setup, request, introduction, restricted tail. Short clip is seven seconds starting exactly at introduction's symbolic first frame; comparison verifies invented first-frame token and interval, not physical camera footage. Cue geometry uses normalized 100×100 rectangles and relative cut time, with up to two short lines (maximum 24 characters per line), matched words, continuous cue intervals, distinct speaker label and credit boxes. A diagrammed overlap is rejected. This tests a structured layout premise, not actual rendered video readability, captions for disability access or media editing.

Before recovery, no release-shaped candidate appears. D02 source match and D03 credit proposals are independent branches: checker separately mutates each to confirm the other is retained. A preview can exist without consent. Original cut, refusal, revised cut and two separately scoped agreement records are versioned; artist's signature-like fixture token does not authenticate a person or permit broader reuse. Introducing participant's other rights are not established by exchange. In real work, identify and independently verify all rights holders, including participant, music, venue and other recording rights as applicable; absence of evidence is unresolved, not permission.

## Model / recipe matrix

| Model | Work boundary | Recipe/local world key |
|---|---|---|
| capability | Artist, videographer/contributor, editor, introducer and venue collaborator; source stays with contributor | focused / lab (default); review-context / lab (default) |
| release-review | Independent venue reviewer; only exact approved excerpt reference and credit, no full source | review-context / review (references lab) |

Both recipes use organization, territory and language parameters. Richer recipe adds a distinct venue lifecycle, not another copy of the editing team. Its wrong-venue-reference scenario rejects a copied approval targeting an unapproved venue and accepts only a matching scoped fiction-only reference to current excerpt digest, credit and venue. Even that is only a candidate review. A real World is justified by independent rights/lifecycle, not one role. Typed references relation proposes an owner-reviewed authorized excerpt reference, not a native cross-Universe edge or grant. Configured language is display-only; rewriting/translating spoken wording, credits or subtitles needs separate review, not automatically inherited approval.

Possible reviewed reuse: R081 journalist (source versus claim and agreed evidence), R082 news editor (versioned editorial correction), R083 reader/witness (private account and refused sharing), R085 event coordinator (venue scope), cultural/media environment recipes. No sibling runtime dependency or admitted version assumed.

## Privacy projection and source rights

| Restricted to creator/contributor review space | Allowed public candidate shape after exact fixture review |
|---|---|
| Full recording, private setup/tail transcript markers, source descriptor/hash, unapproved draft, artist and contributor agreement/refusal records, private metadata | Existing short-reference link; agreed cut reference and revision; exact cut duration; agreed credit and single venue; two authorized cue descriptors with request/introduction text |
| Contributor identity/contact and rights records | Only explicit agreed fictional credit, not private permissions or contributor metadata |
| Prior version, alternate venue, additional footage or altered subtitle | No release scope inferred; must repeat exact cut/venue artist and contributor review |

Fixture contains descriptors only, not media bytes or private personal data. No downloaded image, asset, generated visual, audio or actual clip/source content included. Full source remains in fictional contributor review space. Synthetic candidate public object contains only exact allowlisted excerpt descriptor/credit/venue; no private recording locator, unapproved segments, original media or consent record.

## Owner selection and boundaries

| Capability | Selection | Reason and unresolved contract |
|---|---|---|
| koa-workflow.role-rehearsal | Required reference for both models | Exact W084 route and pattern/guard evidence. Native Studio remains owner-native; no adopted session adapter. |
| kontexte.mission-frames | Optional reference | photo-ou-pas frame verified in index; pedagogical creation-sharing analogy only. |
| mediatheque.evidence-custody | Required handoff proposal for both models | Additional catalogue capability materially relevant to approved excerpt provenance and representation receipt. Real instance would retain only permitted references/representations with owner-approved contract; contributor keeps original. No custody grant, actual accepted receipt, native IK adoption or transfer. |
| iconik.visual-assets | Omitted | Snapshot concerns still visual import/generation, approval and connector export, not timeline editing or contributor footage rights. No approved still asset required, no paid generation or provider call. |
| kolor.role-illustrations | Omitted | Pose sheets and derived role artwork unnecessary; source rights cannot be inferred. |
| karacter.fictional-characters | Omitted | No actor simulation by personality, real traits or character canon needed. |
| khorus.vocal-learning | Omitted | Vocal exercise/prototype not a clip consent or audio editing engine. No song, voice recording, microphone, scoring or server use. |

All six specified owner archives and their catalogue evidence files verified; additional Médiathèque owner archive and contract pointers verified. Source-verification.json records exact bytes and relevant supplemental paths. Source Kreative labels are not an adopted capability in frozen catalogue, so no native editing profile claimed. Original required Iconik proposal replaced by material custody proposal for authorized representation only. Both assembly scopes remain blocked by required unresolved handoffs, including richer independent venue custody proposal. Actual release and participant rights, contributor approval, review/rendering and owner receipt are separate gates. No external effects.

## Reproduce local checks

From repository root:

    python library/packs/role-w084/0.1.0/check_replay.py
    python -m orkestra preview library/packs/role-w084/0.1.0/composition.json
    python -m orkestra assembly library/packs/role-w084/0.1.0/assembly.json

The checkpoint's generic checker is strengthened as a fixed fixture assertion script, not executable pack runtime or media engine. Maintainer must inspect it before executing. It compares synthetic timeline descriptors, exact scoped consent and projection, normalized boxes, timestamps and candidate references. No actual link resolution, original-frame match, rendered caption inspection or viewer observation occurred. If separately authorized, inspect owner Workflow Studio 1.2.1 offline: open local kOA-Workflow-Studio.html, select 100 roles → W084 → Brief → Rehearse the interruption, inspect history/layout and M24 recovery. Source docs/contract.md and docs/studio.md describe that workflow. Native owner tools not executed; these JSON fixtures are not claimed Studio-compatible native sessions.

See REVIEW.md, checkpoint-digests.json, source-verification.json and test-results.json for exact hashes, tested scope and unresolved qualifications.
