# P005 review — 24 December 2026

**Status: validated local review candidate; owner admission and native qualification blocked.**

## Source evidence and decisions

- Staged snapshot: znapshot_OrKestra_12241344.zip, SHA-256 038628af9f5582043525743486d70ed8a96061bd369b897a1225a7dedc55ccc8.
- Expanded SmartDump: kOA_SMARTDUMP_1d1c36b1-b34d-4a40-b3cb-7d60d19904db.zip, SHA-256 d3ed7545efe9d3caf6f46755e1acaa8d8bb6f474fc60beefcd333f1b0d73f526. Matches catalogue source_sha256; the 13-repository edition was not used.
- Frozen upstream index SHA-256 b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f; ecosystem catalogue SHA-256 e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783. All original non-P005 snapshot files preserved, byte for byte (2646/2646).
- KeyFlow, Kontexte and Koali-Spaces: three source archives and five exact catalogue evidence files inspected and verified. Supplemental owner document/code locators have exact hashes in contract.json. The observed KeyFlow 0.1.0 local engine and other owner schemas are references, not adopted P005 interfaces. No real owner service accessed or owner repository changed; no native owner tests executed. Source integrity does not establish current facts, rights, live permission or qualification.
- The initial P005 checked only echoed version/hash strings, trusted unvalidated field metadata and ignored P024. It returned sensitive field IDs, treated null as absence/default and reported no scoped policy. Revised P005 verifies the full mapping and label projection, separates policy and locale, uses stable snake_case IDs, requires explicit fixture ports and masks owner-only fields.
- Added the fixture-authority test-only port; all local port and payload schemas intentionally tightened under the frozen envelope. A successful diagnostic or resolution is not owner admission. No native submission, workflow, form engine, route or authorization subsystem added.

## Reproducible results

Environment: Python 3.12.16, baseline jsonschema==4.26.0, Node v24.24.0. Commands run from the staged repository root; PYTHONUTF8=1 and PYTHONDONTWRITEBYTECODE=1 for shared runs.

| Check | Actual result |
|---|---|
| python -m unittest discover -s workstreams/platform/parameters/tests -v | PASS — 23 tests, including 27 fixture replay subtests |
| python tools/check_workstream_contract.py REQUEST RESULT (each fixture pair) | PASS — 27/27 correlated envelopes |
| python -m unittest discover -s tests -v | PASS — 42/42 |
| node --test tests/launchpad.test.js | PASS — 5/5 |
| python -m orkestra validate | PASS — 143 packs, 143 binding overlays, 401 upstream references, 55 components; offline only |
| python tools/verify_upstream.py SMARTDUMP | PASS — 401 entries, 196 source files, zero mismatches |
| python tools/verify_ecosystem.py SMARTDUMP | PASS — 55 components, 62 evidence files, zero mismatches |
| python -m orkestra assembly examples/assembly-education.json | PASS — simulated school context remains blocked, native_effect=false, native_importable=false |
| Byte comparison against supplied snapshot outside reserved P005 namespace | PASS — 2646/2646 original unrelated files unchanged |

The replay suite independently checks expected status/issue, then exact saved result, not just the golden file. Additional assertions cover zero/false defaults, optional and required values, locale invariance, deterministic repetition, policy pin mismatch, revocation and scope denial before lookup, owner-only required/optional and attempted input, malformed/oversized/nonfinite values, unknown operation/type/field/constraint, invalid mapping/default/bounds, tamper and duplicate IDs, source/version and translation identity mismatch, port exception/denial and forged effect claims. All input data is fictional; non-English text in the locale fixture is solely test label content.

Module SHA-256 (checkpoint): d05c00fdbd1e8dd9a1fae9104e855c26dd64446cf943d29b24fcc7ce566a7fc8.

Module SHA-256 (revised): aacd6a2673fce8567021774deb21f7f685ff1097a42328504ed5368d130be1ef.

## Remaining questions and review gates

- I003 must resolve incompatible draft payload/port shapes, determine the revised version policy, and connect actual reviewed P001 and P024 mappings without importing unreviewed sibling code. P024/P009/P015 and owner authorization remain unresolved. The policy fixture is no substitute for time-valid authenticated owner policy.
- Exact recipe pack bytes and owner form version/digest need an owner-reviewed mapping producer; this slice pins normalized mapping bytes and uses synthetic reference objects. Native owner contracts remain null/unresolved. No deployment or operational handoff is possible.
- The supported subset is deliberately narrow (text, integer, boolean, select; exact locale only). No free-floating field or hidden/conditional/computed/attachment/consent or unsupported rule is accepted. Bounds and stable snake_case IDs are local design decisions. Review number/decimal, multi-select, fallback and complex rules with owners before extension. Label content is unapproved and unfit for publication.
- The module validates bounded parsed dictionaries, not raw JSON bytes or an authenticated API boundary. A future adapter must reject duplicate JSON keys, enforce source rights, process isolation, grant expiry, cryptographic origin and exact native mode, never pass sensitive data to P005, and separately verify owner acceptance receipts. String values are not content-classified; the baseline must use fictional non-sensitive data only.
