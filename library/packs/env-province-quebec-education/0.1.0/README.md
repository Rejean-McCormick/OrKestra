# E017 — Quebec education services and learning policy

Reusable design-only work base for a fictional education programme revision, school readiness, accessible communication and community evidence. This pack is not an organizational chart, a real programme, an admission or a claim of authority. Eligibility, actual source records, release decisions, learning activity and permission stay with their respective owners.

## Models, roles, local responsibilities and dossier map

| Model | Fictional work context and scope | Role analogies and responsibilities | Dossiers |
|---|---|---|---|
| education-policy | case-alpha/education-policy; fictional policy office and independent constituent correspondence | W031: prepare scoped candidate, seek separate authority review; W032: collect questions, escalate misleading scope, never authorize policy | work-record (scope/version); strategic-context (dated official plan) |
| school-coordination | case-alpha/school-coordination; school-a readiness and planning, not a provincial database | W018: review scope/capacity and accept school-local plan; W019: independent evidence reviewer, no school mandate inferred; W020: fictional vocational readiness criteria, no credential | work-record (capacity); tutoring-context (dated official framework) |
| accessibility | case-alpha/accessibility; distinct school-controlled disclosure and fictional guardian perspective | W002: request and acknowledge understanding; W015: prepare minimally scoped accessible summary; W011: optional fictional comprehension observation; W018: review school-side audience and scope, not actual permission | work-record (minimum programme information); access-research (two historical reference leads) |
| public-evidence-and-consultation | case-alpha/public-evidence-and-consultation; source and feedback steward, not publication authority | W032: intake and forward reviewed themes; W019: source/review hold; W020: preserve workshop-theme evidence; W011: optional supervised fictional observation only, never approval/publication | work-record (feedback categories); exception-review (historical official consultation booklet) |

The scope keys identify **candidate design work boundaries**, not deployed Worlds or permissions. case-beta is a separate fictional organization and territory, with its own programme and school-z. Teachers, pupils, guardians, school administrators, external researchers, vocational institutions and policy offices have separate membership and data authority. School membership grants no parent access and vice versa. Academic sites and vocational institutions retain their own independent instances and evidence. An owner-qualified reader would explicitly check scope, exact publication version, audience, fields, permission freshness and owner acceptance on every read.

All student, guardian, disability/accommodation, family, assessment, individual correspondence and original consultation materials remain owner-local. There are no actual private records. Child roles are fictional and optional; a refused or absent contribution is handled as a completed local opt-out checkpoint with no observation or count disclosed, not a forced assignment. An independent reviewer may continue using the remaining explicitly allowed evidence. No guardian, pupil or teacher is assigned institutional publication authority.

## Recipes and variants

| Recipe | Local candidate worlds | Default | Relations and use |
|---|---|---|---|
| lean-starter | education-policy, school-coordination | education-policy | School plan depends on exact reviewed programme scope; a separate prospective publication interface proposes minimal information only. No guardian or consultation data implied. |
| full-environment | education-policy, school-coordination, accessibility, public-evidence-and-consultation | education-policy | Adds school-to-accessibility dependency and minimal audience-specific proposed publication; consultation references reviewed policy and coordinates optional separately consented feedback. No cross-scope data transfer. |

Both recipes take organization, territory and language. Example: case-alpha selects full-environment in English; independent case-beta selects lean-starter in French. A different hypothetical school network may use the same lean template with a new scope/territory/language and independently reviewed content; a different organization never inherits case-alpha data, roles, sources or grants. A locale parameter changes presentation intent, not semantic identity or authorization. Candidate local typed edges are not native effects. Cross-Universe reads require a future separately authorized versioned publication reference; no native cross-Universe edge is proposed.

## Mandatory rehearsal: pilot eligibility changes

Entry: fictional relative day 10, r1 lists school-a and school-b. Revised r2 lists only school-a and becomes effective day 20. r3 is a reviewed successor at fictional day 30 when the former notice is withdrawn. The independent case-beta source b1 remains separate.

1. **Policy:** scope and source checks, constituent questions gathered in parallel, minimal draft prepared, wrong all-schools notice held, exact candidate approval recorded only by the fictional owner.
2. **School:** candidate publication reference must match r2 and audience. Capacity, vocational readiness and academic review run independently, then principal merges and holds conflicting room/capacity or unaccepted source. Local receipt acknowledges r2 without roster or grades.
3. **Access:** verify school receipt, explicit audience and owner review; draft accessible minimal programme summary, supported fictional comprehension observation optional, check audience allowlist. Parent acknowledges understanding, not policy or permission. A stale/denied draft returns unavailable with no data.
4. **Consultation:** explicit fictional scope and consent prerequisites, dated source review, optional independently supplied issue categories, review and disposition. Hold an unconsented item or stale source; acknowledgements are candidate receipts only. No actual vote, outcome or publication.

For each model the pack has named step IDs, real pattern refs, role, scope, explicit predecessor DAG, evidence checkpoint and a scope-specific hold and recovery. Selected local proof labels designate evidence to prepare; they are not real owner receipts. The model exit conditions are a reviewed candidate reference or a documented hold; no automatic reassignment, authorization or native effect.

The mandatory positive school/guardian projections both contain exactly five fields: programme_id=fictional-pilot, revision=r2, school=school-a, eligibility=eligible, effective_day=20. No personal identifiers, reason for access, assessment, other school list or private counts. On denied/missing/withdrawn/wrong scope/source/audience, the output is status=unavailable with data={} and both native_effect and authorization_granted false. On reviewed r3, return the same five fields with revision=r3 and effective_day=30. Historical r1/r2 stay owner-local, not displayed as current. Missing evidence is not a contradiction; isolation of one item is not withdrawal of unrelated references.

`rehearsal.json` contains exact synthetic sources and local pins, four proposed receipt references and 17 concrete inputs/expected results. `rehearsal-evidence.json` records an ad hoc local truth-table comparison against the authored criteria (17/17); no native workflow, identity, permission, version service, actual publication or owner receipt was exercised. `validation.json` records actual CLI checks.

## Source-to-local role and pattern mapping

Each source role file is `kOA-Workflow_Code_snapshot.zip / data/roles/Wnnn.json`; native decision IDs below were observed, not executed. Local pattern selection is an analogy; newly combined decisions are not a verified native mapping. All selected M keys are drawn from the frozen upstream registry. See pack.json for exact per-step mapping.

| W key | Observed decision/pattern sequence | Selected local pattern analogy |
|---|---|---|
| W031 | D01:M03 D02:M38 D03:M09 D04:M24 D05:M35 D06:M48 | scope M03, source M38, audience M24, simulation acceptance M35; no publication |
| W032 | D01:M01 D02:M07 D03:M44 D04:M26 D05:M52 D06:M26 | questions M01, consent prerequisite M07, escalation M44, acknowledgement M26 |
| W018 | D01:M03 D02:M10 D03:M17 D04:M30 D05:M26 D06:M47 | scope M03, capacity M10, merge M30, acknowledge M26; audience restriction M14 is local analogy |
| W019 | D01:M46 D02:M09 D03:M38 D04:M23 D05:M43 D06:M42 D07:M59 | verify evidence M38; second review M33 is a local analogy, not an observed W019 decision |
| W020 | D01:M08 D02:M20 D03:M19 D04:M57 D05:M37 D06:M58 | completion criteria M08, preserve evidence M58, no certification |
| W002 | D01:M01 D02:M16 D03:M14 D04:M49 D05:M37 | request M01, confirm understanding M37; no ability to grant access inferred |
| W015 | D01:M08 D02:M20 D03:M20 D04:M57 D05:M24 | adapt summary M24; student feedback remains private |
| W011 | D01:M31 D02:M17 D03:M06 D04:M42 D05:M32 D06:M56 | local observation M17 / explanation M56; never authorize |

Observed World/topic pointers: `legacy:ethikos-elections-quebec-2026-fr`, `dossier:ai_education`, `world:unesco/unesco-education`. These are archival inspirations, not current facts or institutional partnership. Kontexte's verified `docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md` lists the existing frames `affiche-service`, `mode-emploi-visible`, `maquette-accessible`, `notice-ambigue`, `conseil-du-village` and `photo-ou-pas`. Candidate reuse: service notice and ambiguity for policy/access, visible instructions and accessible model for teaching, class council/photo consent for fictional consultation. Do not invent new native missions, synchronize underlying Worlds or treat frame selection as deployment. The second catalogue evidence file `docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md` distinguishes role-frame capabilities from server permissions. Native mapping and review remain open; R002/R011/R015/R018/R019/R020/R031/R032 are potential reuse after I001, not dependencies or assumed admitted.

## Model-to-capability matrix and least privilege

Each local model has required Workflow Codex pattern reference (not runtime execution) and optional Kontexte mission-frame reference.

| Model | Additional binding | Need/mode | Boundary |
|---|---|---|---|
| education-policy | konnaxion.civic-context | required/handoff_proposal | civic draft proposal only; not programme authority |
| school-coordination | ekole.learning-workspace | required/handoff_proposal | local school workspace; no provincial policy state |
| school-coordination | ekole-quebec.quebec-curriculum | optional/reference | separate candidate curriculum pack, not school approval |
| school-coordination | kompose.educational-rehearsal | optional/handoff_proposal | non-dispatchable local rehearsal; Orgo owns operational Tandem |
| school-coordination | inkuisite.assessment | optional/reference | assessment authoring and native feedback only; no real attempts, grade or credential transfers |
| accessibility | ekole.learning-workspace | optional/reference | school-private learning state; no guardian grant |
| accessibility | akor.collaborative-mission | optional/handoff_proposal | explicitly scoped fictional educational participation; no role-to-permission inference |
| public-evidence-and-consultation | konnaxion.civic-context | optional/handoff_proposal | reviewed candidate consultation draft; no final decision or authorization |

Exact catalogue IDs, native file locators and binding DAGs are in bindings.json (16 bindings). owner-evidence.json records all eight selected archives, exact file byte pins, native instructions and additional document review leads. Akor's integration guide explicitly identifies plans/proposals, not published HTTP APIs; Kompose local preview is not operational Tandem; Inkuisite owns exam/rubric/attempt/feedback, not credential or cross-owner grades. Ekole remains neutral learning engine, separate from Ekole-Quebec's documented 202-course candidate pack and independent learner/teacher or academic sites. No institution approval is inferred. No native contracts adopted in capture. Proposed receipt fields: owner/native operation, scope, version, digest, audience/fields, expiry, correlation, review decision and verified acceptance; all remain separate owner-authenticated contract requirements. No receipt or grant is fabricated.

## Public source candidates and freshness

Five official government-hosted documents were accessed for limited bibliographic and contextual inspection on 2026-12-23. All source records remain public_source_candidate / review_required and reference_only. Dates with year precision are indicated in public-source-review.json; published_on stays null rather than inventing a day. No document text or byte digest is copied or claimed.

| Dossier | Official reference candidate | Date precision / use |
|---|---|---|
| strategic-context | Ministry strategic plan 2023–2027 | legal deposit 2023; planning horizon, not an eligibility decision |
| tutoring-context | Tutoring programme reference framework | legal deposit 2025; review current applicability and funding |
| access-research | Educational services organisation (EHDAA) | legal deposit 2007; historical, verify current policy/terminology |
| access-research | Digital action plan in education and higher education, 2018–2019 report | legal deposit 2020; historical activity report, not measured outcome |
| exception-review | Educational success meeting consultation booklet | legal deposit 2021; historical questions, not active consultation or adopted measures |

Exact URL, issuer, date limits, effective/reporting period, retrieval/review date, rights and applicability are in source_records and public-source-review.json. No current officeholders or real competencies are asserted. Before adoption, verify successor or correction, owner-issued eligibility text and exact effective date; validate current school/local mandates and accessibility guidance; obtain source reuse rights if needed; check independent disclosure policies and publication/withdrawal route. If evidence is unavailable, keep a gap and no live assertion; if conflicting, retain both sources and request qualified review. No actual current pilot, partnership or authorization exists in this example.

## Reusable work and review

Use the scope-record, source-review, independent evidence checks, audience review, held correction and exact candidate acceptance fragments after maintainer/owner review. This candidate needs I001 role mapping, I002 pack review, I003/I004 qualified handoff contracts and an authorized disclosure contract (I005) before native integration. No proposed edits to shared core, schema or catalogue; a reusable richer source-date record, publication withdrawal and explicit opt-out step contracts may be reviewed centrally later.

Reproduce from repository root:

    python -m orkestra preview library/packs/env-province-quebec-education/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-province-quebec-education/0.1.0/assembly-request.json
    python -m orkestra assembly library/packs/env-province-quebec-education/0.1.0/assembly-reversed-request.json
    python -m orkestra validate
    python -m unittest discover -s tests -v
    node --test tests/launchpad.test.js

The preview has four candidate worlds; independent assembly uses full alpha and lean beta. Both correctly block required civic draft and learning-workspace handoffs; unavailable optional proposals are separately listed. Reverse request context ordering yields the identical plan. No native_importable, native_effect, cross_scope_data_access or owner_approval is true.
