# W079 — A missing accent on the first label

R079 | role-w079@0.1.0 | candidate_design_only | English | entirely fictional

## Capability and actors

The operator catches a one-character difference in the first exhibit-label example before the batch repeats it. This reusable capability coordinates a documentary hold, exact approved wording and proof, first-sample and label-event accounting, corrected sample and close-up, independent inspector review, and a documentary queue reference. It is not a manufacturing process, printer configuration, equipment controller, operational hold/release system or production authorization.

| Local role | Verified source actor | Sees, receives, proposes, accepts or hands off |
|---|---|---|
| production-machine-operator | W079 exact focal role D01/D03/D05 and M15 interruption | Sees fictional sample 01 and spelling mismatch; records documentary hold and batch history; receives editor's corrected proof, compares supplied fictional sample 02 and attaches close-up; replaces outdated review link and requests fresh review. Does not operate equipment, change settings, authorize batch or approve their own sample. |
| content-editor | W079 exact D02/D04 actor | Verifies signed wording, locale, issue date and version; links corrected proof to the exact first sample and signed wording. Does not issue quality approval or release the order. |
| quality-inspector | W079 exact D06 actor; W080 exact quality-inspector focal role in separate reviewed workflow, analogy only | Opens current review request and exact sample/close-up, independently confirms wording/sample identity and records fictional approval and sole documentary queue reference. Actual approval, safety, effects and permissions remain with the owner. |

All three source actors are directly present in W079. W080 is a related reference, not an imported runtime dependency or authority.

## Source mapping and guards

Source: `kOA-Workflow_Code_snapshot.zip / data/roles/W079.json`, SHA-256 `dcde001fb7d3c72c63673a2ab462bd2c9229aedb7257b73a399f1bae55ce005d`. replay.json preserves exact native IDs, patterns, actors, places, guards and prerequisites. Local IDs do not represent native decisions.

| Native decision | Pattern | Native actor | Local fixture step and proof (scenarios[*].evidence) | Source guard / prerequisites |
|---|---|---|---|---|
| D01 | M40 | Production machine operator | step-01: sample 01 missing accent, synthetic image and documentary hold linked to exact order/run | true; none |
| D02 | M38 | Content editor | step-02: signed approved reference shows exact “École”, locale, issue date, version and source history | true; D01 |
| D03 | M22 | Production machine operator | step-03: immutable fictional event history at hold; one sample and zero production labels | false; D01 |
| D04 | M42 | Content editor | step-04: corrected proof includes É and links exact sample 01 and current wording digest | false; D02, D03 |
| D05 | M32 | Production machine operator | step-05: supplied sample 02 with correct exact wording/locale, version, proof and close-up checked | true; D04 |
| D06 | M35 | Quality inspector | step-06: independent reviewer opens exact corrected sample and matching close-up, signs fictional approval; queue points only to approved sample 02 version | true; D05 |

Both false and true source guard steps require concrete local evidence; flags do not imply permission. D02 and D03 are independent after hold; failure in the wording evidence retains valid batch history, failure in batch accounting retains verified wording, but either blocks D04. Original M15 exception before D06: proof link opens first sample. The checker actually resolves the stale attachment to sample 01, retains first sample and stale request, and then verifies the newly resubmitted attachment resolves current sample 02 and matching close-up. A correct visible word does not itself authorize approval. Earlier D01–D05 are retained during the interruption; D06 and the documentary queue approval remain blocked until valid recovery.

## Three concrete fictional rehearsals

**Source success measure: Number of additional labels recorded as produced before the corrected sample receives approval.**

The metric is calculated from unique exact-scope documentary batch events of kind production-label (not sample or archived sample-record revision). Before any valid approval, all additional production-label events remain preapproval; before and after the successful replays the metric is zero. If the event ledger is invalid, no numeric measure is asserted. Negative cases inject a single additional label event before the hold and after the hold but before review, each yields 1 and blocks approval. No actual output, machine settings or operation involved.

| Scenario | Trigger and source concern | Before recovery | After valid recovery |
|---|---|---|---|
| original | Fictional Alder Exhibit Studio, EX-42: sample 01 “Ecole”, signed wording “École”, fr-CA. Review link erroneously opens first sample. | 0 additional labels, documentary hold, D06 blocked | Exact sample 02 v1, proof and close-up approved in fixture, queue references 02 v1 only; 0 |
| bilingual | Fictional Cedar Community Archive, CA-42: “Memoire — Memory” instead of signed “Mémoire — Memory”, fr-CA/en-CA. An independent scope has identical local order/run/sample identifiers. | 0; stale attachment blocked, unrelated scope not counted | Exact own-scope bilingual sample 02 v1, current wording v3, 0; independent order unchanged |
| revision | Fictional Birch Museum Workshop, BM-42: first “Ecole”; signed reference revised from v1 to v2 with visually identical “École”. Retired proof and sample 02 v1 have correct visible wording and same close-up pixels but wrong reference lineage. Initial stale link opens 01 and another outdated review points to 02 v1. | 0; historical records/requests retained, no approval of either stale version | Current proof and sample 02 v2 approved, matching close-up and renewed review v3; only exact 02 v2 linked; 0 |

Exact raw Unicode code-point equality is required in this local fixture: do not strip accents, use case-insensitive matching, silently translate, or normalize the signed string. A composed and canonically decomposed representation may look identical; the fixture rejects a changed representation without an explicit owner-reviewed equivalence contract. This is a conservative design choice, not a universal native Unicode policy. Each case explicitly captures locale, signed reference issue/version, proof, sample identity and image digests. A correction with equal visible wording still requires the current source/approval version.

Each PNG is a newly generated synthetic label illustration, not an actual photo or produced item. Full card 720x360; close-up crop [16,116,704,205], checked byte hashes, dimensions and exact image pixel equality using Pillow. The revision's old and current corrected cards display visible identical wording, with different version headers; their close-up hashes match but the full-image and source record hashes differ. Text validation compares structured fixture strings rather than OCR or real visual inspection. No instructions about machine use, product safety, printing settings or manufacturing process.

## Reproduce and inspect

From repository root (normal OrKestra requirements plus Pillow for this pack's PNG pixel tests; tested with Pillow 13.0.0):

```sh
python library/packs/role-w079/0.1.0/check_replay.py
python library/packs/role-w079/0.1.0/check_evidence.py /path/to/expanded-SmartDump.zip
python -m orkestra preview library/packs/role-w079/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w079/0.1.0/assembly.json
```

Inspect replay.json and replay-result.json. First read exact scope/order/run, initial records and sample-event history. Check D01 hold, D02 signed current wording, D03 accounting and D04 proof digest lineage. D05 contains exact sample record and close-up attached to current proof. Compare outdated_request (resolved to 01), recovery_evidence.current_request (resolved to current sample 02) and reviewer_opened/approval/queue. In revision inspect retired source, proof, sample and review request and verify current supersession hashes. The fixed fixture resolver receives scoped request and designated reviewer, resolves exact matching attachment tuple to a source sample, checks current proof and approval separately, and denies other scope or wrong reviewer. The tests use immutable input data, synthetic signature booleans, canonical JSON digests and actual image checks. No native signature, photo authenticity, authorization or live production behavior tested.

For authorized source inspection, use kOA-Workflow's supplied local Workflow Studio as described in docs/roles.md: open kOA-Workflow-Studio.html, choose **100 roles**, W079, **Brief**, **Rehearse the interruption** before D06. No native tool was executed/imported, no workflow engine or manufacturing adapter implemented here.

## Model and recipe matrix

| Local model | Recipe | World keys | Scope |
|---|---|---|---|
| capability | focused | lab (default) | One multi-actor documentary first-label review context |
| capability | review-context | lab (default), review | Separate wording/quality collaboration contexts reusing capability, typed owner-approved reference only |

Both recipes carry organization, territory and language parameters. composition.json selects focused for fictional Alder. assembly.json uses the same pinned pack in two separately scoped fictional organizations for focused and review-context. Real manufacturing and exhibit editorial records may live in independently owned contexts, with a separately authorized wording or exact sample-approval reference at the handoff; no raw record synchronization, implicit rights or cross-Universe native edge. Candidate combinations W075 (individual-item hold/history), W076 (exact label and receipt reconciliation), W078 (restricted evidence version), W080 (quality review) are verified source references/analogies, not native dependencies. No hardwired single-role World or duplicate queue.

## Privacy and scope

**This exercise records a production hold and sample approval. Equipment settings and machine operation stay outside the workflow.**

| Classification | Field boundary and audience |
|---|---|
| Internal fixture evidence | Signed wording/version, synthetic sample images and close-up, proof and review request history, private label event history, inspector approval and queue reference; only actual owner-authorized scoped roles in a real system. |
| Fictional order-coordinator summary | order_id, run_id, sample_id, sample_version, approval_status, additional_labels_before_approval. Allowlisted only after exact same-scope fictional approval, current queue digest and explicit summary review/audience. |
| Authorized public fields | None — no publication or real disclosure granted. |
| Out of scope | Equipment settings, machine operation/commands, safety procedures, physical release, actual output or real production qualification. |

Approval markers in this pack are synthetic. They neither authorize production nor create native effects. Denied or stale summary approvals suppress projection while preserving valid local review. Missing source/authority is unavailable, not proof of contradiction or correct manufacture. Dossiers are fictional/not_applicable questions only, no public-source claims.

## Owner references

- Required reference `koa-workflow.role-rehearsal`, docs/roles.md: exact source role/decision/pattern references, no new workflow studio.
- Optional reference `kontexte.mission-frames`, archived `invitation-multilingue` frame: multilingual wording analogy only; no adopted production mission.
- Required handoff proposal `orgo.operational-work`, README.md: documentary hold, proof/sample review and scoped queue reference for owner review, depends on workflow reference. Actual Orgo Work owns Case/Task mutations and effects; no exact production operation, permission or authoritative queue approval contract/receipt established. Source Kristal place reference remains metadata; no semantic authority or new canon.
- Omitted Orgo-Worlds `orgo-worlds.operational-simulation`: potential fixture environment only; no need to activate native simulations/IdP or copied operational state. Omitted Kor `kor.mobile-projection`: potential exact owner-filtered device capture/projection; Kor 0.7.0 supports owner surface versions and local offline capture, not approval authority, new global inbox or adopted production workflow. The local fixture uses no owner UI or device capture; neither owner required.

See validation/evidence.json for all five owner archive/member hashes including supplemental instructions. Both required native owner-handoff plans remain blocked in distinct scopes; no adopted contract, permissions, native release, DaaT or IK activation or deployment. Qualification requires owner review of exact operation/version/rights/receipt and approved release semantics.
