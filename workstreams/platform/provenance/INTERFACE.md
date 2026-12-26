# P015 — Assembly provenance and exact owner locators

**Local draft 0.1.0, revised candidate.** This module owns only local assembly/build provenance and reference checking. It is not an owner registry, source custody service, semantic authority, signature verifier, qualification ledger, native resolver or execution engine.

## Invocation and local state

`module.run(request: dict, ports: Mapping[str, Callable[[dict], dict]]) -> dict` accepts the frozen workstream envelope and the closed per-operation payload/result schemas in `contract.json`. Call from reviewed integration code with injected ports; neither the request nor the catalogue is an authorization token. No state is persisted. The catalogue is read from its fixed repository-relative location and verified against its frozen raw SHA-256 before resolution. No source archive is fetched, discovered, extracted or evaluated by the module. The archive verification mode reads one exact regular, unencrypted ZIP entry in memory and returns no bytes.

Every result echoes valid operation/request ID, always has `simulation_only: true` and `native_effect: false`, and has empty `data` on non-success. Invalid input is rejected, unavailable/denied prerequisites are blocked, and unexpected errors are sanitized. Local success means only the specific operation below was performed.

## Operations

All examples below abbreviate the payload portion of an envelope; complete requests/results are in `fixtures/`. The example scopes are fictional. The catalogue locators refer to the supplied documentary source capture, not live objects.

| Operation | Input | Local result | Evidence scope |
|---|---|---|---|
| `resolve_ref` | scope; exact reference (owner capability ID, locator, capture-date version, SHA-256, scope); expected_digest; optional verification | reference and evidence_level | exact catalogue member pointer, or exact archive and member bytes |
| `verify_digest` | scope, content, expected_digest; optional encoding | digest, integrity_only=true | SHA-256 of exact supplied bytes |
| `trace_origin` | scope, target, nodes (id, scope, kind, digest, parents) | ordered trace (id/kind/digest), integrity_only=true, evidence_level | authorized fictional graph and declared digest shape only |

### resolve_ref — design resolution versus actual byte verification

`fixtures/request-resolve_ref.json` resolves the C0 authority-map member with catalogue capture date `2026-12-23`, exact capability ID, owned member locator and digest; the result is `pinned-catalogue-member-reference-only`. The optional `verification: "catalogue_reference"` is the default for compatibility with the checkpoint. It does not assert that source bytes were fetched or checked during the invocation.

`fixtures/request-resolve_ref-archive.json` requests `verification: "archive_member"`. After scope/payload authorization and a successful exact catalogue match, the module calls the separately injected `fixture-archive` port. It compares returned scope, contract version, reference, archive basename, declared archive digest and request digest, decodes canonical base64, computes the archive SHA-256 from bytes, and compares it to the exact frozen catalogue archive pin. It then selects the one exact member (no filesystem extraction), checks regular-file type, encryption flag and size, reads bounded bytes, and computes the member SHA-256. Only then does it return `verified-pinned-archive-member-bytes`. It never returns the archive or member content. Missing port or unauthenticated acknowledgement blocks; a wrong archive/member digest rejects.

The **capture date is not an owner contract version**. Known catalogue matches are design references; a pointer is not a grant. Native runtime object locators, semantic IDs, receipts and signature profiles are not interpreted by this operation.

### verify_digest

`fixtures/request-verify_digest.json`: payload scope `fictional-school`, content `fictional source`, expected digest `3e091e0b943d7e5c4b0357a384068e7357da5153f277d4d556d7ef67161f9358`. Returns that digest and `integrity_only: true`. Encoding defaults to exact UTF-8 (no Unicode normalization or line-ending conversion); use `encoding: "base64"` for arbitrary bytes including empty binary content. Canonical base64 is required. Tampering or malformed encoding rejects. A matching digest establishes byte identity with the expected digest, not source authenticity, truth or admission.

### trace_origin

`fixtures/request-trace_origin.json` includes source node `a` and assembly node `b` whose parent is `a`; target `b` yields [a, b] in that order. Kinds are closed to source, semantic, assembly, release, qualification. These are classifications of **declared** evidence, not endorsed states. The revised result adds `evidence_level: "declared-digests-and-graph-only"` to prevent confusing graph validation with content verification. The retained `integrity_only: true` field means the output cannot establish authority/truth; it does not assert node bytes were verified.

The traversal uses iterative DFS with stable parent order. It ignores unrelated nodes outside the target ancestry, filters foreign-scope nodes before building the visible graph, rejects duplicate visible node IDs and reachable cycles, and blocks entirely if a target or reachable parent is absent/foreign. It never returns a partial ancestry, private foreign ID, foreign count, raw proof or claim value. Only the exact complete payload acknowledged by the injected scope policy is eligible for trace; a caller-supplied scope label alone is insufficient. Source provenance, epistemic/semantic evidence, computational assembly/build provenance, publication/release and independent qualification stay separate. An evidence node of kind qualification is not a qualification receipt.

## Ports, denial semantics and bounds

There are no P-workstream dependency ports. Both ports below are controlled test/integration doubles, never native interfaces.

- `fixture-authority` (required for all three operations): request includes local operation, scope, version and fingerprint of the complete local JSON payload, simulation_only=true. Response must acknowledge exact scope/version/fingerprint, simulation_only=true and allowed=true. Denied responses are blocked before any reference lookup. The digest is stable local JSON, not JCS or a signature. The integration owner must supply a real reviewed policy adapter later; the test grant double merely exercises the code path.
- `fixture-archive` (required only for archive_member): exact request and response shapes are in contract.json. The trusted test caller may retrieve the selected archive from the supplied SmartDump and return canonical base64. P015 treats those bytes as untrusted and verifies both frozen pins itself. No endpoint, credential, arbitrary path or production connector.

The same explicit policy denial is emitted for present and absent pointers, with no data. After a scoped policy acknowledgement, an absent local catalogue pointer is `reference-missing`; a missing/foreign trace target or parent or wrong reference scope is `reference-unavailable`, indistinguishable to avoid an existence oracle. Version mismatches are explicit only for an already located authorized catalogue owner. Port errors do not expose exception details. The result preserves correlation but contains none of the denied locator or evidence bytes.

Limits: 1 MB request UTF-8 JSON; 512 KiB digest content; 32 MiB raw archive, up to 30,000 archive entries, 2 MiB selected member; 1,000 graph nodes, 1,000 unique parents/node; bounded identifier and digest shapes. This is a local test budget, not production adversarial isolation. Full production ingress must additionally enforce JSON duplicate-key/size limits before parsing, authenticating principals, grant expiry/revocation and reviewed resource budgets.

## Owner and integration boundaries

- C0 owns the architectural and contract registry; P015 reads the pinned design reference, never creates a second owner map.
- Médiathèque owns actual source, snapshot, representation and custody receipts; a P015 digest is not its receipt. Kristal owns semantic authority/provenance and its canonicalization profiles; P015 does not implement native epistemic validation.
- IK profiles apply only to explicitly adopted sender/receiver pairs; no OrKestra profile adoption is demonstrated by the captured Konnaxion–Orgo lock. P015's local JSON fingerprint is not IK JCS.
- kOA-Audit owns private audit observation and independent qualification evidence, not P015's synthetic graphs. No findings are disclosed or turned into certification.

The code uses no sibling imports and does not alter the original core planner or schemas. The existing reference-only request and result are retained; verify_digest extends content encoding; trace_origin adds an explicit evidence-level field and deterministic parent ordering. The new fixture-archive port is conditional only. The I003 static guard currently permits a narrow list of imports and will reject `base64`, `io`, and `zipfile`; propose explicit review/allowlisting of these standard-library modules for this workstream (bounded in-memory reading, never extract or execute). Do not modify or bypass the shared guard in this branch. The reviewed-module manifest will deliberately reject revised bytes until the maintainer approves the new digest and reviewed contract. Existing callers of the trace result need to confirm the additional field. No native qualification or permissions are asserted.

## Reproduction

From repository root:

```sh
python -m unittest discover -s workstreams/platform/provenance/tests -v
# Also exercise all five exact source archives and eight selected member files:
ORK_P015_SMARTDUMP=/absolute/path/to/expanded-smartdump.zip python -m unittest discover -s workstreams/platform/provenance/tests -v
python tools/check_workstream_contract.py workstreams/platform/provenance/fixtures/request-resolve_ref.json workstreams/platform/provenance/fixtures/result-resolve_ref.json
python -m unittest discover -s tests -v
python -m orkestra validate
```

Without the separately supplied SmartDump, the one exact-source test skips by design; synthetic archive tests still run. The archive fixture's successful evidence-level result requires those actual supplied source bytes, not a fabricated source document. All test archive/graph content is fictional except the explicitly labelled pinned documentary snapshot verification.
