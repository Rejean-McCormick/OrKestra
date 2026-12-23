# E039 — Media, research, library and cultural institutions

Source-aware journalism, research, documentary preservation, learning and cultural events. Local fictional composition base, not deployed software or a statement of institutional authority.

## Scope and reuse
Primary work scope: editorial-claim-a. Each model is a distinct data/work boundary within a candidate assembly; participating roles have proposed responsibilities only, subject to local owner permission checks. A second organization/territory uses a separate scope even when selecting the same recipe. Role IDs are never grants. Existing apps own their source records and lifecycle; OrKestra owns recipe metadata, design plans and references.

| Model ID | Dossier/work record | Role analogies | Proposed owner | Local scope |
|---|---|---|---|---|
| editorial-workflow | editorial claim | W081, W082, W086 | mediatheque.evidence-custody | editorial-claim-a/editorial-workflow |
| research-evidence | research evidence | W088, W096, W097 | mediatheque.evidence-custody | editorial-claim-a/research-evidence |
| library-and-documentary-access | documentary lineage | W083, W087 | mediatheque.evidence-custody | editorial-claim-a/library-and-documentary-access |
| cultural-event-coordination | event correction | W084, W085 | mediatheque.evidence-custody | editorial-claim-a/cultural-event-coordination |

## Recipes
- Lean starter: editorial-workflow + research-evidence; default editorial-workflow, bounded entry and review.
- Full environment: editorial-workflow + research-evidence + library-and-documentary-access + cultural-event-coordination; default editorial-workflow; typed references carry proposed scoped version references, not data.
- Variant: independent organization/territory B uses the lean recipe; configure actual mandates, scope, language and owner policy separately. Assembly fixture selects A/full and B/lean. The French parameter is a locale request, not a translated dataset.

## End-to-end fictional scenario
A corrected count is republished with evidence; original claim stays historical and authorized; no fabricated quotes.

Entry: candidate revision r2 in editorial-claim-a with r1 historical baseline. Input: fictional count 18 corrected to 16 with evidence version.
Each model scopes its relevant artifact, records evidence and checks source identity in parallel, reviews evidence and acknowledges exact scoped revision. The next owner may consume at most a proposed candidate receipt, not private data. Expected candidate projection after scope/version match and explicit simulated review: **count 16, correction and evidence reference**.
Measure: one accepted or held receipt per affected model, zero unaccepted native effects, no restricted field in any proposed cross-context handoff. Scope and revision explicit.

Exception: old count excluded from current summary but history retained. Affected review stays held until independently reviewed correction; unrelated evidence unchanged and history retained. Private owner-local: restricted source communication and contributor notes. No publication or transfer authorized. The rehearsal fixture specifies receipt references and expected positive/negative cases, not an executed native replay.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios use M03 scope, M38 source verification, M22 documentation, M33 second review and M26 acknowledgement. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| editorial-workflow | W081 — Journalist | data/roles/W081.json | D01:M04, D02:M22, D03:M17, D04:M23, D05:M33, D06:M48 | analogy only |
| editorial-workflow | W082 — News editor | data/roles/W082.json | D01:M38, D02:M42, D03:M18, D04:M35, D05:M48, D06:M47, D07:M54 | analogy only |
| editorial-workflow | W086 — Spectator | data/roles/W086.json | D01:M03, D02:M17, D03:M28, D04:M20, D05:M32, D06:M49 | analogy only |
| research-evidence | W088 — Researcher | data/roles/W088.json | D01:M16, D02:M22, D03:M17, D04:M09, D05:M57, D06:M48 | analogy only |
| research-evidence | W096 — Data analyst | data/roles/W096.json | D01:M03, D02:M38, D03:M22, D04:M23, D05:M21, D06:M36 | analogy only |
| research-evidence | W097 — Records officer | data/roles/W097.json | D01:M09, D02:M38, D03:M14, D04:M58, D05:M49, D06:M32 | analogy only |
| library-and-documentary-access | W083 — Reader and witness | data/roles/W083.json | D01:M40, D02:M14, D03:M38, D04:M42, D05:M52, D06:M54 | analogy only |
| library-and-documentary-access | W087 — Librarian | data/roles/W087.json | D01:M08, D02:M10, D03:M26, D04:M30, D05:M32, D06:M48 | analogy only |
| cultural-event-coordination | W084 — Artist | data/roles/W084.json | D01:M46, D02:M38, D03:M03, D04:M20, D05:M07, D06:M48 | analogy only |
| cultural-event-coordination | W085 — Event coordinator | data/roles/W085.json | D01:M06, D02:M10, D03:M13, D04:M29, D05:M47, D06:M19, D07:M54 | analogy only |

World/dossier references: world:koali-scenario-mosaic/ksm-news-evidence, world:konvergence-koali/media-network, world:unesco/unesco-culture-heritage. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R081, R082, R083, R084, R085, R086, R087, R088, R096, R097 may be considered after I001, never assumed now.

## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| editorial-workflow | editorial-workflow-patterns | required | reference | koa-workflow.role-rehearsal |
| editorial-workflow | editorial-workflow-frames | optional | reference | kontexte.mission-frames |
| editorial-workflow | editorial-workflow-owner | required | handoff_proposal | mediatheque.evidence-custody |
| editorial-workflow | editorial-workflow-optional | optional | handoff_proposal | skope.source-discovery |
| research-evidence | research-evidence-patterns | required | reference | koa-workflow.role-rehearsal |
| research-evidence | research-evidence-frames | optional | reference | kontexte.mission-frames |
| research-evidence | research-evidence-owner | optional | handoff_proposal | mediatheque.evidence-custody |
| library-and-documentary-access | library-and-documentary-access-patterns | required | reference | koa-workflow.role-rehearsal |
| library-and-documentary-access | library-and-documentary-access-frames | optional | reference | kontexte.mission-frames |
| library-and-documentary-access | library-and-documentary-access-owner | optional | handoff_proposal | mediatheque.evidence-custody |
| cultural-event-coordination | cultural-event-coordination-patterns | required | reference | koa-workflow.role-rehearsal |
| cultural-event-coordination | cultural-event-coordination-frames | optional | reference | kontexte.mission-frames |
| cultural-event-coordination | cultural-event-coordination-owner | optional | handoff_proposal | mediatheque.evidence-custody |

All owner handoff proposals unresolved; no endpoint, actual data access, adopted contract or native receipt inferred. Proposed receipt fields are owner identity, scoped immutable revision, operation, separate consent/policy decision, correlation. Native contract must be owner-qualified.

| Capability | Evidence pointer | SHA-256 | Boundary |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | Native decision/pattern IDs; do not recreate Workflow Studio. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | Reference existing frames; no replacement mission bank. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | Reference existing frames; no replacement mission bank. |
| mediatheque.evidence-custody | Mediatheque_Code_snapshot.zip / README.md | 985c98fae169eb68d6788958501435ade478cebb2b2645298bd79c8fc72a8990 | Accepted source/snapshot custody and receipts; not knowledge authority. |
| skope.source-discovery | Skope_Code_snapshot.zip / README.md | 93cda79cda277b98fd5ba1bf075b91f914bcbd5a370113e8edad565d2a7b605d | Source acquisition candidates only; no unsanctioned scans. |
| spek.editorial-recipes | Spek_Code_snapshot.zip / docs/POINT_ENTREE_REGISTRES_SPEK.md | c046bf3753999b947a050a8729646a5bc4d3e05c8020e564926ffa24d0b9f785 | Editorial templates and review; not epistemic arbitration. |
| encyklopedia.encyclopedic-read | EncyKlopedia_Code_snapshot.zip / AGENTS.md | e36ed43744e044e9d13d1460d947b097df6d6d6cd69768c9d25865567ef9b77c | Read only admitted material; do not rebuild source indexes or claim truth authority. |
| konstellation.native-knowledge-view | Konstellation_Code_snapshot.zip / docs/CURRENT_NATIVE_ML6.md | cbb2f8ee29ffccb8743c4514a04db28206c88fdf5bdbeb0602f7abd7a3020eeb | Private native ML6 reader; do not infer graph from unsupported artifacts. |
| iconik.visual-assets | Iconik_Code_snapshot.zip / README.md | 0b9d03dbd4737c82528328ac034c8e833904b55395c0bb013f0290f4614dfd93 | Approved asset references only; no paid generation. |
| katalyse.research-return | Katalyse_Code_snapshot.zip / README.md | 7b700aadb5272e4606faafdadd00976236c9c6e479cf6add775d7a5d5be6175a | Authorized context and reviewed candidate return; Keen Konnect authority retained. |

## Provenance and rights
Fictional inputs and receipt expectations. Source hashes verify identity, not rights or current factual accuracy. Actual mandates, responsible office, policy, data definitions, source freshness/issuer, retention and access require context-specific owner review. No current primary-source candidate added.

## Reproduction
From repository root:
    python -m orkestra preview library/packs/env-services-information-culture/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-services-information-culture/0.1.0/assembly-request.json

Inspect no native effect, no native import, independently scoped plans and both required and optional unresolved owner paths. Review.md describes results and limits.
