# E016 — Quebec provincial coordination

Candidate design only. Fictional offices, pilot, decisions, observations and receipts; no statement about current Quebec authority or officeholders.

## Models and roles
| Model | Owner-local responsibility | Role analogies | Private material |
|---|---|---|---|
| Central coordination | Fictional coordination office checks exact decision, receiving ministry interface and scope | W031 review; W059 coordination and receipt | deliberations, readiness notes |
| Assembly and public questions | Separate fictional inquiry office handles scoped question and bounded answer | W032 inquiry/escalation; W036 intake and response acceptance | requester details and correspondence |
| Policy consultation | Separate analytical office retains attributed inputs and quality checks | W096 synthesis; W081 attribution review only | submissions, sampling detail |
| Public reporting | Separate records office preserves drafts and evidence; separate publication authority unresolved | W097 custody and correction; W081 independent editorial review | internal drafts and restricted source metadata |

Neither minister, member, journalist, analyst nor records officer labels grant permissions. W081 is not the accepting institutional policy/publication authority. Each office has distinct membership, object ownership and policy; even within the same institution the local owner checks access. Cross-Universe reads require a future authorized publication reference (instance, Universe, World, release, object, version, digest, allowed audience, expiration), never a native edge.

## Recipes
Lean starter: coordination + inquiry, default coordination; scoped reference only. Full environment: all four models, default coordination; coordination and reference relations distinguish work from data access. Both expose organization, territory and language. Variant: independent fictional organization B uses lean recipe with a separate territory and French language request, not inherited authority or translated facts. The assembly fixture uses two independent scopes.

## Rehearsal
Entry: A1 announcement; D2 decision for A only; observation O1 unavailable. Coordination produces a scope receipt only after local fictional review and receiver acceptance. Inquiry uses the candidate scope receipt to draft a bounded answer. Consultation works independently on attributed proposals and produces a local synthesis. Reporting references those receipts only after separate fixture audience and version checks. Draft output: announcement A; decision A; B out of scope; delivery unknown. Never infer delivery from absence, announcement, decision or consultation. Private notes not included in projection. See rehearsal.json for exact inputs, expected cases and measured offline rule checks; these do not execute owner workflows.

## Role and pattern mapping
Native source IDs are consulted as analogies. Scenario steps use exact pinned pattern IDs; see the model-specific matrix below. These are fresh local design scenarios, not verbatim native workflow runs.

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


| Local step | W analogy | Pattern |
|---|---|---|
| central-coordination/capture | W059 | pattern:M04 — Identify the case |
| central-coordination/scope | W031 | pattern:M03 — Set the scope |
| central-coordination/interfaces | W059 | pattern:M29 — Coordinate teams |
| central-coordination/review | W031 | pattern:M35 — Authorize a step |
| central-coordination/ack | W059 | pattern:M26 — Acknowledge receipt |

| Local step | W analogy | Pattern |
|---|---|---|
| assembly-and-public-questions/intake | W036 | pattern:M01 — Capture a request |
| assembly-and-public-questions/classify | W032 | pattern:M44 — Escalate a blocker |
| assembly-and-public-questions/source | W036 | pattern:M09 — Assemble the case file |
| assembly-and-public-questions/answer | W032 | pattern:M52 — Respond to a request |
| assembly-and-public-questions/receive | W036 | pattern:M26 — Acknowledge receipt |

| Local step | W analogy | Pattern |
|---|---|---|
| policy-consultation/scope | W096 | pattern:M03 — Set the scope |
| policy-consultation/review-input | W081 | pattern:M17 — Record observations |
| policy-consultation/quality | W096 | pattern:M38 — Verify the source |
| policy-consultation/synthesis | W096 | pattern:M22 — Document the work |
| policy-consultation/second-review | W081 | pattern:M33 — Obtain a second review |
| policy-consultation/receive | W096 | pattern:M26 — Acknowledge receipt |

| Local step | W analogy | Pattern |
|---|---|---|
| public-reporting/register | W097 | pattern:M58 — Preserve evidence |
| public-reporting/verify | W081 | pattern:M33 — Obtain a second review |
| public-reporting/visibility | W097 | pattern:M14 — Restrict visibility |
| public-reporting/correct | W097 | pattern:M42 — Correct and resubmit |
| public-reporting/review | W081 | pattern:M33 — Obtain a second review |
| public-reporting/archive | W097 | pattern:M32 — Check against criteria |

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
| central-coordination | coord-world-release | optional | handoff_proposal | konnaxion-worlds.world-pack |
| assembly-and-public-questions | inquiry-civic-context | optional | handoff_proposal | konnaxion.civic-context |
| policy-consultation | consult-discovery | optional | reference | skope.source-discovery |
| public-reporting | report-custody | required | handoff_proposal | mediatheque.evidence-custody |
| public-reporting | report-comparison | optional | reference | kristal-manager.federation-registry |

All handoff proposals remain unresolved. Proposed only: exact owner, scope, operation, revision and digest, separate policy decision, correlation, acceptance/hold and expiry. No endpoints, grants or native receipts.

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


## Public-source candidates
All retrieved via authoritative web documents on 2026-12-24; no text copies; rights reference_only. Exact day not invented for month/year-only documents. Effective dates unknown/not applicable for these documentary references, not operational rules. Review date 2026-12-24 is a candidate appraisal, owner review still required.

- results-guide: Secrétariat du Conseil du trésor, [Guide sur la gestion axée sur les résultats](https://cdn-contenu.quebec.ca/cdn-contenu/adm/org/sous-secretariat-performance-efficacite/guides-processus-consignes/GuideGestionAxeeResultat.pdf). 2014 legal deposit, ISBN 978-2-550-70021-0; all rights reserved. Methodology only; check later editions and applicability.
- assembly-order: Assemblée nationale du Québec, [Feuilleton et préavis de l’Assemblée, no. 15](https://www.assnat.qc.ca/Media/Process.aspx?MediaId=ANQ.Vigie.Bll.DocumentGenerique_215235&process=Default&token=ZyMoxNwUn8ikQ+TRKYwPCjWrKwg+vIv9rjij7p3xLGTZDmLVSmJLoqe%2FvG7%2FYWzz). Dated cover and p. 3; document dated November 5, 2025. Historical order paper, not proof of adoption or current agenda.
- consultation-report: Ministère des Transports et de la Mobilité durable, [Projet de reconstruction du pont de la route 138 à Batiscan — Rapport de consultation](https://cdn-contenu.quebec.ca/cdn-contenu/adm/min/transports/transports/projets_routiers/Mauricie/pont-route-138-batiscan/rapport-consultation-fev-2024-pont-r138.pdf). February 2024 cover; section 2 dates consultation January 15–28, 2024. Historical consultation method, not representative consent, approval or delivery.
- annual-report: Ministère du Conseil exécutif, [Rapport annuel de gestion 2024-2025](https://cdn-contenu.quebec.ca/cdn-contenu/adm/min/conseil-executif/publications-adm/rapport-annuel-de-gestion/RAG_conseil-executif-2024-2025.pdf). October 2025 legal deposit, ISBN 978-2-555-02394-9; all rights reserved; reporting period ends 2025-03-31. Historical reporting period only; check underlying measures and subsequent reports.

## Reproduction
From repository root:
- python -m orkestra preview library/packs/env-province-quebec-core/0.1.0/composition-request.json
- python -m orkestra assembly library/packs/env-province-quebec-core/0.1.0/assembly-request.json
- python -m orkestra validate
Native owner contracts, exact mandates, scopes, policy, publication interface, source rights and role/frame mapping need qualified owner review. See REVIEW.md.
