# E001 — Personal hub and learning

Personal dashboard, self-directed learning, private projects, reading and affiliation tracking. Local fictional composition base, not deployed software or a statement of institutional authority.

## Scope and reuse
Primary work scope: personal-reader. Each model is a distinct data/work boundary within a candidate assembly; participating roles have proposed responsibilities only, subject to local owner permission checks. A second organization/territory uses a separate scope even when selecting the same recipe. Role IDs are never grants. Existing apps own their source records and lifecycle; OrKestra owns recipe metadata, design plans and references.

| Model ID | Dossier/work record | Role analogies | Proposed owner | Local scope |
|---|---|---|---|---|
| personal-planning | weekly commitments | W001, W009 | kor.mobile-projection | personal-reader/personal-planning |
| learning-journal | private study journal | W014, W087 | ekole.learning-workspace | personal-reader/learning-journal |
| knowledge-follow-up | followed notices | W083, W096 | konstellation.native-knowledge-view | personal-reader/knowledge-follow-up |
| contribution-portfolio | portfolio contribution receipt | W009, W014 | koa-wormhole.context-navigation | personal-reader/contribution-portfolio |

## Recipes
- Lean starter: personal-planning + learning-journal; default personal-planning, bounded entry and review.
- Full environment: personal-planning + learning-journal + knowledge-follow-up + contribution-portfolio; default personal-planning; typed references carry proposed scoped version references, not data.
- Variant: independent organization/territory B uses the lean recipe; configure actual mandates, scope, language and owner policy separately. Assembly fixture selects A/full and B/lean. The French parameter is a locale request, not a translated dataset.

## End-to-end fictional scenario
A person follows a changed public notice and a private course plan; the private plan never becomes visible to a municipality; a withdrawn source falls out of the view.

Entry: candidate revision r2 in personal-reader with r1 historical baseline. Input: municipal notice n2 supersedes n1; course plan remains private; notice n2 withdrawn.
Each model scopes its relevant artifact, records evidence and checks source identity in parallel, reviews evidence and acknowledges exact scoped revision. The next owner may consume at most a proposed candidate receipt, not private data. Expected candidate projection after scope/version match and explicit simulated review: **no withdrawn notices; private plan visible only in personal scope**.
Measure: one accepted or held receipt per affected model, zero unaccepted native effects, no restricted field in any proposed cross-context handoff. Scope and revision explicit.

Exception: remove notice n2 from public projection. Affected review stays held until independently reviewed correction; unrelated evidence unchanged and history retained. Private owner-local: course plan and study notes. No publication or transfer authorized. The rehearsal fixture specifies receipt references and expected positive/negative cases, not an executed native replay.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios use M03 scope, M38 source verification, M22 documentation, M33 second review and M26 acknowledgement. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| personal-planning | W001 — Resident | data/roles/W001.json | D01:M40, D02:M17, D03:M22, D04:M42, D05:M48, D06:M54 | analogy only |
| personal-planning | W009 — Job seeker | data/roles/W009.json | D01:M03, D02:M38, D03:M14, D04:M09, D05:M35, D06:M26 | analogy only |
| learning-journal | W014 — Adult learner | data/roles/W014.json | D01:M22, D02:M31, D03:M17, D04:M33, D05:M56 | analogy only |
| learning-journal | W087 — Librarian | data/roles/W087.json | D01:M08, D02:M10, D03:M26, D04:M30, D05:M32, D06:M48 | analogy only |
| knowledge-follow-up | W083 — Reader and witness | data/roles/W083.json | D01:M40, D02:M14, D03:M38, D04:M42, D05:M52, D06:M54 | analogy only |
| knowledge-follow-up | W096 — Data analyst | data/roles/W096.json | D01:M03, D02:M38, D03:M22, D04:M23, D05:M21, D06:M36 | analogy only |
| contribution-portfolio | W009 — Job seeker | data/roles/W009.json | D01:M03, D02:M38, D03:M14, D04:M09, D05:M35, D06:M26 | analogy only |
| contribution-portfolio | W014 — Adult learner | data/roles/W014.json | D01:M22, D02:M31, D03:M17, D04:M33, D05:M56 | analogy only |

World/dossier references: world:koali-scenario-mosaic/ksm-credentials, world:koali-scenario-mosaic/ksm-jeremie, world:koali-scenario-mosaic/ksm-math-atlas. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R001, R009, R014, R083, R087, R096 may be considered after I001, never assumed now.

## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| personal-planning | personal-planning-patterns | required | reference | koa-workflow.role-rehearsal |
| personal-planning | personal-planning-frames | optional | reference | kontexte.mission-frames |
| personal-planning | personal-planning-owner | required | handoff_proposal | kor.mobile-projection |
| personal-planning | personal-planning-optional | optional | handoff_proposal | koa-wormhole.context-navigation |
| learning-journal | learning-journal-patterns | required | reference | koa-workflow.role-rehearsal |
| learning-journal | learning-journal-frames | optional | reference | kontexte.mission-frames |
| learning-journal | learning-journal-owner | optional | handoff_proposal | ekole.learning-workspace |
| knowledge-follow-up | knowledge-follow-up-patterns | required | reference | koa-workflow.role-rehearsal |
| knowledge-follow-up | knowledge-follow-up-frames | optional | reference | kontexte.mission-frames |
| knowledge-follow-up | knowledge-follow-up-owner | optional | handoff_proposal | konstellation.native-knowledge-view |
| contribution-portfolio | contribution-portfolio-patterns | required | reference | koa-workflow.role-rehearsal |
| contribution-portfolio | contribution-portfolio-frames | optional | reference | kontexte.mission-frames |
| contribution-portfolio | contribution-portfolio-owner | optional | handoff_proposal | koa-wormhole.context-navigation |

All owner handoff proposals unresolved; no endpoint, actual data access, adopted contract or native receipt inferred. Proposed receipt fields are owner identity, scoped immutable revision, operation, separate consent/policy decision, correlation. Native contract must be owner-qualified.

| Capability | Evidence pointer | SHA-256 | Boundary |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | Native decision/pattern IDs; do not recreate Workflow Studio. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | Reference existing frames; no replacement mission bank. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | Reference existing frames; no replacement mission bank. |
| koa-wormhole.context-navigation | kOA-Wormhole_Code_snapshot.zip / kOA-Wormhole-Navigation.md | 2709a6bb1343d7ace5738ee3f57c10c00dbda13e8fcabec6ddc1cfafe133619e | Offline demo; owner resolver rechecks permissions and return point. |
| kor.mobile-projection | Kor_Code_snapshot.zip / README.md | e9f5d638665360c81a18385f550b9a5806588f1a2736f906fde351c92323761f | Owner-filtered projection; no cross-tenant inbox. |
| koali-spaces.host-surfaces | Koali-Spaces_Code_snapshot.zip / docs/02-architecture/01-authority-boundaries.md | ade0566733687e63a328adbad539ee94c8daae73d894d3fdbb0ed8ecfff125cb | Host owns admitted routes/Space lifecycle; no duplicate shell. |
| koali-spaces.host-surfaces | Koali-Spaces_Code_snapshot.zip / contracts/koa/route-contribution.schema.json | 1a7df65aee752f9f9bc486bdc4c70b2d3ceb3fd8a5c9fbe5747ee15a797d1471 | Host owns admitted routes/Space lifecycle; no duplicate shell. |
| konfid.policy-binding | Konfid_Code_snapshot.zip / docs/BRANCH08_POLICY_BRIDGE.md | c1d599a6fa5874a5b205e61b88618c422abe859e5ce9d4e8439c35647d636825 | No universal app grants; app-local policy authoritative. |
| konstellation.native-knowledge-view | Konstellation_Code_snapshot.zip / docs/CURRENT_NATIVE_ML6.md | cbb2f8ee29ffccb8743c4514a04db28206c88fdf5bdbeb0602f7abd7a3020eeb | Private native ML6 reader; do not infer graph from unsupported artifacts. |
| lattik.knowledge-navigation | LattiK_Code_snapshot.zip / README.md | ba6a29aa24f75cb1445c20df2f424f288fdd893f10ab1bdaf121797b513a012d | Knowledge tree exploration, not global shell. |
| ekole.learning-workspace | Ekole_Code_snapshot.zip / docs/ECOSYSTEME.md | ddabc8aa6489615dce22c132b208a82eb78bfa8633d9b78393712429843863c0 | Neutral pedagogical engine; owner local learning state. |

## Provenance and rights
Fictional inputs and receipt expectations. Source hashes verify identity, not rights or current factual accuracy. Actual mandates, responsible office, policy, data definitions, source freshness/issuer, retention and access require context-specific owner review. No current primary-source candidate added.

## Reproduction
From repository root:
    python -m orkestra preview library/packs/env-personal-hub/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-personal-hub/0.1.0/assembly-request.json

Inspect no native effect, no native import, independently scoped plans and both required and optional unresolved owner paths. Review.md describes results and limits.
