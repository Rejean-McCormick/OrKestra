# I003 — Platform assembly review

**Exit gate: blocked; locally reviewed and tested candidates are staged.** No native owner qualification or final interface approval is asserted.

## Intake and review

All 24 reserved platform directories P001–P024 are present. These were written directly in reserved namespaces by parallel implementation workers, rather than received as externally supplied archives; there was no contributor archive extraction or automatic code loading. Verified every reserved identity, version, operation inventory, expected file layout, file hash, absence of symbolic links and unexpected files, and 147 owner-evidence references against the SmartDump bytes (references may repeat across workstreams). The frozen source indexes remain unchanged.

Read module implementations before running tests, checked restricted imports and no external process/network call patterns; this static check is a review aid and not a general sandbox or guarantee of safety. The reviewed-module manifest records exact individual file hashes and each isolated test command/output. Tests were executed in separate Python processes, not through automatic plugin discovery. The two locally generated contract dialects are retained as independent drafts. The integration facade requires explicitly approved module and contract SHA-256 pins; no caller request may self-approve code.

## Reproducible verification

From repository root (using Python 3.11+ and jsonschema):

```
python workstreams/integration/platform-assembly/review_platform.py --source-dir /path/to/extracted/SmartDump/smartdump
python workstreams/integration/platform-assembly/validate_fixture.py -v
python workstreams/integration/platform-assembly/test_scoped_view.py -v
python workstreams/integration/platform-assembly/test_multi_recipe.py -v
python -m orkestra validate
python -m unittest discover -s tests -v
node --test tests/launchpad.test.js
```

Actual results:

- 24 independent platform test suites, 84 unittest methods passed (additional operation subtests run; not counted as methods).
- 130 exact request/result fixture pairs passed frozen envelope schemas and correlation checks. Operation-level request/response schemas were checked on successful fixtures.
- 147 owner evidence reference hashes matched the actual source members in the supplied source archive.
- 2 explicit facade tests passed (real P004 frozen assembly and rejected hash/approval drift).
- 6 P009→P012 cross-module tests passed (scoped route grouping, version and expiry, revocation, full field redaction, forged metadata and subject, context filter).
- 4 multi-recipe proposed-extension tests passed (two recipes in one scope, explicit default alias, independent second scope, deterministic plan, duplicate scopes/aliases and revision drift rejected). This extension is a separate local candidate, not a replacement or native runtime.
- Consolidated reference validation passed: 143 packs (140 assignment contributions + 3 starters), 143 binding overlays, 401 upstream refs and 55 ecosystem components.
- Original baseline regression suite: 42 Python tests passed. Node launchpad: 5 tests passed (headless DOM/clipboard double).

The platform implementations were reviewed and their local test outcomes recorded. No production authorization, native deployment or owner-native integration was tested. The source archive is a supplied reference capture, not an authorization grant.

## Gate decision

The scope-preserving P009→P012 adapter is implemented and tested with trusted synthetic inventory/clock/subject/receipt inputs; this is a real local cross-module adapter, not a generic dependency grant. I003 does not claim broader port interoperability. The P001–P012 dependency reply contracts and P013–P024 generic operation acknowledgement contracts differ materially. The latter do not resolve actual provider results. See INTERFACE-MATRIX.md for every workstream's intended ownership, precise mismatches and corrective actions.

P004 itself still uses frozen per-context single-recipe assembly. Proposed integration extension multi_recipe.py uses the frozen multi-selection preview and each recipe’s pinned capability planner to build a same-scope multi-recipe candidate with explicit aliases and defaults; independently tested. Parameter-overlay choice and cross-selection dependency mapping remain unresolved, and no runtime data access is allowed. P006 remains a candidate mapping, not a native compiler. P001/P010 require state store contracts with atomic immutable version handling. Several claimed dependency names are incompatible with the actual owning workstreams and must be replaced with explicit reviewed adapters. No module should be exposed to untrusted remote input until schema/size/privacy validation and permission boundaries are additionally hardened. P015 and P019 source pin strengthening was reviewed and included before the final module manifest.

Retain all 24 candidates, freeze their reviewed pins, and integrate additional local adapters one at a time. I004 and I005 may rehearse local candidates but cannot claim owner qualification from I003; I006 must disclose the blocked gate. Full I003 acceptance requires reviewed compatible interface and ownership matrix, explicit reference and scoped grant proof, and test coverage of the remaining provider interfaces. No changes to baseline core/schema or platform siblings were made during this review.
