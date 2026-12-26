# P006 — Owner-native candidate packaging

Version 0.1.0, isolated review candidate. The proposed artifact format is
`orkestra.native-candidate/0.2`: a closed, deterministic JSON field projection
with an explicit provenance trail, **not** a native Universe Pack, World Pack,
scenario, receipt, import directory, or file that can be passed to a loader.

## Operations

| Operation | Local result |
| --- | --- |
| compile_candidate | ok when a fictional conversion review artifact can be assembled; candidate hash, frozen-plan pin, known manifest field subset, source references, and blocked preflight |
| native_preflight_report | blocked even when the projection checks pass; reports the same candidate hash and exact classes of missing native prerequisites; no candidate payload |

Both consume the closed request schema in contract.json. The complete executable
examples are `fixtures/request-compile_candidate.json` and
`fixtures/request-native_preflight_report.json`, paired with the corresponding
`result-*.json`. Both request payloads have classification=fictional, the exact
observed owner format pin, one P004 compose payload, its expected plan SHA-256,
and one or more P019 compile_rehearsal payloads plus their expected plan digests.
The fixture contains the W001 role laboratory, with a rehearsal for its original
scenario and two unconverted scenario references. No scenario is emitted.

A compact example of the returned preflight fields (excerpt; actual result is
the frozen result envelope plus the complete closed data object):

```json
{
  "classification": "fictional",
  "manifest_subset_validation": "passed-local-projection-only",
  "native_schema_validation": "not-qualified",
  "native_handoff": "blocked",
  "native_importable": false,
  "import_performed": false
}
```

## Procedure and invariants

1. Validate the frozen request envelope and closed local payload; bound size,
   depth, nodes, context count and scenario review requests. Reject unsupported
   fields. Require exact observed nested-v3 / engine 0.3.7 / pack v1 and file pins.
2. Require an explicitly configured fixture policy for the entire scope,
   subject, operation, correlation and exact payload hash before reading any
   predecessor. Recheck before returning metadata; denial returns no data.
3. Invoke P004 through an injected port with its installed compose contract.
   Check the exact result schema, correlation and plan fingerprint. Scope,
   subject, selected pins, edges and parameter schema pins must correspond.
   Reconstruct the composition preview independently with the reference core
   and installed immutable pack/binding bytes. Never import the sibling.
4. Resolve each cited owner catalogue reference through P015 using its exact
   installed resolve_ref contract, capture date and file-byte digest. Do not
   confuse a successful local reference resolution with a native permission.
5. Invoke P019 for explicitly selected rehearsal references. Match scope,
   subject, recipe, pack/binding, model, scenario and workflow pins plus mapping
   and ABI; verify the exact plan digest. Keep only hashes and statuses in the
   candidate. Unconverted scenarios are explicitly reported; fixture rehearsal
   data is never copied into a native scenario.
6. Generate deterministic in-memory field projections, with a private candidate
   visibility constraint, exact default and source-derived World identity/title.
   No native seed version is assigned; no YAML, scenario JSON, owner paths,
   registry entry, relations, subscriptions, credentials, public visibility,
   load request, or activation is produced. Run the closed local projection
   schema; native preflight remains blocked. Output digest is canonical local
   JSON SHA-256, not a signature or native checksum.

No state or filesystem writes are made by run(). The only callable ports are the
explicit dependency and policy names. No dynamic imports of contributor code,
owner services or side effects. The fixture-only policy response is not a
credential, grant or an owner acceptance receipt. Integration must control
callable injection and preserve denial, scope and revocation boundaries.

## Dependency proposals and evidence

| Port | Exact installed operation | Scope / mode |
| --- | --- | --- |
| P004 | composer / compose | One scoped candidate composition; exact predecessor contract and module pins |
| P015 | provenance / resolve_ref | Catalogue reference only, exact scoped source identity and digest |
| P019 | workflow-bridge / compile_rehearsal | Selected design scenario, explicit local fixture only |
| policy-fixture | P006 proposed check | Echo scope, subject, operation, request id, payload digest, simulation_only; allowed=true, revoked=false, fixture_only=true |

The P004, P015, P019 request and result payload schemas, paths, version, raw
contract and module digests are recorded in contract.json; their frozen
workstream envelope is used directly. Child correlation IDs are deterministic
hashes of the parent ID and dependency payload; they do not constitute an
idempotency key for actual external effects. Fixtures reproduce the P004 shape
using the shared reference assembly and the exact local W001 pack/binding pins;
the P019 response is the installed fictional rehearsal fixture. Tests do not
execute or import any predecessor module. The P015 double returns the exact
catalogue reference only.

## Owner contract boundary

Konnaxion-Worlds has observed `kx-universe-pack/v1`, `kx-world-pack/v1`,
nested layout and versioned parser rules. Its actual owner parser requires a
semver seed version, native scenario schema header and at least one scenario
with valid unique keys. The supplied capture has parser code and examples,
not a standalone adopted P006 manifest JSON Schema. The local closed field
subset is derived from those observations; it does not assert full native
schema conformance. Exact parser and documentation hashes are in contract.json.

The Manager reviews/loads only under its owner control; the Capsule Manager
has its own lifecycle controls. The IK profile index contains owner profiles
but supplies no adopted OrKestra P006 profile. Orgo-Worlds rehearsal material
and the proposed server-side bridge do not confer actual operational identity
or task authority. No native approved adapter exists in the frozen catalogue.
The five exact capability IDs, owner evidence, observed version pins where
applicable, permission prerequisites and unresolved adoption are recorded in
contract.json.

I003 must review the expanded P006 payload (not backward compatible with the
old scope/world-list proposal), the selected P004/P015/P019 envelope shapes,
policy port and status=blocked report data, and design the reviewed fixture
facade. I004 must obtain actual scenario/manifest schema versions, exact
supported native interfaces, owner acceptance and authorization, resource and
collision checks, independently qualified tests and receipts. No owner
contract, role grant, version pin, rehearsal, or local test promotes a fixture.

## Reproduce

From repository root, Python 3.11+ with the existing requirements:
`python -m unittest discover -s workstreams/platform/native-compiler/tests -v`.
On Windows set PYTHONUTF8=1; PYTHONDONTWRITEBYTECODE=1 avoids untracked bytecode.
For each request/result fixture run
`python tools/check_workstream_contract.py REQUEST RESULT`.
