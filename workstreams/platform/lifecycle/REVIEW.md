# P007 review — local lifecycle reducer

**Maturity:** isolated review candidate. Native owner admission, permissions,
authentication, activation, rollback and operational deployment are unresolved.
Nothing was executed against an owner service.

## Baseline and source review

Input: znapshot_OrKestra_12241805.zip, the fresh installed 156-candidate snapshot,
and the expanded kOA SmartDump of 2026-12-23 (outer capture SHA-256
d3ed7545efe9d3caf6f46755e1acaa8d8bb6f474fc60beefcd333f1b0d73f526).
Both frozen indexes and their contents verified against the capture: 401
upstream references and 55 ecosystem components / 62 evidence files.
All five assigned owner catalogue capabilities and actual source evidence
are pinned, with supplementary source-native schema/document locators and
raw SHA-256 in contract.json. Owner schema version observations are not
adopted P007 contracts; no owner-qualified receipt API was found.

The original candidate only checked generic scope/receipt fields and an
echoed P021 result, omitted P006/P008 and had no independent receipt evidence
or true three-way upgrade comparison. The replacement adds immutable intent
binding, exact candidate and predecessor pins, separate independent fixture
receipt observations, bounded time validity, fail-closed rechecks and
deterministic three-way diff. Preparation never means activation. Upgrade
and rollback have opposite explicit version direction constraints, and
separate effect identities. Konductor remains reference only.

The fixture registry copies the supplied installed P006 fictional result as
the base candidate; local adaptation and incoming revision variants are
explicitly synthetic, schema-conforming variations for testing conflict
classification, not claims that P006 compiled them. Four separate fictional
intent histories and separate synthetic issuer/documentary observation
collections are test data, not signed receipts or producer authority.
No real identifiable data or owner code/credentials included. Source rights
and provenance remain with owners; no third-party source redistribution
rights asserted.

## Tests and evidence

- 52 local unittest methods passed (including a subtest for every fixture
  pair). The main tests cover successful build candidate review, separate
  upgrade, activation and rollback observations, three-way conflicts,
  deterministic replay, missing/duplicate/forged/expired/future/revoked
  receipt references, wrong scope/version/effect, denied receipt even with
  recomputed hash, independent issuer mismatch, diagnostic window, missing
  clock, native-approval flag rejection, policy revocation during review,
  malformed payload/port, frozen/predecessor pin drift and non-fixture mode.
- 13 request/result fixture pairs passed the frozen envelope checker; actual
  module outcomes were independently replayed in test_fixture_pairs.
- The source verifiers passed all 401/55 entries. Shared validation reported
  143 valid packs; 42 shared Python tests and 5 Node tests passed.
- Baseline assembly preview exercised using examples/assembly-municipal-personal.json;
  result remained simulation only, native_effect=false.
- Comparison against the source snapshot confirmed 3,156 unrelated files
  preserved byte-for-byte, no added files outside the reserved namespace.

Module SHA-256: eaa035219c24be27f07d20bfe69d68a4c0346ce0ba94f92f01e2e22315573da9.

## Decisions and unresolved conditions

The reducer is stateless by design: readonly configured fixture history,
receipt observation and clock ports serve as isolated test state. It does
not reserve IDs, persist decisions, model actual releases or manage native
idempotency. Exact local hashes are integrity pins, not authentication;
a trusted fixture injector can fabricate evidence by design, so fixture
checks cannot qualify a native receipt. The receipt TTL cap for the
independent diagnostic fixture reflects a historical documented 900-second
Gate window; it is not a native expiry algorithm or authority to continue
an expired campaign. Required review parties are conservative local
proposals, not owner-imposed universal lifecycle requirements.

The four predecessor contracts do not expose the precise lifecycle
interfaces needed here: P006 lacks a stored revision resolver; P008/P009
lack the required owner targets; P021 checks documentary IK profile
observations, not these release receipts. Accordingly the explicit proposed
facades are not drop-in sibling adapters. I003 must reconcile their closed
shapes, review the upgraded P007 payload and choose a scoped durable
review-reference storage interface. I004 must establish effect-specific
native owner contracts, authentication/signatures, permission and
independent release qualification, actual receipt verification and expiry,
native recovery policy and separate acceptance before any effect.
No deployment, owner admission or activation is claimed by this ZIP.
