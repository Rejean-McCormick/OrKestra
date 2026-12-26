# P001 — Recipe registry and immutable admission

**Local draft 0.1.0, revised candidate.** P001 registers only OrKestra candidate library packs and capability-binding overlays. C0 remains architecturally authoritative, the Worlds manager owns owner-local preview/import/load, Kristal Manager owns its private federation routing, and native applications own policy, lifecycle and releases. No native service is called.

## Call and lifecycle boundary

`module.run(request: dict, ports: Mapping[str, Callable[[dict], dict]]) -> dict` accepts the frozen workstream envelope and the closed per-operation schemas in contract.json. Results preserve correlation and always set simulation_only=true, native_effect=false. Local admission registers an immutable candidate, not owner or operational admission. Metadata explicitly states candidate_design_only, owner_admitted=false, deployed=false and review_receipt.native_qualified=false. The local validation receipt is a deterministic fingerprint of the scoped revision metadata and the frozen source index pins; it is not a signature, native acceptance receipt, public claim, or independent review.

The baseline copy of P001 incorrectly delegated its atomic storage to P015. P015 owns provenance and exact-reference/digest verification, not registry writes. This revision introduces a separate caller-injected P001 `registry-store`, keeps P015 as a provenance-only dependency using its reviewed candidate envelope, and adds an explicit `fixture-authority` port. No sibling code is imported, executed, or presumed integrated.

## Operation examples

Full executable input/result pairs are in fixtures/. All payloads have a `scope` that designates one independent **candidate library scope**, not a real tenant credential. Identical pack IDs can exist in separate scopes; cross-scope catalogue admission/version reconciliation remains the maintainer's responsibility. A version cannot be overwritten inside a scope.

### admit_candidate

Example input fixture: `request-admit_candidate.json`. Relevant payload fields:

```json
{
  "scope": "fictional-library-a",
  "namespace": "starter-personal",
  "version": "0.1.0",
  "pack_json": "[exact UTF-8 pack JSON text from fixture]",
  "pack_sha256": "85f322ef89eba8e0a39932ad8a7962c40ac8ac1ba9c91139954242fa773620f8",
  "bindings_json": "[exact UTF-8 binding overlay JSON text from fixture]",
  "bindings_sha256": "7a7ea7711d9ccc8e359578633447c374471769039527143d8d6c1c7ea3b02279"
}
```

The bracketed text above is explanatory; use the exact fixture bytes for reproducible hashing. The revision ID comes from scope+namespace+exact version, never a request-supplied file path.

Algorithm:

1. Check envelope size, closed payload and scope/namespace/version format; obtain explicit scope/operation/exact revision and payload fingerprint acknowledgement from the injected authority. No source lookup or store access before policy.
2. Missing, blank or null overlay blocks; missing overlay digest blocks. Compute both expected SHA-256 values over exact supplied UTF-8 bytes (no normalization, whitespace rewriting or canonical JSON substitution).
3. Parse duplicate-key-free standard JSON with nonfinite constants rejected, check actual raw frozen index hashes, enforce source revision and ecosystem pin equality, and use the existing library-pack and capability-bindings schemas and semantic validators. Check namespace, canonical numeric version, all upstream refs, every local model, exact capability IDs/file evidence locators, overlay pack digest, and dependency DAG. Unknown owner/locator or frozen pin is blocked.
4. Invoke injected P015 verify_digest twice (pack and overlay), and resolve_ref in catalogue_reference mode for every distinct selected owner evidence locator. Require exact correlated P015 envelopes and evidence results; no archive fetch or native owner call is made. The declared dependency does not receive storage commands.
5. Compute scoped metadata and deterministic local validation receipt; invoke the P001 atomic store with both bytes and row. An inserted row is returned with idempotent=false; exact same bytes and metadata return idempotent=true without new state; either a pack or overlay byte change at the same immutable revision rejects with revision-conflict and no competing metadata.

Example output is `result-admit_candidate.json`. Both digests, source pins, candidate status, exact scope and local receipt remain visible, not the raw content. `request-idempotent.json` and `request-conflict.json` are replayed after the first admission.

### resolve_revision

Payload `request-resolve_revision.json`: scope, pack_id, version, pack_sha256 and bindings_sha256. No latest/current alias or implicit version is allowed. Policy must authorize that request's exact revision. Frozen source indexes are verified again; the store only supplies a row and both exact byte strings if the requested four-field pack identity and scope match. P001 validates the closed row and receipt, hashes the returned bytes and independently calls P015 verify_digest for both. Outcome `result-resolve_revision.json` returns the same metadata/receipt, not raw pack or binding text. Missing version blocks; competing hash rejects without the actual competing hashes. Corruption or forged scope/receipt blocks or rejects without exposing content.

### list_revisions

Payload `request-list_revisions.json`: scope and pack_id. No unscoped enumeration. A scoped authority must explicitly list permitted versions (never implicit “all”). Query the store only for those versions, validate every returned row against exact scope, pack and allowlist, reject duplicates or unexpected rows, and sort visible revisions numerically (0.2.0 precedes 0.10.0). With an empty allowlist the result is an empty array, never a hidden count or ID. Example `result-list_revisions.json` follows admission; `request-list-hidden.json` demonstrates withholding the existing revision. Listing is local metadata only; the provided store also rechecks blob hashes before returning records. P015 is not called on metadata-only listing.

## Fixture ports, state and atomicity

Exact port shapes are in contract.json.

- **fixture-authority** (all operations): trusted integration test code injects a caller-scoped policy double, not request authority. Request has scope, namespace, operation, local contract version, explicit requested revision (null for list), payload SHA-256 fingerprint, simulation_only. Response must echo the exact scope/namespace/op/revision/version/fingerprint, set fixture_only=true, allowed=true and revoked=false. For list only, visible_versions must be a finite unique list of exact permitted versions. Denials are identical for existing and nonexistent versions.
- **P015** (admit and resolve): request is the frozen provenance workstream envelope. Admission checks exact two artifact digests and distinct catalogue pointers. Exact lookup rechecks the two artifact digests; listing has no provenance operation. Deterministic request ID derives from caller correlation, operation and payload. A wrong workstream, order-independent wrong digest/reference, correlation, owner-state assertion or non-simulation envelope blocks. The tests use an explicit P015 double implementing the verified P015 candidate response shapes. This is not cross-module qualification or approval of the revised P015 bytes.
- **registry-store** (all operations): inject a distinct `FixtureRegistryStore()` instance per test/scratch context or a reviewed implementation of its CAS protocol. This implementation is included in module.py, not an algorithm delegated to a fake success stub. Request plus response echo the exact policy context/fingerprint. Admit takes a closed row and exact two UTF-8 texts; resolve takes exact revision and both digest pins; list takes only explicitly allowed version IDs. States inserted, existing, conflict, missing, capacity, invalid, ok are local store states. Competing metadata never leaves the store.

The store is deliberately **process-local**. It uses an RLock around one copy-on-write state snapshot (immutable row JSON bytes keyed by scope+pack+version, immutable raw blobs keyed by scope+SHA-256). It computes both digests, checks for collisions, existing row/byte equality and capacity, then commits one state tuple containing the row and both blobs together. Concurrent identical admissions produce one insertion and idempotent repeats; concurrent different identities at the same revision produce one insertion and conflict, with no orphaned blob. Two scopes cannot share content or enumerate each other's records. Returned dictionaries are reconstructed from immutable row bytes, not references to stored mutable data.

Limits: 1,000,000 encoded request bytes; 512 KiB each raw pack/overlay before dependency calls; canonical nonnegative numeric version components; 200 permitted/listed revisions per pack/scope; 1,000 revisions and 64 MiB of raw blobs per store instance. No persistent DB, crash recovery, store migration, filesystem sync, quota by tenant, or multi-process transaction semantics. A production adapter needs a reviewed durable CAS with policy revalidation inside the transaction and an unknown-outcome recovery protocol. If an injected store errors after its own commit, do not claim no local write occurred; exact same bytes can be retried safely with the supplied store. No request may select a filesystem path or create a scope in a native system.

## Source boundaries and I003 integration proposal

- C0's catalogue and architectural contracts are source references. P001 checks the frozen OrKestra evidence index, not the active C0 portfolio or permissions.
- Konnaxion-Universe-Worlds-Manager v3 discovers native YAML owned by Konnaxion Worlds; explicit Load Universe remains owner-local and separate from preview. An OrKestra candidate row is not YAML deployment approval.
- Kristal-Manager's `koa.manager.current-federation/1` local candidate is a private sealed index; its member identities, private routes, semantic revision selection and qualification are not replicated here.
- The supplied catalogue has no adopted P001 interface or grant. Local candidate admission remains possible with unresolved native handoff proposals; actual owner qualification remains blocked downstream. Do not reinterpret the local validation receipt as authority.

The frozen request/result envelope, common schemas, base CLI and ecosystem planner are unchanged. The revised P001 payload requires scope and version + exact digests on admission/lookup and adds scoped local metadata/receipt on results. Existing fixtures are updated. Consumers need an explicit approved interface change during I003; a legacy unscoped call is rejected, not upgraded silently. The module imports only frozen common core/validator code and standard library; I003's current static import guard does not allow threading (needed for RLock). Propose narrow review/allowlisting for this module, with **no** shared patch or bypass included. The reviewed-module manifest pins the original module/contract digests and must reject the revised bytes until maintainer review. Real P001↔P015 adapter tests and native handoff qualification are future gates.

## Reproduction

From repository root:

```sh
python -m unittest discover -s workstreams/platform/registry/tests -v
# Also verify the actual supplied source capture (not needed for synthetic store tests):
ORK_P001_SMARTDUMP=/absolute/path/to/expanded-smartdump.zip python -m unittest discover -s workstreams/platform/registry/tests -v
python tools/check_workstream_contract.py workstreams/platform/registry/fixtures/request-admit_candidate.json workstreams/platform/registry/fixtures/result-admit_candidate.json
python -m unittest discover -s tests -v
python -m orkestra validate
node --test tests/launchpad.test.js
```

The test suite directly exercises all fixture scenario pairs. Without the external SmartDump only the separately labelled exact-source test skips. No documentary source archive or owner content is bundled.
