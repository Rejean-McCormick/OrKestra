# E011 — Municipal culture, sports and community life

Candidate composition library, version 0.1.0. All organizations, events, participants, facility dimensions, receipts and permissions in the rehearsals are **fictional simulation inputs**. This is not municipal software deployment, a replacement service or an assertion about actual Lévis facilities. No owner state was read or written. The two frozen source indices remain unchanged.

## Adoption map

These functional boundaries may be assembled as candidate Worlds; a role is not a World and a local role label is not a membership or grant. Real institutions can establish different owners, departments and application instances within each authorized context; neither the archived Worlds nor this design establish actual departmental mandates.

| Model | Participating roles and responsibility | Owner-local records | Candidate output and receiving role |
|---|---|---|---|
| Library services | Librarian specifies rules and accepts roster; branch assistant confirms table; volunteer lead verifies commitments; outgoing and relief volunteers exchange claim tags | Patron and volunteer contacts, appointment register, claim tags, shift reasons; proposed library service/Orgo case owner | Numbered public appointment times and broad type only; library publication owner reviews |
| Community events | Coordinator compares venue and accepts exact booking; attendant verifies room; quartet leader verifies setup; greeter checks signs; artist specifies credit and consent; spectator proposes interval; video editor edits; archivist accepts only permitted version | Booking recipients, private needs, artist contacts, full recording and consent; proposed event/Orgo work owner, media owner keeps original | Minimal versioned venue notice to independent notice owner; scoped approved media reference to foyer display owner only |
| Recreation scheduling | Coach scopes and revises practice, field scheduler owns offer confirmation, assistant coach reviews staffing and arrival | Facility schedule and private family confirmations, attendance and accessibility requests; proposed facility/Orgo work owner | Current capacity/entrance receipt for specific event and interval to event coordinator; team receives only own revised venue/time |
| Public feedback | Activity leader owns anonymous input plan; paper steward and tablet volunteer independently collect, resolve and check; coordinator and greeter review notice | Anonymous slip register and raw observations (no names), original notice history; proposed feedback/Konnaxion context owner | Aggregate nonbinding preference totals plus unresolved count; notice correction receipt to event coordinator, not actual publication |

Each role is grounded in a W source or a named collaborator observed in that workflow; collaborator IDs are proposed local roles, not invented standalone W IDs. The foyer excerpt uses W084/W086 as rights analogies; no media asset is supplied, and a consent fixture is not a permission. The role list in `pack.json` and `source-mapping.json` specifies actor references. Real appointment rules, assignment authority, event safety, availability, retention, editorial responsibility, accessibility definitions, rights and verification must be confirmed by the receiving institution.

## Recipe and context matrix

| Recipe | Model keys | Default | Typed local edges |
|---|---|---|---|
| lean-starter | community-events, recreation-scheduling | community-events | events depends_on recreation (candidate exact facility receipt) |
| full-environment | all four independent models | community-events | previous edge; events publishes_to feedback (proposal only); library references events (programme reference only) |

Lean is useful for venue and performer planning; **final notice verification remains held if an authorized feedback/publication path is absent**. Full demonstrates the end-to-end correction path with separate model ownership and also includes library services. No global shared roster or source record. All parameters are organization, territory and language. In Alder (full, en), event-011 belongs to Alder only. In Birch (lean, fr), independent records and owner policies are required. The language parameter is a preference, not an English-to-French translation or authority conversion. For another municipality of the same type, customize facility booking rules, library service mandate, event release roles, locale, public notice channels and consent review; do not transplant private records or assume any real partnerships. Future authorized publication references may cross independent contexts only after bilateral review; no native cross-Universe edge or shared object is supplied.

The archived `world:levis/levis-vie-communautaire` and `world:levis/levis-communications-citoyens` are design references, not replicas or installed Worlds. Labs R010, R084, R085, R086, R087, R089 and R090 are future candidate reuse after I001; no pack or sibling implementation is a dependency here. Compare existing Kontexte frame analogies `reparer-pour-un-autre`, `spectacle-imprevu`, `photo-ou-pas`, `horaires-contradictoires` and `vote-projet-commun` against the exact index and role/mission document in source verification. No new mission bank is introduced.

## Checkpoints and measured outcomes

1. **Clinic:** reserve T1 and T2 and get accepted volunteer availability independently; duplicate offer aliases V1 so only four initial slots are supported. Hold the two affected half-hours until V2 confirms. Preserve claim list and table hours; accepted relief matches C1–C3. Six slots, no clashes. Public time/type only. No actual bookings.
2. **Concert relocation:** 50 visitors, four accessible places, 18:00–19:30 including setup and departure. The fictional facility owner confirms A at 48/2 (reject) and B at 60/5 (eligible); these dimensions refer to the event audience and places, not legal occupant-load or physical accessibility certification. The separate performer confirmation and booking must refer to B/r2, exact context and interval. Recreation scheduling hands over a candidate receipt. Event coordinator accepts it in the simulation; independent performer confirmation remains current if a poster fails.
3. **Foyer excerpt:** 10–22-second interval only, contextual credit and foyer-only consent. A playlist link makes r1 unacceptable; standalone r2 needs fresh consent, independent archive review and no autoplay. Zero seconds outside agreed interval; no original or video file exported.
4. **Recreation:** hold this Saturday only, confirm field and staff then new practice revision. Correct this occurrence to East/r2, next week remains West/r1. F1 explicitly accepts and arrives; F2 pending, F3 declines; no stale confirmations counted. Evening venue receipt remains independent from family records.
5. **Feedback:** paper S1=A, S2=B, torn=A; tablet S1=A, S3=A after empty initialization. Deduplicate S1, leave torn unmatched (no inference from choice or identity), reviewer confirms A=2/B=1/unresolved=1. It is a nonbinding preference, not a vote decision. Notice branch independently receives minimal event revision, checks page/message/poster and accepts only corrected projection.

### Mandatory cross-model rehearsal: exact fictional outcome

In Alder scope `alder/event-011`, booking `venue-b-r2` (facility owner) is eligible only if owner, scope, revision, permission-for-fixture projection, confirmed capacity/access, interval and conflict check match. A 48/2 room fails both demand constraints. Unknown accessibility is a hold, not proof of impossibility. Confirmation `quartet-r2` separately matches room, layout, start/end and scope. Candidate event projection is:

```json
{"event":"event-011","revision":2,"venue":"Room B","entrance":"East","start":"18:00","end":"19:30"}
```

No raw ticket addresses, private accommodation requests, performer contact, volunteer roster or other owner's record included. In the full composition, the feedback notice owner sees only these six fields and the correlation reference; not an implicit permission to fetch booking or family records. Page and ticket message already match r2 while poster still advertises courtyard/r1. Verification is held. Fictional correction receipt `poster-correction-r2` marks r1 superseded and acknowledges r2, with exact event scope, owner and separate simulation-only acceptance. Replace poster content, preserve prior poster as history, and independently compare all three current channels. Event coordinator acknowledges exact corrected version: `candidate_verified` at 17:19 after facility confirmation 17:00 (19 fixture minutes; W085 measurement). No real publishing, tickets sent, routes certified, or owner receipts fabricated. A real new version, withdrawal, unknown permission, missing owner contract, extra field, wrong context, expired/changed venue or stale notice reopens the affected review. No automatic retry or inference of consent. An external source gap is unknown, never a contradiction.

## Dossier and rights map

Each model has one fictional working seed and one real **historical public-source candidate**; eight dossier seeds total. See `source-candidates.json` for full issuer, locator, period, date precision, retrieval/review dates and applicability. Exact publication day is unavailable, so closed-schema `published_on` is null; edition/period is recorded separately, not invented. Reviewed by maintainer/owner only after current primary evidence and license review; review due 2027-01-15.

| Domain | Fictional question | Dated reference-only candidate (not fixture evidence) |
|---|---|---|
| Library | Which staffed appointments and claim tags can be accepted? | City newsletter December 2025, p. 8, historical programme and schedule |
| Events | Which venue and version-limited excerpt are appropriate? | City newsletter October 2025, p. 9, historical cultural programme |
| Recreation | What current capacity and access details are confirmed by owner? | City accessibility action plan 2023–2024, p. 7, historical planning context |
| Public feedback | Which submissions are unique and which remain unresolved? | SOM citizen satisfaction report June 2023, p. 21, city-hosted historical study |

Verify current branch schedule, facility reservation and capacity/entrance/accessibility details for exact date, current event listing and correction channel owner, actual notice publication rights, and current participation scope/mandate. Ask relevant owners for exact dated evidence and retention/scope policies. Do not derive current capacities, service partners, policy positions or competencies from past information. No document or copyrighted text reused; no reuse license claimed; all URLs are reference-only. Snapshot bytes are provenance, not truth, authority or license.

## Source-to-local decision and role coverage

Each row below refers to the native decision/pattern/actor as an **analogy**, not a replay of a native ID. For the complete upstream graph including prerequisites and source guards consult `source-mapping.json`. Local actions, prerequisites, proofs and interruption recovery are in `pack.json`. Local accepted proofs are fictional; even native guard=true in the source is not an app grant.

| Scenario / local step | Source decision / M | Source actor | Source guard | Local role |
|---|---|---|---|---|
| clinic/rules | W087 D01 / M08 | Librarian | False | librarian |
| clinic/tables | W087 D02 / M10 | Branch assistant | False | branch-assistant |
| clinic/offers | W087 D03 / M26 | Volunteer lead | True | volunteer-lead |
| clinic/claim-list | W010 D03 / M22 | Community volunteer | False | volunteer |
| clinic/roster | W087 D04 / M30 | Librarian | False | librarian |
| clinic/takeover | W010 D04 / M27 | Relief volunteer | True | relief |
| clinic/trial | W087 D05 / M32 | Librarian | True | librarian |
| clinic/calendar | W087 D06 / M48 | Librarian | True | librarian |
| clinic/interruption-before-roster | W087 exception before D04 / M34 | Volunteer lead | None | volunteer-lead |
| relocation/compare | W085 D01 / M06 | Event coordinator | False | coordinator |
| relocation/reservation | W085 D02 / M10 | Hall attendant | True | attendant |
| relocation/performer | W085 D03 / M13 | Quartet leader | True | performer |
| relocation/move-plan | W085 D04 / M29 | Event coordinator | True | coordinator |
| relocation/page-message | W085 D05 / M47 | Event coordinator | False | coordinator |
| relocation/signs | W085 D06 / M19 | Courtyard greeter | False | greeter |
| relocation/verify | W085 D07 / M54 | Event coordinator | True | coordinator |
| relocation/interruption-before-verify | W085 exception before D07 / M41 | Courtyard greeter | None | greeter |
| excerpt/credit | W084 D03 / M03 | Artist | False | artist |
| excerpt/interval | W086 D01 / M03 | Spectator | False | spectator |
| excerpt/rights | W086 D03 / M28 | Archivist | True | archivist |
| excerpt/edit | W084 D04 / M20 | Video editor | False | video-editor |
| excerpt/consent | W084 D05 / M07 | Artist | True | artist |
| excerpt/review | W086 D05 / M32 | Archivist | True | archivist |
| excerpt/accept | W086 D06 / M49 | Archivist | True | archivist |
| excerpt/interruption-before-review | W086 exception before D05 / M14 | Spectator | None | spectator |
| facility-reservation/hold | W090 D01 / M39 | Sports coach | False | coach |
| facility-reservation/booking | W090 D02 / M10 | Field scheduler | True | scheduler |
| facility-reservation/staff | W090 D03 / M13 | Assistant coach | True | assistant-coach |
| facility-reservation/plan | W090 D04 / M43 | Sports coach | True | coach |
| facility-reservation/fresh | W090 D05 / M07 | Sports coach | True | coach |
| facility-reservation/arrivals | W090 D06 / M17 | Assistant coach | False | assistant-coach |
| facility-reservation/verify | W090 D07 / M23 | Sports coach | True | coach |
| facility-reservation/interruption-before-fresh | W090 exception before D05 / M42 | Sports coach | None | coach |
| feedback/open | W089 D01 / M05 | Community activity leader | False | leader |
| feedback/paper | W089 D02 / M17 | Paper steward | False | paper |
| feedback/tablet-setup | W089 D03 / M15 | Tablet volunteer | True | tablet |
| feedback/tablet | W089 D04 / M21 | Tablet volunteer | False | tablet |
| feedback/merge | W089 D05 / M45 | Community activity leader | True | leader |
| feedback/check | W089 D06 / M32 | Paper steward | True | paper |
| feedback/totals | W089 D07 / M48 | Community activity leader | True | leader |
| feedback/notice | W085 D05 / M47 | Event coordinator | False | coordinator |
| feedback/poster | W085 D06 / M19 | Courtyard greeter | False | greeter |
| feedback/notice-check | W085 D07 / M54 | Event coordinator | True | coordinator |
| feedback/interruption-before-merge | W089 exception before D05 / M04 | Paper steward | None | paper |

## Owner binding and authority matrix

| Model / ID | Capability | Need / mode | Dependency |
|---|---|---|---|
| library-services / library-services-patterns | koa-workflow.role-rehearsal | required / reference | none |
| library-services / library-services-frames | kontexte.mission-frames | optional / reference | none |
| community-events / community-events-patterns | koa-workflow.role-rehearsal | required / reference | none |
| community-events / community-events-frames | kontexte.mission-frames | optional / reference | none |
| recreation-scheduling / recreation-scheduling-patterns | koa-workflow.role-rehearsal | required / reference | none |
| recreation-scheduling / recreation-scheduling-frames | kontexte.mission-frames | optional / reference | none |
| public-feedback / public-feedback-patterns | koa-workflow.role-rehearsal | required / reference | none |
| public-feedback / public-feedback-frames | kontexte.mission-frames | optional / reference | none |
| library-services / library-services-owner | orgo.operational-work | required / handoff_proposal | library-services-patterns |
| recreation-scheduling / recreation-scheduling-owner | orgo.operational-work | required / handoff_proposal | recreation-scheduling-patterns |
| community-events / community-events-owner | orgo.operational-work | required / handoff_proposal | community-events-patterns, recreation-scheduling-owner |
| public-feedback / public-feedback-owner | konnaxion.civic-context | required / handoff_proposal | public-feedback-patterns, community-events-owner |
| community-events / community-events-artwork | iconik.visual-assets | optional / handoff_proposal | community-events-patterns |

Exact catalogue evidence locators and actual byte digests appear in `bindings.json` and `source-verification.json`. Workflow and Kontexte are design references; no Studio executor or mission bank is copied. Native Workflow owner tooling can be inspected from its captured README, `docs/roles.md`, `docs/studio.md` and `data/roles/W*.json`; only the owner can qualify an actual run or choose a native frame. Orgo's Work contract owns task/case lifecycle and organization scoping; no E011 endpoint or reservation contract adopted. Konnaxion owns scoped civic records/decision state and eligibility; no permission, decision or publication inferred. Iconik's existing approved static sign asset may be useful as an optional proposal, but text-only notice verification needs no image; no paid generation or media release is implied. Khorus is rejected for this workflow (vocal coaching, not booking or event coordination; captured v0.6 prototype status). C0 owns the architectural portfolio. Worlds Manager, Konfid, navigation and knowledge products remain separate; none is needed as a new capability binding merely to label roles or locate source files. DaaT external-only, no active connection; no IK adoption assumed.

Proposed owner receipt envelope (not a native schema): owner, context/organization instance, operation, input/output revision digests, exact purpose/audience, owner policy decision with expiry, acceptor, evidence reference, correlation/idempotency, supersedes and rejection/unknown-effect handling. Actual capability and contract version, grant, source resolver, authorization/retention, qualified effect receipt, expiry and revision invalidation are unresolved. No global identity or permission by translation. OrKestra only stores design metadata and fictional fixture evidence. Independent context scopes do not share receipts or history.

## Offline reproduction

From repository root:

```sh
python -m orkestra validate
python -m unittest discover -s tests -v
node --test tests/launchpad.test.js
python library/packs/env-municipal-community-culture/0.1.0/test_rehearsal.py
python -m orkestra preview library/packs/env-municipal-community-culture/0.1.0/composition-request.json
python -m orkestra assembly library/packs/env-municipal-community-culture/0.1.0/assembly-request.json
```

The source mapping and five scenario DAGs are declarative; the Python fixture assertions verify specific local outcomes and rejection cases only, not a competing workflow engine. Hold the named step, retain all independently completed steps, inspect the correction evidence, then re-evaluate the affected dependency closure; fixture states are not native lifecycle transitions. The assembly should explicitly block required Orgo/Konnaxion paths, show optional Iconik unavailability, and prohibit effects, native import and cross-scope access in both contexts. See REVIEW and validation evidence for actual results, not a claim of operational qualification.
