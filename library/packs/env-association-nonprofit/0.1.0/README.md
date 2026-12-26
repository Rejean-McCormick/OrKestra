# E004 — Association and nonprofit

Version 0.1.0, candidate design only. A reusable local composition for membership, conflict-of-interest review, volunteer coordination, event resource planning and accountability. All people, organizations, permissions, dates, locations, ballots, work records and decisions are fictional. No actual nonprofit, municipal decision, public authority, real booking, election, publication or identity system is implemented.

## Work boundaries and recipes

| Model | Actors and responsibilities | Fictional dossier(s) | Lean | Full |
|---|---|---|---|---|
| association-governance | Explicit admitted member discloses connection/recuses; independent chair chooses scoped mandate; independent review member verifies version; coordinator acknowledges narrow authority | membership-register; decision-mandate | yes | yes |
| volunteer-desk | Volunteer owns shift response; coordinator checks exact event conflict and offers/commits only with scoped mandate and affirmative acceptance; relief volunteer accepts exact slot and matches three claim codes | shift-roster; accepted-handoff | yes | yes |
| event-operations | Event coordinator compares booking, hall attendant confirms venue, activity leader confirms resources, volunteer accepts exact duty; paper steward and activity leader independently reconcile anonymous sample slips | event-booking-and-tally | no | yes |
| public-accountability | Librarian analogy prepares minimal source-reviewed summary; independent reviewer verifies scope/version; chair accepts exact fictional public preview only | public-summary | no | yes |

Lean starter: governance + desk, default governance; beta fictional reading nonprofit uses a separate named fixed booking fixture port (not the event model, owner service or sibling branch). Its independent scope/association, distinct event/shift IDs, day, title, organization/territory and locale remain separate. No event or accountability model selected, no synthetic public summary emitted for beta. Full: alpha fictional mural association all four models. Both parameterize organization/territory/language; beta's French locale does not imply translated data, authority or adoption.

Typed local references: desk → governance exact narrow mandate; full desk → event restricted current booking/duty conflict check; accountability → desk aggregate scheduling coverage and → event non-sensitive booking/anonymous aggregate only. These are consumer-to-source proposals, not native cross-Universe edges, task writes, universal membership or shared tables. Institutional board owns actual membership, recusal and delegation; event organizer/venue own bookings; operational workflow owner owns tasks; editorial owner owns actual publications. No separate World per individual and no copies of existing native Worlds.

## Owner capability matrix and least privilege

Every model binds required Workflow Codex source-pattern design reference and optional Kontexte frame reference.

| Model | Exact source frame IDs | Required proposed owner | Optional paths |
|---|---|---|---|
| governance | conseil-du-village; regles-ateliers | Orgo operational-work (review tasks only; institution owns board and mandate) | Konnaxion civic-context for deliberation if adopted; Konfid policy-binding reference |
| volunteer desk | coup-de-main; horaires-contradictoires | Orgo operational-work (owner case/task acceptance and assignment) | KeyFlow parameter-forms reference, fixed-form parameters only |
| event operations | spectacle-imprevu; vote-projet-commun; ressources-a-partager | Orgo operational-work (reservation/resource work only; venue and activity owner retain authority) | frame reference only |
| accountability | bulletin-local; affiche-service | Mediatheque evidence-custody for exact reviewed source/summary versions (not publication) | Konnaxion civic-context reviewed public-facing context if explicitly adopted |

Orgo Work owns operational case/task effects in its Organization; no direct state mutation or authorization from OrKestra, governance, role label or support. Konnaxion is a context/deliberation candidate, not a finalized municipal or association decision engine. Konfid bridge SPEC_DECISION_REQUIRED, no raw wire equivalence or inferred ALLOW; local policy authoritative. KeyFlow's owner-local form preview/spec is a reference only, not a deployed form engine or grant. Mediatheque custody/receipt does not grant read, source truth, editorial approval or publication. Skope source-discovery omitted because no external source acquisition is required; no unsanctioned scan. Owner-qualified World conversion separate; no DaaT connection or IK profile adoption inferred.

Source World inspirations: world:konvergence-koali/orgo-events (1.0.0, simulated event coordination) and world:levis/levis-vie-communautaire (0.5.0, archived municipal persona projection baseline). Do not copy simulation persons, municipal authority, operational registry or voting demo. Exact bytes in REVIEW.md and rehearsal.json. This pack is institution-neutral, not a statement about an actual municipality.

## Role and pattern source mapping

Six source workflow files W010, W034, W058, W085, W089, W087 and native decision IDs, needs, guards and exception are verified directly in the supplied SmartDump. Native roles are inspirations only: W034 councillor disclosure and independent forum chair, W058 supervisor/relief sorter, W010 volunteer/shift coordinator/relief, W085 coordinator/hall attendant/quartet leader/greeter, W089 activity leader/stewards, W087 librarian/branch assistant/volunteer lead. Association membership, board chair, editorial reviewer and delegated operational mandate do not have exact W role IDs; these are explicitly narrower local analogies. The fixture chair-authority port is an invented, explicitly reviewed association-specific test input, not a native policy or real authority grant.

| Model / local checkpoint | Local role | Source decision / pattern | Native actor | Native guard |
|---|---|---|---|---|
| association-governance / review-members | reviewer | W034:D03 / M17 | Access coordinator | true |
| association-governance / record-disclosure | member | W034:D02 / M22 | Municipal councillor | true |
| association-governance / choose-mandate | chair | W034:D04 / M06 | Forum chair | true |
| association-governance / review-mandate | reviewer | W034:D03 / M17 | Access coordinator | true |
| association-governance / offer-delegation | coordinator | W058:D06 / M27 | Incoming supervisor | true |
| volunteer-desk / check-existing | volunteer | W010:D01 / M01 | Community volunteer | false |
| volunteer-desk / read-booking | coordinator | W058:D01 / M17 | Team supervisor | false |
| volunteer-desk / detect-conflict | coordinator | W058:D02 / M05 | Dispatch lead | false |
| volunteer-desk / offer-relief | coordinator | W010:D02 / M11 | Shift coordinator | true |
| volunteer-desk / accept-relief | relief | W058:D03 / M13 | Relief sorter | true |
| volunteer-desk / commit-reassignment | coordinator | W058:D04 / M11 | Team supervisor | false |
| volunteer-desk / acknowledge-items | relief | W010:D04 / M27 | Relief volunteer | true |
| event-operations / select-booking | coordinator | W085:D01 / M06 | Event coordinator | false |
| event-operations / confirm-venue | hall | W085:D02 / M10 | Hall attendant | true |
| event-operations / confirm-activity | leader | W085:D03 / M13 | Quartet leader | true |
| event-operations / confirm-duty | event-volunteer | W058:D03 / M13 | Relief sorter | true |
| event-operations / offer-booking | coordinator | W085:D04 / M29 | Event coordinator | true |
| event-operations / collect-slips | steward | W089:D02 / M17 | Paper steward | false |
| event-operations / reconcile-slips | leader | W089:D05 / M45 | Community activity leader | true |
| event-operations / accept-tally | steward | W089:D06 / M32 | Paper steward | true |
| public-accountability / read-current-event | reporter | W087:D02 / M10 | Branch assistant | false |
| public-accountability / read-coverage | reporter | W087:D03 / M26 | Volunteer lead | true |
| public-accountability / prepare-summary | reporter | W087:D04 / M30 | Librarian | false |
| public-accountability / review-summary | reviewer | W034:D05 / M24 | Municipal councillor | false |
| public-accountability / approve-preview | chair | W034:D06 / M48 | Forum chair | true |

W034 M14 prevents sign-in sheet details in an invitation; W010 M29 revises handoff without abandoning pending work; W058 M29 avoids changing booked departure when coverage cannot satisfy it; W085 M41 corrects stale signage; W089 M04 leaves torn number unresolved rather than guessing; W087 M34 leaves competing assignment unlisted until an accepted replacement. Native guard true is not a local grant. All local checkpoints have separate fixture proof checks; source graph and exception mappings are not native workflow execution. A reviewer may inspect source original via the qualified owner's supported workflow tool, after version/rights/permission review; no native runner invented.

Source measures retained as references: W010 unattended minutes and patron queries; W034 unanswered access questions; W058 unassigned parcels; W085 time from room confirmation to last verified sign/message; W089 unmatched or twice-counted slips; W087 same-volunteer/table overlapping bookings. Local measurable adaptations: shift coverage minutes, exact accepted replacement count, matched prep claim codes, unresolved anonymous slips and zero scheduled overlapping active commitments. No actual service, venue access, ballot, attendance, source work or institutional outcome claimed.

## End-to-end mandatory rehearsal

Alpha includes explicit invitation acceptance and admission for 3 members; chair authority (fixture-only port), private member disclosure and recusal, current reviewed mandate r2, restricted to the affected shift S1 at the 14:00–15:00 slot and exact event. Prior mandate r1 concerns another shift; it cannot be used. Independent reviewer and chair separately accept exact r2 and coordinator acknowledges narrow scope. Membership or role label alone is never enough. Old mandate missing/newer head known, foreign scope, unreviewed mandate, recused reviewer, unadmitted coordinator or wrong commit actor holds reassignment.

Event booking r1 13:00–14:00 on FICTIONAL-DAY-A, fictional room and two tables. Original volunteer explicitly accepts separate event duty and S1 desk shift 14:00–15:00. Independent S2 (another volunteer, separate table, 15:00–16:00) remains valid. Revised booking r2 moves event to 14:00–15:00, same as S1; both hall and activity leader and event volunteer must confirm exact current booking. Event's own booking remains confirmed during the desk hold, not actual attendance or provision of service.

| Phase | Booking | S1 | S2 | Confirmed desk shifts | Uncovered desk minutes | Public candidate |
|---|---|---|---|---:|---:|---|
| initial | r1 13:00–14:00 | Original accepted | Accepted | 2 | 0 | r1 visible |
| conflict | r2 14:00–15:00 | Held (60-minute overlap, replacement offer pending) | Unchanged | 1 | 60 | Held/empty |
| accepted | r2 | Replacement accepts exact offer; no commit yet | Unchanged | 1 | 60 | Held/empty |
| committed | r2 | Mandate-authorized coordinator commits accepted replacement; relief matches P1/P2/P3 | Unchanged | 2 | 0 | r2 visible |

Original shift record remains as evidence even when held or superseded. Old conflicting record is not on the active board; no double-booked active shifts. Offer sequence 1 pins exact booking digest, mandate, prior shift digest, shift ref/time and replacement actor. Acceptance sequence 2 pins offer bytes (counterfactual decline separately tested), never inferred from availability. Commit sequence 3 pins acceptance digest, mandate digest and coordinator. Acknowledgement sequence 4 matches three fictional claim codes. No assigned service credit or real schedule. A commit before acceptance, altered acceptance, denied/wrong-scope mandate, stale booking or offer, overlapping same volunteer/table, missing current booking or missing acknowledgement holds dependent result. Missing booking prevents a safe active-board projection; independent original evidence remains intact. Pending and merely accepted phases show no replacement count; after commit one accepted replacement and zero active overlaps. Source r2 known, summary r1 never falls back while current r2 cannot be reviewed.

### Independent anonymous sample tally and accountability

Activity model also reconciles independent fictional anonymous mural-preference slips. Paper: 01 Blue, 02 Green, 03 Blue, torn number Green; tablet: 01 Blue, 03 Green, 04 Green. Identical repeat 01 counted once, conflicting 03 held, torn number held; no identity-to-vote link, no guessing or actual ballot/election. Resolved totals Blue 1 / Green 2, unresolved 2, identical repeats 1. Paper steward independently reviews aggregate against source digest. Tally remains independently available when booking fails; when tally review fails, booking/desk can still progress but public summary held. No approved actual project/design or voting authority.

Accountability accepts only current event summary, current aggregate coverage and reviewed aggregate tally receipts. Summary r2 links exact booking digest and both accepted receipt digests, prior summary digest and current head, source version review, explicit reviewer approval and separate chair acceptance. Pending coverage or absent acknowledgement means no public preview, even if event is booked. The emitted `public-summary.json` is a deterministic **fictional local public preview** containing only allowlisted non-sensitive fields; it is not uploaded, actually published, or presented as truth about a real association. Source record IDs, raw ballot rows, people, personal contacts, reasons, member names, recusal detail, venue access requests and private receipts are suppressed. Source corrections require new reviewed exact summary. Public counts in a real small group may risk re-identification; owner editorial/privacy review still required.

## Scope and privacy projection

| Audience / port | Allowed local fixture fields | Never shared / real authority gap |
|---|---|---|
| Association governance | Scoped fictional invitation and admission, private disclosure/recusal, exact mandate review | no universal grant, no public disclosure; membership and board authority owner-only |
| Desk coordinator (explicit scope, role-specific fixture actor and reviewed mandate) | Active shift ID/revision/time/table/fictional volunteer, held count and uncovered minutes | private reason/contact, member records, ballot data; no independent actual role grant |
| Desk conflict-check receipt | current event ID/day/time, accepted duty actor ref, current booking digest | not a public source, membership, patron data, full booking or publication access |
| Public accountability receipt | minimal event/date/resource summary and digest, aggregate accepted shift count/overlaps/uncovered minutes, aggregate tally and unresolved count | raw rosters, vote slips, disclosure, contacts, private reasons |
| Fictional public preview | summary revision, title/day/time, planned and confirmed shifts, scheduled overlaps, uncovered minutes, replacement count, aggregate design totals/unresolved count, fictional/no-effect label | individual participants, actual status, membership, internal IDs, source hashes, scope or venue contact |
| Other organization / denied marker | empty | no cross-scope data or metadata |

Receipt proposals carry classification, exact scope/source/target model, kind, source ref/revision, minimal payload, explicit test consent, native_effect=false and deterministic canonical JSON SHA-256. Separate purpose and audience, exact source/version and owner authority checked; no real owner receipt or authenticate/authorize method implemented. Missing, stale, altered or contradictory evidence holds affected path; source corrections preserve unaffected accepted work and known current-head selection. No actual identity, retention/revocation, conflict-of-interest policy, quorum, bylaws, verified venue resources, volunteer eligibility, staffing safety, data rights, editorial/publishing contract, owner API, receipt signature, transport or institution accreditation asserted. Real adoption requires local owner confirmation and exact permitted version/interface.

## Reproduce

From repository root:
```sh
python -m orkestra validate
python -m unittest discover -s tests -v
node --test tests/launchpad.test.js
python library/packs/env-association-nonprofit/0.1.0/check_replay.py
python library/packs/env-association-nonprofit/0.1.0/check_replay.py --report
python library/packs/env-association-nonprofit/0.1.0/check_replay.py --public-summary
python -m orkestra preview library/packs/env-association-nonprofit/0.1.0/composition-request.json
python -m orkestra preview library/packs/env-association-nonprofit/0.1.0/composition-lean.json
python -m orkestra assembly library/packs/env-association-nonprofit/0.1.0/assembly-request.json
```

Tests cover accepted-versus-committed, decline, reordered commit, wrong actor/recused reviewer/denied or stale mandate, invalid shift offer, stale booking, scope/permission/receipt mismatch, venue confirmation, independent tally, anonymous tally shape, unreviewed or stale summary, private fields, missing acknowledgement and separate lean fixture-port case. Fixed checker is not a generalized workflow, policy or booking engine. Validation and digests in REVIEW.md and validation.json. A passing candidate preview is not owner activation; required and optional unresolved paths remain separate.

Reuse proposals after I001: R010, R034, R058, R085, R089, R087; E003 may later propose a separately authorized published event-time reference, never source memberships, rosters or votes. E001 may separately consume a reviewed aggregate publication reference if owner-authorized. No sibling imports or real cross-Universe edges. Real published reference would require exact owner/instance, Universe/World/release, publication type/key/version, digest, permissions, rights, retention and correction policy. Keep those contracts unresolved until adopted.
