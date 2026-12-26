# E006 — Municipal direction and council

**env-municipal-general@0.1.0 | candidate design only.** A reusable municipal coordination environment, not a city administration, financial system, council voting system or installed software. Fictional approved scope, schedules, budget-interface extracts, observations, roles and candidate receipts are local test data. No live officeholder, departmental mandate, entitlement, appropriation, decision or effect is inferred.

## World and responsibility boundaries

The four models are reusable work boundaries. Neither a model nor a recipe is an actual native World. All role labels identify exercise participants; roles do not grant membership, rights, private access, public authority or a mandate. Native owners retain data and execution.

| Model | Participants and proposed local responsibility | Private source / authoritative owner | Candidate output and recipient |
|---|---|---|---|
| council-workflow | Mayor W033 frames and acknowledges **already** approved fictional scope; Municipal councillor W034 records disclosure and review; Council clerk (named W033 collaborator, W097 Records officer analogue) checks actual selected fictional minutes, not a new vote | Separate council/records membership and minutes; owner-controlled civic decision, Konnaxion civic context and clerk's actual documentary authority, Médiathèque only custody | Exact decision reference, project, r2 scope and synthetic review receipt to coordination and communication after independent acceptance |
| general-coordination | Municipal project coordinator W035 takes exact scope, records observations and checks plan-vs-field; Project manager W059 reconciles two departmental reports and both explicit simulated reviews | Separate department/project context; department owners retain schedules and field evidence; Orgo owns actual case/task/effect. Role is not permit/site authority | Scoped two-site plan reference, observed/pending status to dossier and communication; no raw department or observation records |
| dossier-oversight | Accountant W054 compares saved fictional estimate versions against declared ceiling and scope; W035 inventories sites and checks alignment, acknowledges reviewed interface status only | Separate finance/dossier instance and restricted estimates; actual accounting/appropriation owner not established. Orgo proposed review tasks; Médiathèque candidate custody for accepted extracts, not budget authority | Exact decision version and interface state “estimate-reviewed-not-authorized” to communication, no budget amounts or spend permission |
| decision-communication | Public service counter clerk W036 prepares exact public candidate; Municipal councillor W034 reviews approved scope/observed status and privacy. No actual publication mandate implied | Separate editorial/release membership; owners validate public scope/rights; Konnaxion candidate civic projection only, no finalized state | Candidate closed six-field scope/status summary and local readback, no native publication |

The clerk is a real named collaborator in W033 source, not an independent W role invented here; W097 is a restricted-record/version analogue. Other actors have exact focal source W IDs; local allocation still needs institutional and owner review. No global identity/grants. Other departments remain separate; no new engine, runtime, budget ledger, political decision authority or native calendar.

## Source role/pattern coverage matrix

Source W files and patterns are pinned; local step IDs are new analogies, not source decisions or native execution. The following are specific source anchors, not one-to-one native mappings.

| Model / local step | Role / local pattern | Verified source W/decision or pattern analogy |
|---|---|---|
| council scope | W033 / M03 set scope | W033 D01 M40 identifies missing approved benches; local M03 scopes review, not a vote |
| council minutes | W033 named Council clerk, W097 analogue / M38 | W033 D02 M38 verifies adopted minutes; W097 Records officer for restricted version control |
| council disclosure | W034 / M22 | W034 D02 M22 discloses volunteer connection; preserve review separately |
| council accept | W033 / M26 | W033 D05 M48 checks both owners before publication and W036 D02/D05 M26 acknowledge receipt; local receipt only |
| coordination receive | W035 / M26 | W035 D01/D02 M40/M38 flags and checks source; W036 D05 M26 receipt analogue |
| coordination compare-dates | W059 / M40 | W059 D01 M04 revised milestone; W035 D01 M40 flags conflict |
| coordination observe | W035 / M17 | W035 D03 M17 site supervisor observation and D04 M23 separates authorization/actual opening; W033 D06 M17 installed evidence; local W035 coordinates evidence, not field authority |
| coordination agree-plan | W059 / M29 | W059 D04 M29 revised plan, D05 M07 team agreements; no actual approval |
| coordination status | W035 / M23 | W035 D04 M23 authorization time versus actual observation; W033 D07 M59 closure only after observation |
| dossier receive | W035 / M26 | W036 D05 M26 receipt analogue |
| dossier extract | W054 / M16 | W054 D01 M16 retains original reporting extracts |
| dossier inventory | W035 / M09 | W033 D03 M09 independent work-source inventory; W035 D02/D03 separates official and field sources |
| dossier review | W054 / M33 | W054 D06 M33 reporting analyst second check; W054 D04 M23 record comparison; local accountant reviews sample interface only |
| dossier accept | W035 / M26 | W036 D05 M26 explicit receipt, not budget authority |
| communication receive | W036 / M26 | W036 D02/D05 M26 private receipt/acceptance |
| communication draft | W036 / M24 | W034 D05 M24 adapts invitation, W033 D05 M48 decision plus verification |
| communication review | W034 / M33 | W034 D04 M06 chair's independent choice, W054 D06 M33 second review analogue; not role authority |
| communication readback | W036 / M53 | W036 D06 M53 confirm delivery from recipient view; W035 D05 M48 verified notice |

Additional source role mapping: W033, W034, W035, W036, W054 and W059 are exact focal workflows; W097 is an explicitly reviewed analogue. Native exception patterns in the originals remain owner-specific; the new local interruption before each step is source-inspired (historical draft, conflicting departmental schedule, stale estimate, misleading disclosure). No exact native conversion asserted.

Kontexte existing frames: conseil-du-village (council work), horaires-contradictoires (scheduling), budget-marche (budget interface), bulletin-local (decision communication). Consult existing frame index and RoleFrame; no mission bank replacement.

The three world:levis/levis-direction-generale, world:levis/levis-finances, world:levis/levis-affaires-juridiques-greffe are exact upstream references to 0.5.0 nested YAML baseline dated 2026-09-29, persona-projection seed metadata. These are archive design references, not actual municipal competence, current installation or permission. Do not copy the legacy Universe, role profiles or scenario data. Konnaxion-Worlds owns acceptance/WorldRelease; Manager preview and explicit load are different operations, neither used here.

## Recipes and reusable composition

| Recipe | Local bindings / default | Typed candidate references | Use |
|---|---|---|---|
| lean-starter | council-workflow (default), general-coordination | coordination references council scope receipt | Small institution with separate records and coordination roles, independent scopes |
| full-environment | council-workflow (default), general-coordination, dossier-oversight, decision-communication | coordination references council; dossier references coordination; communication references council, coordination and dossier, with exact receipt review | Four independent work boundaries and six focal roles, plus named clerk analogue |

Both recipes parameterize organization, territory, language. The example full composition pins pack bytes. Assembly uses case-alpha, a fictional Aster municipality, full; case-beta, a fictional Birch municipality, lean, FR locale request only (repository content English, no real translated notices). Rehearsal physically excludes dossier/communication from beta and tests refusal of alpha's receipt in beta even with same role label. All internal scopes are explicit model subscopes. Scenario step scope strings demonstrate alpha; reuse in beta requires separately generated scope-specific records (provided for lean models), never substitution of an existing receipt or membership. No native cross-Universe edge; future cross-institution read only by actual authorized publication reference, not directly through recipe. Reviewed R033/R034/R035/R036/R054/R059 role packs may be considered after I001, never dependencies; explicit fixtures implement this candidate independently.

## End-to-end mandatory rehearsal

**Conflicting departmental dates circulate; a council decision is not equivalent to implementation; track approved scope and subsequent observations.**

All inputs are fiction, with relative Day integers for comparison, not actual calendar dates or performance. Alpha's two symbolic sites F-ALPHA-NORTH and F-ALPHA-SOUTH belong to F-CASE-ALPHA-D2. r1 historical draft omits a site. Dated fictionally adopted r2 selects both. Two local departmental reports give installation-target Day 4 and Day 6. They are retained; no arbitrary choice based on title or recency. Reviewed r3 reports and explicit two-department agreement resolve Day 6 as a **plan**. One separately reviewed observation records installation at North on Day 7; South has no observation. No claim of actual field work.

| Replay phase | Completed work retained | Held / recovery | Candidate outcome |
|---|---|---|---|
| initial | council scope and councillor disclosure | minutes stale r1; hold accept until exact dated r2 selected | no approved scope receipt, no implementation |
| council-corrected | council all 4, coordination receive/compare-dates/observe | two conflicting departmental dates; independent observation inventory stays; obtain r3 agreement | adopted scope only; implementation unverified |
| schedule-corrected | coordination all 5, dossier receive/inventory | stale one-site estimate r1; retain independent list | plan Day 6, North observed, South pending |
| dossier-corrected | dossier all 5, communication receive/draft | misleading draft claims both complete and includes internal finance note; reject | exact r2 estimate review: 4+6=10 fictional planning units against 12 comparison ceiling, no actual funding/authorization |
| communication-corrected | all 18 steps across four models | corrected r2 projection explicitly reviewed and checked against readback | approved scope two sites; Day 6 plan; 1 observed, 1 pending; no public effect |

Five candidate handoffs and separate receiving acceptance: council→coordination, council→communication, coordination→dossier, coordination→communication, dossier→communication. Receipts pin producer/receiver scope, exact artifact digest, revision, explicit simulated policy/acceptance and target-specific closed payload. They are not actual owner-issued receipts. No private records traverse contexts. Council approval/source record and plan alone do not establish implementation. Diagnostic subsequent South observation on Day 9 produces all-observed *local observation diagnostic* only; cannot update existing receipt or publish until new artifact, exact revision and separate reviewer/recipient acceptance. Missing observation is unavailable, not proof of contradiction; wrong-site, duplicate or unreviewed observation is refused.

Beta's two sites and distinct Day 5/8 conflicting dates are independently generated; agreed Day 8 and one observed, one pending. No finance or communication projection exists in its lean rehearsal. Foreign-scope or stale receipt, denied policy, wrong digest, unreviewed correction, scope drift, private extra fields or claimed real grants hold the affected target and descendants. Unrelated completed branch evidence is retained. Model-local steps and DAGs are in pack.json, actual per-phase inputs, expected step states, negative cases and fixture-only receipts are in rehearsal.json. No generic workflow engine.

Metrics for this finite exercise: 18/18 alpha local steps after recovery; 9/9 beta lean steps; one of two independently observed alpha sites (one pending); count of unauthorized native effects = 0. Exact approved scope/plan/states are asserted, not operational performance.

## Dossiers and public-source research candidates

Each model has a fictional work dossier and public-source candidate. The eight seeds span council record review, department schedule/observations, budget interface/correction and communication. Research candidates for actual Lévis jurisdiction are kept separate from synthetic data, not copied/consumed.

| Model / candidate source | Dated evidence | Status / applicability gap |
|---|---|---|
| council / Lévis municipal bulletin December 2024 | December 2024 issue, exact day unverified | Session-information navigation reference; not minutes, current officeholders or current authority |
| coordination / Bilan des activités 2024 | 2024 reporting period; filename indicates 2 July 2025, exact publication date not confirmed | Report distinguishes retrospective and future plans; not evidence of current actions or departments' authority |
| oversight / Proposition budgétaire 2026 | Cover dated 26 November 2025; explicitly preliminary | Not adopted budget, appropriation or spending authority; review actual adopted record and amendment |
| communication / Stratégie lévisienne de sécurité routière 2024–2028 | Cover September 2024; exact day not established | Strategy/initiative framing, not observed delivery or current implementation |

Issuer Ville de Lévis, verified source locations and retrieval 2026-12-23; review due 2027-01-23 is proposed, not completed. Exact HTTPS URLs, dates/periods, known status, source locations, rights and applicability in source-notes.json and schema-valid source_records. Reference_only, no reuse licence established; no actual document content, names or financial facts copied. A source's cover date/period is not an effective legal date or independently verified publication day; missing dates explicitly unresolved. No raw byte pins for external web resources; no factual assertion of current operations. Specific next research: actual adopted resolution and current minutes, adopted budget and amendment, confirmed departmental report/version and dated observation, rights/access and public disclosure policy. No actual jurisdiction assumed for the fixture. These are public_source_candidate/review_required, not knowledge authority.

## Owner and least-privilege handoff matrix

| Model | Required candidate references/handoffs | Optional references/unavailable proposals |
|---|---|---|
| Council | Workflow exact patterns; Konfid scope/policy review; Konnaxion civic source scope | Kontexte frame; Manager explicit local review; Worlds owner WorldRelease admission proposal |
| Coordination | Workflow; Konfid; Orgo operational review dependent on council scope | Kontexte frame; Médiathèque optional evidence custody |
| Dossier | Workflow; Konfid; Orgo review dependent on coordination; Médiathèque proposed custody | Kontexte frame |
| Communication | Workflow; Konfid; Konnaxion projection dependent on council, coordination and dossier required proposals | Kontexte frame |

Binding IDs, need/mode, exact evidence locators, explicit dependency closure and pack/catalog hashes in bindings.json. Required unresolved blocks handoff; optional unresolved reported separately, not treated as a grant or prerequisite for local replay. Worlds/Manager optional unavailable review paths do not activate anything. Source evidence archive hashes in REVIEW. Owner local policy independently authoritative; no IK adoption, direct DB reads, actual receipt or new owner service. Proposed future receipt expectations: exact owner identity/contract version, source and target contexts, approved operation, immutable version/digest, scoped policy decision, correlation, explicit receiver decision, effect status. Existing owners must specify and qualify interface; none inferred here.

| Record/field class | Projection boundary |
|---|---|
| Exact decision_ref, approved_sites, target_day, observed_sites, pending_sites, implementation_state | Closed candidate public fields ONLY, separate owner review required; no actual publication |
| Source minutes and clerk's private detail; disclosure/briefing comments | Council records scope only |
| Source reports, role/team correspondence, actual observation proof | Coordination scope only; minimal date/status receipt only |
| Budget extract rows, ceiling, estimates, variance, working notes | Dossier scope only; receipt conveys reviewed/not-authorized status, not amounts or spend permission |
| Owner receipts, policy/grants, membership, source histories | Internal scoped review only; no role-label inference or raw cross-Universe access |
| Wrong scope, denial, stale or unknown version, unreviewed correction | No payload, no visibility or existence hint, no native effect |

## Reproduction

From repository root:

    python library/packs/env-municipal-general/0.1.0/check_rehearsal.py
    python -m orkestra preview library/packs/env-municipal-general/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-municipal-general/0.1.0/assembly-request.json

Finite local checker operates only on fiction, not external sources or owner endpoints. No authorized owner replay, UI, load or actual publication performed. See validation.json and REVIEW.md for executed checks and exact digest changes.
