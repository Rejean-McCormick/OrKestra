# E019 — Quebec territory, housing and environment

Candidate design base, not a real government organization or legal eligibility decision. Province, municipality, households, evidence sources and consultation each retain independent authority and membership. Do not treat territorial hierarchy as parent-database membership.

| Model | Candidate owner boundary | Responsibility |
|---|---|---|
| territorial-planning | Provincial decision record owner | W031 scopes decision; W032 receives questions and acknowledges exact reference. No municipal authorization. |
| housing-coordination | Separate household owners, competent intake owner | W004 and W005 document only their own questions; no mutual access, approval or eligibility determination. |
| energy-environment-evidence | Independent evidence/source owners | W096 checks version and methods; W091 documents own observation; no merged truth claim. |
| consultation | Municipality-owned project and consultation records | W035 tracks project; W063 reviews evidence; no execution from an announcement, no actual publication. |

| Model | Dossier IDs and scope | Scenario |
|---|---|---|
| territorial-planning | work-record: Scoped provincial programme decision; ogat-2024: Planning instrument scope | Scope a fictional provincial decision |
| housing-coordination | work-record: Independent household questions; housing-strategy-2024: Housing strategy measure scope | Coordinate separate household questions |
| energy-environment-evidence | work-record: Regional climate and farm observation pair; green-plan-2026: Climate programme and water-area proposal evidence | Compare regional climate evidence |
| consultation | work-record: Municipal consultation and project status; exception-review: Consultation: correction and exception record | Distinguish municipal consultation from project execution |

## Recipes and variant
Lean starter: territory and housing models, default territorial-planning. Full environment: four models with typed references/coordination; municipal consultation references decision and evidence separately, and the evidence model never reads private housing requests. Select only local models. An independent regional planning body variant uses lean under distinct organization, territory and locale; adapt mandates through owner review. The two-context assembly fixture expresses separate scope IDs, not cross-Universe membership. No native edge or implicit grant.

## Mandatory end-to-end rehearsal
- Entry: fictional P-019/r2 is a reviewed province-owned decision reference for Region-A, effective 2027-04-01, evaluated 2027-04-02. M-019/r1 is independently municipality-owned, with no accepted execution evidence.
- Territorial planning records region/date/source version. W032 acknowledges receipt; this is not a decision or an execution receipt.
- Housing records only independent local applicability questions H-T/r1 and H-O/r1. Neither actor reviews the other's record. Owner-local permission and competent intake review are unresolved.
- Evidence preserves distinct E-01/r1 and F-01/r2, differing scopes and periods. Comparison remains unresolved; no aggregation from noncomparable evidence.
- Municipal consultation M-019/r1 records questions and technical evidence separately. W035 acknowledges reviewed documentation only. Municipal execution remains unknown even after P-019 accepted. Exact separate municipality-owned accepted execution evidence for the current project and programme version would allow the fictional documentation state only.
- Correction: withdraw affected projection on revocation, supersession or changed effective date. Retain historic source only owner-locally; require exact successor and renewed acceptance. Unrelated source records unchanged.
- Exit measure: one scoped decision reference, municipal status unknown absent receipt; no claimed eligibility, effect or access. Denied/wrong-scope requests have no private metadata; private submissions, household details and farm evidence remain with owners. Rehearsal.json and programme-replay-cases.json specify exact checkpoints, inputs and observed local rule outputs.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios use M03, M38, M22, M23, M33, M52 and M26 as candidate analogies; each step retains its precise source pattern ID. Analogy may cross role-source patterns and is not an adopted mandate. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| territorial-planning | W031 — Cabinet minister | data/roles/W031.json | D01:M03, D02:M38, D03:M09, D04:M24, D05:M35, D06:M48 | analogy only |
| territorial-planning | W032 — Member of the National Assembly | data/roles/W032.json | D01:M01, D02:M07, D03:M44, D04:M26, D05:M52, D06:M26 | analogy only |
| housing-coordination | W004 — Tenant | data/roles/W004.json | D01:M01, D02:M10, D03:M26, D04:M22, D05:M36 | analogy only |
| housing-coordination | W005 — Homeowner | data/roles/W005.json | D01:M03, D02:M52, D03:M52, D04:M23, D05:M06 | analogy only |
| energy-environment-evidence | W091 — Farmer | data/roles/W091.json | D01:M12, D02:M47, D03:M21, D04:M23, D05:M53, D06:M59 | analogy only |
| energy-environment-evidence | W096 — Data analyst | data/roles/W096.json | D01:M03, D02:M38, D03:M22, D04:M23, D05:M21, D06:M36 | analogy only |
| consultation | W035 — Municipal project coordinator | data/roles/W035.json | D01:M40, D02:M38, D03:M17, D04:M23, D05:M48, D06:M36 | analogy only |
| consultation | W063 — Civil engineer | data/roles/W063.json | D01:M04, D02:M38, D03:M09, D04:M03, D05:M33, D06:M16 | analogy only |

World/dossier references: legacy:canada-quebec-public-debates-2026, dossier:clean_energy_climate, dossier:regulatory_delays. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R004, R005, R031, R032, R035, R063, R091, R096 may be considered after I001, never assumed now.


Kontexte frame candidates: carte-incomplete (scope gaps), reserve-eau (evidence questions), bulletin-local (summary), vote-projet-commun (deliberation analogy only). Refer to docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md; no adopted frame/mission or actual vote.

## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| territorial-planning | territorial-planning-patterns | required | reference | koa-workflow.role-rehearsal |
| territorial-planning | territorial-planning-frames | optional | reference | kontexte.mission-frames |
| territorial-planning | territorial-planning-owner | required | handoff_proposal | konnaxion.civic-context |
| territorial-planning | territorial-planning-optional | optional | handoff_proposal | skope.source-discovery |
| housing-coordination | housing-coordination-patterns | required | reference | koa-workflow.role-rehearsal |
| housing-coordination | housing-coordination-frames | optional | reference | kontexte.mission-frames |
| housing-coordination | housing-coordination-owner | optional | handoff_proposal | konnaxion.civic-context |
| energy-environment-evidence | energy-environment-evidence-patterns | required | reference | koa-workflow.role-rehearsal |
| energy-environment-evidence | energy-environment-evidence-frames | optional | reference | kontexte.mission-frames |
| energy-environment-evidence | energy-environment-evidence-owner | required | handoff_proposal | mediatheque.evidence-custody |
| consultation | consultation-patterns | required | reference | koa-workflow.role-rehearsal |
| consultation | consultation-frames | optional | reference | kontexte.mission-frames |
| consultation | consultation-owner | required | handoff_proposal | konnaxion.civic-context |
| energy-environment-evidence | energy-environment-evidence-research | optional | handoff_proposal | katalyse.research-return |
| energy-environment-evidence | energy-environment-evidence-registry | optional | reference | kristal-manager.federation-registry |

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


Proposed receipt fields: exact owner and subject/project identity, scope, version/digest, operation, permitted recipient and independently reviewed policy/acceptance, correlation and expiry, withdrawal/supersession. These are design expectations, not native contracts. Katalyse and Kristal Manager optional candidates imply no research run, canon copy or access. Actual execution remains owner-local; Orgo/Worlds may be considered only with separate reviewed contracts, not adopted here.

## Source and freshness
Four dated official Quebec announcement references in pack.json and source-review.json remain reference-only candidates. Review actual instruments, measure effective dates, geographic applicability, issuer, rights and later corrections before use. Historical legacy public-debate references do not establish current positions. All rehearsal requests, evidence, owners and receipts are fictional. No actual policy, eligibility, approval, deployment or publication.

## Reproduction (repository root)
    python -m orkestra validate
    python -m orkestra preview library/packs/env-province-quebec-territory/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-province-quebec-territory/0.1.0/assembly-request.json
    python -m unittest discover -s tests -v
    node --test tests/launchpad.test.js
See REVIEW.md and validation.json. The programme fixture rule evaluator was run locally for evidence; the pack is data-only.
