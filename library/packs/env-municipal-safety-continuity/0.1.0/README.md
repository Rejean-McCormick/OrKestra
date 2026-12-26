# E012 — Municipal public safety and continuity

Candidate design only. Four reusable functional boundaries for **nonoperational** continuity information and public notice revision. Not an emergency alert system, enforcement system, court, publication authority, archive engine, or deployment. All scenario content invented. Neither OrKestra nor a role label grants authority.

## Context and model boundaries

Archived Lévis Worlds inspire subject boundaries only. Juniper Municipality (case-alpha) and Willow District (case-beta) are fictional independent institutions. Each model has its own owner-local scope and app instance; selecting a recipe is not membership or access. Actual institutions could be distinct Universes/app tenants. No cross-Universe native edge. Cross-boundary use must be an independently admitted publication/reference receipt with separate permissions. Police, court, legal, reporting and municipal records remain independent; no actual records of those institutions modeled or requested.

| Model | Owner-local record and proposed roles | Boundary |
|---|---|---|
| continuity-planning | Fictional planning desk: W037 verifies source, W038 compares labels, W036 inventories and proposes reference. Orgo owns work. | No dispatch, tactical detail, command, or response. |
| public-information | Fictional office: W036 receives/drafts/readbacks, W038 observes withdrawal, W039 independent review analogy. Civic owner controls actual publication; Kor only projects. | Fictional review is not public-office mandate. No external alert. |
| records-and-review | Fictional restricted repository: W097 preserves evidence, W039 checks revision approval, W040 checks reader view by analogy. Médiathèque custody proposal. | No court/police/legal records, privileged access or judicial decisions. |
| resident-feedback | Fictional desk: W036 acknowledges, W097 matches revision, W081 reviews aggregates. Orgo owns work; KeyFlow previews, Kor filters. | Private contacts/tickets not published; no inferred headcount. |

## Recipe and reuse matrix

| Recipe | Selected models | Default | Local relations |
|---|---|---|---|
| lean-starter | continuity-planning, public-information | continuity-planning | public-information → continuity-planning (references) |
| full-environment | continuity-planning, public-information, records-and-review, resident-feedback | continuity-planning | public-information → continuity-planning (references); records-and-review → public-information (references); resident-feedback → public-information (references); resident-feedback → records-and-review (references) |

All parameters: organization, territory, language. Full recipe uses Juniper and fictional administrative information sheet; lean Willow uses a visitor information leaflet, physically excludes records-and-review and resident-feedback and has its own revision evidence. Locale fr is requested locale, not proof of translated owner content; both fixtures explicitly English. No fallback to another tenant. Real native release selection belongs to Worlds. Consider role labs R036/R037/R038/R039/R040/R081/R097 only after I001 reviewed admission; not imported or assumed available. Adapt to nonoperational community-centre/public service desk information with owner-qualified source and publication contracts.

## Source role mapping

Source-native W/D/M IDs verified in SmartDump. Local steps are new scoped design steps, not native IDs or execution. All seven role labels have exact W sources; proposed different functions (notably W039/W040) are analogies requiring local mandate review.

| Native W (source title) | Observed native D/M route (G = guarded) | Applicability / gap |
|---|---|---|
| W036 — Public service counter clerk (A receipt for two of three attachments) | D01:M09, D02:M26, D03:M25, D04:M23 G, D05:M26, D06:M53 G | Partial receipt, matched file, no promise; continuity inventory, information intake/readback, feedback acknowledgements. |
| W037 — Police officer (A French copy of the front desk conversation) | D01:M01, D02:M22, D03:M38, D04:M24 G, D05:M32 G, D06:M53 G | Attribution and correction contact; source verification only, no policing or public approval. |
| W038 — Firefighter (Cedar Room on the listing, Studio 3 at the door) | D01:M17, D02:M38, D03:M22, D04:M42 G, D05:M19, D06:M59 G | Observed naming discrepancy and verified correction; nonoperational observation and withdrawal readback only. |
| W039 — Lawyer (Two drafts of the client’s covering letter) | D01:M41, D02:M38 G, D03:M09, D04:M30, D05:M07 G, D06:M35 G, D07:M53 G | Hold competing versions, exact approved preview; independent documentary review analogy, no legal advice or actual approval mandate. |
| W040 — Judge (The hearing that appears twice) | D01:M04, D02:M10, D03:M09, D04:M35 G, D05:M47, D06:M48 G, D07:M32 G | One revised public calendar entry, private replies isolated; independent audience comparison analogy, no judicial office or court record. |
| W081 — Journalist (How many people came to the festival?) | D01:M04, D02:M22, D03:M17, D04:M23 G, D05:M33 G, D06:M48 G | Defined source units, no inferred headcount; aggregate question review analogy, not municipal publishing authority. |
| W097 — Records officer (Two files called final) | D01:M09, D02:M38 G, D03:M14 G, D04:M58 G, D05:M49, D06:M32 G | Separate draft/approved copy and reader/reviewer scopes; archive and receipt matching analogy, no cross-institution entitlement. |

### Source-to-local role/pattern coverage

Local pattern IDs exist in pinned registry. Pattern outside focal W route is composition analogy, not native map. Local withdrawal uses M42 correction; native publication/retraction semantics remain unresolved.

| Model / step | Role | Pattern (source title) | Prerequisites | Scope-specific proof |
|---|---|---|---|---|
| continuity-planning/scope | W037 | pattern:M03 — Set the scope | entry | Scoped brief, no action direction. |
| continuity-planning/observe | W038 | pattern:M17 — Record observations | scope | Two attributed version observations, private observation retained. |
| continuity-planning/inventory | W036 | pattern:M09 — Assemble the case file | scope | One family, r1 and r2 references. |
| continuity-planning/verify | W037 | pattern:M38 — Verify the source | observe, inventory | Current r2 with exact hash; historical r1 retained. |
| continuity-planning/offer | W036 | pattern:M26 — Acknowledge receipt | verify | Targeted candidate receipt and acceptance; no transmission. |
| public-information/receive | W036 | pattern:M26 — Acknowledge receipt | entry | Recipient-specific local acceptance. |
| public-information/withdraw | W038 | pattern:M42 — Correct and resubmit | receive | Exact withdrawal observation with supersession reference. |
| public-information/draft | W036 | pattern:M24 — Adapt the result to its audience | receive | Two drafts with separate versions and exact evidence. |
| public-information/review | W039 | pattern:M33 — Obtain a second review | draft | Digest-bound fictional approval; no legal/publication authority. |
| public-information/readback | W036 | pattern:M53 — Confirm delivery | withdraw, review | Exact r2 candidate; one withdrawn; zero native effect. |
| records-and-review/inventory | W097 | pattern:M09 — Assemble the case file | entry | Restricted manifest with exact revisions. |
| records-and-review/check-approval | W039 | pattern:M38 — Verify the source | inventory | Current approval and withdrawal receipt matched. |
| records-and-review/check-view | W040 | pattern:M32 — Check against criteria | inventory | Audience comparison, preserves restricted drafts. |
| records-and-review/archive | W097 | pattern:M58 — Preserve evidence | check-approval, check-view | Restricted history, minimal current index reference. |
| resident-feedback/intake | W036 | pattern:M09 — Assemble the case file | entry | Three distinct ticket records. |
| resident-feedback/receipt | W036 | pattern:M26 — Acknowledge receipt | intake | Three exact receipt references. |
| resident-feedback/match | W097 | pattern:M23 — Match records | intake | One superseded question reference flagged. |
| resident-feedback/aggregate | W081 | pattern:M23 — Match records | match, receipt | Three questions; two answered from r2, one pending; residents unknown. |
| resident-feedback/review | W081 | pattern:M33 — Obtain a second review | aggregate | Aggregate-only candidate, no reporting or publication. |

### Exact Kontexte frame references

From docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md and docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md: existing neutral educational frames, not municipal authorities or new missions.

| Model | Existing frame ID | Why / limit |
|---|---|---|
| continuity-planning | message-fragmente | Reconcile incomplete message; not operational planning. |
| public-information | bulletin-local | Community information; not alert authority. |
| records-and-review | photo-ou-pas | Sharing/protecting content; not custody entitlement. |
| resident-feedback | notice-ambigue | Clarification need; no live resident data. |

## Rehearsal: supersession without private disclosure

rehearsal.json is a fully populated finite synthetic fixture. check_rehearsal.py validates exact source, local proof, receipt, revision and closed public field projection. Not a native executor, resolver, general-purpose authority evaluator or runtime. All approvals/withdrawals fictional markers. Source documents in source-notes are not consumed by replay.

Entry: case-alpha contains one fictional r1 administrative sheet with fictional approval and conflicting source r2. Continuity observes discrepancy and independently inventories both originals. Source verification refuses r1; selects exact r2 and proposes receipt to public information, whose separate receiver accepts just family, revision, supersedes and exact notice hash. No external transfer.

Known supersession triggers fictional withdrawal evidence. Contaminated candidate contains synthetic restricted placeholder; stale approval or altered bytes cannot support r2. Withdrawal independently confirmed while review holds r2; old r1 never returns as current. After exact independent r2 review, readback shows precisely one corrected candidate. Old original, rejected draft, notes remain in owner-local history. Late old message cannot replace reviewed current snapshot. Offline/unknown freshness never asserts either edition current. No operational or tactical content exists.

Full recipe: records recipient separately accepts notice readback, approval and withdrawal references, checks current reader index independently, keeps r1/rejected draft only in restricted records. Old approval cannot support r2. Feedback receives current reference and minimal archive index hash; three fictional questions have separate receipts, one cites stale r1, two answered using current reference, one pending. Three questions do not establish three residents. Independent receipts survive aggregate hold. Lean context uses same correction controls without records or feedback models.

| Phase | Current local candidate view | Withdrawn | Unresolved / preserved |
|---|---|---|---|
| initial | r1 only (fictionally approved) | none | r2 source comparison pending |
| superseded-held | none | r1 | r2 contaminated/old approval refused; independent inventory and withdrawal preserved |
| corrected | exact r2 only | r1 | native contract, authority and publication unresolved |
| offline-stale | none asserted current | r1 retained as known | freshness/owner confirmation unknown |
| late-old | exact r2 remains | r1 | delayed old message rejected; no fallback |

Measures: one corrected current notice, one withdrawn original, zero restricted fields in public candidate, no actual effects. Full feedback: 3 question tickets, 2 answered, 1 pending, distinct residents unknown. Actual withdrawal across channels, cached client invalidation, delivery and publication are separate owner operations not tested. Signalled supersession without exact scoped withdrawal proof withholds current candidates and leaves withdrawal unresolved. Wrong scope, denied/absent permission, obsolete source, faulty readback, actual permission flag, rehashed changed text and private extra payload refused.

### Least privilege and projections

| Owner boundary | Private only | Candidate shared fields (exact review required) |
|---|---|---|
| Continuity source | Private marker, observation, originals | Notice ID, revision, supersedes and candidate notice hash |
| Public information | Rejected draft, approval and audit working records | Notice ID, revision, language, label, text, correction_channel; minimal review/withdrawal digest references |
| Records | History, private approval and draft refs | Current notice ID, revision and hash / index hash only |
| Feedback | Ticket IDs, per-question details, contact placeholder, receipts | Question count, answered/pending counts, unit, unknown distinct resident count, current revision |

No raw private source, personnel identity, operational detail, actual incident or real contact. Hashes are local synthetic correlations, not signatures or owner acceptance. Each receipt pins source/target scope, revision, artifact hash, closed payload, recipient acknowledgement and explicit fictional policy; actual_permission=false. No role grants, translation grants, inferred authority, shared global records or universal Konfid allow.

## Dossier map and public-source review

One fictional and one public-source candidate dossier per model. Retrieved 2026-12-23; proposed review 2027-01-23. source-notes.json records issuer, native titles/URLs, date evidence, effective period, applicability, status, rights and checklist; no documents or sensitive detail copied. Exact publication day unavailable where published_on null. Date evidence is not legal effectiveness or validity.

| Model | Fictional dossier | Candidate source | Known date / effective period |
|---|---|---|---|
| continuity-planning | Continuity planning — fictional evidence | [Plan de sécurité civile — Ville de Lévis](https://www.ville.levis.qc.ca/fileadmin/documents/securite/VdeL_Plan_securite_civile2025_WEB.pdf#page=3) | 2025 edition indicated by document filename; exact issue day not independently established; Effective date and supersession not verified |
| public-information | Public information — fictional evidence | [Lévis municipal bulletin — June 2025](https://www.ville.levis.qc.ca/fileadmin/documents/journal-levisinforme/JM_JUIN_2025.pdf#page=15) | June 2025 issue; exact publication day not established; Historical issue only |
| records-and-review | Records and review — fictional evidence | [Politique sur la gouvernance de la protection de la vie privée et des renseignements personnels (P-2024-003)](https://www.ville.levis.qc.ca/fileadmin/documents/ville/P-2024-003_-_Politique_gouvernance_protection_vie_privee_et_renseignements_personnels.pdf#page=2) | Publication day unverified; table identifies policy P-2024-003; Document header states 2024-07-02 effective date; current applicability not established |
| resident-feedback | Resident feedback — fictional evidence | [Bilan des activités 2024 — Ville de Lévis](https://www.ville.levis.qc.ca/fileadmin/documents/pdf/la-ville/Bilan24-levis-2juillet2025-web.pdf#page=61) | 2024 reporting period; filename suggests 2 July 2025, not independently verified as publication date; Historical reporting period, no current state implied |

All candidates reference_only; no licence, current authorization or applicability inferred. Privacy policy exclusions require special owner review; never infer mandates from document. Missing revision/effective dates are unresolved evidence, not contradiction. No actual policy interpreted as legal advice.

## Ecosystem model-to-capability matrix

Every reference is exact in frozen catalogue; all handoffs unresolved. Required unresolved native paths block, optional paths reported separately. Local reference plan grants nothing.

| Model | Binding | Need / mode | Capability | Local prerequisites |
|---|---|---|---|---|
| continuity-planning | plan-patterns | required / reference | koa-workflow.role-rehearsal | none |
| continuity-planning | plan-frame | optional / reference | kontexte.mission-frames | none |
| continuity-planning | plan-policy | required / handoff_proposal | konfid.policy-binding | plan-patterns |
| public-information | notice-patterns | required / reference | koa-workflow.role-rehearsal | none |
| public-information | notice-frame | optional / reference | kontexte.mission-frames | none |
| public-information | notice-policy | required / handoff_proposal | konfid.policy-binding | notice-patterns |
| records-and-review | records-patterns | required / reference | koa-workflow.role-rehearsal | none |
| records-and-review | records-frame | optional / reference | kontexte.mission-frames | none |
| records-and-review | records-policy | required / handoff_proposal | konfid.policy-binding | records-patterns |
| resident-feedback | feedback-patterns | required / reference | koa-workflow.role-rehearsal | none |
| resident-feedback | feedback-frame | optional / reference | kontexte.mission-frames | none |
| resident-feedback | feedback-policy | required / handoff_proposal | konfid.policy-binding | feedback-patterns |
| continuity-planning | plan-work | required / handoff_proposal | orgo.operational-work | plan-policy |
| continuity-planning | plan-world | optional / handoff_proposal | konnaxion-worlds.world-pack | plan-patterns |
| public-information | notice-owner | required / handoff_proposal | konnaxion.civic-context | notice-policy |
| public-information | notice-mobile | required / handoff_proposal | kor.mobile-projection | notice-owner |
| records-and-review | records-custody | required / handoff_proposal | mediatheque.evidence-custody | records-policy |
| records-and-review | records-work | optional / handoff_proposal | orgo.operational-work | records-policy |
| resident-feedback | feedback-work | required / handoff_proposal | orgo.operational-work | feedback-policy |
| resident-feedback | feedback-form | optional / reference | keyflow.parameter-forms | none |
| resident-feedback | feedback-mobile | optional / handoff_proposal | kor.mobile-projection | feedback-policy |
| resident-feedback | feedback-civic | optional / handoff_proposal | konnaxion.civic-context | feedback-policy |

### Owner review gaps

- kOA-Workflow: native role/decision graph from data/roles and docs/contract.md; Workflow Studio/CLI may inspect W036–W040, W081/W097 in pinned library if qualified. No native session exported or executed; local DAG IDs not native.
- Kontexte: frame selection and authoring review; no new bank or automatic World.
- Konnaxion: civic owner controls authorized publication and lifecycle; no notice-specific contract established. Distinguish content, approval, withdrawal, owner readback and transport/delivery. No finalized decision.
- Orgo: Organization tenant boundary; Work owns cases/tasks, orchestration evaluation separate from effects; exact profile and owner policy required.
- Konfid: branch 08 bridge envelope differs from native governance evaluator; exact transport/profile, policy decision, scope, expiry and receipt unresolved; no implicit allow.
- KeyFlow: local form preview only; no actual submission/publication engine attested.
- Kor: owner-filtered projection and offline freshness; transport/display not domain outcome. Actual channel removal or cache expiry unqualified.
- Worlds: candidate release review; owner controls acceptance/assignment; no native import. Médiathèque: instance-specific custody and rights; cannot grant publication or semantic authority.
- C0 retains portfolio authority. No DaaT connection or IK adoption assumed. Future contract must pin owner/profile/schema/version, mode, institution/app instance, purpose, identity/authorization, expiry, idempotency/correlation, readback, withdrawal acknowledgement, unknown effect and rollback rules. No endpoint invented.

## Reproduction

From repository root (offline):

    python -m orkestra validate
    python -m unittest discover -s tests -v
    node --test tests/launchpad.test.js
    python library/packs/env-municipal-safety-continuity/0.1.0/check_rehearsal.py
    python -m orkestra preview library/packs/env-municipal-safety-continuity/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-municipal-safety-continuity/0.1.0/assembly-request.json

Expected: two independent plans, six distinct candidate World keys, required/optional unresolved separated, no import, effect, grant or cross-scope access. See REVIEW and validation.json. Shared-schema changes maintainer-only; none required here.
