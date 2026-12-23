# E013 — Municipality — integrated Lévis-inspired scenario

Complete reusable municipality blueprint with distinct administrative owners and coordination hub. Local fictional composition base, not deployed software or a statement of institutional authority.

## Scope and reuse
Primary work scope: municipal-demo-a. Each model is a distinct data/work boundary within a candidate assembly; participating roles have proposed responsibilities only, subject to local owner permission checks. A second organization/territory uses a separate scope even when selecting the same recipe. Role IDs are never grants. Existing apps own their source records and lifecycle; OrKestra owns recipe metadata, design plans and references.

| Model ID | Dossier/work record | Role analogies | Proposed owner | Local scope |
|---|---|---|---|---|
| general-administration | administrative dossier | W033, W035, W034 | konnaxion.civic-context | municipal-demo-a/general-administration |
| resident-services | intake record | W036, W001, W061 | konnaxion.civic-context | municipal-demo-a/resident-services |
| infrastructure-and-planning | scoped inspection | W063, W064 | orgo.operational-work | municipal-demo-a/infrastructure-and-planning |
| finances-and-resources | resource review | W054, W059 | mediatheque.evidence-custody | municipal-demo-a/finances-and-resources |
| community-and-communications | publication and follow-up | W085, W096 | koa-wormhole.context-navigation | municipal-demo-a/community-and-communications |

## Recipes
- Lean starter: general-administration + resident-services; default general-administration, bounded entry and review.
- Full environment: general-administration + resident-services + infrastructure-and-planning + finances-and-resources + community-and-communications; default general-administration; typed references carry proposed scoped version references, not data.
- Variant: independent organization/territory B uses the lean recipe; configure actual mandates, scope, language and owner policy separately. Assembly fixture selects A/full and B/lean. The French parameter is a locale request, not a translated dataset.

## End-to-end fictional scenario
Run a three-department fictional dossier from intake to evidence, decision, publication, scoped correction and follow-up.

Entry: candidate revision r2 in municipal-demo-a with r1 historical baseline. Input: intake a1 to inspection a2 to decision a3 to notice a4; correction a5 narrows scope.
Each model scopes its relevant artifact, records evidence and checks source identity in parallel, reviews evidence and acknowledges exact scoped revision. The next owner may consume at most a proposed candidate receipt, not private data. Expected candidate projection after scope/version match and explicit simulated review: **a5 supersedes a4; three departments retain original records**.
Measure: one accepted or held receipt per affected model, zero unaccepted native effects, no restricted field in any proposed cross-context handoff. Scope and revision explicit.

Exception: second department scope remains awaiting acceptance. Affected review stays held until independently reviewed correction; unrelated evidence unchanged and history retained. Private owner-local: resident ticket contact and internal budget notes. No publication or transfer authorized. The rehearsal fixture specifies receipt references and expected positive/negative cases, not an executed native replay.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios use M03 scope, M38 source verification, M22 documentation, M33 second review and M26 acknowledgement. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| general-administration | W033 — Mayor | data/roles/W033.json | D01:M40, D02:M38, D03:M09, D04:M18, D05:M48, D06:M17, D07:M59 | analogy only |
| general-administration | W035 — Municipal project coordinator | data/roles/W035.json | D01:M40, D02:M38, D03:M17, D04:M23, D05:M48, D06:M36 | analogy only |
| general-administration | W034 — Municipal councillor | data/roles/W034.json | D01:M01, D02:M22, D03:M17, D04:M06, D05:M24, D06:M48 | analogy only |
| resident-services | W036 — Public service counter clerk | data/roles/W036.json | D01:M09, D02:M26, D03:M25, D04:M23, D05:M26, D06:M53 | analogy only |
| resident-services | W001 — Resident | data/roles/W001.json | D01:M40, D02:M17, D03:M22, D04:M42, D05:M48, D06:M54 | analogy only |
| resident-services | W061 — Road construction worker | data/roles/W061.json | D01:M40, D02:M39, D03:M38, D04:M37, D05:M35, D06:M31 | analogy only |
| infrastructure-and-planning | W063 — Civil engineer | data/roles/W063.json | D01:M04, D02:M38, D03:M09, D04:M03, D05:M33, D06:M16 | analogy only |
| infrastructure-and-planning | W064 — Site inspector | data/roles/W064.json | D01:M40, D02:M42, D03:M38, D04:M32, D05:M22, D06:M26 | analogy only |
| finances-and-resources | W054 — Accountant | data/roles/W054.json | D01:M16, D02:M38, D03:M17, D04:M23, D05:M56, D06:M33 | analogy only |
| finances-and-resources | W059 — Project manager | data/roles/W059.json | D01:M04, D02:M12, D03:M13, D04:M29, D05:M07, D06:M48 | analogy only |
| community-and-communications | W085 — Event coordinator | data/roles/W085.json | D01:M06, D02:M10, D03:M13, D04:M29, D05:M47, D06:M19, D07:M54 | analogy only |
| community-and-communications | W096 — Data analyst | data/roles/W096.json | D01:M03, D02:M38, D03:M22, D04:M23, D05:M21, D06:M36 | analogy only |

World/dossier references: universe:levis, legacy:levis-civic-simulation-2026, world:levis/levis-direction-generale, world:levis/levis-genie, world:levis/levis-communications-citoyens. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R001, R033, R034, R035, R036, R054, R059, R061, R063, R064, R085, R096 may be considered after I001, never assumed now.

## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| general-administration | general-administration-patterns | required | reference | koa-workflow.role-rehearsal |
| general-administration | general-administration-frames | optional | reference | kontexte.mission-frames |
| general-administration | general-administration-owner | required | handoff_proposal | konnaxion.civic-context |
| general-administration | general-administration-optional | optional | handoff_proposal | konnaxion-worlds.world-pack |
| resident-services | resident-services-patterns | required | reference | koa-workflow.role-rehearsal |
| resident-services | resident-services-frames | optional | reference | kontexte.mission-frames |
| resident-services | resident-services-owner | optional | handoff_proposal | konnaxion.civic-context |
| infrastructure-and-planning | infrastructure-and-planning-patterns | required | reference | koa-workflow.role-rehearsal |
| infrastructure-and-planning | infrastructure-and-planning-frames | optional | reference | kontexte.mission-frames |
| infrastructure-and-planning | infrastructure-and-planning-owner | optional | handoff_proposal | orgo.operational-work |
| finances-and-resources | finances-and-resources-patterns | required | reference | koa-workflow.role-rehearsal |
| finances-and-resources | finances-and-resources-frames | optional | reference | kontexte.mission-frames |
| finances-and-resources | finances-and-resources-owner | optional | handoff_proposal | mediatheque.evidence-custody |
| community-and-communications | community-and-communications-patterns | required | reference | koa-workflow.role-rehearsal |
| community-and-communications | community-and-communications-frames | optional | reference | kontexte.mission-frames |
| community-and-communications | community-and-communications-owner | optional | handoff_proposal | koa-wormhole.context-navigation |

All owner handoff proposals unresolved; no endpoint, actual data access, adopted contract or native receipt inferred. Proposed receipt fields are owner identity, scoped immutable revision, operation, separate consent/policy decision, correlation. Native contract must be owner-qualified.

| Capability | Evidence pointer | SHA-256 | Boundary |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | Native decision/pattern IDs; do not recreate Workflow Studio. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | Reference existing frames; no replacement mission bank. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | Reference existing frames; no replacement mission bank. |
| konnaxion.civic-context | Konnaxion_Code_snapshot.zip / README.md | a0638151b1ae8073e6ebccc16b0edad2e3eeb94b1255e961b4d62587423b966a | No finalized civic decision or native state write. |
| konnaxion-worlds.world-pack | Konnaxion-Worlds_Code_snapshot.zip / README_UNIVERSES_NESTED_V3.md | ae97f50281234ea948e09a82aa70a7eec76b084acadc90b309d7d1a8bea2a945 | Owner accepts and assigns WorldRelease; preview never activates. |
| konnaxion-universe-worlds-manager.world-review | Konnaxion-Universe-Worlds-Manager_Code_snapshot.zip / README_NESTED_MANAGER_V3.md | caff4e05dfa67b0d242c6fb535d4f8f15743e2a97a97bb3699534dee9056909a | Owner local preview/load; no automatic loader. |
| orgo.operational-work | Orgo_Code_snapshot.zip / README.md | 43b5050baa59d0a1068a43843bfa0e7e5065eded22b2158d142739ab37cc80cc | Orgo owns case/task/effect; no direct state write. |
| skope.source-discovery | Skope_Code_snapshot.zip / README.md | 93cda79cda277b98fd5ba1bf075b91f914bcbd5a370113e8edad565d2a7b605d | Source acquisition candidates only; no unsanctioned scans. |
| mediatheque.evidence-custody | Mediatheque_Code_snapshot.zip / README.md | 985c98fae169eb68d6788958501435ade478cebb2b2645298bd79c8fc72a8990 | Accepted source/snapshot custody and receipts; not knowledge authority. |
| koa-wormhole.context-navigation | kOA-Wormhole_Code_snapshot.zip / kOA-Wormhole-Navigation.md | 2709a6bb1343d7ace5738ee3f57c10c00dbda13e8fcabec6ddc1cfafe133619e | Offline demo; owner resolver rechecks permissions and return point. |
| koali-spaces.host-surfaces | Koali-Spaces_Code_snapshot.zip / docs/02-architecture/01-authority-boundaries.md | ade0566733687e63a328adbad539ee94c8daae73d894d3fdbb0ed8ecfff125cb | Host owns admitted routes/Space lifecycle; no duplicate shell. |
| koali-spaces.host-surfaces | Koali-Spaces_Code_snapshot.zip / contracts/koa/route-contribution.schema.json | 1a7df65aee752f9f9bc486bdc4c70b2d3ceb3fd8a5c9fbe5747ee15a797d1471 | Host owns admitted routes/Space lifecycle; no duplicate shell. |
| kristal-manager.federation-registry | Kristal-Manager_Code_snapshot.zip / docs/FEDERATION_CURRENT_R9.md | f3363ff691271fbaf2bfb96756359fe976af46cc439ad2e0ac2753ef04371636 | Private pinned federation; no canon copy; comparison is candidate. |
| kristal-manager.federation-registry | Kristal-Manager_Code_snapshot.zip / docs/SEMANTIC_RECONCILIATION_V515.md | c4f9fefb12fce6636f3f010f263f76558d2705f0553ac4dd54082e27ff3117f0 | Private pinned federation; no canon copy; comparison is candidate. |

## Provenance and rights
Fictional inputs and receipt expectations. Source hashes verify identity, not rights or current factual accuracy. Actual mandates, responsible office, policy, data definitions, source freshness/issuer, retention and access require context-specific owner review. No current primary-source candidate added.

## Reproduction
From repository root:
    python -m orkestra preview library/packs/env-municipal-integrated/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-municipal-integrated/0.1.0/assembly-request.json

Inspect no native effect, no native import, independently scoped plans and both required and optional unresolved owner paths. Review.md describes results and limits.
