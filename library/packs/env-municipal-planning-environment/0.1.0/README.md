# E009 — Municipal planning and environment

Design-only base for municipal planning, environmental evidence, permits correspondence, consultation and programme follow-up; not an actual municipality or legal decision system.

| Model | Proposed local department / authority | Work and acceptance |
|---|---|---|
| planning-review | Planning documentation owner | W070 drafts; W063 independently reviews scoped evidence; no permit approval. |
| environment-evidence | Independent source owners and evidence custodian | W096 checks provenance; W035 reviews scope and question; receipt acknowledges index, not truth. |
| consultation | Consultation record owner | W034 reviews issue register; W033 acknowledges candidate summary; no vote or publication. |
| scoped-programme-follow-up | Programme record owner | W097 verifies custody and version; W035 tracks milestone evidence; no execution or spending approval. |

These fictional boundaries are not statements of Quebec municipal mandates. Owner membership and permissions must be verified. No role-to-grant inference, cross-Universe native edge or private transfer.

| Model | Dossier IDs | Scenario ID |
|---|---|---|
| planning-review | permit-correspondence; ogat-2024 | permit-correspondence |
| environment-evidence | geographic-report-pair | compare-geographic-reports |
| consultation | consultation-issue-register; water-consultation-2024 | consultation-summary |
| scoped-programme-follow-up | milestone-evidence; exception-review; pnaat-plan-2023 | programme-correction |

## Recipes and variant
Lean starter: planning-review and environment-evidence, default planning-review. Full environment: all four models, default planning-review, typed scoped coordination/reference intent only. Independent regional planning organization variant: select lean under separate organization, territory and language parameters; use distinct owners and scope. French locale is a request, not an authority. The assembly request selects separate full and lean contexts.

## End-to-end rehearsal
1. Start P-01/r2 with a missing coverage check; W070 records a correspondence draft, W063 checks versions. No permit issued.
2. W096 receives fictional EA/r1 (zone A, period 1, method A) and EB/r2 (zone B, period 2, method B). W035 records a scope comparability question. Do not merge, average or extrapolate. Exact output: two cards and one unresolved question.
3. An owner-local candidate receipt references the two distinct versions; recipient must independently accept. Planning correspondence stays held for affected coverage. Private source payload never travels.
4. C-01 consultation records unresolved question using separate reviewed draft summary; attributed submissions and applicant details remain private. No actual publication.
5. F-01 distinguishes claim from evidence. Withdrawal of EA/r1 suppresses the affected card and retains EB/r2; EA/r3 needs independent review and acceptance. Prior version stays owner-local.
6. Exit: two scope-labelled cards, zero real grants or effects. Unauthorized requests expose no card or metadata. Geographic-replay-cases.json contains 15 synthetic tests, input, expected and observed outputs. These are review-only local rule checks, not native execution.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios use M03 scope, M38 source verification, M22 documentation, M33 second review and M26 acknowledgement. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| planning-review | W070 — Architect | data/roles/W070.json | D01:M40, D02:M38, D03:M23, D04:M42, D05:M35, D06:M48 | analogy only |
| planning-review | W063 — Civil engineer | data/roles/W063.json | D01:M04, D02:M38, D03:M09, D04:M03, D05:M33, D06:M16 | analogy only |
| environment-evidence | W096 — Data analyst | data/roles/W096.json | D01:M03, D02:M38, D03:M22, D04:M23, D05:M21, D06:M36 | analogy only |
| environment-evidence | W035 — Municipal project coordinator | data/roles/W035.json | D01:M40, D02:M38, D03:M17, D04:M23, D05:M48, D06:M36 | analogy only |
| consultation | W033 — Mayor | data/roles/W033.json | D01:M40, D02:M38, D03:M09, D04:M18, D05:M48, D06:M17, D07:M59 | analogy only |
| consultation | W034 — Municipal councillor | data/roles/W034.json | D01:M01, D02:M22, D03:M17, D04:M06, D05:M24, D06:M48 | analogy only |
| scoped-programme-follow-up | W035 — Municipal project coordinator | data/roles/W035.json | D01:M40, D02:M38, D03:M17, D04:M23, D05:M48, D06:M36 | analogy only |
| scoped-programme-follow-up | W097 — Records officer | data/roles/W097.json | D01:M09, D02:M38, D03:M14, D04:M58, D05:M49, D06:M32 | analogy only |

World/dossier references: world:levis/levis-urbanisme, world:levis/levis-environnement, world:levis/levis-developpement-economique. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R033, R034, R035, R063, R070, R096, R097 may be considered after I001, never assumed now.


Kontexte frame candidates: carte-incomplete (missing scope), reserve-eau (evidence question), bulletin-local (reviewed summary), vote-projet-commun (deliberation discussion, no vote). Source locator docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md. Educational analogies only.

## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| planning-review | planning-review-patterns | required | reference | koa-workflow.role-rehearsal |
| planning-review | planning-review-frames | optional | reference | kontexte.mission-frames |
| planning-review | planning-review-owner | required | handoff_proposal | konnaxion.civic-context |
| planning-review | planning-review-optional | optional | handoff_proposal | skope.source-discovery |
| environment-evidence | environment-evidence-patterns | required | reference | koa-workflow.role-rehearsal |
| environment-evidence | environment-evidence-frames | optional | reference | kontexte.mission-frames |
| environment-evidence | environment-evidence-owner | required | handoff_proposal | mediatheque.evidence-custody |
| consultation | consultation-patterns | required | reference | koa-workflow.role-rehearsal |
| consultation | consultation-frames | optional | reference | kontexte.mission-frames |
| consultation | consultation-owner | optional | handoff_proposal | konnaxion.civic-context |
| scoped-programme-follow-up | scoped-programme-follow-up-patterns | required | reference | koa-workflow.role-rehearsal |
| scoped-programme-follow-up | scoped-programme-follow-up-frames | optional | reference | kontexte.mission-frames |
| scoped-programme-follow-up | scoped-programme-follow-up-owner | optional | handoff_proposal | konnaxion.civic-context |
| environment-evidence | environment-evidence-research | optional | handoff_proposal | katalyse.research-return |
| environment-evidence | environment-evidence-federation | optional | reference | kristal-manager.federation-registry |

| Capability | Evidence pointer | SHA-256 | Boundary |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | Native decision/pattern IDs; do not recreate Workflow Studio. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | Reference existing frames; no replacement mission bank. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | Reference existing frames; no replacement mission bank. |
| konnaxion.civic-context | Konnaxion_Code_snapshot.zip / README.md | a0638151b1ae8073e6ebccc16b0edad2e3eeb94b1255e961b4d62587423b966a | No finalized civic decision or native state write. |
| skope.source-discovery | Skope_Code_snapshot.zip / README.md | 93cda79cda277b98fd5ba1bf075b91f914bcbd5a370113e8edad565d2a7b605d | Source acquisition candidates only; no unsanctioned scans. |
| mediatheque.evidence-custody | Mediatheque_Code_snapshot.zip / README.md | 985c98fae169eb68d6788958501435ade478cebb2b2645298bd79c8fc72a8990 | Accepted source/snapshot custody and receipts; not knowledge authority. |
| katalyse.research-return | Katalyse_Code_snapshot.zip / README.md | 7b700aadb5272e4606faafdadd00976236c9c6e479cf6add775d7a5d5be6175a | Authorized context and reviewed candidate return; Keen Konnect authority retained. |
| kristal-manager.federation-registry | Kristal-Manager_Code_snapshot.zip / docs/FEDERATION_CURRENT_R9.md | f3363ff691271fbaf2bfb96756359fe976af46cc439ad2e0ac2753ef04371636 | Private pinned federation; no canon copy; comparison is candidate. |
| kristal-manager.federation-registry | Kristal-Manager_Code_snapshot.zip / docs/SEMANTIC_RECONCILIATION_V515.md | c4f9fefb12fce6636f3f010f263f76558d2705f0553ac4dd54082e27ff3117f0 | Private pinned federation; no canon copy; comparison is candidate. |


Possible receipts: exact artifact, owner, scope, version/digest, recipient, independent policy/acceptance, correlation, expiry and correction status. All handoffs unresolved. Katalyse and Kristal Manager optional candidates do not perform research, canon copying or access.

## Source and freshness
Three official Quebec announcement references are linked in source-review.json and pack.json, with retrieval and review dates, reference-only rights and applicability questions. No current legal status inferred and no source text redistributed. Current planning documents, maps, local consultation records and programme measure evidence remain to be verified. Other dossiers and receipts are fictional.

## Reproduction from repository root
    python -m orkestra validate
    python -m orkestra preview library/packs/env-municipal-planning-environment/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-municipal-planning-environment/0.1.0/assembly-request.json
    python -m unittest discover -s tests -v
    node --test tests/launchpad.test.js

See REVIEW.md, validation.json and geographic-replay-cases.json.
