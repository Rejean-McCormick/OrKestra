# E036 — Early childhood and primary education

**Version 0.1.0, revised candidate design only.** Four functional boundaries for early-learning activity planning, classroom learning access, school scheduling and private guardian communication. This is a data-minimizing composition and local fictional rehearsal, not a school management system, attendance service, translated communication provider, assessment engine, or native World release. All identifiers, days, rooms, learner keys, family notes, route drawings, inventory and receipts are deliberately fictional. No real child record, grade, school, guardian relationship, school policy, facilities access, or message delivery is represented.

## Model and recipe map

| Model / department | Local role responsibilities (verified focal W references) | Dossiers | Lean / Full |
|---|---|---|---|
| early-learning / daycare | w017 educator (W017) reviews activity materials, proposes successor board and checks expiry; w002 guardian (W002) offers generic preference and checks the generic view. Educator accepts only fictional current board. | activity-board | — / yes |
| primary-classroom / instructional team | w015 teacher (W015) receives own scoped minimal learning request, plans activity, accepts schedule receipt and offers own learner private task; w011 pupil (W011) proposes generic route drawing and inspects class view. Teacher reviews only fictional work and accepts current room response. | private-learning-request, classroom-plan | yes / yes |
| school-coordination / scheduling | w018 principal (W018) reviews class-level request and hypothetical room availability, proposes corrected schedule and receipt; w015 teacher (W015) confirms activity needs, not individual accommodation. Principal's authority is simulated only. | room-review | — / yes |
| guardian-communication / private family channel | w002 guardian submits scoped request and confirms readable current task; w015 teacher authors task; w030 interpreter (W030) flags stale text, may review task facts only with separate qualified scope. Guardian receipt is fictional, not approval of attendance or learner outcome. | family-task-receipt | yes / yes |

All six focal roles have byte-verified W references. Named collaborating actors in upstream workflows are not automatically native roles here: W002's class teacher and W018's teaching team are mapped by analogy to W015; the W030 interpreter pattern is adapted to a task-version review, not a real translation. Actual school staffing, centre lead, timetable clerk, facilities, language reviewer, guardian relationship and teacher authority are institutional review gaps. No new native IDs or role grants.

**Lean-starter:** classroom + guardian communication; default primary-classroom, typed coordinates relation for proposed private request/current task response. Review any needed scheduling with actual school owner outside this starter (not qualified by omission). **Full-environment:** four models, default primary-classroom, two coordinates relations (classroom–guardian and coordination–classroom) and a generic reference relation from early learning to guardian communication. Relations are design intent, not native readable edges. Early-learning operations remain a separately scoped daycare application instance, even if the organization hosts both; generic wording could be reused only after owner rights/receipt review. A different legal institution must get independent scope/identity/owner grant and no cross-Universe native edge. The variant school-b is a small independently operated school with lean starter, language parameter fr and separate territory. It does not share the school-a teaching or guardian records; the language parameter is no translation or permission. Both recipes use organization, territory, language; actual instance and native keys remain unassigned.

## Source-to-local role and pattern mapping

The mapping is **pattern analogy**, not a native decision conversion or replication of the source workflows. Native source guard is recorded separately from local fictional acceptance; local evidence check is not a Workflow Studio decision. See source-verification.json for exact workflow/pattern/World locators and digests. W002 private date and Plan B catch-up, W011 classroom model route, W015 separate anonymous diagram/private assessment, W017 scoped correction/expiry and no names on shared board, W018 class-level room and accessible-route review, and W030 precise current offline record are the specific source concerns reused. No actual pickup, student assessment, physical access determination or real translation is performed.

| Model / local step | Native W / decision / pattern | Source actor → local role | Source guard |
|---|---|---|---|
| early-learning / activity-intake | W017 / D01 / M01 | Early childhood educator → w017 | false |
| early-learning / family-preference | W002 / D01 / M01 | Parent or guardian → w002 | false |
| early-learning / revise-activity | W017 / D03 / M16 | Early childhood educator → w017 | false |
| early-learning / family-check | W002 / D03 / M14 | Parent or guardian → w002 | true |
| early-learning / educator-close | W017 / D05 / M54 | Early childhood educator → w017 | true |
| primary-classroom / private-intake | W002 / D02 / M16 | Class teacher → w015 | false |
| primary-classroom / route-draft | W011 / D04 / M42 | Primary school pupil, age 8 → w011 | false |
| primary-classroom / review-task | W015 / D04 / M57 | Primary school teacher → w015 | true |
| primary-classroom / room-accept | W018 / D05 / M26 | Teaching team → w015 | true |
| primary-classroom / peer-view | W011 / D06 / M56 | Primary school pupil, age 8 → w011 | true |
| primary-classroom / catchup-offer | W002 / D04 / M49 | Class teacher → w015 | true |
| school-coordination / slot-request | W018 / D01 / M03 | School principal → w018 | false |
| school-coordination / teacher-confirm | W018 / D05 / M26 | Teaching team → w015 | true |
| school-coordination / room-check | W018 / D04 / M30 | School principal → w018 | true |
| school-coordination / schedule-receipt | W018 / D06 / M47 | School principal → w018 | true |
| guardian-communication / notice | W002 / D01 / M01 | Parent or guardian → w002 | false |
| guardian-communication / teacher-response | W002 / D04 / M49 | Class teacher → w015 | true |
| guardian-communication / language-check | W030 / D01 / M40 | Interpreter → w030 | false |
| guardian-communication / guardian-receipt | W002 / D05 / M37 | Parent or guardian → w002 | true |

## Executable multi-model rehearsal

Reproduce from checkpoint root:

```sh
python library/packs/env-schools-early-primary/0.1.0/check_rehearsal.py
python -m orkestra preview library/packs/env-schools-early-primary/0.1.0/composition-request.json
python -m orkestra assembly library/packs/env-schools-early-primary/0.1.0/assembly-request.json
python -m orkestra assembly library/packs/env-schools-early-primary/0.1.0/assembly-reversed.json
python -m orkestra assembly library/packs/env-schools-early-primary/0.1.0/negative-binding-pin.json
```

Last command must reject the wrong exact overlay pin; reversed context requests must produce identical deterministic assembly. The rehearsal uses fixed authored evidence; no generic engine or external call. Domain checker verifies successor records, exact role/context/field-specific fixture policies, current source byte-derived digests, receipt digests, selection rules and scope. It does not execute upstream decisions.

### End-to-end absence activity: school-a

1. **Guardian → primary classroom:** fictional private notice for 2030-05-10 (only a school-local fictional learner key, date, and catch-up request). Fixture policy checks current notice revision and exact recipient teacher role; teacher's authored acceptance receipt binds the envelope digest. Family reason and contact never travel.
2. **Classroom:** independent generic route draft already exists. Teacher retains it and private request receipt, revises the class model from four to three participating stations, Plan A → Plan B (square, ramp, new door, counter). Only activity code, date, proposed slot and generic access requirement go to coordination, not individual presence or station count.
3. **School coordination:** teacher confirms exact slot envelope. Room A has an otherwise committed fictional hold; stale r1 schedule response rejected. Principal checks table of fictional holds (room B free and generic model accessibility requirement matching) and proposes r2 tied to exact request and review evidence. Until current receipt, classroom room acceptance, class board and private response remain held. Guardian request, independent draft, plan revision and confirmation are retained; daycare independently completes.
4. **Classroom receives corrected schedule:** room B and morning-2. Teacher accepts exact current schedule receipt. Fictional generic class view receives only model activity, Plan B, route, room and slot. Separate private task for the same opaque learner key links current plan, original request receipt, and schedule receipt. The task envelope to guardian contains only plan, date and prompt; no raw learner key, other pupils, private teacher note, room inventory, or family reason.
5. **Guardian:** cached Plan A text is rejected, even if its old receipt is internally consistent. Optional interpreter port is unavailable, no review or receipt claimed; the fictional guardian understands the already readable English text. A checked one-page fictional Plan B prompt replaces the cache and is confirmed against exact private envelope digest. If language support is required, keep guardian receipt held; teacher's current board/task remain reviewable, and do not substitute an untranslated or unreviewed copy. This is a structured text fixture, not an actual translation, language validation or real paper delivery.
6. **Independent early-learning branch:** fictional daycare-a activity inventory drops three picture-sort trays to two. Educator holds stale board, retains generic family preference and prior board, verifies revised r2 inventory and generic view. Guardian sees only activity, tray count and regular slot. No primary notice, learner key or school schedule travels. Only current board remains active; previous board retained historically. school-b model record remains independently pinned and unchanged.

| Rehearsal measure | Exact expected fictional result |
|---|---|
| Primary activity | 4 → 3 stations, Plan B, room B; 1 private catch-up receipt; 0 disallowed class-view fields |
| Coordination | current schedule r2; no conflicting hold in selected room; stale r1 rejected |
| Family communication | task r2, 1 current private receipt, 0 extra requests in the provided request log; optional language path unavailable |
| Required language support variant | guardian receipt held; current classroom board and task offer retained |
| Early-learning | 2 trays, board r2, 0 outdated active board entries |
| Independent school | unchanged exact original record digest; no transferred record |

The fictional receipt's envelope digest binds the local source/recipient/projection/revision. Its identifiers and `fixture_permission` are **test inputs only**, never owner grants, real signatures, memberships or delivery proof. Native permission/effect flags are always false; actual receipt expected fields (contract version, owner identity, recipient binding, authorized audience, revision and expiry, verification and consequence) must be qualified before use. No real retry or external effect. For real cross-Universe reuse use future owner-authorized publication references with separate rights and receipt, never native inter-Universe data edge.

### Holds, corrections and unresolved cases

- Missing fixture permission, revoked grant, mismatched policy or role, foreign scope/application instance, stale or mismatched source digest, extra payload, wrong receipt, wrong predecessor or unconfirmed teacher, conflicting room and unreadable/required language support all cause local rejection or explicit hold. Independent work and prior record versions survive. No automatic reassignment, approval, promotion, deletion or fallback to a weaker scope.
- Corrections require same scoped record ID/model, incremented revision and exact predecessor digest. Receipt for old revision cannot admit new content; new review is needed. Source mismatch/unavailable evidence is not proof of contradiction; actual owners must resolve real records. A fictional response may demonstrate readiness for review, not actual grant or deployment.
- The class view never exposes attendance identity, reason, family contact, capacity impact tied to an identifiable child, individual task, assessment, teacher note or language needs. School coordination gets only class-level schedule request and generic requirement. Private notices and records stay in their scoped departments. The fixture has exact allowlists and tests rejecting a grant that tries to expand its own projection.

## Owner capability boundaries

| Model | Required reference / handoff proposal | Optional design references / proposals |
|---|---|---|
| early-learning | koa-workflow.role-rehearsal; ekole.learning-workspace | kontexte.mission-frames; kompose.educational-rehearsal |
| primary-classroom | koa-workflow.role-rehearsal; ekole.learning-workspace | kontexte.mission-frames; ekole-quebec.quebec-curriculum (proposal); akor.collaborative-mission; kolor.role-illustrations |
| school-coordination | koa-workflow.role-rehearsal; orgo.operational-work | kontexte.mission-frames; kin-city.spatial-simulation (proposal); kompose.educational-rehearsal; konnaxion-worlds.world-pack |
| guardian-communication | koa-workflow.role-rehearsal; ekole.learning-workspace | kontexte.mission-frames; akor.collaborative-mission |

The overlay pins exact catalogue and pack bytes, dependencies require the source/owner review before a proposed handoff, and assembly explicitly shows required owner handoffs blocked and optional curriculum/spatial proposals unresolved. No native availability inferred. Kontexte frame candidates: `tuteurs-temporaires` (differentiated activities), `carte-incomplete` (map evidence), `horaires-contradictoires` (schedule conflicts), `invitation-multilingue` (multilingual message). Suggested age levels are source references, not approval of specific curriculum. Ekole neutral engine owns local learning state, separate teacher/learner view and education records. Ekole-Quebec is separate candidate content (202 courses), not school approval, and no particular licensed/approved course selected. Institution-specific content, applicability, grade level, curriculum, academic site and enrollment membership require local confirmation; academic-site owners retain separate authority, no automatic academic site binding or integration. Akor participation is no teacher/student role grant. Kompose rehearsal is not operational Tandem; Orgo owns case/task/effect and operational Tandem. Kolor visuals are not identity or permissions; no artwork generated or copied. Kin-City virtual spatial test is not physical room safety or Place publishing. Konnaxion-Worlds owns native Universe/World control plane; inspiration refs `world:koali-scenario-mosaic/ksm-ekole` and `world:unesco/unesco-education` are snapshot-only, not imported Universes. No DaaT active connections or IK profile adoption.

## Privacy, freshness and adoption

| Record/field | Scope / candidate audience |
|---|---|
| Reason, contact, family language preference | Private guardian context; no classroom feed, coordination or interpreter export |
| Opaque learner key, date and requested catch-up | Fictional guardian-to-own-teacher permitted fixture only; not a public calendar entry |
| Individual task and teacher note | Teacher and own learner/authorized guardian via separate current task projection; note remains private |
| Class route, plan, room, slot | Generic class board only after current scope-reviewed schedule; no individual details |
| Activity code/date/slot/generic access requirement, proposed room receipt | Principal/teacher class-level only; no individual accommodation or attendance |
| Daycare activity, trays and regular slot | Separate daycare generic family-facing scope only |
| Optional interpreter | Exact task facts only after own scoped review permission; currently unavailable |

All dossier seeds fictional/not_applicable, no review date or real public source. The SmartDump is 2026-12-23 snapshot with byte evidence, not current deployments or source truth. Source refs only; upstream licenses and redistribution rights not inferred. Local owners must establish institution, education/daycare mandate, specific native instances, school district and curriculum authority, identity/guardian relation, class enrollment and teacher assignment, records access, child privacy and retention policy, accessibility and language support, actual scheduling holds and facilities, delivery and withdrawal rules, rights and current owner contracts. No externally sourced factual or personal data. All repository docs in English; retain source-native IDs.

Proposed future reuse only after I001 review: R002 family link/request, R011 route activity, R015 criteria/anonymous diagrams and private feedback, R017 scoped revision/expiry, R018 scheduling/access and R030 versioned language-access verification. No sibling pack is imported or treated as admitted. The pack is ready for local inspection/adaptation, not owner-qualified operation. See REVIEW.md, source-verification.json and checkpoint-digests.json.
