# E026 — UNESCO-inspired education and culture

Fictional international collaboration design; not a UNESCO partnership, official guidance, or deployment. OrKestra owns recipes and proposed references only.

## Models, roles and local boundaries

| Model | Local department / owner of records | Proposed roles | Local evidence |
|---|---|---|---|
| education-cooperation | Institution A education pilot; Ekole owns learning state | Teacher W015 compares delivery; professor W019 reviews evidence; principal W018 accepts pilot scope | Source v2 and pilot review, no student records |
| cultural-heritage | Institution A library; source authority/community controls rights; Mediatheque custody if qualified | Librarian W087 preserves allowed pointers, researcher W088 checks provenance | Reference-only custody and attribution |
| learning-access | Institution A access review; Ekole owns learning state | Interpreter W030 proposes adaptation, principal W018 checks and accepts with separate review | Offline/readable checks, no disability or learner data |
| translation-review | Institution A editorial group; source authority retains meaning | Interpreter W030 compares language versions, journalist W081 records editorial evidence and acknowledges separately reviewed candidate | Language versions, source date, scope, no endorsement |

Every role is a design analogy, not a grant. The recipient's separate mandate, exact source bytes, rights, scope, revision and review must be verified independently. A second institution has its own membership, application instance and source custody. No cross-Universe edge or shared private records; any future cross-context transfer requires an authorized publication reference, not a raw receipt or permission inferred from a role.

## Recipes

| Recipe | Models | Default | Purpose |
|---|---|---|---|
| lean-starter | education-cooperation, cultural-heritage | education-cooperation | local evidence review before a pilot |
| full-environment | all four | education-cooperation | translation candidate waits for education, heritage and access receipts |

Both take organization, territory and language. Variant B: a fictional university library cooperation group may use the lean recipe in another territory, with French locale and distinct memberships; no receipt travels merely because the same pack is selected. A locale parameter does not translate a source.

## Mandatory rehearsal: multilingual revision

Entry: fictional institution A, guidance v1 archived, v2 dated 2026-12-18 adds a local distribution-rights condition. Source owner remains independent. Three local models review scope, evidence/custody, and access in parallel; each proposes one simulated receipt pinned to v2/r2. Translation review accepts only the exact three separately reviewed receipts for A. The English variant preserves the condition; a fictional French r2 missing it must be held and a corrected r3 independently reviewed. No actual publication, institutional endorsement, native effect or grant. A denied or revoked recipient receives only an unavailable result without metadata; stale source/receipt or unsupported rights hold the affected candidate. History stays with the authorized origin; B is unchanged.

Exit: candidate-only owner-local projection with exact source ID/version/date, locales, revision and explicit non-endorsement, or structured hold/unavailable. Measure: 3 scoped receipts, 2 language variants, zero private payload and zero native effects. The decision-table fixture tests boundary logic, not actual translation fidelity, owner authorization or native workflow. The fictional French literal strings are scenario data; all authoring prose remains English.

## Dossier map

Each model has one fictional work-record and one dated public source candidate (8 total). Source titles and URLs are metadata only. No instrument text or program guidance reproduced. See source-review.md for issuer/date/rights/applicability.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios use exact source pattern IDs listed below and in pack.json. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| education-cooperation | W015 — Primary school teacher | data/roles/W015.json | D01:M08, D02:M20, D03:M20, D04:M57, D05:M24 | analogy only |
| education-cooperation | W018 — School principal | data/roles/W018.json | D01:M03, D02:M10, D03:M17, D04:M30, D05:M26, D06:M47 | analogy only; acceptance requires local mandate |
| education-cooperation | W019 — University professor | data/roles/W019.json | D01:M46, D02:M09, D03:M38, D04:M23, D05:M43, D06:M42, D07:M59 | analogy only |
| cultural-heritage | W087 — Librarian | data/roles/W087.json | D01:M08, D02:M10, D03:M26, D04:M30, D05:M32, D06:M48 | analogy only |
| cultural-heritage | W088 — Researcher | data/roles/W088.json | D01:M16, D02:M22, D03:M17, D04:M09, D05:M57, D06:M48 | analogy only |
| learning-access | W030 — Interpreter | data/roles/W030.json | D01:M40, D02:M38, D03:M01, D04:M24, D05:M33, D06:M37 | analogy only |
| learning-access | W018 — School principal | data/roles/W018.json | D01:M03, D02:M10, D03:M17, D04:M30, D05:M26, D06:M47 | analogy only |
| translation-review | W081 — Journalist | data/roles/W081.json | D01:M04, D02:M22, D03:M17, D04:M23, D05:M33, D06:M48 | analogy only |
| translation-review | W030 — Interpreter | data/roles/W030.json | D01:M40, D02:M38, D03:M01, D04:M24, D05:M33, D06:M37 | analogy only |

World/dossier references: world:unesco/unesco-education, world:unesco/unesco-culture-heritage, world:unesco/unesco-commons. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R030, R015, R018, R019, R081, R087, R088 may be considered after I001, never assumed now.


## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| education-cooperation | education-cooperation-patterns | required | reference | koa-workflow.role-rehearsal |
| education-cooperation | education-cooperation-frames | optional | reference | kontexte.mission-frames |
| education-cooperation | education-cooperation-owner | required | handoff_proposal | ekole.learning-workspace |
| education-cooperation | education-cooperation-optional | optional | handoff_proposal | encyklopedia.encyclopedic-read |
| cultural-heritage | cultural-heritage-patterns | required | reference | koa-workflow.role-rehearsal |
| cultural-heritage | cultural-heritage-frames | optional | reference | kontexte.mission-frames |
| cultural-heritage | cultural-heritage-owner | optional | handoff_proposal | encyklopedia.encyclopedic-read |
| learning-access | learning-access-patterns | required | reference | koa-workflow.role-rehearsal |
| learning-access | learning-access-frames | optional | reference | kontexte.mission-frames |
| learning-access | learning-access-owner | optional | handoff_proposal | ekole.learning-workspace |
| translation-review | translation-review-patterns | required | reference | koa-workflow.role-rehearsal |
| translation-review | translation-review-frames | optional | reference | kontexte.mission-frames |
| translation-review | translation-review-owner | required | handoff_proposal | semantik-architect.language-realization |
| cultural-heritage | heritage-discovery | optional | handoff_proposal | skope.source-discovery |
| cultural-heritage | heritage-custody | optional | handoff_proposal | mediatheque.evidence-custody |
| translation-review | translation-lexical | optional | handoff_proposal | dik.lexical-alignment |
| education-cooperation | education-context | optional | reference | konnaxion.civic-context |

All owner handoffs unresolved. Reference-only plans grant no access. Proposed receipt fields: owner instance, scope, source and artifact version/digest, operation/profile pin, separate authorizer, exact recipient, correlation/idempotency, expiry, outcome and verification. Missing actual contract or unknown effect means hold, no retry. See owner-contracts.md.

| Capability | Evidence pointer | SHA-256 | Boundary |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | Native decision/pattern IDs; do not recreate Workflow Studio. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | Reference existing frames; no replacement mission bank. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | Reference existing frames; no replacement mission bank. |
| encyklopedia.encyclopedic-read | EncyKlopedia_Code_snapshot.zip / AGENTS.md | e36ed43744e044e9d13d1460d947b097df6d6d6cd69768c9d25865567ef9b77c | Read only admitted material; do not rebuild source indexes or claim truth authority. |
| ekole.learning-workspace | Ekole_Code_snapshot.zip / docs/ECOSYSTEME.md | ddabc8aa6489615dce22c132b208a82eb78bfa8633d9b78393712429843863c0 | Neutral pedagogical engine; owner local learning state. |
| skope.source-discovery | Skope_Code_snapshot.zip / README.md | 93cda79cda277b98fd5ba1bf075b91f914bcbd5a370113e8edad565d2a7b605d | Source acquisition candidates only; no unsanctioned scans. |
| mediatheque.evidence-custody | Mediatheque_Code_snapshot.zip / README.md | 985c98fae169eb68d6788958501435ade478cebb2b2645298bd79c8fc72a8990 | Accepted source/snapshot custody and receipts; not knowledge authority. |
| dik.lexical-alignment | diK_Code_snapshot.zip / docs/decisions/ADR-DIK-FEDERATION-06-conciliation-v515.md | 3e7881f09ef53208b66b5fc0dd1ac59997699476262381bf3ae2c3ee77a1d90e | Namespace/identity and source evidence; no auto exact match or merge. |
| semantik-architect.language-realization | SemantiK-Architect_Code_snapshot.zip / README.md | d3e74cc057c2fbd24225792b72030f8ce863fe65f676e07f99f0db642c3db8c3 | Faithful realization, no change of semantic content or authorization. |
| konnaxion.civic-context | Konnaxion_Code_snapshot.zip / README.md | a0638151b1ae8073e6ebccc16b0edad2e3eeb94b1255e961b4d62587423b966a | No finalized civic decision or native state write. |

## Reproduction

From repository root, run:
```sh
python -m orkestra validate
python -m orkestra preview library/packs/env-unesco-education-culture/0.1.0/composition-request.json
python -m orkestra assembly library/packs/env-unesco-education-culture/0.1.0/assembly-request.json
python -m orkestra assembly library/packs/env-unesco-education-culture/0.1.0/assembly-lean-request.json
```
Both assembly requests remain blocked at unresolved required handoffs, with optional gaps listed independently. The model scenarios and rehearsal results are design evidence. See REVIEW.md.
