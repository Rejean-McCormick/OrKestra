# E025 — Generic country government blueprint

Country-neutral governance template with institution-owned domains and parameterized mandates. Local fictional composition base, not deployed software or a statement of institutional authority.

## Scope and reuse
Primary work scope: fictional-jurisdiction-a. Each model is a distinct data/work boundary within a candidate assembly; participating roles have proposed responsibilities only, subject to local owner permission checks. A second organization/territory uses a separate scope even when selecting the same recipe. Role IDs are never grants. Existing apps own their source records and lifecycle; OrKestra owns recipe metadata, design plans and references.

| Model ID | Dossier/work record | Role analogies | Proposed owner | Local scope |
|---|---|---|---|---|
| executive-coordination | executive proposal | W031, W059 | orgo.operational-work | fictional-jurisdiction-a/executive-coordination |
| public-domain-ministries | ministry scope | W032, W036 | konnaxion.civic-context | fictional-jurisdiction-a/public-domain-ministries |
| intergovernmental-coordination | interjurisdictional inquiry | W088, W096 | orgo.operational-work | fictional-jurisdiction-a/intergovernmental-coordination |
| public-information | public information | W081, W097 | konnaxion.civic-context | fictional-jurisdiction-a/public-information |

## Recipes
- Lean starter: executive-coordination + public-domain-ministries; default executive-coordination, bounded entry and review.
- Full environment: executive-coordination + public-domain-ministries + intergovernmental-coordination + public-information; default executive-coordination; typed references carry proposed scoped version references, not data.
- Variant: independent organization/territory B uses the lean recipe; configure actual mandates, scope, language and owner policy separately. Assembly fixture selects A/full and B/lean. The French parameter is a locale request, not a translated dataset.

## End-to-end fictional scenario
Instantiate two distinctly fictional jurisdictions; reveal unknown mandates and avoid assuming Canadian competencies apply globally.

Entry: candidate revision r2 in fictional-jurisdiction-a with r1 historical baseline. Input: jurisdiction Alpha has local owner A; Beta mandate unknown.
Each model scopes its relevant artifact, records evidence and checks source identity in parallel, reviews evidence and acknowledges exact scoped revision. The next owner may consume at most a proposed candidate receipt, not private data. Expected candidate projection after scope/version match and explicit simulated review: **separate location/mandate labels and unknown Beta responsibilities**.
Measure: one accepted or held receipt per affected model, zero unaccepted native effects, no restricted field in any proposed cross-context handoff. Scope and revision explicit.

Exception: Beta requires owner review before handoff. Affected review stays held until independently reviewed correction; unrelated evidence unchanged and history retained. Private owner-local: private institution working notes. No publication or transfer authorized. The rehearsal fixture specifies receipt references and expected positive/negative cases, not an executed native replay.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios use M03 scope, M38 source verification, M22 documentation, M33 second review and M26 acknowledgement. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| executive-coordination | W031 — Cabinet minister | data/roles/W031.json | D01:M03, D02:M38, D03:M09, D04:M24, D05:M35, D06:M48 | analogy only |
| executive-coordination | W059 — Project manager | data/roles/W059.json | D01:M04, D02:M12, D03:M13, D04:M29, D05:M07, D06:M48 | analogy only |
| public-domain-ministries | W032 — Member of the National Assembly | data/roles/W032.json | D01:M01, D02:M07, D03:M44, D04:M26, D05:M52, D06:M26 | analogy only |
| public-domain-ministries | W036 — Public service counter clerk | data/roles/W036.json | D01:M09, D02:M26, D03:M25, D04:M23, D05:M26, D06:M53 | analogy only |
| intergovernmental-coordination | W088 — Researcher | data/roles/W088.json | D01:M16, D02:M22, D03:M17, D04:M09, D05:M57, D06:M48 | analogy only |
| intergovernmental-coordination | W096 — Data analyst | data/roles/W096.json | D01:M03, D02:M38, D03:M22, D04:M23, D05:M21, D06:M36 | analogy only |
| public-information | W081 — Journalist | data/roles/W081.json | D01:M04, D02:M22, D03:M17, D04:M23, D05:M33, D06:M48 | analogy only |
| public-information | W097 — Records officer | data/roles/W097.json | D01:M09, D02:M38, D03:M14, D04:M58, D05:M49, D06:M32 | analogy only |

World/dossier references: legacy:canada-quebec-public-debates-2026, universe:unesco. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R031, R032, R036, R059, R081, R088, R096 may be considered after I001, never assumed now.

## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| executive-coordination | executive-coordination-patterns | required | reference | koa-workflow.role-rehearsal |
| executive-coordination | executive-coordination-frames | optional | reference | kontexte.mission-frames |
| executive-coordination | executive-coordination-owner | required | handoff_proposal | orgo.operational-work |
| executive-coordination | executive-coordination-optional | optional | handoff_proposal | konnaxion.civic-context |
| public-domain-ministries | public-domain-ministries-patterns | required | reference | koa-workflow.role-rehearsal |
| public-domain-ministries | public-domain-ministries-frames | optional | reference | kontexte.mission-frames |
| public-domain-ministries | public-domain-ministries-owner | optional | handoff_proposal | konnaxion.civic-context |
| intergovernmental-coordination | intergovernmental-coordination-patterns | required | reference | koa-workflow.role-rehearsal |
| intergovernmental-coordination | intergovernmental-coordination-frames | optional | reference | kontexte.mission-frames |
| intergovernmental-coordination | intergovernmental-coordination-owner | optional | handoff_proposal | orgo.operational-work |
| public-information | public-information-patterns | required | reference | koa-workflow.role-rehearsal |
| public-information | public-information-frames | optional | reference | kontexte.mission-frames |
| public-information | public-information-owner | optional | handoff_proposal | konnaxion.civic-context |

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
| konfid.policy-binding | Konfid_Code_snapshot.zip / docs/BRANCH08_POLICY_BRIDGE.md | c1d599a6fa5874a5b205e61b88618c422abe859e5ce9d4e8439c35647d636825 | No universal app grants; app-local policy authoritative. |

## Provenance and rights
Fictional inputs and receipt expectations. Source hashes verify identity, not rights or current factual accuracy. Actual mandates, responsible office, policy, data definitions, source freshness/issuer, retention and access require context-specific owner review. No current primary-source candidate added.

## Reproduction
From repository root:
    python -m orkestra preview library/packs/env-country-generic/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-country-generic/0.1.0/assembly-request.json

Inspect no native effect, no native import, independently scoped plans and both required and optional unresolved owner paths. Review.md describes results and limits.
