# P023 — Offline recipe distribution and cache safety

Draft 0.1.0; local fictional simulation, not an admitted revision. This workstream
owns only the recipe descriptor export and cache invalidation plan. It does not
own the recipe registry, source provenance, permissions, publication, knowledge
canon, operating system, capsule lifecycle, navigation or native activation.
No network, extraction, native commands, file writes, deployment or owner receipts
are performed by the module.

## Entry point and examples

Call `run(request: dict, ports: Mapping[str, Callable[[dict], dict]]) -> dict`.
Use the frozen `orkestra.workstream-request/1.0` and
`orkestra.workstream-result/1.0` envelopes with workstream
`offline-distribution`. Each request carries an operation, correlation ID,
`simulation_only: true` and an operation-specific payload. The result preserves
the operation/correlation on shaped inputs and has `native_effect: false`,
`simulation_only: true`, status, data and issues. Full closed payload shapes and
port contracts are in `contract.json`.

All examples are executable JSON pairs under `fixtures/`, with a closed fictional
port database in `fixture-ports.json`. Example summaries (the complete, exact
requests and byte-bearing results are in the linked repository-relative files):

| Operation | Request | Successful result |
|---|---|---|
| `build_export_plan` | `fixtures/request-build_export_plan.json`: scoped subject, trusted-date claim, policy pin, two exact recipe selectors | `fixtures/result-build_export_plan.json`: manifest, manifest SHA-256, base64 ZIP and ZIP SHA-256; one reference-only descriptor and one minimized reusable descriptor |
| `validate_bundle` | `fixtures/request-validate_bundle.json`: same selectors and policy, original issue date, current checked date, archive bytes and both digests | `fixtures/result-validate_bundle.json`: `valid: true` and verified manifest/archive digests |
| `invalidate_cache` | `fixtures/request-invalidate_cache.json`: scoped subject, trusted-date claim, current policy and three known cache handles | `fixtures/result-invalidate_cache.json`: `invalidated: ["fixture-expired","fixture-old-policy"]`, `retained: ["fixture-fresh"]`, inventory and remaining digests, `cache_update_mode: "plan-only"` |

A full result always has `activation: false` and
`native_qualification: "unresolved"` in successful data. Non-successful results
carry empty data and generic issue codes. Missing dependency examples, stale
policy, wrong scope and traversal examples are separately recorded in the
contract's fixture-pair list. The replay suite executes every pair.

## Deterministic export and validation

1. Authorize the fictional scope and subject with a separately injected authority
   and time policy. Read the exact current policy from P009. The request cannot
   grant itself rights or set the trusted date. Expiry is an exclusive UTC
   calendar date; no wall-clock or ambient identity is read.
2. Resolve exact pack/version/recipe and SHA-256 selectors with P009 rights and
   P010 availability checks before fetching any source. Both export and cache
   rights must be explicitly present. Denied/missing/unqualified input blocks
   the whole bundle with no per-entry failure detail or partial archive.
3. P015 resolves pinned provenance. P001 provides pinned pack and binding
   overlay UTF-8 bytes. Hash the bytes, check the pinned upstream and ecosystem
   indices, pack identity/status, overlay identity and its pack-byte digest,
   and validate local recipe world/model/edge/binding closure. P001 remains
   responsible for complete registry schema and admission checks; P015 for
   authoritative source resolution. P023 does not replace either one.
4. Project only stable model/world IDs, typed local relations, default world and
   parameter slot names for `licensed_for_reuse`. `reference_only` contains the
   pinned selector and a null recipe. Never copy arbitrary source titles,
   comments, descriptions, source text, owner binding fields, parameter values,
   external route, private graph, native read cache or runtime binaries. Even
   these minimized descriptors are fictional; an operational redistribution
   would need exact rights review of identifiers and content.
5. Sort selectors, rows and archive paths. Serialize compact canonical ASCII
   JSON, with fixed ZIP timestamp (1980-01-01), regular-file metadata and
   ZIP_STORED only. Manifest includes scope, subject, policy, issue date, source
   pins, exact member size and SHA-256, effective expiry (minimum of policy,
   rights and publication expiry), and non-activation flags. Archive paths are
   generated as `recipes/<pack_id>/<version>/<recipe>.json`; the only other
   member is `manifest.json`. SHA-256 is byte integrity, not a signature,
   author identity, truth assertion, publication or legal permission.
6. Validation re-resolves all current scoped policy, rights, source and publication
   data. Reconstruct the allowed canonical archive from source, using the
   original issue date if not in the future. Recheck both digests, exact member
   set and bytes, and exact canonical ZIP bytes. Reject traversal, path aliases,
   unknown members, duplicate names, symlinks, directories, compression,
   encryption, noncanonical headers, trailing bytes and malformed archives.
   There is no extraction, even for a valid archive.

Limits: up to 16 selectors, 17 ZIP members, 64 KiB per member and 384 KiB
archive; 512 KiB base64; additional JSON depth/node/size bounds. Cache handle
sets have a bounded size defined in the contract. Same inputs and independently
resolved fixture values yield identical bytes. A change of pin, policy,
rights, expiry, availability or projected bytes does not silently upgrade an
old bundle; it requires a new review/export. A physically offline caller can
validate using an explicitly obtained current, scoped, trustworthy local
policy/source snapshot; no snapshot or stale/unavailable inputs fail closed.
P023 does not claim to detect revocation while disconnected from the authority.

## Cache ownership and scope

Only a caller-supplied exact set of already known opaque cache IDs can be
planned. The independent cache-inventory port checks scope and subject, returns
exact matching records and a canonical inventory digest. Unknown or
other-scope handles block indistinguishably. Invalidate expired entries,
stale policy, changed/denied rights, withdrawn availability and inconsistent
source pins. A missing/unqualified dependency blocks rather than granting
access. Return only allowed input handles and the old/new inventory digests;
no other-scope counts, IDs, source contents or denial details. No file
deletion or actual state change occurs. A dedicated caller-owned fixture
cache test applies a compare-and-swap using the entire selected inventory
fingerprint; repeated application against the changed inventory fails. This
operation checks metadata and source/rights, not stored archive bytes:
the caller must use `validate_bundle` before reading/using cached bytes.

## Proposed integration ports

These are local fixture contracts, not imports or owner-approved adapters.
The common query contains scope, subject, as_of, current policy,
workstream version, operation, purpose, payload_digest, simulation_only
and a selector or requested cache handle set as appropriate. The response
must bind to the exact canonical SHA-256 of that query, echo scope, subject
and version, explicitly allow the scoped query, remain simulation-only,
and carry the purpose-specific data in the closed shape in the contract.
No echo alone constitutes authority; the injected fixture independently
looks up the identity and records, checks permissions and selects data.
A real adapter needs independent authentication and owner qualification;
P023 has no such facility.

| Port | Proposed purpose | Required response data |
|---|---|---|
| fixture-authority | authority/time | current policy and as_of |
| P009 | policy / rights | policy and expiry / exact selector, rights, policy, expiry, export and cache permission |
| P010 | publication availability | exact selector, availability, expiry |
| P015 | integrity provenance | exact selector, both frozen SHA-256 pins, integrity-only marker |
| P001 | registry bytes | exact selector, pack_text, bindings_text, candidate-only marker |
| cache-inventory | dedicated scoped inventory | exact records and inventory digest |

The fixture contract intentionally has no native owner operation. Candidate
capability IDs, file-byte evidence pins, observed source versions and unresolved
adoption/permission are listed in `contract.json`. The ecosystem planner and
binding contract retain design-reference status; a descriptor relation is not
a native cross-Universe link. No .kxcap, OS release, Kristal content, ML6 graph
or Wormhole route is produced. Unsupported native or non-simulation requests
are rejected or blocked. Future staged integration must review the exact
contracts, pin/admission rules, signature and revocation strategy, and
owner-approved permission and separate effect receipts.

## Reproduction

From the unchanged ecosystem checkpoint repository root with Python 3.11+
and the existing pinned jsonschema dependency, run:

```sh
python -m unittest discover -s workstreams/platform/offline-distribution/tests -v
python -m unittest discover -s tests -v
python -m orkestra validate
node --test tests/launchpad.test.js
python tools/check_workstream_contract.py workstreams/platform/offline-distribution/fixtures/request-build_export_plan.json workstreams/platform/offline-distribution/fixtures/result-build_export_plan.json
```

Use the same shared checker for all pairs listed in `contract.json`.
The checker validates envelopes only; the module suite validates business logic.
The module imports standard-library base64, io and zipfile solely for strict
in-memory archive processing. I003 must explicitly review these imports before
admission, along with the changed candidate bytes; no shared allowlist was changed.
