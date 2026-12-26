# R021 review — 2026-12-23

## Admission status

Revised **candidate_design_only**, tested offline. The reserved version 0.1.0 is retained for branch review; changed bytes are not an admitted immutable version. Maintainer must review and explicitly reconcile or assign a successor version before replacement. This candidate was developed against a fresh checkpoint extraction, not a merge of R003/R007. No patient data, clinical use, release, publication, actual owner effect or permission.

## Audit and improvements

| Observed checkpoint gap | Revised evidence |
|---|---|
| Generic evidence tokens without clock label or date proof | Specific fictional scoped/date-stamped receipts, entry identity, label, revision, raw file hashes and private amended note linking both originals. |
| Replacement scenarios largely paraphrased | Non-clinical counter missing index receipt and withdrawn import receipt plus superseded amendment; distinct evidence, measure and recovery. |
| Shared generic fixture scope | Distinct scopes and assigned principal identities; two unrelated cases deliberately share label K81, never assume identity from label. |
| Exception handled only with a recovery token | Current assignment, date, shift, revision, amendment digest and explicit verified replacement/bookmark; D05 held until current. |
| No measured result for count of shifts asking twice | Deduplicated synthetic post-receipt follow-up count for three scenarios. Zero only with a verified receipt and closed window; unknown otherwise. |
| Projection included a case reference, violating W021 boundary | Strict two-key board projection: correction_owner, review_status; no case, visit ID/date, receipts, clock, link or clinical data. Private outputs separate and assigned. |
| Generic Orgo handoff, omitted private authority | Narrow Orgo status-only proposal, Klinik engineering-only reference and Konfid policy reference; optional Kontexte frame, no Pathos use. |

## Source verification and rights

Frozen upstream SHA-256: `b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f`.
Frozen ecosystem SHA-256: `e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783`.
W021 original file SHA-256: `1d6d9be59ef738fc3bbdb06347ced6c33ee19ac74520453c5b9ab6c4f37d594f`.
W026/W036/W097 limited analogous refs and M40/M38/M23/M27/M04 verified in original archive and frozen index. W021 authored D01–D05 mapping, guards, prerequisites, exception before D05 and original success measure preserved. Frame horaires-contradictoires verified in Kontexte index, analogy only.

All six suggested owners' selected evidence locators were verified against the capture, including both Kontexte entries. Supplemental reviewed snapshot docs (Workflow contract and Studio guidance, Orgo contracts and v3 task/case boundary, Klinik ownership and structured contracts) and relevant owner instructions support the limits; see source-verification.json for exact hashes. Capture is partial; SHA-256 matches establish bytes, not factual accuracy, current availability, authorization, adoption, signatures, rights or qualification. No right to redistribute owner software/corpora asserted. No external public-source claims, medical record, diagnosis, treatment, actual clinical note or identity. All new receipts/amendments/assignments/metrics are clearly labelled fictional documentation examples; canaries are synthetic exclusion tokens, not patient data.

## Digest changes

| Artifact | Checkpoint SHA-256 | Revised SHA-256 |
|---|---|---|
| pack.json | `84f9ab614359993d460e3fb05066a74b6610ebab7f6be249a740aeec42adf283` | `34ed0c5a5c7e91fc11b19e6b089f2ed8ec6308178b6f454c836ea58806b0c9d1` |
| bindings.json | `f5d6f8450f3694b2e3a0e16c0fde8cd74044e062b1eed8e2befa44cc8a747777` | `85f77c5f7870d4d1e97a47c1213a9382100c565e8f764868c2be9e010cac3537` |
| replay.json | `2c05eb88adb5555df30393432a3c4053db5791f099e1d6f7a9f5a39040c93e66` | `f6d469b8cb215e4aec9f5b56bdc4a32f5e9cc9fb34ba1259e5927968beff0b6b` |

Both requests pin revised pack bytes and assembly pins the overlay. digest-changes.json records every namespace member except itself. Both frozen indices and all 1769 original archive members outside R021 were independently compared byte-for-byte with the checkpoint. No changes to other assignments, shared code, schemas or indices.

## Executed local tests

- Scoped replay checker: PASS, 410 counted checks in three fictional contexts. Original labels 07:40 arrival and 08:05 upload; transfer 09:12 received and 10:05 indexed; correction 06:50 arrival and corrected 07:22 upload. Two of three fictional incoming shifts ask for a second explanation, counting repeated requests from the same shift once. The measure is not real performance evidence.
- All 11 fictional receipt/amendment files referenced and exact raw SHA-256 matched. Preserved original/withdrawn versions and desk branch, no source record overwritten.
- `python -m orkestra validate`: PASS, 143 packs and 143 overlays; 401 references and 55 components.
- `python -m unittest discover -s tests -v`: PASS, 42 tests, no modifications to original tests.
- `node --test tests/launchpad.test.js`: PASS, 5 tests.
- `python -m orkestra preview library/packs/role-w021/0.1.0/composition.json`: PASS, plan `dbb1066f3379d1f444101a509aaf62d498e3dac6d5001fad9d9e571e629c019e`, native_importable=false.
- `python -m orkestra assembly library/packs/role-w021/0.1.0/assembly.json`: PASS as blocked design plan, fingerprint `e19c720bc21a9b8edf4ff7b02e8c662f2452252b063035c6d40be3f61633dc45`; both scopes required shift-board-proposal unresolved, owner_approval=false, no native effect or cross-scope data access.
- Negative exact pack and binding pin requests: expected rejection, exit 2 for both.
- Full upstream and ecosystem source verification: PASS, no mismatches, byte verification only.
- Native Studio session, actual Klinik amendment/bookmark, actual Orgo projection, Konfid policy authorization, clinical/operational review, publication and live performance: NOT RUN / unresolved.

## Limitations and next acceptance

The inherited checker is a scoped synthetic assertion harness, not a native Workflow engine, receipt verifier, clinician, medical timestamp adjudicator, dashboard or policy-decision service. It compares pinned local files and fixture assertions; these do not prove original real-world clock accuracy, authenticated identity, medical correctness, publication authority or actual acknowledgment. Date and local clock labels are fictional, not timezone normalization rules. The aggregate shift count uses three isolated hypothetical observations, not a quality KPI. Actual privacy safeguards must be independently checked, including metadata filtering, authorization, minimal role aliases, audit, retention and revocation. No role-, language-, topology- or reference-derived permission.

Klinik's captured engineering-only boundary owns private clinical-domain material; nothing clinical is needed or supplied here. An actual handoff requires owner approval, private current assignment/receipt handling, exact independently qualified contract, authorization and revision/withdrawal evidence; Orgo would receive only correction owner and review status with no private locator. Konfid bridge remains SPEC_DECISION_REQUIRED; Pathos excluded. Actual implementation may require current expanded owner documentation and authorization; do not invent them.

Proposed shared change (notes only): owner-reviewed status receipt and private evidence-reference contracts could encode scope/revision/assignment and field minimization explicitly. No shared schema change is made. Cross-pack use remains proposal until reviewed.

Inventory: 1 model, 4 roles, 3 scenarios, 3 fictional dossiers, 2 recipes, 5 bindings, 11 scoped receipt/amendment fixtures, evidence files and reproduction checker. Independent maintainer, domain and rights reviews required before admission, native qualification separately required before use.
