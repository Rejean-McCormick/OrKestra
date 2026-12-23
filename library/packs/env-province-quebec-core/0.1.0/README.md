# E016 — Quebec provincial coordination

Provincial policy coordination, authority scope, ministry interfaces and public accountability. Local fictional composition base, not deployed software or a statement of institutional authority.

## Scope and reuse
Primary work scope: pilot-region-a. Each model is a distinct data/work boundary within a candidate assembly; participating roles have proposed responsibilities only, subject to local owner permission checks. A second organization/territory uses a separate scope even when selecting the same recipe. Role IDs are never grants. Existing apps own their source records and lifecycle; OrKestra owns recipe metadata, design plans and references.

| Model ID | Dossier/work record | Role analogies | Proposed owner | Local scope |
|---|---|---|---|---|
| central-coordination | coordination plan | W031, W059 | orgo.operational-work | pilot-region-a/central-coordination |
| assembly-and-public-questions | public inquiry ledger | W032, W036 | koa-wormhole.context-navigation | pilot-region-a/assembly-and-public-questions |
| policy-consultation | pilot scope evidence | W081, W096 | konnaxion.civic-context | pilot-region-a/policy-consultation |
| public-reporting | announcement and review | W097, W081 | koa-wormhole.context-navigation | pilot-region-a/public-reporting |

## Recipes
- Lean starter: central-coordination + assembly-and-public-questions; default central-coordination, bounded entry and review.
- Full environment: central-coordination + assembly-and-public-questions + policy-consultation + public-reporting; default central-coordination; typed references carry proposed scoped version references, not data.
- Variant: independent organization/territory B uses the lean recipe; configure actual mandates, scope, language and owner policy separately. Assembly fixture selects A/full and B/lean. The French parameter is a locale request, not a translated dataset.

## End-to-end fictional scenario
A provincial announcement covers a limited pilot; clarify official scope and distinguish announcement, decision and observed delivery.

Entry: candidate revision r2 in pilot-region-a with r1 historical baseline. Input: announcement p1 covers A only; decision p2 separately pinned; observed delivery absent.
Each model scopes its relevant artifact, records evidence and checks source identity in parallel, reviews evidence and acknowledges exact scoped revision. The next owner may consume at most a proposed candidate receipt, not private data. Expected candidate projection after scope/version match and explicit simulated review: **pilot decision scope A and delivery unknown**.
Measure: one accepted or held receipt per affected model, zero unaccepted native effects, no restricted field in any proposed cross-context handoff. Scope and revision explicit.

Exception: do not mark delivered. Affected review stays held until independently reviewed correction; unrelated evidence unchanged and history retained. Private owner-local: restricted correspondence. No publication or transfer authorized. The rehearsal fixture specifies receipt references and expected positive/negative cases, not an executed native replay.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios use M03 scope, M38 source verification, M22 documentation, M33 second review and M26 acknowledgement. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| central-coordination | W031 — Cabinet minister | data/roles/W031.json | D01:M03, D02:M38, D03:M09, D04:M24, D05:M35, D06:M48 | analogy only |
| central-coordination | W059 — Project manager | data/roles/W059.json | D01:M04, D02:M12, D03:M13, D04:M29, D05:M07, D06:M48 | analogy only |
| assembly-and-public-questions | W032 — Member of the National Assembly | data/roles/W032.json | D01:M01, D02:M07, D03:M44, D04:M26, D05:M52, D06:M26 | analogy only |
| assembly-and-public-questions | W036 — Public service counter clerk | data/roles/W036.json | D01:M09, D02:M26, D03:M25, D04:M23, D05:M26, D06:M53 | analogy only |
| policy-consultation | W081 — Journalist | data/roles/W081.json | D01:M04, D02:M22, D03:M17, D04:M23, D05:M33, D06:M48 | analogy only |
| policy-consultation | W096 — Data analyst | data/roles/W096.json | D01:M03, D02:M38, D03:M22, D04:M23, D05:M21, D06:M36 | analogy only |
| public-reporting | W097 — Records officer | data/roles/W097.json | D01:M09, D02:M38, D03:M14, D04:M58, D05:M49, D06:M32 | analogy only |
| public-reporting | W081 — Journalist | data/roles/W081.json | D01:M04, D02:M22, D03:M17, D04:M23, D05:M33, D06:M48 | analogy only |

World/dossier references: legacy:ethikos-elections-quebec-2026-fr, legacy:canada-quebec-public-debates-2026, dossier:regulatory_delays. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R031, R032, R036, R059, R081, R096, R097 may be considered after I001, never assumed now.

## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| central-coordination | central-coordination-patterns | required | reference | koa-workflow.role-rehearsal |
| central-coordination | central-coordination-frames | optional | reference | kontexte.mission-frames |
| central-coordination | central-coordination-owner | required | handoff_proposal | orgo.operational-work |
| central-coordination | central-coordination-optional | optional | handoff_proposal | konnaxion.civic-context |
| assembly-and-public-questions | assembly-and-public-questions-patterns | required | reference | koa-workflow.role-rehearsal |
| assembly-and-public-questions | assembly-and-public-questions-frames | optional | reference | kontexte.mission-frames |
| assembly-and-public-questions | assembly-and-public-questions-owner | optional | handoff_proposal | koa-wormhole.context-navigation |
| policy-consultation | policy-consultation-patterns | required | reference | koa-workflow.role-rehearsal |
| policy-consultation | policy-consultation-frames | optional | reference | kontexte.mission-frames |
| policy-consultation | policy-consultation-owner | optional | handoff_proposal | konnaxion.civic-context |
| public-reporting | public-reporting-patterns | required | reference | koa-workflow.role-rehearsal |
| public-reporting | public-reporting-frames | optional | reference | kontexte.mission-frames |
| public-reporting | public-reporting-owner | optional | handoff_proposal | koa-wormhole.context-navigation |

All owner handoff proposals unresolved; no endpoint, actual data access, adopted contract or native receipt inferred. Proposed receipt fields are owner identity, scoped immutable revision, operation, separate consent/policy decision, correlation. Native contract must be owner-qualified.

| Capability | Evidence pointer | SHA-256 | Boundary |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | Native decision/pattern IDs; do not recreate Workflow Studio. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | Reference existing frames; no replacement mission bank. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | Reference existing frames; no replacement mission bank. |
| konnaxion.civic-context | Konnaxion_Code_snapshot.zip / README.md | a0638151b1ae8073e6ebccc16b0edad2e3eeb94b1255e961b4d62587423b966a | No finalized civic decision or native state write. |
| konnaxion-worlds.world-pack | Konnaxion-Worlds_Code_snapshot.zip / README_UNIVERSES_NESTED_V3.md | ae97f50281234ea948e09a82aa70a7eec76b084acadc90b309d7d1a8bea2a945 | Owner accepts and assigns WorldRelease; preview never activates. |
| orgo.operational-work | Orgo_Code_snapshot.zip / README.md | 43b5050baa59d0a1068a43843bfa0e7e5065eded22b2158d142739ab37cc80cc | Orgo owns case/task/effect; no direct state write. |
| skope.source-discovery | Skope_Code_snapshot.zip / README.md | 93cda79cda277b98fd5ba1bf075b91f914bcbd5a370113e8edad565d2a7b605d | Source acquisition candidates only; no unsanctioned scans. |
| mediatheque.evidence-custody | Mediatheque_Code_snapshot.zip / README.md | 985c98fae169eb68d6788958501435ade478cebb2b2645298bd79c8fc72a8990 | Accepted source/snapshot custody and receipts; not knowledge authority. |
| kristal-manager.federation-registry | Kristal-Manager_Code_snapshot.zip / docs/FEDERATION_CURRENT_R9.md | f3363ff691271fbaf2bfb96756359fe976af46cc439ad2e0ac2753ef04371636 | Private pinned federation; no canon copy; comparison is candidate. |
| kristal-manager.federation-registry | Kristal-Manager_Code_snapshot.zip / docs/SEMANTIC_RECONCILIATION_V515.md | c4f9fefb12fce6636f3f010f263f76558d2705f0553ac4dd54082e27ff3117f0 | Private pinned federation; no canon copy; comparison is candidate. |
| koa-wormhole.context-navigation | kOA-Wormhole_Code_snapshot.zip / kOA-Wormhole-Navigation.md | 2709a6bb1343d7ace5738ee3f57c10c00dbda13e8fcabec6ddc1cfafe133619e | Offline demo; owner resolver rechecks permissions and return point. |

## Provenance and rights
Fictional inputs and receipt expectations. Source hashes verify identity, not rights or current factual accuracy. Actual mandates, responsible office, policy, data definitions, source freshness/issuer, retention and access require context-specific owner review. No current primary-source candidate added.

## Reproduction
From repository root:
    python -m orkestra preview library/packs/env-province-quebec-core/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-province-quebec-core/0.1.0/assembly-request.json

Inspect no native effect, no native import, independently scoped plans and both required and optional unresolved owner paths. Review.md describes results and limits.
