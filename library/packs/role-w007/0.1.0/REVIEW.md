# R007 review — 2026-12-23

## Admission and audit

Revised **candidate_design_only**, locally tested. Reserved version 0.1.0 is kept for branch review per assignment. Changed bytes are not an immutable admitted revision; maintainer must explicitly reconcile or choose a successor before replacement. R003 was not merged: R007 was prepared in a fresh extraction of the consolidated checkpoint.

| Weakness in checkpoint | Revised evidence |
|---|---|
| Generic evidence tokens and shared fixture scope | Three independent scopes and trip refs; explicit fictional principals, choice, itinerary revision, checked/saved media and raw fixture-file digests. |
| No concrete offline lookup measurement | Bounded post-recovery offline-only trace; computes first correct time/door response, rejects invalid, unsaved, foreign and connected attempts. Timings are synthetic only. |
| Transfer and correction variants mostly paraphrased | Distinct community-return missing-download case and refused-language case, each with specific evidence and expected results. |
| Stale phone copy not distinguished from invalid owner artifact | Original and transfer preserve both D03/D04; correction holds D03 plus D05/D06, keeps D04 current and history separate. Exact resend receipt and patient comparison required. |
| Static privacy projection key check | Explicit scope/trip/revision and assigned-principal fixture allowlists, deny/revocation/widening/foreign-scope counterexamples and exclusion canaries. |
| Travel role analogues and owner handoff overly generic | W074 related dispatcher exercise and W030 interpreter exercise source-pinned; narrowed Kor handoff, Konfid authority reference, optional KeyFlow/Kontexte. diK, Klinik and Pathos remain unconnected. |

## Source integrity and rights

Frozen upstream SHA-256: `b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f`.
Frozen ecosystem SHA-256: `e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783`.
W007 source SHA-256: `65f9aff7040cdf637880dd5e298be7a0863b5e8451cb2212e32106ad1bc91711`.
W030 source SHA-256: `d7f9498623160c610eeea9e5caedd256e62abeb0bf5a50348a764b427ec0cf03`.
W074 source SHA-256: `7bb541eca28d9a748f10d8058dae648951238bc369df4624c0e35c43c7276fca`.
Verified six decisions D01–D06, patterns M01/M10/M24/M22/M37/M54, prerequisites, guards, M45 exception before D05 and exact source measure. The related V26 routes are design references only; no implied role equivalence, shared booking or execution.

The six suggested owners' catalogue members and the Kor and diK catalogue members were verified against actual captured bytes; supplemental owner docs (Workflow contract/Studio, KeyFlow implementation status, Kor delivery contract and owner-surface schema, Klinik contract README), and relevant captured instructions were inspected. source-verification.json records hashes and status; test-results.json records the full verifiers. Actual snapshot dates and hash matches establish bytes only, not rights, current service behavior or owner adoption. No upstream corpus/software redistribution right asserted. No real identities, appointment details, clinical observations, trip purpose, audio, translation, external public-source claims or private patient information included. The two private field canaries are synthetic exclusion markers, not actual data.

## Digest changes relative to checkpoint

| Artifact | Checkpoint SHA-256 | Revised SHA-256 |
|---|---|---|
| pack.json | `7155a6c44f34300e0097ca28c51a6c82b17dbc026bb890908fc1f21ec248945b` | `4de1e97d3fea778ec9433345e46ab5cc6040c02bd86f84d8419612a9e74a9f58` |
| bindings.json | `d9ca3dc1e76a262a5fb752ead5112ef71531953b43bada4f79623c197e5f1442` | `31a0bdccde9725fb735ef93682b2128a2b7fce40bc5c19f97becc4ebfbd886dd` |
| replay.json | `5c3c55ded50904f80fa0e6656da271f20e5bb87a27b385057e3051d401b17d4e` | `7343480fdc3102b31aec8b6681578c0143e3a87342e3add94c1214e241a15525` |

Both requests pin exact revised pack bytes, and assembly pins revised overlay bytes. digest-changes.json lists every scoped file except itself, including new mock files. Verified all 1769 original archive members outside this namespace against the checkpoint byte-for-byte, including both frozen indices. No shared or unrelated contents updated.

## Executed tests

- Local fixture checker: PASS, 327 counted checks in three contexts. First matching offline lookup at 12,500 / 8,300 / 18,600 **synthetic** milliseconds; these are not human or audio playback measurements. All 11 mock media/card files are referenced and byte-pinned, no real media.
- `python -m orkestra validate`: PASS, 143 packs, 143 binding overlays, 401 upstream references and 55 components.
- `python -m unittest discover -s tests -v`: PASS, 42 tests, no changes to original tests.
- `node --test tests/launchpad.test.js`: PASS, 5 tests.
- `python -m orkestra preview library/packs/role-w007/0.1.0/composition.json`: PASS, `ce629b59e08cb6e0aebfaad7b3fa639a562569ee0f5265e453033aa8aba476f7`, native_importable=false.
- `python -m orkestra assembly library/packs/role-w007/0.1.0/assembly.json`: PASS as blocked design plan, `6435cd8b20ba7c3a4b97c2a70a90f2dd386ab8c6c62198fbc8b4060c91744737`; two independent scopes, each required offline-delivery-proposal unresolved, no owner approval, native effect, cross-scope access or permission.
- Pack and overlay wrong digest negative requests: expected rejection, exit 2 each.
- Full upstream and ecosystem source verifiers: PASS, zero mismatches, source-byte identity only.
- Source-native Studio replay, actual audio generation/review/playback, real timed usability study, owner policy/transport integration, actual publication or booking: NOT RUN, unsupported/unqualified and out of local simulation scope.

## Limits and next acceptance

The mock audio contains only metadata; it neither performs translation nor demonstrates voice quality, offline media playback, accessibility or comprehension in the requested language. The first-match algorithm checks fictional timestamps and exact details; it cannot prove real time or real network isolation. The fictional permission checker is not a general authorization service or grant. The unchanged independent card is a dated synthetic JSON record, not an actual printed artifact. Actual patient-directed language/format selection and owner-qualified translation, audio byte integrity, accessible card rendering, privacy and scoped delivery/revocation, domain owner and carrier receipt need explicit approval and separate testing. The source shows a possible travel workflow, not real clinical or transport service authority.

If native delivery is desired, resolve Kor owner-authored surface/profile and actual transport-domain owner, bilateral adoption, exact version/digest, actual identity and local authorization, offline expiry/revocation, receipts and qualified interpreter review. Konfid policy bridge remains SPEC_DECISION_REQUIRED. KeyFlow local preview and Kontexte analogy convey no submission or publication authority. No clinical reasoning or pathology references in the itinerary/overlay; no Klinik/Pathos use. No DaaT or IK connection.

Proposed shared change (note only): owner-reviewed artifact evidence envelope could pin trip version, checked rendition, local save receipt, scope and expiration and distinguish a missing rendition from a contradicted or refused one. No change to shared code or schemas requested or made.

Candidate inventory: one model, three roles, three fictional scenarios, three dossiers, two local recipes, five selected capability bindings. Eleven mock fixture files, local evidence and reproduction tests. Maintainer and domain/rights reviewers must approve before admission, and owner-qualified testing before any real use.
