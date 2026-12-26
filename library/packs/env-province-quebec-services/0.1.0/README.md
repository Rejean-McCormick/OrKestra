# E018 — Quebec public services and health-access coordination

Candidate design only. This base rehearses administrative access, regional programme scope, nonclinical appointment continuity and public correction. It is not a health service, eligibility engine, legal interpretation, clinical record or publication system. All sample records are fictional.

## Model and source map

| Model | Local responsibilities | Source analogies | Dossiers |
|---|---|---|---|
| service-access | Counter receipt, separate household choice, booking matching, accessible information | W036 M09/M26; W003 M07; W026 M04; W030 M38 | access-info, household-boundary |
| regional-coordination | Programme issuer scope, scheduler capacity and independent acceptance | W031 M03/M38; W025 M10/M30/M47 | programme-scope, capacity |
| appointment-continuity | Patient preference, scoped support referral, booking matching, administrative discrepancy, interpretation | W007 M01/M37; W028 M10/M25; W026 M04; W021 M40; W030 M24 | cancellation-source, delegation-source |
| public-accountability | Confidential intake plus separate public revision and withdrawal proposal | W036 M09/M26; W021 M40; W031 M38/M35/M51 | complaints-source, public-correction |

See role-pattern-map.json for exact W/M keys and archive locators. These are local design analogies, not exact native decision mapping or validated mandates. The pinned hospital-ops World is a scope/coordination inspiration, the Quebec elections legacy World is civic context inspiration, and immigration_capacity is an archival dossier reference only. No claims about current programmes, elections, capacity or policy are inferred from these. Kontexte's existing frame index and reusable role/mission frame are references, not a replacement frame registry; no exact applicable native frame adoption established.

## Recipes and boundaries

* lean-starter: service-access and regional-coordination; default service-access. Use for a small fictional counter and regional liaison.
* full-environment: all four models; default service-access. Regional planning depends on an explicitly accepted scope reference, appointment continuity references programme revision, and public accountability receives only a publication proposal from regional programme owner. These edges are design-only.
* Variant: a fictional rural service counter can select lean-starter, separate the regional planning from a partner organization in a second assembly context, and choose French as a language parameter. An independent interpreter review is needed; no authority by translation. Parameters are organization, territory, language.

The two independent contexts in assembly-request.json demonstrate isolation. assembly-required-optional.json selects the lean path: required policy and operational handoffs remain unresolved, optional form/civic proposals remain distinct. No cross-Universe native edge. A future authorized publication interface must resolve exact issuer, context, version, audience, recipient and revocation before any reference is read.

## Capability and least-privilege matrix

| Model | Design references | Proposed owner handoffs |
|---|---|---|
| service-access | Workflow Codex, Kontexte | optional KeyFlow form preview and Konnaxion civic context; required Konfid/local permission resolution |
| regional-coordination | Workflow Codex, Kontexte | required Orgo scheduling/case proposal and Konfid/local permission resolution |
| appointment-continuity | Workflow Codex, Kontexte | required Orgo recipient acceptance and Konfid/local permission resolution |
| public-accountability | Workflow Codex, Kontexte | required Konnaxion civic review and Konfid/local permission resolution |

No native owner receipt or grant. Klinik and Pathos are private unqualified documentary references only, deliberately absent from bindings; never patient data or clinical use. Owner evidence paths and hashes are in owner-evidence.json. The source archive is partial; native implementation status, permission, bilateral versions and rights remain unqualified.

## Rehearsal

Read rehearsal.json: r1 withdrawn, r2 only region A, affected programme/referral scope changes. Counter accepts intake completeness only, regional scheduler accepts planning evidence, receiving desk must independently accept exact permitted reference, patient confirms format and understanding, programme issuer reviews a public correction without any appointment receipt. Household authorizes only household arrangements; patient permissions are separately checked, never joined with household. No clinical decision. An incorrect recipient/scope or denied permission returns unavailable without private metadata. Source/capacity/translation/correction mismatch holds affected handoff; unrelated booking remains unchanged. Retain owner-local history, require successor r3 and renewed acceptance. Expected outputs are documentary oracle fixtures, not owner results.

Public-source-review.json records four dated Quebec government pages, exact URLs, observed page update dates, unknown effective dates and review limitations. Reference only; no republication rights established. Domain owner must verify current territorial applicability, programme scope, effective date, cancellation authority, accessibility and complaint procedure before use.

Reusable fragments: receipt with missing items; versioned territory scope; scoped referral and recipient acceptance; accessible notice revision matching; public withdrawal with separate confidential receipt. R003/R007/R021/R025/R026/R028/R030/R031/R036 are candidate reuse after I001, not dependencies. No actual admission.

## Proposed interoperability

I002/I003/I004 review must obtain local owner contracts for identity, recipient scope, permitted fields, exact source and policy revisions, acceptance or denial, revocation, expiry, idempotency and receipt verification. No adapter or invented endpoint is provided. Native World conversion, operational effects, public releases and data access remain blocked.
