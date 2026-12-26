# E003 — Friends and interest communities

Version 0.1.0, candidate design only. A reusable local composition for voluntary circles, shared projects, interest collections and small events. Its records, invitations, people, places, dates, permissions and receipts are fictional. This is not an account system, civic authority, real booking or publication engine.

## Models, responsibilities and recipes

| Working boundary | Participating actors and decisions | Fictional dossiers | Lean | Full |
|---|---|---|---|---|
| circle-coordination | Organizer reviews invitation and explicit admission; invited person accepts invitation or not; participants propose and separately accept/decline a date; organizer offers a minimal accepted roster reference | invitation-register; outing-choices | yes | yes |
| interest-collections | Adult learner follows public topic and selects a private note; study partner independently reviews counts; artist accepts only selected credit and one local review venue | topic-follow; collection-revision | yes | yes |
| small-events | Event coordinator checks current circle receipt; scheduler confirms fictional venue; helper confirms exact slot; coordinator replaces/checks affected notice | event-notice | no | yes |
| contribution-follow-up | Volunteer labels three prep items; coordinator and alternate relief separately accept current slot; relief acknowledges exact matched claim codes; spectator/permission holder authorize a bounded text manifest; reviewer checks exact replacement | contribution-review | no | yes |

Lean starter selects circle + independent interest collection (reading group beta: Tuesday proposed, Thursday revised; no event booking or contribution path), default circle. Full selects all four models (sketch outing alpha: Saturday 1 → Saturday 2). Both parameterize organization, territory, language; beta's French parameter is not a translated dataset or owner contract. The local typed references from circle to interest permit separate selection of public topic metadata only, from event to circle minimal confirmed planned date/count, and from contribution to event checked current event notice reference only. They are not native cross-Universe edges, data joins, actual membership, identity or access grants. The lean fixture confirms a circle date but intentionally does not offer an event-model receipt when that model is not selected.

The work boundaries may correspond to different owner instances and institutional scopes. Circles own local invite/admission decisions; neither following nor accepting an outing implies membership in another organization. The venue owner controls actual reservations; a volunteer coordinator owns preparation offers/acceptance; the rights holder owns specific excerpt consent; an editorial owner controls actual publication. No model creates a separate World per individual or copies the archived native Universe.

## Owner binding matrix and interoperability

Each model has a required Workflow Codex design reference and optional Kontexte frame reference, with exact evidence locators; every proposed native handoff remains unresolved.

| Model | Exact Kontexte frame IDs | Required handoff proposal | Optional path |
|---|---|---|---|
| circle-coordination | horaires-contradictoires; accueil-nouveaux | Orgo operational-work (invitation/RSVP task coordination only) | Konfid policy-binding design reference |
| interest-collections | bibliotheque-vivante; photo-ou-pas | Mediatheque evidence-custody (scoped source/version custody only) | Wormhole context-navigation owner resolver |
| small-events | randonnee-symbolique; spectacle-imprevu | Orgo operational-work (booking/review work, not venue authority) | Kor mobile-projection (filtered event notice) |
| contribution-follow-up | coup-de-main; merci-collectif | Orgo operational-work (prep tasks, human acceptance and receipt) | Mediatheque evidence-custody (bounded manifest custody) |

The pinned Kontexte frames are neutral design references, not new deployed missions. Orgo owns operational case/task effects in its Organization scope; it does not own every community membership, private learning, venue allocation or editorial decision. Mediatheque custody/receipt is not source truth, rights, consent or publication. A real collection owner and local publication policy must be separately established. Konfid's bridge is SPEC_DECISION_REQUIRED (no direct equivalence or inferred ALLOW); local app and institution policy authoritative. Wormhole rechecks owner permission/return point; Kor presents owner-filtered projections, never a global inbox.

Akor is not necessary for fixed outing logistics or simple interest review; its complementary learning mission may be useful in a later qualified learning context. Konnaxion civic-context is not required for a private voluntary circle; no civic decision or native membership service inferred. Karacter is a fictional character modeling application, not a basis for profiling group members; Kamel is a card transformation owner with unverified API, not needed to hold a local bounded textual manifest. No paid generation, native IK adoption, DaaT connection or owner endpoint assumed. Native source inspiration: universe:konvergence-koali (version 1.0.1), world:konvergence-koali/orgo-events (version 1.0.0); source YAML describes simulated event coordination, not an actual deployed group. Worlds owner would need to review native release/admission; no installation needed for local rehearsal.

## Source-to-local role and decision mapping

Verified source W010 community volunteer, W014 adult learner, W084 artist, W085 event coordinator, W086 spectator and W090 sports coach. All original graph/actor/guard/exception references are stored separately in rehearsal.json. Source measures below inspire narrower local outcomes: W010 unattended minutes and patron queries at handoff; W014 earlier pages reopened; W084 time to find who proposed introduction; W085 time from venue confirmation to last checked sign/message; W086 material outside allowed interval; W090 number of older attendance replies silently carried over. No actual measures of those original contexts, no native replay or fabricated source outcome.

Organizer and invited participant/proposer are local analogies to shift/event coordination and private family responses (W010/W085/W090); no exact native role ID or mandate for ordinary social membership is inferred. Study partner and artist, hall attendant/field scheduler, helper/greeter, coordinator/relief, spectator/archivist are source collaborators; a separate permissions holder is the W086 permissions-lead analogy, not a native role assignment. Local graph differs by design from source; exact W/M evidence is pinned, not copied into a competing native mission.

| Model / local checkpoint | Local role | Source decision / pattern | Native actor | Native guard |
|---|---|---|---|---|
| circle-coordination / check-invitations | organizer | W010:D02 / M11 | Shift coordinator | true |
| circle-coordination / propose-outing | organizer | W085:D01 / M06 | Event coordinator | false |
| circle-coordination / record-opt-out | participant | W090:D05 / M07 | Sports coach | true |
| circle-coordination / review-new-date | proposer | W090:D04 / M43 | Sports coach | true |
| circle-coordination / confirm-current | organizer | W090:D05 / M07 | Sports coach | true |
| circle-coordination / offer-roster | organizer | W085:D04 / M29 | Event coordinator | true |
| interest-collections / select-topic | learner | W014:D01 / M22 | Adult learner | false |
| interest-collections / flag-old-note | learner | W014:D02 / M31 | Adult learner | false |
| interest-collections / restore-note | learner | W014:D03 / M17 | Adult learner | false |
| interest-collections / review-context | reviewer | W014:D04 / M33 | Study partner | true |
| interest-collections / accept-credit | artist | W084:D05 / M07 | Artist | true |
| small-events / read-roster | coordinator | W085:D01 / M06 | Event coordinator | false |
| small-events / check-venue | scheduler | W085:D02 / M10 | Hall attendant | true |
| small-events / check-helper | helper | W090:D03 / M13 | Assistant coach | true |
| small-events / replace-notice | coordinator | W085:D05 / M47 | Event coordinator | false |
| small-events / verify-notice | coordinator | W085:D07 / M54 | Event coordinator | true |
| contribution-follow-up / request-prep | volunteer | W010:D01 / M01 | Community volunteer | false |
| contribution-follow-up / label-items | volunteer | W010:D03 / M22 | Community volunteer | false |
| contribution-follow-up / accept-relief | coordinator | W010:D02 / M11 | Shift coordinator | true |
| contribution-follow-up / accept-tray | relief | W010:D04 / M27 | Relief volunteer | true |
| contribution-follow-up / offer-excerpt | spectator | W086:D01 / M03 | Spectator | false |
| contribution-follow-up / check-excerpt | reviewer | W086:D05 / M32 | Archivist | true |

Exact native exception inspirations: W010 M29 delayed relief (scoped takeover), W014 M45 old sketch restored, W084 M24 obscured speaker label (revision/limited credit analogy), W085 M41 old poster, W086 M14 next-act link, W090 M42 stale calendar occurrence. Source guard true is not permission; local proof checks all checkpoints, independently of native guard flag. The original source files can be inspected in owner-approved Workflow tooling following the owner's exact supported mode/version after qualification. No native executor exists in this pack.

## Mandatory end-to-end rehearsal: alpha

Input: three explicit, separately admitted fictional invitation acceptances and one nonmember who follows the fictional public topic. Both organizer and members have only local synthetic roles. Event OUTING-A has hash-linked proposal revisions; organizer proposes original date, member 2 proposes a different date. The proposed head moves to revision 2; previous accepts remain history, never transferred. Member 3 declines the revised outing privately (not a withdrawal from the circle). The proposer has not accepted the revised date merely by proposing it.

| Phase | Head | Private current choices | Invited circle projection | Event/contribution |
|---|---|---|---|---|
| initial | r1 FICTIONAL-SATURDAY-1 14:00–16:00 | 3 accepts | r1 date/count 3 | Current notice/3 prep items |
| proposed | r2 FICTIONAL-SATURDAY-2 14:00–16:00 | 1 opt-out, 2 pending, 0 current accepts | status held; no old or new confirmed date/count | Notice and event prep held |
| confirmed | r2 FICTIONAL-SATURDAY-2 14:00–16:00 | 1 opt-out, 2 fresh accepts | r2 date/count 2 | Current confirmed notice, 3 prep items accepted |

Exact measures: 0 old attendance replies inherited, membership count remains 3 throughout, 0 memberships generated by topic follows, 2 current acceptances after revised proposal, 0 private fields in public topic, no actual attendance. The outsider can inspect the fictional public topic and their own follow but has an empty private circle and event projection. Opted-out member keeps explicit circle membership but no event-participant view. A held revision does not fall back to an earlier date even offline when newer head is known. The fixed fixture's conservative policy requires all invited members to respond (accept or opt out) and at least 2 current accepts; pending stays unresolved. A third reschedule, withdrawal or membership revocation needs an owner-reviewed successor and fresh policy/consent (not modeled as a generalized event engine).

Small event receives a minimal exact current roster receipt; independent venue and helper acceptance must both match the hash of that receipt body. Correct stale calendar/poster only for the affected instance; next occurrence remains unchanged. The checked notice is fictional venue label FICTIONAL-PAPER-GALLERY, current date/time and planned count, not a live venue address or travel route. An old notice, missing or changed acceptance, wrong scope or receipt hash holds event projection; no actual event published, booked or attended. No participant names, contact or private replies transfer.

Contribution task is separate from RSVP. Volunteer explicitly offers a fictional 30-minute prep slot and labels P1, P2 ready, P3 unfinished; original relief declines, alternate and coordinator agree exact task bytes/version; relief matches all 3 codes. No assignment based on availability, membership or publication; no automatic service credit. When the event or relief is held, independent excerpt branch persists; when the excerpt is held, the accepted prep branch persists. The spectator offers a fictional **text manifest**, 10–14-second bounds for a hypothetical clip at reading-room-review only, not audio/video or actual archival content. Old r1 contains next-act link, r2 removes it; spectator, rights-holder and reviewer match exact r2 and venue. Outside-interval manifest seconds = 0; no real playback tested, no publication, no wider access or rights granted.

Interest collection independently retains public topic metadata and private follow marks. Learner restores current r2 note with row/square outside edge counts (10/8); no actual source notebook reproduced. Reviewer independently accepts selected counts and artist permits only the limited current note/credit for collection-review-only. Wrong revision, stale note, missing review or changed venue holds selected note, not topic or unrelated outing. Source originals and rough notebook remain private. This is a fictional selected textual note, not real art or learning certification.

## Scope, privacy, receipt and correction rules

| Audience | Allowed fixture fields | Excluded and unresolved |
|---|---|---|
| Public topic | topic_id, title | follower IDs/counts, member roster, event ID/date, notes, records, contact, decisions |
| Own follow | topic_id, following (exact scope/person marker; no membership) | other follows, circle access |
| Invited circle member | confirmed event ID/revision/date/time/title/count or held status | private invites, reasons, individual replies, receipt digests, real identities |
| Current confirmed invitee | checked current notice ID/revision/date/time/fictional venue/count | opted-out people, private contacts, identities, booking data, other circle |
| Selected collection review | exact current note ID/revision/counts/question/credit | private notebook, raw original, follower identities, different venue |
| Prep task + excerpt reviewers | own scoped fixture records and exact task/review acknowledgment | another role's private data, patron details, source recording, other intervals, event membership inference |

Only a known scope and explicit test marker enable fixture projection, plus exact membership/RSVP where relevant. This is a narrow test allowlist, **not** a real permission system. Raw rehearsal.json contains only invented records and must be treated as developer fixture, not end-user projection. Owner-local scopes are separate even within one context; beta has its own invitation, topic, note, dates and recipe (no event/contribution models). No cross-scope leakage by role similarity, topic follow, dates, IDs, metadata, parameter or language. Different scope, denied markers and nonmembership fail closed.

Candidate receipt fields: classification, exact source/target model, scope, kind, source ref/revision, minimal payload including current proposal/notice digest where applicable, consent marker, native_effect=false, canonical JSON SHA-256. Event requires correct circle receipt; contribution requires exact checked notice receipt; no raw membership record carried. Digest verifies local bytes, not cryptographic actor identity, real consent, rights or authority. Preserve original revisions; a new head requires fresh acceptances, stale known source is not silently reused, unknown/contradictory evidence held. Missing actual owner interfaces, mandates, ticket/venue capacity rules, circle membership authority, ledger lifecycles, retention/revocation, privacy/rights, authenticated participants, supported transport, adoption, publication and versioned receipts require owner review. No inferred source truth or owner access.

## Reproduce and extend

From repository root with frozen checkpoint:
```sh
python -m orkestra validate
python -m unittest discover -s tests -v
node --test tests/launchpad.test.js
python library/packs/env-friends-interests/0.1.0/check_replay.py
python library/packs/env-friends-interests/0.1.0/check_replay.py --report
python -m orkestra preview library/packs/env-friends-interests/0.1.0/composition-request.json
python -m orkestra preview library/packs/env-friends-interests/0.1.0/composition-lean.json
python -m orkestra assembly library/packs/env-friends-interests/0.1.0/assembly-request.json
```

Rehearsal data, deterministic fixed checker and replay-results.json are inspectable, including negative stale proposal, old RSVP, missing response, nonmember response, wrong context/permission, wrong receipt target/revision, old note, missing helper/notice, nonaccepting relief, bad excerpt permission and independent lean case. They do not implement native membership, publishing, workflow execution, scheduling, access control or a universal verifier. Preview is not an installation; required and optional owner proposals stay unresolved (see validation.json and REVIEW.md).

Candidate reusable fragments: explicit invitation, revision-specific acceptance, declining separate from membership, private follow versus public topic, minimal date/roster receipt, corrected notice, claim-code handoff, review-only excerpt. Role labs R010, R014, R084, R085, R086 and R090 may be considered after I001 admission; no sibling pack imported. E001 personal hub could link an explicitly authorized topic publication or checked event reminder, never raw circle membership/replies. E002 household could separately opt in to an event-time reference, no shared identity or cross-Universe edge. Actual publication/resolution would require the precise owner-approved source type/key/version, release/instance scope, payload digest and permission/rights/receipt; no such interface is adopted here. Adapt scope/organization/territory/language and owner policy separately; submit revised immutable candidates for maintainer review.
