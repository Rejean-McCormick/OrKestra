# E024 — Canada external relations and cooperation

Diplomatic information coordination, trade-policy research, intergovernmental source comparison and public reporting. Local fictional composition base, not deployed software or a statement of institutional authority.

## Scope and reuse
Primary work scope: briefing-demo-a. Each model is a distinct data/work boundary within a candidate assembly; participating roles have proposed responsibilities only, subject to local owner permission checks. A second organization/territory uses a separate scope even when selecting the same recipe. Role IDs are never grants. Existing apps own their source records and lifecycle; OrKestra owns recipe metadata, design plans and references.

| Model ID | Dossier/work record | Role analogies | Proposed owner | Local scope |
|---|---|---|---|---|
| cooperation-dossiers | cooperation inquiry | W031, W088 | konnaxion.civic-context | briefing-demo-a/cooperation-dossiers |
| trade-public-policy-evidence | public policy source comparison | W096, W082 | mediatheque.evidence-custody | briefing-demo-a/trade-public-policy-evidence |
| international-briefing | international briefing | W081, W082 | konnaxion.civic-context | briefing-demo-a/international-briefing |
| public-source-correction | source correction | W097, W082 | mediatheque.evidence-custody | briefing-demo-a/public-source-correction |

## Recipes
- Lean starter: cooperation-dossiers + trade-public-policy-evidence; default cooperation-dossiers, bounded entry and review.
- Full environment: cooperation-dossiers + trade-public-policy-evidence + international-briefing + public-source-correction; default cooperation-dossiers; typed references carry proposed scoped version references, not data.
- Variant: independent organization/territory B uses the lean recipe; configure actual mandates, scope, language and owner policy separately. Assembly fixture selects A/full and B/lean. The French parameter is a locale request, not a translated dataset.

## End-to-end fictional scenario
Two attributed sources have different date/context and uncertainty; no invented positions, no tactical detail, no truth by popularity.

Entry: candidate revision r2 in briefing-demo-a with r1 historical baseline. Input: source A dated Day A context alpha; source B Day B context beta and unresolved uncertainty.
Each model scopes its relevant artifact, records evidence and checks source identity in parallel, reviews evidence and acknowledges exact scoped revision. The next owner may consume at most a proposed candidate receipt, not private data. Expected candidate projection after scope/version match and explicit simulated review: **attributed date/context and uncertainty only**.
Measure: one accepted or held receipt per affected model, zero unaccepted native effects, no restricted field in any proposed cross-context handoff. Scope and revision explicit.

Exception: no unsupported institution positions; DaaT unavailable. Affected review stays held until independently reviewed correction; unrelated evidence unchanged and history retained. Private owner-local: restricted research correspondence. No publication or transfer authorized. The rehearsal fixture specifies receipt references and expected positive/negative cases, not an executed native replay.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios use M03 scope, M38 source verification, M22 documentation, M33 second review and M26 acknowledgement. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| cooperation-dossiers | W031 — Cabinet minister | data/roles/W031.json | D01:M03, D02:M38, D03:M09, D04:M24, D05:M35, D06:M48 | analogy only |
| cooperation-dossiers | W088 — Researcher | data/roles/W088.json | D01:M16, D02:M22, D03:M17, D04:M09, D05:M57, D06:M48 | analogy only |
| trade-public-policy-evidence | W096 — Data analyst | data/roles/W096.json | D01:M03, D02:M38, D03:M22, D04:M23, D05:M21, D06:M36 | analogy only |
| trade-public-policy-evidence | W082 — News editor | data/roles/W082.json | D01:M38, D02:M42, D03:M18, D04:M35, D05:M48, D06:M47, D07:M54 | analogy only |
| international-briefing | W081 — Journalist | data/roles/W081.json | D01:M04, D02:M22, D03:M17, D04:M23, D05:M33, D06:M48 | analogy only |
| international-briefing | W082 — News editor | data/roles/W082.json | D01:M38, D02:M42, D03:M18, D04:M35, D05:M48, D06:M47, D07:M54 | analogy only |
| public-source-correction | W097 — Records officer | data/roles/W097.json | D01:M09, D02:M38, D03:M14, D04:M58, D05:M49, D06:M32 | analogy only |
| public-source-correction | W082 — News editor | data/roles/W082.json | D01:M38, D02:M42, D03:M18, D04:M35, D05:M48, D06:M47, D07:M54 | analogy only |

World/dossier references: dossier:canada_us_autonomy, dossier:tech_sovereignty, dossier:middle_east_policy, legacy:canada-quebec-public-debates-2026. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R031, R081, R082, R088, R096, R097 may be considered after I001, never assumed now.

## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| cooperation-dossiers | cooperation-dossiers-patterns | required | reference | koa-workflow.role-rehearsal |
| cooperation-dossiers | cooperation-dossiers-frames | optional | reference | kontexte.mission-frames |
| cooperation-dossiers | cooperation-dossiers-owner | required | handoff_proposal | konnaxion.civic-context |
| cooperation-dossiers | cooperation-dossiers-optional | optional | handoff_proposal | skope.source-discovery |
| trade-public-policy-evidence | trade-public-policy-evidence-patterns | required | reference | koa-workflow.role-rehearsal |
| trade-public-policy-evidence | trade-public-policy-evidence-frames | optional | reference | kontexte.mission-frames |
| trade-public-policy-evidence | trade-public-policy-evidence-owner | optional | handoff_proposal | mediatheque.evidence-custody |
| international-briefing | international-briefing-patterns | required | reference | koa-workflow.role-rehearsal |
| international-briefing | international-briefing-frames | optional | reference | kontexte.mission-frames |
| international-briefing | international-briefing-owner | optional | handoff_proposal | konnaxion.civic-context |
| public-source-correction | public-source-correction-patterns | required | reference | koa-workflow.role-rehearsal |
| public-source-correction | public-source-correction-frames | optional | reference | kontexte.mission-frames |
| public-source-correction | public-source-correction-owner | optional | handoff_proposal | mediatheque.evidence-custody |

All owner handoff proposals unresolved; no endpoint, actual data access, adopted contract or native receipt inferred. Proposed receipt fields are owner identity, scoped immutable revision, operation, separate consent/policy decision, correlation. Native contract must be owner-qualified.

| Capability | Evidence pointer | SHA-256 | Boundary |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | Native decision/pattern IDs; do not recreate Workflow Studio. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | Reference existing frames; no replacement mission bank. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | Reference existing frames; no replacement mission bank. |
| konnaxion.civic-context | Konnaxion_Code_snapshot.zip / README.md | a0638151b1ae8073e6ebccc16b0edad2e3eeb94b1255e961b4d62587423b966a | No finalized civic decision or native state write. |
| skope.source-discovery | Skope_Code_snapshot.zip / README.md | 93cda79cda277b98fd5ba1bf075b91f914bcbd5a370113e8edad565d2a7b605d | Source acquisition candidates only; no unsanctioned scans. |
| mediatheque.evidence-custody | Mediatheque_Code_snapshot.zip / README.md | 985c98fae169eb68d6788958501435ade478cebb2b2645298bd79c8fc72a8990 | Accepted source/snapshot custody and receipts; not knowledge authority. |
| daat.external-interop | Daat_Code_snapshot.zip / docs/40-CURRENT-DEPLOYMENT-SCOPE.md | 76b6159b9ec057fbcbab80eaac2d08cc09d8e454e3f14a8c516d2cf62bbae9c0 | Zero active connections declared 2026-12-12; external mapping only; no internal bus. |
| semantik-architect.language-realization | SemantiK-Architect_Code_snapshot.zip / README.md | d3e74cc057c2fbd24225792b72030f8ce863fe65f676e07f99f0db642c3db8c3 | Faithful realization, no change of semantic content or authorization. |

## Provenance and rights
Fictional inputs and receipt expectations. Source hashes verify identity, not rights or current factual accuracy. Actual mandates, responsible office, policy, data definitions, source freshness/issuer, retention and access require context-specific owner review. No current primary-source candidate added.

## Reproduction
From repository root:
    python -m orkestra preview library/packs/env-country-canada-external/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-country-canada-external/0.1.0/assembly-request.json

Inspect no native effect, no native import, independently scoped plans and both required and optional unresolved owner paths. Review.md describes results and limits.
