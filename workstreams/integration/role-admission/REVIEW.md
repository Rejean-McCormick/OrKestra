# I001 — Role library admission and owner-binding review

**Disposition:** reviewed, locally tested candidate role library; domain/rights review and owner qualification remain open. The local gate may feed I002 for candidate environment composition, not a native installation, deployment or operational grant.

## Inputs and immutable identities

R001–R100 arrived as 100 separate archived namespaces. Each has an exact version 0.1.0 pack, sidecar, source-specific README and REVIEW, composition request, two-context assembly request, fictional replay and local replay assertion script. The original 401-entry index and 55-component catalog remain byte-for-byte unchanged. The expanded SmartDump SHA-256 matched the catalog. The owner-native source snapshots are not packaged as deliverables.

`admission-manifest.json` pins every archive SHA-256, exact pack and sidecar bytes, all eight artifact hashes, upstream workflow source digest, requested version, frame ID, scope test result, and unresolved status. `source-coverage.json` records the direct source comparison. `archive-inspection.json` records the second inspection. The role version identities remain immutable for this candidate; changed contents require a new candidate review/version if admitted. These manifests contain no owner acceptance or real authorization.

## Review scope and evidence

- **100/100 source workflows:** exact bytes matched the original captured workflow archive and frozen W references; 595 decisions, all decision-specific actors, M-patterns, dependencies, source guards and evidence descriptions matched. All 100 original exception checkpoint IDs, owners, pattern IDs, proof descriptions and recovery text matched. Source privacy boundary and success measure retained.
- **100/100 archive inspections:** allowed precisely eight relative file names per reserved versioned namespace; no traversal, absolute paths, duplicates, symlinks, encrypted members, executable mode bits, shared-file changes, unexpected code or checksum mismatch accepted. The only Python file per contribution was reviewed by source and exact SHA-256 and matched the same fixture-only assertion utility; it imports only JSON and Path. Text heuristic screening for obvious private keys, token patterns and email addresses found no matches. This is not a comprehensive privacy or license certification. A fresh stage was made from the frozen baseline and the inspected candidate archives.
- **100/100 model and overlay checks:** each single coherent multi-actor model has a binding overlay, two recipes (focused and separate review context), and three local fictional scenarios (original, alternate-context analogy and correction/revision case). Every exact selected owner capability and evidence locator matched its catalog; archive and evidence bytes verified with the supplied capture. Each owner contract remains unadopted.
- **100/100 Kontexte frame checks:** each selected frame actually exists within the pinned frame index and the captured 60-frame neutral catalogue, and is explicitly linked as a design analogy, not a newly deployed mission. Human educational/domain review of whether adaptation fits the neutral frame's invariant remains required; exact ID membership does not certify semantic equivalence.
- **100/100 replay fixture checks:** 300 scenarios, 2,775 aggregate local assertion/check groups including scoped interruption, prerequisite propagation, independently retained steps, recovery evidence and wrong-scope/stale-version/missing-guard failures. All evidence and progress are synthetic; no native implementation or true outcome inferred. There are 300 fictional dossiers and 200 recipes.
- **100/100 composition and assembly checks:** actual frozen `orkestra.core.preview` and `orkestra.ecosystem.assembly` functions executed, one independent role namespace per scoped assembly stage. Required handoffs remained blocked, denied permission and native-effect flags were false, context data isolated, and intentional wrong overlay pins rejected.
- The public candidate projection is deliberately limited to fictional case reference/review status; source-specific private versus publishable content is described in each role README, not a real field-level owner policy. Domain approval must implement a precise publication/permission contract and re-review any projection that becomes more detailed.

No independent reviewer has yet exercised the native Workflow Studio; no source branch was executed and no native owner interface was invoked. Actual decision coverage is structural and documentary; the alternate and correction scenarios are candidate adaptations of one source-specific graph. They do not claim to establish domain outcomes or complete owner conversion. A reviewer can inspect and test each original exception locally.

## Exact test evidence

Environment: Python 3.12.16, Node 24.24.0. Shared commands from the role-only integration stage (100 role packs + 3 baseline starters, no E or P outputs):

| Command/check | Result | Evidence |
|---|---|---|
| `python -m orkestra validate` | PASS: 103 packs, 103 binding overlays, 401 upstream refs, 55 components | validate-role-stage.txt |
| `python -m unittest discover -s tests -v` (frozen tests) | 41 PASS, 1 FAIL: baseline test expected precisely 3 overlays rather than 103 | unittest-original-baseline-role-stage.txt |
| `node --test tests/launchpad.test.js` | 5/5 PASS | node-role-stage.txt |
| unittest after proposed focused test patch, separate clean archive stage | 42/42 PASS | unittest-proposed-patch-role-stage.txt |
| Each role's `check_replay.py` and actual core preview/assembly APIs, independently pinned negative and scope checks | 100/100 PASS | admission-manifest.json |

The patch is a proposed integration-only test correction. It requires the three historical starter overlay identities to remain present and checks all catalogued pack models; it does not relax schema, pin, owner evidence, or scope validation. It has been tested on the clean staged branch; this gate did not edit the shared baseline. See ADR-001.md and proposed-starter-test.patch. If a later I003/I006 maintainer adopts a logically equivalent patch, rerun combined tests and retain the baseline-failure record.

## Reproduction

From repository root, run:

```sh
python workstreams/integration/role-admission/verify_roles.py PATH_TO_EXPANDED_SMARTDUMP.zip
python workstreams/integration/role-admission/inspect_candidates.py PATH_TO_EXPANDED_SMARTDUMP.zip PATH_TO_ROLE_CONTRIBUTION_ARCHIVES
python -m orkestra validate
python -m unittest discover -s tests -v
node --test tests/launchpad.test.js
```

The second command requires the original R001.zip–R100.zip with their contribution-format manifest.json (archival review inputs). The admission manifest pins these bytes; it does not imply copies of the archives are embedded in the consolidated library. No archive code is imported by either source-review tool. The exact local fixture helper is reviewed before execution. For any role, run its documented checker, composition and assembly CLI commands. Core API tests provide the same frozen validation logic.

## Blockers, scope and next gate

1. Owner native contracts, permissions, adoption, runtime access, interface schema versions, qualification and receipts are unverified for every candidate handoff. The campaign's catalog intentionally specifies no adopted contracts. Reference-only plans are not real grants.
2. Domain/rights review: educators, service owners, clinical/legal/financial/civic authorities, custodians and authors retain decision and publication responsibilities. All examples are fictional design rehearsals. Source patterns are cited from a partial capture; rights to copy or redistribute upstream assets are unestablished. No source claim is a live authoritative fact.
3. Candidate variant and frame analogies require expert review against each domain's real constraints. Original source graph evidence is verified; alternative-context evidence remains synthetic and its source-specific mapping can be refined under controlled versions.
4. Recipe variants reuse independent model contexts rather than create deployed Worlds per role. Cross-context private data remains denied; cross-pack reusable roles in I002 are candidate references only unless reviewed and bound.
5. I002 can proceed with these locally reviewed role inputs once all E001–E040 candidate outputs are received. This is not approval to activate, publish or change owners' applications.

Reviewed locally as part of the implementation program. No operational effect, owner receipt or human owner acceptance is asserted.
