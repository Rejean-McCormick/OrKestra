# E002 — Family and household

Candidate design only, version 0.1.0. This reusable offline composition models shared decisions, a calendar, a consented chore, support, private notes, school catch-up, home projects and meal coordination. It operates on fictional local fixture records, not native accounts or actual households. The model is neither a deployed World nor a household scheduler, clinical support plan, procurement system or access-control engine.

## Work boundaries and recipe matrix

| Local model | Actors and responsibilities | Dossiers (all fictional) | Lean | Full |
|---|---|---|---|---|
| household-coordination | Guardian proposes event and accepts chore; host approves event/alternate interval; caregiver accepts or refuses availability and owns individual note; visitor independently accepts only a proposed interval | calendar; support-review | yes | yes |
| parent-and-guardian-communication | Guardian sends scoped request, checks task-only preview and confirms received copy; class teacher controls current classroom drawing, correction and family delivery. Pupil participates with guardian; no invented independent account or grant | school-request | yes | yes |
| home-projects | Tenant owns private ticket request/acceptance; repair worker corrects same-item note; homeowner controls separate scope comparison; two fictional contractors each respond to current sketch, never see competing replies | repair-ticket; quote-review | no | yes |
| meal-planning | Host supplies accepted event time/headcount; cook compares same-wait sample and accepts exact roster revision; taster accepts attributed observation only | meal-roster | no | yes |

These are working boundaries, not one World per person. Lean is a two-model household with school coordination only; full also includes independent tenant/work and homeowner/comparison subscopes, and meal planning. Both default to household-coordination and parameterize organization, territory and language. Beta is an alternate small household with a craft afternoon, different school material, independently accepted event and no home or meal model; its French language parameter is not a translated owner contract or an interoperability claim. The typed local `references` relations are consumer-to-source intentions, not membership, access, shared identity or native cross-Universe edges.

## Owner and least-privilege mapping

Every model uses required Workflow source references and optional Kontexte framing references. The actual source frame IDs (not a new mission bank) are:

| Model | Kontexte frames | Required owner handoff proposal | Optional path |
|---|---|---|---|
| Household | horaires-contradictoires; coup-de-main | Orgo operational-work (only a candidate for work/calendar chores; no family authority presumed) | Kor mobile projection; Konfid policy-binding reference only |
| School | message-fragmente | Ekole learning-workspace (local pedagogical state; teacher acceptance and family institutional access unresolved) | Wormhole context-navigation, owner resolver rechecks policy and return point |
| Home | reparer-pour-un-autre | Orgo operational-work (ticket/scope tasks only; neither property authority nor binding contract) | Médiathèque evidence custody, not source/acceptance authority |
| Meal | repas-partage | Orgo operational-work (coordination only, no culinary recipe, restriction record or safety authority) | none beyond frame reference |

Akor is not required for a private lesson receipt; it is a collaborative learning mission owner, not a household organizer. KeyFlow local parameter forms are optional future form review, unnecessary for these fixed requests. Spek editorial recipe/layout capability is not a food recipe owner. Worlds source inspiration is `world:koali-scenario-mosaic/ksm-recipes` and `world:koali-scenario-mosaic/ksm-ekole` (archived 0.5.0; no import, installation or release selection). Exact source archive and byte pins are in REVIEW.md and rehearsal.json. Konfid policy bridge is not an adopted shared grant; an app-local policy and membership check remain obligatory. No DaaT connection, IK adoption, native execution, credentials or owner mutation.

## Source mapping

W002 guardian, W003 caregiver, W004 tenant, W005 homeowner and W047 cook source JSON and original exceptions are pinned in rehearsal.json. Collaborators are actor labels observed in those workflows rather than separately invented W IDs. Host is an analogy to W003's host choice (not its own native W ID); guardian calendar proposal and event acceptance are analogies, not school authority. Visitor derives from W003's first/second visitor; teacher from W002; repair worker from W004; contractors from W005; taster from W047. No independent pupil account, repair coordinator authority or assistant cook grant inferred. Native source graph retained as evidence; local steps are intentionally narrower analogies, not native IDs or a complete replay of each role laboratory.

| Model / local step | Local actor | Source decision / pattern | Source actor | Source guard |
|---|---|---|---|---|
| household-coordination / propose-event | guardian | W002:D01 / M01 | Parent or guardian | false |
| household-coordination / check-host | host | W003:D01 / M07 | Family caregiver | true |
| household-coordination / check-availability | caregiver | W003:D04 / M30 | Family caregiver | true |
| household-coordination / review-coverage | visitor | W003:D02 / M10 | First visitor | false |
| household-coordination / accept-event | guardian | W003:D04 / M30 | Family caregiver | true |
| parent-and-guardian-communication / private-request | guardian | W002:D01 / M01 | Parent or guardian | false |
| parent-and-guardian-communication / prepare-plan | teacher | W002:D02 / M16 | Class teacher | false |
| parent-and-guardian-communication / check-class-view | guardian | W002:D03 / M14 | Parent or guardian | true |
| parent-and-guardian-communication / recover-copy | teacher | W002:D04 / M49 | Class teacher | true |
| parent-and-guardian-communication / accept-task | guardian | W002:D05 / M37 | Parent or guardian | true |
| home-projects / tenant-request | tenant | W004:D01 / M01 | Tenant | false |
| home-projects / scope-review | homeowner | W005:D01 / M03 | Homeowner | false |
| home-projects / correct-work-note | repair-worker | W004:D04 / M22 | Repair worker | false |
| home-projects / correct-quote | contractor | W005:D02 / M52 | First contractor | false |
| home-projects / accept-ticket | tenant | W004:D05 / M36 | Tenant | true |
| home-projects / accept-scope | homeowner | W005:D05 / M06 | Homeowner | true |
| meal-planning / accept-event-ref | host | W003:D04 / M30 | Family caregiver | true |
| meal-planning / prepare-trial | cook | W047:D01 / M16 | Cook | false |
| meal-planning / check-pair | cook | W047:D04 / M20 | Cook | false |
| meal-planning / review-observation | taster | W047:D05 / M55 | Taster | true |
| meal-planning / accept-roster | cook | W047:D06 / M48 | Cook | true |

Source true guards are not local/policy grants. Local proof checks are explicit for all checkpoints, even when the source guard is false. W003 M29 shortened overlap and host approval; W002 M24 blank-link family-folder recovery; W004 M04 wrong-drawer correction; W005 M42 stale-sketch replacement; W047 M32 equal waiting-time comparison are exception inspirations. Full source native prerequisites, actor labels, guard flags and exceptions remain in the fixture's source_workflows map. Local checkpoints are the pack scenario DAGs, not changes to Workflow Codex. A qualified owner could inspect original role files in pinned native tooling following owner instructions; no native runner is invoked or claimed.

## End-to-end rehearsal (alpha, full)

Start from explicitly fictional EVENT-A revision 1, a shared Saturday event. Revision 2 has a parent digest and explicit host/guardian accepts tied to its exact bytes. The current-head fixture determines which revision may be projected; stale revision 1 is not a fallback.

| Phase | Calendar | Planned meal count | Support | Covered / uncovered minutes |
|---|---|---|---|---|
| initial | r1 14:00–16:00 | 3 | caregiver accepts r1 | 120 / 0 |
| changed | r2 15:00–17:00 | 2 | caregiver refuses r2; unassigned | 0 / 120 |
| recovered | r2 15:00–17:00 | 2 | caregiver remains unassigned; host and alternate visitor explicitly accept 15:30–16:30 | 60 / 60 |

No inferred attendance, availability, coverage fitness or automatic assignment. The calendar has its own host/guardian approval; review-coverage and final scenario closure may stay held when a new support response is missing. Meal consumes planned count/time for the accepted event only; this does not depend on completing support coverage or prove that attendance has occurred. The independent chore accepted by guardian remains. The individual note is a holder-only fictional record; neither note nor refusal reason appears in household/shared, class, meal or home projections.

School entry: guardian privately requests one catch-up task on FICTIONAL-DAY. Independent current plan preparation and class privacy review; blank link prevents family receipt. Teacher checks textual Plan B r2, guardian confirms receipt; class view is only task_status. After acceptance, purpose-limited time-block receipt gives household only a private learning reminder 18:00–18:15. Beta independently uses 19:00–19:15. This is a textual fixture, not a real drawing or verified student outcome. Source W002 measure is the number of repeat requests for current drawing/next task; our fixture has one request and one checked recovery, no repeated request evidenced, no real-world measurement.

Home entry: tenant ticket A and homeowner sketch A are distinct record scopes. Wrong pantry-drawer note (r1) becomes same cutlery-drawer note r2, worker confirms, tenant accepts. Only appointment window 11:00–11:30 may reach household. Independently contractor 1's outdated two-shelf sketch is held while contractor 2's current reply stays available; corrected reply includes all five scope lines for r2. Homeowner reviews exactly one difference (remove-bookcase); no purchase, price, repair instruction, property connection, actual work or financial recommendation. Tenant and homeowner acceptance are independent. Source measures concern correct repair and comparable scope; fixture has one corrected ticket and one remaining scope difference.

Meal entry: accepted event receipt and independent fictional recipe pair (reference r1). Old sample waits 2/8 min unequal; set aside and compare replacement r2 waits 3/3 min and equal nominal quantities (100g fictional sample metadata, not a cooking or dietary instruction). Taster reviews a single attributed fictional texture observation, not general truth. Cook confirms exact current roster revision; output updated time/headcount, no identity, restrictions, medical detail, food safety or calorie guidance. Missing event reference holds roster, not independent approved observation; unequal replacement holds observation and roster closure. The explicit source comparison concern is control of waiting times; no publication authority.

## Privacy projection and candidate receipt interfaces

| Audience | Allowed local fixture fields | Never included / authority gap |
|---|---|---|
| Invited household, exact scope | event ID/revision/day/title/time/planned count, support status and coverage minutes without personal reason, accepted chore, school time block only, home appointment time block only, meal roster time/count | private note, family circumstances, private contacts, school material, ticket/work notes, quote details, entry codes, dietary restrictions, other household |
| Caregiver individually | personal note ID/text only via holder/scope marker | no shared forwarding or access by role translation |
| Teacher for exact lesson | request date and learning request | family circumstances/contact, unrelated household records |
| Guardian for lesson | current checked lesson ref/revision/sheet/prompt after receipt | other pupils, institutional accounts or class data |
| Class task view | task_status only | absence details, lesson request, family identity or note |
| Tenant / worker or homeowner / each contractor | their own separate scoped ticket or current scope reply in fixture; no global view | other subrecord or competing firm reply; no real access |
| Meal cook/taster | minimal event ref plus time and planned headcount; private local sample and limited observation | support reason, school/home details, personal restrictions |

Cross-model fixtures are explicit candidate receipts with classification, source and target model, scope, kind, exact source reference/revision, minimal payload, purpose-limited consent marker, native_effect=false and canonical JSON SHA-256. Check exact values, revocation/missing/foreign markers, role-specific acceptance and owner/source revision; no live sharing. SHA-256 here proves only local bytes, not identity or consent. New version requires new acceptance; a missing current record holds dependent outputs; missing evidence differs from contradictory evidence. Separate scopes are independent even with the same recipe, role labels or language. Real institutions must confirm invite/membership, authorized representatives (including school/family roles), ownership, record visibility, receipt format, source freshness, confidentiality, acceptance, retention and correction. These proposed receipt forms are not adopted owner contracts.

## Reproduce and adapt

From the repository root (requires the frozen checkpoint, not sibling assignment artifacts):
```sh
python -m orkestra validate
python -m unittest discover -s tests -v
node --test tests/launchpad.test.js
python library/packs/env-family-household/0.1.0/check_replay.py
python library/packs/env-family-household/0.1.0/check_replay.py --report
python -m orkestra preview library/packs/env-family-household/0.1.0/composition-request.json
python -m orkestra preview library/packs/env-family-household/0.1.0/composition-lean.json
python -m orkestra assembly library/packs/env-family-household/0.1.0/assembly-request.json
```

The fixed Python checker tests synthetic records and produces replay-results.json. It is not an engine, native API or generalized security verifier. Its negative cases exercise stale head, missing/corrupt actor consent, absent alternate, revision mismatch, incorrect drawer or stale quote, unmatched sample, foreign receipt, denied marker and distinct alpha/beta scopes. A failed owner assembly path is correctly blocked: local preview is not an install. See validation.json for actual results and REVIEW.md for precise byte pins and limitations.

Possible future reuse: role laboratories R002, R003, R004, R005 and R047 after I001 review; E001 personal hub might link only a separately opted-in time-block publication (not the individual note); family/community context must be explicitly authorized at the owning institution. No sibling pack or cross-Universe link is required in these recipes. Adapt fixture parameters locally, obtain owner-reviewed interfaces before replacing fixture ports, and produce new versioned artifact/digests rather than altering an admitted immutable candidate.

