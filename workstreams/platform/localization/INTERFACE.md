# P024 — Locale selection and owner-language projections

Draft version 0.1.0, local candidate only. The frozen `orkestra.workstream-request/1.0` and `orkestra.workstream-result/1.0` envelopes are unchanged. Operation schemas are closed in `contract.json`. This is not an adopted owner profile.

## Architecture and ownership

OrKestra owns display-label metadata attached to an exact local recipe revision. It does not own linguistic meaning, terms or senses, model IDs, membership, policy, knowledge admission, form execution, or RuntimeSets. A stable label key is scoped by (scope, recipe ID, source version/digest, stable ID, locale). Neither equal labels nor a translated role establish semantic identity or permission. Source pins and local JSON hashes are not signatures.

The caller supplies a fictional, already scoped record set, or the current immutable record for a write proposal. P024 has no persistent store, no global cache, no sibling imports and no filesystem writes at runtime. Its register operation produces a compare-and-swap proposal; the caller must atomically check the predecessor pin if it ever implements an admitted store. A replay of the exact current record returns unchanged; a stale version or conflicting revision cannot overwrite a record. A new source version needs its own reviewed source context; this candidate does not rebase or translate semantic changes.

A record contains the recipe-label ID, exact locale, label, scope, recipe source pin, positive revision, previous record digest (null for revision 1), optional owner projection reference, and its own SHA-256 digest over the entire record except digest. Digests use sorted, compact ASCII-escaped JSON, not JCS or a native owner canonicalization. Local labels are limited to 512 characters, nonblank, without C0 control characters. This draft supports lowercase 2–3 letter language codes with optional uppercase two-letter region (e.g. en, fr, fr-CA); this is deliberately not the entirety of BCP 47. There is no inferred language hierarchy, normalization of actual meaning, automatic translation, or unsupported-script guessing.

## Operations and examples

All requests include scope and exact source {recipe_id, version, digest}, plus the operation fields below. Examples are complete envelope pairs in fixtures.

| Operation | Additional inputs | Output |
|---|---|---|
| register_translation | translation, current (null or record), expected_digest (null or predecessor/current pin) | stable_id, translation, state=created/revised/unchanged, authority_changed=false |
| resolve_locale | id, locale, fallback (null or exact tag), records | stable_id, requested_locale, resolved_locale, coverage, label, record_digest, authority_changed=false |
| diff_translation | old, new (same identity and pinned source, exactly adjacent revisions or equal) | stable_id, changed, projection_changed, before_digest, after_digest, authority_changed=false |

- **Create:** fixture request-register_translation.json outputs a revision-1 label "Reviewer". An existing current record or replay is explicit in request-register_translation-revise.json / request-register_translation-replay.json. No persistence or implicit update.
- **Resolve:** request-resolve_locale.json requests fr, explicitly falls back to en, and returns "Reviewer", coverage=fallback, resolved_locale=en. request-resolve_locale-exact.json returns the fictional French label for fr (exact). request-resolve_locale-missing.json requests ja with no fallback and returns label=null, resolved_locale=null and coverage=missing while keeping the original stable ID. Duplicate label identities in the supplied record set are rejected, never selected by array order. No fallback when an exact selected record's projection proof is denied.
- **Diff:** request-diff_translation.json compares the same fictional stable ID and locale from revision 1 to revision 2, producing changed=true and both record digests. No textual similarity or semantic equivalence decision. Separate projection_changed tracks a reference delta, not a native semantic delta.

The optional projection contains the catalogue capability ID, exact evidence locator/hash, stable fictional owner object ID and its owner version/digest. It is a reference only. request-register_translation-projection.json demonstrates an injected diK reference acknowledgement, not an actual lexical result. No owner data is retrieved or stored. Only the four marked projection-reference owner capabilities can be referenced; RuntimeSet release, candidate understanding and native form-engine operations are not supported here.

## Fixture ports (proposal for I003)

The exact request/response schemas are in contract.json. All allowed responses must echo the full query (scope, local version, operation, request ID, exact payload fingerprint, exact recipe source pin, simulation_only=true), set allowed=true, qualification=fixture_only and native_effect=false. Extra or mismatching fields fail closed. This is intentionally stronger than the checkpoint's generic Boolean acknowledgement. These are NOT existing P009/P015 operation payloads.

| Port | Prerequisite / planned integration |
|---|---|
| fixture-authority | Synthetic trusted caller fixture, checked first; not granted by the user payload. |
| P009 | Exact payload and source scoped disclosure/action-intent check. I003 must adapt the future reviewed P009 policy contract, including actual authenticated principal, resource scope, time/expiry/revocation, and allowed fields. No P009 import. |
| P015 | Exact source revision/digest and provenance validation. I003 must adapt reviewed P015 resolve_ref/verify_digest outputs and verify fresh bytes. No P015 import. |
| owner-projection | Required only for a selected/registered/diffed referenced record; additionally echoes the exact projection and record digest and mode=reference_only. Future owner must authorize and validate the exact native object and supported version/mode. There is no approved owner adapter. |

The blocked result carries no data and a generic issue. A malformed payload is rejected; unexpected adapter failure returns controlled error, not permission. Missing projection receipts block rather than degrade into a guessed label. Native effects remain false in every path.

## Native reference boundaries

Catalogue pins are verified for the seven assignment owners; all selected evidence entries and additional observed contract documents are recorded in contract.json. No adopted P024 contract was identified. A documented native profile is not a bilateral P024 interface.

- diK: keep namespace and native identity distinct; lexical evidence and candidate conciliation, not merging labels.
- SemantiK Architect: capability profiles are versioned and require exact released language/RuntimeSet evidence; this module only references a fictional projection and never realizes language.
- SenTient: candidate understanding, not dictionary or canon; reference only.
- SemantiK Runtime Orchestrator: owns release validation and activation. Unsupported by P024, even with a fixture port.
- EncyKlopedia: only admitted and authorized derived material; observed V9 policy is a target rather than runtime config.
- Konstellation: private native reader with exact Manager identities, supported artifacts and reader policy; no ML6 graph invention, no authorization inherited from a reference.
- KeyFlow: stable field IDs and explicitly marked locale fallback in its own engine; this module owns recipe labels, not form rendering or validation.

No owner text is republished; native filenames and hashes serve as reference-only provenance. No license/adoption, source freshness or permission is inferred.

## Reproduction

From repository root:

    python -m unittest discover -s workstreams/platform/localization/tests -v
    python -m orkestra validate
    python -m unittest discover -s tests -v
    node --test tests/launchpad.test.js

Validate each request/result envelope pair with:

    python tools/check_workstream_contract.py workstreams/platform/localization/fixtures/request-resolve_locale.json workstreams/platform/localization/fixtures/result-resolve_locale.json

Repeat for the exact, fallback, missing, projection, creation, revision, replay, stale-source, diff and unavailable fixture pairs. The unit tests execute the actual logic; the shared checker only validates envelope correlation.

## Integration compatibility

The immutable shared schemas, indexes, owner catalogue, planner and core are unchanged. The draft 0.1.0 operation payload and port schemas were intentionally strengthened and are incompatible with the checkpoint's minimal label-only payloads. I003 must review this proposed change, transition callers/fixtures, reconcile the version or preserve the old immutable candidate, and test the actual P009/P015 adapter wiring. Application ownership, native contract adoption, scoped permission, qualification and source freshness remain blocked. This module must never be routed to an owner endpoint or used to activate a RuntimeSet based on a fixture.
