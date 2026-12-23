# Composition, preflight and lifecycle

## Inputs and outputs

A composition request uses [composition-request.schema.json](../schemas/composition-request.schema.json): one candidate Universe key, simulation mode, organization/territory/language values, a nonempty selection of uniquely aliased pack revisions pinned by SHA-256, each with recipe ID, and a default selection. No implicit latest resolution, no ambient active Universe. The same model may appear more than once when explicitly selected using different aliases. Combining recipes does not automatically deduplicate them.

The preview returns:
- format orkestra.composition-preview/1.0, native_importable=false, candidate_only=true, simulation_only=true;
- requested Universe key and parameters;
- exact selected path, pack/version/digest and recipe;
- candidate world keys constructed as Universe--alias--local; unique within plan, length <= 120; owners still check actual globally unique keys and supported lengths;
- role, dossier and scenario references scoped to model and exact pack;
- explicit candidate topology, one default world, review requirements;
- preview_sha256 from canonical sorted JSON serialization excluding the fingerprint field. It is specific to this offline preview, not a signature, Kristal canonicalization, or security grant.

Check input [composition.json](../examples/composition.json). It intentionally demonstrates different recipe components in a single fictional integration Universe. A person's separate private Universe would remain separately deployed; never collapse it into a municipal live Universe just to read a public notice.

### Determinism and collision handling

Use resolved pack bytes, explicit scope, alias and local IDs. Deterministic sorting protects against order-only changes to selections and recipe topology. No content substitution, implicit copy, "latest", key reuse, or identifier inference. Reject invalid references, unknown defaults, bad digest, duplicate aliases/keys/relations, cycle in depends_on, path mismatch. If a composite key collides with a known live World, the native owner's preflight must refuse or explicitly allocate a new key; CLI cannot discover live state.

## Future compiler and qualification sequence

```text
DESIGN -> VALIDATE -> PREVIEW -> REVIEW INTENT
       -> OWNER-QUALIFIED NATIVE CONVERSION -> HOST PREFLIGHT
       -> APPROVED BUILD (exact seeds) -> READY release set
       -> EXPLICIT ATOMIC PROMOTION -> RUN
```

The existing Worlds contracts kx-universe-pack/v1 and kx-world-pack/v1 remain unmodified. The compiler must first resolve native bindings and host scenario schema, source/seed versions, deterministic checksums, real role/persona and permission policies, locales, external authority activation plan, workload estimates and cycle/lifecycle conflicts. Emit portable nested universe.yaml + worlds/<seed>/world.yaml and adopted payloads only after owner-approved conversion. Native preflight verifies current catalog, installed host integrations, versioned inputs and deployment context. No compiler implemented here; do not relabel OrKestra JSON as a native pack.

Preconditions for real instance adoption: fictional state removed; approved actual owners and policies; scenario data reviewed for licenses and privacy; no simulated decisions, credentials, votes, EkoH scores or fake mandates promoted; exact external Kristal/runtime reference accepted by its owner. World builds through native owner; existing exact releases may be reused by its rules; fresh releases ready first; an approved promotion is atomic across its release set. Browser selection or discovery cannot trigger these transitions. No automatic refresh of installed keys. No external activation piggyback.

## Reuse versus fork

- Reuse a design reference if nothing changes; instance identities and tenant data stay distinct.
- Fork a design when model behavior changes; maintain lineage to exact prior revision, new stable version/name under owner policy.
- Subscribe/follow a permitted publication reference for current information; do not copy business tables.
- Live World fork/restore belongs to native owner. Honor private non-clonable rows and owner-specific lifecycle limits, backups and approval.
- A design upgrade is a three-way reviewed diff (old base, adapted local version, new base). Reconcile model parameters and dependencies; conflicts require local owner choice. Never reset live state from a model update. Source-only changes may create a new reference/dossier revision independently.

## Materialization budget

The library can contain many blueprints with near-zero compute per non-instantiated design. Estimate storage, migration time, indexes, worker quotas and review effort per requested composition before owner builds. Use content-addressed cache for read-only artifacts, quotas, authorized queues, backpressure and idempotent requests. Keep candidate artifacts lightweight. Do not imply infinite live capacity.

## Multi-context assembly (ecosystem edition)

The original preview generates one candidate Universe from selected local recipes. The new assembly request pins each scope independently and binds owner capabilities via an immutable sidecar; it never upgrades a World or grants cross-context access. See [doc 16](16-capability-binding-contract.md) for the closed request and status semantics. Owner-native lifecycle remains with Worlds/Manager/Capsule Manager/platform; independent release evidence is mandatory.
