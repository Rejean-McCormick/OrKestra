# R047 — Cook: A pear trial for the recipe atlas

`role-w047@0.1.0` · Candidate design only · Offline fictional rehearsal

## Role-centered capability and authority

Preserve an existing recipe while documenting a controlled side-by-side substitution comparison, with equal fruit and serving masses, matching vessels, recorded timing, one approved attributed observation and an intelligible trace to both eligible samples. This is a documentation rehearsal, not a recipe-authoring engine, real kitchen, food safety procedure, dietary recommendation, scientific validation or publication service. All observations, protocol identifiers, measurements, sample IDs, credits and restrictions are fictional.

| Actor | Verified W reference and scope | Sees / receives | Owns or proposes within the rehearsal | Handoff / acceptance |
|---|---|---|---|---|
| Cook | W047 exact focal workflow | Dated source reference, trial plan, inventory/clearance status, bowl setup, timings, current excerpt consent | Proposes the comparison, records one pair and replacement evidence, excludes invalid samples, prepares an attributed candidate note | Assistant receives vessel/label plan; taster receives a scoped comparable pair; actual atlas editor/owner would independently review candidate and decide publication. |
| Kitchen assistant | W047 authored collaborator; W088 Researcher/Lab assistant analogy for paired reproducible evidence; W092 Food processing worker analogy for label traceability | Trial plan, labels and matching bowl format | Supplies distinct bowl IDs, label mapping, matching setup and replacement-bowl records | Cook verifies exact labels and conditions. No authority to approve clearance, quality disposition or publication. |
| Taster | W047 authored collaborator; W088 Researcher/Independent researcher analogy for bounded observation and repeatability; W013 University student analogy for agreed credits and limited observations | Comparable current pair and own private tasting notes | Chooses an exact observation and credit (including chosen fictional anonymous attribution), grants candidate-only consent or refuses/withdraws it | Cook receives only approved excerpt and credit plus scoped pair reference. Actual consent, editorial admission and publication remain separate. |

W088, W092 and W013 are verified analogies, not exact standalone W IDs for Kitchen assistant or Taster. W047 supplies their authored actor labels. A second cook is represented as a separate fictional reader using the same focal role, not a newly invented role ID or publishing authority. Kitchen clearance is a scope-limited fictional evidence record, not a real clearance mechanism; the cook cannot override personal restrictions or owner safety policies.

## Native source mapping

Verified source `kOA-Workflow_Code_snapshot.zip/data/roles/W047.json`. Source decisions are mapping notes, not local native task IDs.

| W047 decision | Pattern | Actor | Local fixture | Source prerequisites | Source guard / proof |
|---|---|---|---|---|---|
| D01 | M16 | Cook | step-01 / plan, initial.recipe_before | none | false; dated reference, equal fruit mass and serving mass |
| D02 | M15 | Kitchen assistant | step-02 / bowl_setup, label_mapping | D01 | false; separate bowl IDs, correct labels, same size/format |
| D03 | M13 | Cook | step-03 / clearance | D01 | true; both variants and pair revisions covered by reviewed fictional scope |
| D04 | M20 | Cook | step-04 / original_samples and interruption.replacement_samples | D02, D03 | false; two sample records, only fruit differs under intended controls; preparation/serving/tasting times recorded |
| D05 | M55 | Taster | step-05 / consent, candidate_excerpt | D04 | true; one exact approved observation and chosen credit tied to current comparable pair |
| D06 | M48 | Cook | step-06 / authoring_proposal, reader_check, recipe_after | D05 | true; candidate-only excerpt with links to both current samples and unchanged recipe reference. Native posting remains unresolved. |
| Before D05 | M32 | Cook | interruption | review wait times | One bowl sat longer: compare recorded waits, prepare new pair together and set earlier samples aside from this comparison. Proof: matched waiting times on replacement pair. |

Source true guards require scoped reviewed evidence in the fixture, not actual owner authorization. False guards still require actual fictional data/prerequisites. D02 and D03 can proceed independently once D01 exists. A timing mismatch does not invalidate the recipe plan or independent bowl/clearance history. Original sample records are retained as **excluded comparison evidence**, not silently rewritten. Where a timestamp is missing, D04 is incomplete, not merely a timing discrepancy. D05 and D06 remain blocked until an eligible replacement pair and new consent are present.

Scoped model `trial-note-handoff`: `review-pair` maps to D04/M20 plus M32, `approve-excerpt` to D05/M55, `author-candidate` to D06/M48 as a candidate-only subset. It consumes the correction fixture within its scope; no new kitchen or article execution.

### Source origin and recipe boundary

W047 explicitly originates in `ksm-recipes`. Verified frozen records:
- `case:ksm-recipes`, the source scenario “The pear missing from the atlas”, in owner `data/cases.json`.
- `world:koali-scenario-mosaic/ksm-recipes`, observed synthetic candidate World manifest, in Konnaxion-Worlds.

These references establish source provenance, not identity of an actual apple slaw atlas entry, a usable published recipe or an active World. The original scenario and W047 have distinct workflows and measures; the W047 graph and measure govern this lab. The actual recipe bytes, atlas owner/entry identity and supported publishing interface are unavailable in the supplied catalogue/evidence. Each scenario pins a separate **fictional** recipe reference with dated revision and local JSON SHA-256, verifies exact equality before/after, and proposes an independent note. Not Kristal canonical commitments or native record IDs.

## Rehearsal and source-specific success measure

Each scenario uses a different fictional organization, with distinct trial, recipe, preparation, clearance, tasting and authoring scopes. No actual ingredients, tasting, recipe formula or preparation instructions supplied; numerical masses, timings and control identifiers are evidence placeholders. Neither an approved fictional excerpt nor an integrity hash proves a factual property of fruit or a safe process.

| Scenario | Concrete trigger / mismatch | Recovery and boundary | Expected candidate result |
|---|---|---|---|
| original / willow-kitchen | Fictional apple slaw with pear comparison; same matched bowls and intended conditions; original waits 3 vs 5 fictional minutes. | Exclude both original sample IDs; retain bowl/plan/clearance history; new pair records matched preparation, serving, and 3-minute wait. Fresh consent with chosen fictional credit. | One limited attributed observation with both replacement links and unchanged reference; zero missing repeat details. |
| transfer / community-class | Community class uses coded paper sample cards A/B and a later facilitator must reconstruct the comparison. Station delay leads to mismatched waits. | Exclude original pair, record new coded bowls with a retained key and one shared fictional clock; new consent and class credit; disclose the mapping in approved trial conditions for repetition. No course assessment or private participant notes released. | Traceable coded comparison, zero missing details; observation specifically describes this pair, not all fruit. |
| correction / hotel-training | Training trial lacks a serving timestamp; earlier note has been withdrawn and prior credit declined. Equality is unknown. | D04/D05/D06 blocked until explicit exclusion and new complete pair; fresh exact excerpt and chosen fictional anonymous credit; old note never used. | One candidate note tied to current paired samples; unchanged original reference, zero missing details. |
| attribution-handoff | Scoped subset of correction | New eligible pair, consent and candidate note checked separately from raw private records. | Three scoped checkpoints and candidate-only note; no posting or actual recipe change. |

**Source success measure:** Number of sample details a second cook must ask for before repeating the comparison.

`details_to_ask` derives an explicit checklist of missing recipe pin, trial/sample references, labels and code mapping, masses, bowl format, method/condition reference, clock, and per-sample timing details in the approved candidate record. The fictional second-reader record checks the exact content hash and its question list. Each completed positive case has 0 required questions; a negative test removes bowl format and one serving timestamp and produces 2 specific questions while blocking authoring completion. This is a local completeness check, not actual reader performance, physical repeatability or proof that a result generalizes. The method and condition IDs are intentionally fictional placeholders, not an approved real recipe.

### Reproduce from repository root

```sh
python library/packs/role-w047/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w047/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w047/0.1.0/assembly.json
python library/packs/role-w047/0.1.0/check_assembly.py
```

1. In replay.json inspect initial.recipe_before, its exact local digest, plan, original labels/bowl format, clearance and original_samples. D01, D02 and D03 are completed if their scoped evidence exists. In two unequal-wait cases D04 records historical work, but the comparison is ineligible; in correction D04 is blocked because a timestamp is unavailable.
2. Inspect interruption.excluded and replacement_bowls/replacement_samples. Exclusion proof names both original IDs; new IDs, same trial, scoped clearance, equal control values, same timing basis and matched waits are verified. No old sample remains eligible. D05 cannot succeed until a current pair is comparable.
3. Compare consent and withdrawn_note. Only current pair, exact approved sentence, chosen credit, approved limited scope and non-withdrawn revision proceed. Candidate content must match exactly, including nested conditions. A taster's private notes and restrictions do not enter the draft.
4. Inspect authoring_proposal and reader_check; verify recipe_before/recipe_after equality, exact current sample refs and candidate content digest. Proposed local review is not an owner receipt; actual_receipt is null, owner_approval=false, native_effect=false.
5. Run the checker. It rejects altered controls, missing timestamp, reused or excluded sample IDs, mismatched labels, inadequate clearance, stale/withdrawn consent, broadened claim, changed recipe, fabricated publication receipt, cross-scope and nested-private-field leakage.

If qualified by the source owner, open the supplied `kOA-Workflow-Studio.html` locally, choose **100 roles**, W047, Brief, and Rehearse the M32 interruption before D05; consult its `docs/roles.md` and `docs/contract.md`. This pack does not execute owner tooling or pretend its draft steps import into it.

## Privacy projection and claim limit

Source boundary: Share the approved tasting excerpt and trial conditions. Keep personal restrictions private and limit claims to this comparison.

| Context | Private / never projected | Candidate fields |
|---|---|---|
| Clearance | Personal restriction marker, participant and clearance ID, private assessment, unrelated records | No individual restriction or raw clearance release |
| Tasting | Private notes, participant ID, consent ID, withdrawn earlier note/credit | Exact currently approved excerpt and chosen credit for this pair only |
| Trial / authoring | Organization scope, raw evidence and history, actual owner approval/receipt | Recipe ref (fictional revision/date/digest), trial ref, two eligible sample refs, curated trial conditions (labels, masses, matching vessel/control references, relative times), observation, credit, limited claim |
| Public / other organizations | All actual private records and exam/assessment data | None; no public release authorized here |

`project_excerpt` uses a closed seven-field allowlist, exact scope and active candidate-review access in the fixture, then verifies the entire nested approved content against current pair and consent. Wrong organization, role or scope, missing review, expired/inactive marker, changed contents or nested private-field injection results in denial. No actual role-derived permission or public access. Owner review must separately decide if and where the note may be published, which subject attribution is permitted and whether actual information is safe and appropriate to share.

## Reusable models, dossiers and recipes

| Model | Dossiers | Scenarios | Boundary |
|---|---|---|---|
| capability | intake, review, revision | original, transfer, correction | Multi-actor local comparison, private clearance and scoped excerpt proposal |
| trial-note-handoff | attribution-review | attribution-handoff | Separate current-pair and consent review; candidate authoring reference/receipt boundary without private restriction or canonical content |

All four dossiers are fictional/not_applicable, scoped questions distinguish unavailable evidence from conflict; no live public facts or external source records.

| Recipe | Model(s) / default | Relations |
|---|---|---|
| focused | lab = capability (default) | No relation; bounded multi-role lab |
| review-context | lab = capability (default), review = trial-note-handoff | review references lab; owner-mediated approved excerpt, conditions and sample/source reference only. No cross-context private access or native publication. |

Both parameterize organization, territory and language (English fixture; labels confer no authority). `composition.json` previews focused; `assembly.json` reuses the exact same pack and overlay in independent willow-kitchen and community-class contexts. Real restaurant/menu development, class or household contexts could reuse this locally, subject to their own boundary and qualified owner procedures. Related W046/R046 service context, W091/R091 ingredient/harvest context, W092/R092 production context or W088/R088 reproducibility model could be considered independently after review; no cross-pack imports, no shared private records, native World or runtime grant.

## Candidate bindings and owner responsibility

- kOA-Workflow `koa-workflow.role-rehearsal`: required source reference for both models, no new workflow engine.
- Kontexte `kontexte.mission-frames`: optional observed `repas-partage` shared-meal frame analogy only. No replacement mission bank.
- Orgo `orgo.operational-work`: required handoff proposal for trial task/recovery and review. Real work lifecycle and effects remain with Orgo, and actual kitchen/recipe authority with its domain owner.
- Kristal Manager `kristal-manager.federation-registry`: required design reference for version inventory and source identity boundary of fuller model; actual atlas identity and private source unavailable. No copied canon or automatic selection.
- Kristal Authoring Kit `kristal-authoring-kit.authoring-candidate`: required fuller-model handoff proposal for owner-reviewed local authoring only. Not the atlas authority, no published release or automatic v11 adoption.
- Orgo-Worlds `orgo-worlds.operational-simulation`: optional future fixture compatibility review; not bound because the local source-pattern verifier is sufficient, no need to copy FakePlant/World fixtures or assume educational runtime.
- KeyFlow `keyflow.parameter-forms`: omitted; future local capture form useful only if qualified, not needed for this fixture. No independent form engine or submission authority.
- The actual Kristal Recipes source/entry/owner contract, citation/acceptance policy, publication authority and approved excerpt interface remain unresolved. No competing registry, publication engine, DaaT connection or implicit IK/profile adoption.

See REVIEW.md for exact source pins, tests, digest changes and unresolved owner qualification.
