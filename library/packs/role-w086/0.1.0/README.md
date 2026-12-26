# R086 — Spectator: A duet in the background

Version 0.1.0; candidate_design_only. A reusable role laboratory for consent-scoped offers of excerpts to an archive or local reading room. All events, timecodes, grantor labels, permissions and traces are fictional. This pack does not contain, decode, transport, generate or publish any media. It provides executable checks of synthetic interval and projection evidence, not a video editor, player, access-control engine, archival runtime or permission authority.

## Roles, custody and acceptance

The spectator sees their own original, knows the boundary between acts, owns the private offer and proposed time marks, receives a scoped permissions answer and prepares a standalone candidate excerpt and card. The spectator can withdraw their offer or keep the original private; only the archive instance owner accepts the offered bytes under an actual contract. The spectator cannot approve another contributor's permission. The archivist reviews both scopes and recorded media boundaries and proposes a specific visitor display, not an unrestricted public publication.

| Local role | Verified W references and caveats | Functional contribution and accepting boundary |
|---|---|---|
| Spectator | W086 exact focal actor | D01/D02/D04 and M14 recovery; retains original and offers only a versioned candidate excerpt. Archivist receives the scoped offer. |
| Archivist | W086 exact source actor; W087 Librarian adjacent analogy, not an archivist credential | D03/D05/D06; requests permission answer, rechecks current grants, reviews both channels and sends station proposal to archive owner. |
| Permissions lead | W086 D03 collaborating post explicitly named; W085 Event coordinator analogy | Supplies written answer for specific act, station and permission interval; archive verifies actual authority and all contributors. No separate upstream D ID fabricated. |
| Contributor | W084 Artist analogy; W086 mentions contributors' permissions but has no individual contributor role ID | Retains consent decision; permissions lead/archivist must verify actual contributor rights. No implicit representative mandate. |
| Visitor | W086 source outcome explicitly concerns visitor; W087 library-context analogy | Receives authorized reading-room playback only; cannot navigate to the full original. |
| Station-review archivist and visitor | W086 and W087 | Separate local review checks scoped receipt and public-index fields; no cross-context grant. |

An authenticated owner must decide authority, contributor consent, custody, revocation, retention, visitor access and display. Role titles, translations and source hashes confer none of these.

## Model and recipe matrix

| Recipe | Local models | Default | Use |
|---|---|---|---|
| focused | capability | lab | Spectator, archivist, permissions lead, contributor and visitor cooperate on one rehearsal. |
| review-context | capability + station-review | lab | Independent archive station/index review consumes only a separately authorized excerpt reference, title/date and opaque same-station receipt. |

Both take organization, territory and language; stable English IDs survive localization, not grants. The lab is a reusable model, not a native one-role World. An archive organization could compose it with an owner-controlled preservation World and an independently governed reading-room access World, or a museum could reuse the recipe with a separate local collection, no shared permissions or asset paths. Candidate references: R084 performer consent, R085 event coordination, R087 library context, R083 witness privacy. No sibling import, execution, admission or assumed completion. Any future reference between Worlds remains a candidate only, subject to Worlds/runtime owner and local authorization.

## Exact W086 source coverage

Source: kOA-Workflow_Code_snapshot.zip / data/roles/W086.json, version 1.2.1, SHA-256 8eeefd693e4d297d41e16950bec8396b02700140a0fff76a2b0dbcba21332c71. Original D/M IDs are mapped, not reused as local native decision identifiers.

| Source | Pattern | Actor | Local step / fixture | Source guard / local evidence check |
|---|---|---|---|---|
| D01 | M03 | Spectator | step-01 | false; act title, date, one station, recording offer and adjacent material, spectator scope |
| D02 | M17 | Spectator | step-02 | false; interval and adjacent-media note; original retained by spectator |
| D03 | M28 | Archivist | step-03 | true; written current lead answer, exact scope/station/contributor, both channels |
| D04 | M20 | Spectator | step-04 | false; intersection of time marks and both permissions, independent excerpt, separate title/date, no source link |
| D05 | M32 | Archivist | step-05 | true; both grants and export ref current, signed-in-fixture review, audio and video inspected, zero outside interval |
| D06 | M49 | Archivist | step-06 | true; exact station, matching visitor-only trace, public index title/date only |
| M14 before D05 | M14 | Spectator | interruption/replacements | Source next-act suggestion; independent export and end check, no suggestion. |

D02 and D03 can complete independently after D01; D04 needs both. D05 waits for current D04 evidence, D06 waits for D05. On the original interruption, the old excerpt's recorded proposal remains history, but D04's evidence is held; D01/D02/D03 remain complete. In the permission-revision case D03 and its dependent D04/D05/D06 are held while D02 remains complete. Source guard=false still requires evidence and owner permission before effects. All variant mappings are intentional, source-pattern analogies, not native W conversions. Kontexte photo-ou-pas is verified in the neutral frame index (existing photo/disclosure choice theme); no new mission or deployed World is claimed.

## Synthetic replay cases

| Scenario | Concrete trigger | Recovery and outcome | Out-of-interval diagnostic before / after |
|---|---|---|---:|
| original | Fictional puppet bow at 6,000–14,000 ms; next duet and crowd suggested by player after bow | Standalone version 2; both channels stop at 14,000 ms with no suggestion; title/date card; full source private | 2.5 s / 0 s |
| transfer | Museum oral history 9,000–21,000 ms; follow-up voice persists 1,250 ms after agreed end | Trim and inspect both streams; separate museum desk and permissions; adjacent private voice not audible | 1.25 s / 0 s |
| correction | Dance exhibit 12,000–20,000 ms originally proposed; contributor narrows consent to 14,000–18,000 ms | Hold old grant/export, retain D02 notes, accept only current fictional grant and new four-second standalone trace | 4 s / 0 s |
| station-only | A different room's receipt and obsolete excerpt reference appear in a separate review context | Reject it; compare exact scope, station, export revision, index allowlist | No playback requested; receipt check only |

The exact source success measure is **Seconds of material outside the agreed interval that a visitor can see or hear in the reading room.** Time is in integer milliseconds with half-open intervals [start, end); for each synthetic segment, map presentation-time to source-time at unit speed. Compare against the intersection of spectator offer, time marks and current lead answer. Count the union of unauthorized presentation intervals across audio and video, so simultaneous leakage counts once. Unknown recording IDs count as unauthorized. Missing/invalid trace cannot establish zero; a clipped audio or video channel alone is insufficient. The local checker requires exact coverage of the full approved interval in both channels, no suggestion/source link, current grant versions, matching station, visitor-only access and index fields. Before recovery, the diagnostic measures the hypothetical bad trace, not actual visitor exposure: playback is blocked, visitor exposure unmeasured. After recovery a synthetic visitor trace has zero unauthorized seconds. No actual player was launched and no actual media decoded. Playback suggestions without visible/heard extra content are still refused by the fixture. The simple test traces do not establish correctness for real timebases, codecs, seeks, buffering, UI overlays, thumbnails or accessibility.

## Privacy projection

| Scope | Permitted candidate after local review | Private / excluded |
|---|---|---|
| Spectator custody | Specific offer and scoped time-mark evidence to an authorized archivist | Entire original, unused footage, private source URI and playlist; never included in archive fixture. |
| Permissions lead / archivist | Current contributor permission records restricted to exact station, context, interval and channels; internal excerpt ref and check | Real contact/identity/signature records, other grant scopes, unrelated recordings; no inferred rights. |
| Reading-room visitor | Agreed independent excerpt only, title/date, correct approved station, no download or onward suggestion | Full original, private crowd/duet/adjacent content, raw grant evidence, storage URI, export history. |
| Public index | Title and date only (fixture, not released) | No video, audio, excerpt link, source link, private fields or playlist. |
| Separate review context | Same-scope receipt and excerpt reference if owner-approved, title/date | No private original or sibling context access. |

Fictional grant revocation invalidates dependent decisions, not ownership or unrelated completed work. An absent permission is unavailable evidence, a revoked or mismatched permission is contradiction; neither is consent. All dossiers fictional/not_applicable with null review dates. No actual external public-source candidate or source_records. Source archive metadata is reference-only, not a reuse license.

## Owner binding and limitations

- Required Workflow Codex design reference: exact W/M graph and source guards. Kontexte frame reference: photo-ou-pas is an analogy only.
- Required Médiathèque candidate handoff for accepted excerpt custody and exact instance receipt; 0.5.1 engine and v4 source authority preserve source/snapshot/representation/version and physical rights facts, not epistemic authority. Use only the permitted excerpt; no full original, no invented source UUID, no accepted import or reading-room playback API. No adopted profile for this workflow. The station-review model also requires a custody receipt verification proposal. Owner must enforce instance permissions separately. Existing EncyK/Skope or Kristal contracts prove neither this scenario nor live connections.
- Optional Kor mobile offer projection: version 0.7.0, owner-filtered capture/projection; no cross-tenant inbox or permission from transport, no need to upload private original. Proposed only, owner profile unresolved.
- Konnaxion Kreative station labels are original workflow mapping metadata, not demonstrated services. Civic-context binding omitted because a local reading room does not need civic deliberation or native state writes and no scoped exhibition profile is evidenced. Iconik omitted because generating still assets does not solve consent or linear playback. No paid generation, no competing media engine. Orgo remains operational review owner if separately adopted; no need to attach a workflow engine to the local evidence assertions.
- No supported native excerpt generation, rights adjudication, permission-lead identity, visitor access, actual station/player, public index publication or owner-qualified reading-room receipt interface is established. Konfid and app-local policies retain authority. DaaT external only; no IK profile adoption implied. A real integration must verify exact authorized owner, interface/version/digest, supported mode, scope and consent/grant expiry/revocation, receipt with immutable artifact digest, no-effect behavior and local qualification.

## Reproduce

From repository root:

    python -m orkestra validate
    python -m unittest discover -s tests -v
    node --test tests/launchpad.test.js
    python library/packs/role-w086/0.1.0/check_replay.py
    python -m orkestra preview library/packs/role-w086/0.1.0/composition.json
    python -m orkestra assembly library/packs/role-w086/0.1.0/assembly.json

Inspect replay.json for each initial state, fictional decision proof, interrupted and recovered states and precise measurement. The checker evaluates the fixed scenario shapes using Python stdlib, not a native workflow executor. Composition uses exact pack bytes, assembly uses exact pack and overlay digests and separate fictional organization scopes. Both required native custody handoffs remain blocked. Check test-results.json for results and negative digest tests.

If authorized to use the supplied Workflow Codex 1.2.1 snapshot, open kOA-Workflow-Studio.html offline, choose 100 roles, select W086 (or #W086/D01); review actor/guard evidence and trigger the D05 interruption in the owner's Studio. Owner docs/contract.md describes session events, manual confirmation and retention of unaffected branches. Owner CLI supports node tools/cli.js plan W086 and session inspection/replay of actual koa.workflow/1.0 sessions. replay.json here is not such a session. No owner tools run or qualified by this lab; owner must review any conversion. Actual playback audit requires media inspection and permission confirmation by the archive/permission owners, not this test.
