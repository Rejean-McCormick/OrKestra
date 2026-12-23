# E035 — Digital technology and knowledge infrastructure

Technical support, software, data, document management, cloud/service coordination. Local fictional composition base, not deployed software or a statement of institutional authority.

## Scope and reuse
Primary work scope: release-candidate-a. Each model is a distinct data/work boundary within a candidate assembly; participating roles have proposed responsibilities only, subject to local owner permission checks. A second organization/territory uses a separate scope even when selecting the same recipe. Role IDs are never grants. Existing apps own their source records and lifecycle; OrKestra owns recipe metadata, design plans and references.

| Model ID | Dossier/work record | Role analogies | Proposed owner | Local scope |
|---|---|---|---|---|
| service-desk | support ticket | W095, W058 | konductor.agent-run | release-candidate-a/service-desk |
| software-projects | release review | W094, W059 | konductor.agent-run | release-candidate-a/software-projects |
| data-evidence-stewardship | source log evidence | W096, W097 | katalyse.research-return | release-candidate-a/data-evidence-stewardship |
| service-operations | service review | W094, W095 | konductor.agent-run | release-candidate-a/service-operations |

## Recipes
- Lean starter: service-desk + software-projects; default service-desk, bounded entry and review.
- Full environment: service-desk + software-projects + data-evidence-stewardship + service-operations; default service-desk; typed references carry proposed scoped version references, not data.
- Variant: independent organization/territory B uses the lean recipe; configure actual mandates, scope, language and owner policy separately. Assembly fixture selects A/full and B/lean. The French parameter is a locale request, not a translated dataset.

## End-to-end fictional scenario
A release finding is withdrawn and private log details stay restricted; only dependent review is reopened.

Entry: candidate revision r2 in release-candidate-a with r1 historical baseline. Input: finding f1 withdrawn; release review depending on f1 reopened.
Each model scopes its relevant artifact, records evidence and checks source identity in parallel, reviews evidence and acknowledges exact scoped revision. The next owner may consume at most a proposed candidate receipt, not private data. Expected candidate projection after scope/version match and explicit simulated review: **finding withdrawn and dependent review reopened only**.
Measure: one accepted or held receipt per affected model, zero unaccepted native effects, no restricted field in any proposed cross-context handoff. Scope and revision explicit.

Exception: unrelated completed test remains closed. Affected review stays held until independently reviewed correction; unrelated evidence unchanged and history retained. Private owner-local: private diagnostic logs and tenant IDs. No publication or transfer authorized. The rehearsal fixture specifies receipt references and expected positive/negative cases, not an executed native replay.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios use M03 scope, M38 source verification, M22 documentation, M33 second review and M26 acknowledgement. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| service-desk | W095 — IT support technician | data/roles/W095.json | D01:M02, D02:M25, D03:M26, D04:M50, D05:M54, D06:M59 | analogy only |
| service-desk | W058 — Team supervisor | data/roles/W058.json | D01:M17, D02:M05, D03:M13, D04:M11, D05:M54, D06:M27 | analogy only |
| software-projects | W094 — Software developer | data/roles/W094.json | D01:M31, D02:M08, D03:M15, D04:M42, D05:M32, D06:M58 | analogy only |
| software-projects | W059 — Project manager | data/roles/W059.json | D01:M04, D02:M12, D03:M13, D04:M29, D05:M07, D06:M48 | analogy only |
| data-evidence-stewardship | W096 — Data analyst | data/roles/W096.json | D01:M03, D02:M38, D03:M22, D04:M23, D05:M21, D06:M36 | analogy only |
| data-evidence-stewardship | W097 — Records officer | data/roles/W097.json | D01:M09, D02:M38, D03:M14, D04:M58, D05:M49, D06:M32 | analogy only |
| service-operations | W094 — Software developer | data/roles/W094.json | D01:M31, D02:M08, D03:M15, D04:M42, D05:M32, D06:M58 | analogy only |
| service-operations | W095 — IT support technician | data/roles/W095.json | D01:M02, D02:M25, D03:M26, D04:M50, D05:M54, D06:M59 | analogy only |

World/dossier references: universe:kristal-farms, world:konvergence-koali/tech-development, world:levis/levis-ti-transformation. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R058, R059, R094, R095, R096, R097 may be considered after I001, never assumed now.

## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| service-desk | service-desk-patterns | required | reference | koa-workflow.role-rehearsal |
| service-desk | service-desk-frames | optional | reference | kontexte.mission-frames |
| service-desk | service-desk-owner | required | handoff_proposal | konductor.agent-run |
| service-desk | service-desk-optional | optional | handoff_proposal | katalyse.research-return |
| software-projects | software-projects-patterns | required | reference | koa-workflow.role-rehearsal |
| software-projects | software-projects-frames | optional | reference | kontexte.mission-frames |
| software-projects | software-projects-owner | optional | handoff_proposal | konductor.agent-run |
| data-evidence-stewardship | data-evidence-stewardship-patterns | required | reference | koa-workflow.role-rehearsal |
| data-evidence-stewardship | data-evidence-stewardship-frames | optional | reference | kontexte.mission-frames |
| data-evidence-stewardship | data-evidence-stewardship-owner | optional | handoff_proposal | katalyse.research-return |
| service-operations | service-operations-patterns | required | reference | koa-workflow.role-rehearsal |
| service-operations | service-operations-frames | optional | reference | kontexte.mission-frames |
| service-operations | service-operations-owner | optional | handoff_proposal | konductor.agent-run |

All owner handoff proposals unresolved; no endpoint, actual data access, adopted contract or native receipt inferred. Proposed receipt fields are owner identity, scoped immutable revision, operation, separate consent/policy decision, correlation. Native contract must be owner-qualified.

| Capability | Evidence pointer | SHA-256 | Boundary |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | Native decision/pattern IDs; do not recreate Workflow Studio. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | Reference existing frames; no replacement mission bank. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | Reference existing frames; no replacement mission bank. |
| konductor.agent-run | Konductor_Code_snapshot.zip / docs/architecture/01_DECISIONS_ARCHITECTURE.md | 8c634700a159f2a07c6425c09214e49fe8c521669239e54ddc1b7b036fa762a4 | No run/external effects; owner ABI and qualification required. |
| konductor.agent-run | Konductor_Code_snapshot.zip / contracts/KONDUCTOR_ABI.schema.json | 7faddf8aa566f85d552637b48ad2ef500cdc88a1f8cf843344181d987e4bd06b | No run/external effects; owner ABI and qualification required. |
| katalyse.research-return | Katalyse_Code_snapshot.zip / README.md | 7b700aadb5272e4606faafdadd00976236c9c6e479cf6add775d7a5d5be6175a | Authorized context and reviewed candidate return; Keen Konnect authority retained. |
| interaction-kernel.adopted-profile | Interaction-Kernel_Code_snapshot.zip / README.md | 3612e79962888bc04aadf8be51d42b6e497bf6bbe5abe8b4f543c924ba6680fe | Exact adopted bilateral profile and TCK; no universal bus. |
| konfid.policy-binding | Konfid_Code_snapshot.zip / docs/BRANCH08_POLICY_BRIDGE.md | c1d599a6fa5874a5b205e61b88618c422abe859e5ce9d4e8439c35647d636825 | No universal app grants; app-local policy authoritative. |
| koa-linux-koali.platform-admission | kOA-Linux-Koali_Code_snapshot.zip / README.md | 7503165e679c4ac19b31cc033115119c4aa880d694f5982342b0d1590f580179 | Platform owner release admission; privileged agent effects only by owner. |
| koa-graph.architecture-view | kOA-Graph_Code_snapshot.zip / README.md | e7f98b2d0018a7a8b555132816659eabbea68a0b858db8a3b637343d4f5376a6 | Read-only public C0 projection not runtime registry. |
| koa-audit.private-audit | kOA-Audit_Code_snapshot.zip / README.md | 6b1dbeb8bb1d3a7b5bb160a09a36e4361e48ea3140909f25417b950603de5a99 | Private audit evidence not public portfolio or qualification. |

## Provenance and rights
Fictional inputs and receipt expectations. Source hashes verify identity, not rights or current factual accuracy. Actual mandates, responsible office, policy, data definitions, source freshness/issuer, retention and access require context-specific owner review. No current primary-source candidate added.

## Reproduction
From repository root:
    python -m orkestra preview library/packs/env-enterprise-digital/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-enterprise-digital/0.1.0/assembly-request.json

Inspect no native effect, no native import, independently scoped plans and both required and optional unresolved owner paths. Review.md describes results and limits.
