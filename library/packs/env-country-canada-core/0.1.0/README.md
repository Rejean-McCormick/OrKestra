# E021 — Canada national policy coordination

Candidate design only. Programme F21, regions A/B and relative dates are fictional. Nothing here asserts a real national, provincial, territorial or Indigenous mandate.

## Model, role, dossier and scope matrix
| Model | Local owner and work | Roles | Private records |
|---|---|---|---|
| National coordination | Fictional central office maintains plan and owner-local receipt references | W031 review; W059 coordination and acceptance | deliberations, resource notes |
| Policy scope | Independent regional inquiry offices each hold source and inquiry records | W032 escalation/response analogy; W036 intake/acceptance | requester correspondence |
| Public consultation | Separate analytical unit maintains attributed inputs and sampling evidence | W096 synthesis; W081 editorial attribution | raw submissions and sampling details |
| Programme review | Distinct records office checks evidence/correction custody; publication owner unresolved | W097 custody/corrections; W081 editorial review only | draft and restricted source records |

W032 is a workflow analogy for an inquiry and escalation, not a designation of federal office. W031 does not transfer territorial authority; W081 cannot adopt a programme, grant access or publish a government notice. Each independent regional institution, release and instance resolves its own identity, mandate, policy and membership. Cross-Universe reads require a future authorized publication reference (instance, Universe, World, release, object, version, digest, audience, expiry); no native edge.

## Recipes
Lean starter: national coordination + policy scope, default national coordination. Full environment: all four models, default national coordination; coordinate proposals and reference accepted region-specific receipts, not raw data. Both parameterize organization, territory and language. Variant: standalone fictional organization B uses lean recipe and separate territory with French label preference; no inherited rights or translation of meaning. Assembly selects A/full and B/lean in independent scopes.

## Mandatory rehearsal
Entry: F21 announcement N1, accepted regional schedule A2 Day 4 and B2 Day 7, absent delivery observations. At Day 5, local fictional A schedule is reached and B is not yet scheduled; neither is observed delivery. Coordination produces two independent receipt candidates. Policy scope checks B identity, revision and audience and drafts bounded answer. Consultation separately reviews proposed earlier B date; no change to schedule. Programme review records old nationwide Day 4 draft as historical, and corrects current R2. If B3 proposes Day 9, hold B until B3 current source, separate local review and accepting receiver, then review R3. A stays unchanged. Exit: two scoped draft rows or independent hold, no actual publication/grant, no unsupported delivery. See rehearsal.json for exact fixture cases and checked rule outcomes.

## Role and pattern mapping
Native source IDs are consulted as analogies. Scenario steps use exact pinned pattern IDs; see matrix below. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| national-coordination | W031 — Cabinet minister | data/roles/W031.json | D01:M03, D02:M38, D03:M09, D04:M24, D05:M35, D06:M48 | analogy only |
| national-coordination | W059 — Project manager | data/roles/W059.json | D01:M04, D02:M12, D03:M13, D04:M29, D05:M07, D06:M48 | analogy only |
| policy-scope | W032 — Member of the National Assembly | data/roles/W032.json | D01:M01, D02:M07, D03:M44, D04:M26, D05:M52, D06:M26 | analogy only |
| policy-scope | W036 — Public service counter clerk | data/roles/W036.json | D01:M09, D02:M26, D03:M25, D04:M23, D05:M26, D06:M53 | analogy only |
| public-consultation | W081 — Journalist | data/roles/W081.json | D01:M04, D02:M22, D03:M17, D04:M23, D05:M33, D06:M48 | analogy only |
| public-consultation | W096 — Data analyst | data/roles/W096.json | D01:M03, D02:M38, D03:M22, D04:M23, D05:M21, D06:M36 | analogy only |
| programme-review | W097 — Records officer | data/roles/W097.json | D01:M09, D02:M38, D03:M14, D04:M58, D05:M49, D06:M32 | analogy only |
| programme-review | W081 — Journalist | data/roles/W081.json | D01:M04, D02:M22, D03:M17, D04:M23, D05:M33, D06:M48 | analogy only |

World/dossier references: legacy:canada-quebec-public-debates-2026, dossier:federal_deficit, dossier:canada_us_autonomy. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R031, R032, R036, R059, R081, R096, R097 may be considered after I001, never assumed now.


| Local step | W analogy | Pattern |
|---|---|---|
| national-coordination/intake | W059 | pattern:M04 — Identify the case |
| national-coordination/mandate | W031 | pattern:M03 — Set the scope |
| national-coordination/region-interfaces | W059 | pattern:M29 — Coordinate teams |
| national-coordination/compare | W031 | pattern:M38 — Verify the source |
| national-coordination/ack | W059 | pattern:M26 — Acknowledge receipt |

| Local step | W analogy | Pattern |
|---|---|---|
| policy-scope/capture | W036 | pattern:M01 — Capture a request |
| policy-scope/scope | W032 | pattern:M44 — Escalate a blocker |
| policy-scope/source | W036 | pattern:M09 — Assemble the case file |
| policy-scope/answer | W032 | pattern:M52 — Respond to a request |
| policy-scope/ack | W036 | pattern:M26 — Acknowledge receipt |

| Local step | W analogy | Pattern |
|---|---|---|
| public-consultation/scope | W096 | pattern:M03 — Set the scope |
| public-consultation/extract-themes | W081 | pattern:M17 — Record observations |
| public-consultation/quality | W096 | pattern:M38 — Verify the source |
| public-consultation/synthesis | W096 | pattern:M22 — Document the work |
| public-consultation/review | W081 | pattern:M33 — Obtain a second review |
| public-consultation/ack | W096 | pattern:M26 — Acknowledge receipt |

| Local step | W analogy | Pattern |
|---|---|---|
| programme-review/preserve | W097 | pattern:M58 — Preserve evidence |
| programme-review/scope-review | W081 | pattern:M33 — Obtain a second review |
| programme-review/audience | W097 | pattern:M14 — Restrict visibility |
| programme-review/correct | W097 | pattern:M42 — Correct and resubmit |
| programme-review/review | W081 | pattern:M33 — Obtain a second review |
| programme-review/archive | W097 | pattern:M32 — Check against criteria |

## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| national-coordination | national-coordination-patterns | required | reference | koa-workflow.role-rehearsal |
| national-coordination | national-coordination-frames | optional | reference | kontexte.mission-frames |
| national-coordination | national-coordination-owner | required | handoff_proposal | konnaxion.civic-context |
| national-coordination | national-coordination-optional | optional | handoff_proposal | konnaxion-worlds.world-pack |
| policy-scope | policy-scope-patterns | required | reference | koa-workflow.role-rehearsal |
| policy-scope | policy-scope-frames | optional | reference | kontexte.mission-frames |
| policy-scope | policy-scope-owner | optional | handoff_proposal | konnaxion.civic-context |
| public-consultation | public-consultation-patterns | required | reference | koa-workflow.role-rehearsal |
| public-consultation | public-consultation-frames | optional | reference | kontexte.mission-frames |
| public-consultation | public-consultation-owner | optional | handoff_proposal | koa-wormhole.context-navigation |
| programme-review | programme-review-patterns | required | reference | koa-workflow.role-rehearsal |
| programme-review | programme-review-frames | optional | reference | kontexte.mission-frames |
| programme-review | programme-review-owner | optional | handoff_proposal | konnaxion.civic-context |
| policy-scope | scope-custody | required | handoff_proposal | mediatheque.evidence-custody |
| public-consultation | consult-discovery | optional | reference | skope.source-discovery |
| public-consultation | consult-civic | optional | handoff_proposal | konnaxion.civic-context |
| programme-review | review-custody | required | handoff_proposal | mediatheque.evidence-custody |
| programme-review | review-divergence | optional | reference | kristal-manager.federation-registry |

All owner handoffs are unresolved. Proposed receipt shape only: source owner instance, region, object/version/digest, exact mode, allowed audience, acceptance/hold, correlation, expiry and independent permission decision. No endpoint, granted permission, activation or native receipt.

| Capability | Evidence pointer | SHA-256 | Boundary |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | Native decision/pattern IDs; do not recreate Workflow Studio. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | Reference existing frames; no replacement mission bank. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | Reference existing frames; no replacement mission bank. |
| konnaxion.civic-context | Konnaxion_Code_snapshot.zip / README.md | a0638151b1ae8073e6ebccc16b0edad2e3eeb94b1255e961b4d62587423b966a | No finalized civic decision or native state write. |
| konnaxion-worlds.world-pack | Konnaxion-Worlds_Code_snapshot.zip / README_UNIVERSES_NESTED_V3.md | ae97f50281234ea948e09a82aa70a7eec76b084acadc90b309d7d1a8bea2a945 | Owner accepts and assigns WorldRelease; preview never activates. |
| skope.source-discovery | Skope_Code_snapshot.zip / README.md | 93cda79cda277b98fd5ba1bf075b91f914bcbd5a370113e8edad565d2a7b605d | Source acquisition candidates only; no unsanctioned scans. |
| mediatheque.evidence-custody | Mediatheque_Code_snapshot.zip / README.md | 985c98fae169eb68d6788958501435ade478cebb2b2645298bd79c8fc72a8990 | Accepted source/snapshot custody and receipts; not knowledge authority. |
| kristal-manager.federation-registry | Kristal-Manager_Code_snapshot.zip / docs/FEDERATION_CURRENT_R9.md | f3363ff691271fbaf2bfb96756359fe976af46cc439ad2e0ac2753ef04371636 | Private pinned federation; no canon copy; comparison is candidate. |
| kristal-manager.federation-registry | Kristal-Manager_Code_snapshot.zip / docs/SEMANTIC_RECONCILIATION_V515.md | c4f9fefb12fce6636f3f010f263f76558d2705f0553ac4dd54082e27ff3117f0 | Private pinned federation; no canon copy; comparison is candidate. |
| koa-wormhole.context-navigation | kOA-Wormhole_Code_snapshot.zip / kOA-Wormhole-Navigation.md | 2709a6bb1343d7ace5738ee3f57c10c00dbda13e8fcabec6ddc1cfafe133619e | Offline demo; owner resolver rechecks permissions and return point. |


## Public-source candidates
Official public documentary references retrieved 2026-12-24, candidate appraisal 2026-12-24. No text copied, no redistribution rights established (reference_only). Official notices report issuer claims only and must not establish current legal scope, delivery or real schedules. Effective dates unverified or not applicable; no invented dates.
- yukon-notice: Housing, Infrastructure and Communities Canada, [Canada and Yukon agreement announcement (unsheltered homelessness)](https://www.canada.ca/en/housing-infrastructure-communities/news/2025/02/the-governments-of-canada-and-the-yukon-sign-an-agreement-to-address-unsheltered-homelessness.html). Dated news release, reporting a signed agreement; underlying text and effective dates not retrieved. Compare announcement and local implementation commitments; not proof of delivery or current authority.
- bc-notice: Housing, Infrastructure and Communities Canada, [Canada and British Columbia agreement announcement (homelessness)](https://www.canada.ca/en/housing-infrastructure-communities/news/2025/03/the-governments-of-canada-and-british-columbia-sign-an-agreement-to-address-homelessness.html). Dated news release, reporting a signed agreement; underlying text and effective dates not retrieved. Compare distinct announcement scope; no extrapolation to another territory.
- compute-consultation: Innovation, Science and Economic Development Canada, [What We Heard Report: Consultations on AI Compute](https://ised-isde.canada.ca/site/ised/en/what-we-heard-report-consultations-ai-compute). Dated report, addresses consultations June–September 2024; no effective policy date. Consultation methodology and attribution; not consent, adopted policy or confirmed delivery.
- pco-results: Privy Council Office, [2024-25 Departmental Results Report](https://www.canada.ca/en/privy-council/corporate/transparency/reporting-spending/departmental-results-reports/2024-2025/report.html). Reporting period 2024–25; exact publication day not verified; effective date not applicable. Historical issuer-reported performance only; check measures and later reports before use.

## Reproduction
From repository root:
- python -m orkestra preview library/packs/env-country-canada-core/0.1.0/composition-request.json
- python -m orkestra assembly library/packs/env-country-canada-core/0.1.0/assembly-request.json
- python -m orkestra validate
Review identity, territorial mandate, native source contracts, authorization, media custody, evidence definition, source currency and rights before accepting. No real deployment.

Kontexte reuse candidates: index locates conseil-du-village and vote-projet-commun. These are pedagogical ideas, not actual federal coordination frameworks; adapt only after frame owner review. The historic Canada–Quebec public debates pack and dossier refs are snapshot inspiration, not current policy or an installed native World.
