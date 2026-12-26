# P002 — Recipe discovery and owner resolver hints

Draft 0.1.0, ecosystem edition 3. Local fixture implementation; no owner-admitted profile, actual deployment, navigation or effects.

## Purpose and processing order

Discovery owns a faceted index of locally admitted **recipe design projections** (one row per recipe/model/version, independently scoped). It does not own the C0 portfolio, native World catalogues, knowledge federation, identity, policy, routes or surfaces. A functional role label is a facet, not an entitlement. A local recipe is not a WorldRelease.

1. Validate the closed frozen workstream envelope and operation payload, with bounded plain JSON.
2. Verify the immutable upstream and ecosystem catalogue file hashes. Request the current **fictional** principal/scope/operation projection through the injected P001 port, bound to request ID, payload digest, port version and both frozen catalogue pins. Require independent fixture permission and non-revocation.
3. Discard wrong-scope, wrong-subject, denied or revoked rows before validating visible row metadata, counting, ranking, indexing or calling other ports. Reject conflicting visible identities, projection hashes, unknown capability IDs and wrong evidence locators/digests. Never accept request-supplied recipe rows or claimed grants.
4. Synchronize the caller-owned in-memory fixture index for this scope/subject. Update postings for added, changed and removed rows; abandon previous visible rows on denied or failed reads. Validate returned postings against the minimized fresh projection before use. The cache is never an authority or a stale fallback.
5. Apply exact role, context and capability filters using postings. When a locale is explicitly requested, require the P024 fixture adapter for each selected authorized row. Rank exact stable ID (100), exact local model/recipe ID (80), exact facet (60), exact label (40), weak label (20), weak facet (10); blank query enumerates permitted rows (0). Sort ties by stable ID. Count only permitted, filtered matches, even when limit truncates output.
6. For returned rows only, request optional **reference-only** hints through the declared owner ports. An absent/invalid/mismatched/denied result stays unresolved; explicit permitted unavailable/unsupported responses are distinct. Never return a native destination, URL, receipt, actual availability or qualification. A translation never changes stable identity, permissions or source pins.

The index identifier is `pack_id@version/recipe_id/model_id`; exact pack and bindings byte digests remain separate. Distinct scopes and subjects never share authorization. P001 provides a closed, already-minimized projection (no owner private labels or original native records). The module validates the projection digest, stable identifier, catalogue member references and consistency of visible immutable pack revisions. **P001/integration retains authoritative verification of the actual pack and binding bytes and local admission ledger.** No contributor-supplied code or raw pack content is executed. The fictional fixture data uses current starter design byte hashes and explicitly synthetic artifact digests, not native admission.

## Operations and examples

All examples are executable, fictional request/result pairs under `fixtures/`. The frozen request fields are `format=orkestra.workstream-request/1.0`, `workstream=discovery`, `operation`, `request_id`, `simulation_only=true`, `payload`. Result fields preserve correlation and include `status`, `issues`, `data`, `simulation_only=true`, `native_effect=false`. Any blocked/rejected/error operation carries empty data and a non-identifying issue. `native_qualification=blocked` is present on successful local results; it does not change to ready even when a hint is returned.

### build_index

Request payload:

```json
{"scope":"fictional-workshop","subject":"fictional-reader"}
```

Result in `result-build_index.json`: five visible rows, role/context/capability facet count maps and native qualification blocked. The `index` rows contain only local recipe/model design identifiers, allowed labels/facets and immutable pack/binding pins. There are no owner paths, denied row counts, previous-generation counts or native targets in the output. The current fixture contains an intentionally out-of-scope decoy that is excluded.

### query_models

Request payload:

```json
{
  "scope":"fictional-workshop",
  "subject":"fictional-reader",
  "query":"starter-civic@0.1.0/municipal-mobility/citizen-communications",
  "filters":{"roles":null,"contexts":null,"capabilities":null},
  "locale":null,
  "limit":50
}
```

Result in `result-query_models.json`: `count=2`, `truncated=false`; first match exact ID (100, reason exact-id), second weak label (20, reason weak-label). The returned owner hints carry capability ID and one of unresolved, unavailable, unsupported or fixture-reference-only; destination and live_available are null, native qualification blocked. Role/context/capability filters are exact facet values or null. Text search spans labels, identifiers and facets. The result cap is 50, with an exact authorized total; no cursor/pagination protocol is proposed in this version.

### explain_match

Request payload:

```json
{
  "scope":"fictional-workshop",
  "subject":"fictional-reader",
  "query":"starter-civic@0.1.0/municipal-mobility/citizen-communications",
  "filters":{"roles":null,"contexts":null,"capabilities":null},
  "locale":null,
  "target_id":"starter-civic@0.1.0/municipal-mobility/citizen-communications"
}
```

Result in `result-explain_match.json`: a single `match` with exact-ID score/reasons and minimized owner hints. A denied, out-of-scope, non-matching or unknown target yields the same `match:null`; the response does not confirm existence. This is an explanation of transparent local ranking, not a truth or authority verdict.

## Injected ports (proposed, not adopted)

Every call is a closed JSON fixture-only request/response with exact scope, subject, correlation, protocol version and operation context. The complete schemas are in `contract.json`. No endpoints are inferred. A test double must be independently selected by the caller, never taken from request data.

| Port | Required | Exact boundary |
|---|---|---|
| P001 | All operations | Proposed `read_snapshot` projection interface using the request's operation name, payload hash, both frozen catalogue pins; response echoes the request and supplies allowed/revoked, generation and row projections. Local admission is explicitly simulated; visible rows provide stable IDs, exact pack and binding byte pins, capability evidence and projection digest. |
| index-store | All operations | Caller injects `FixtureIndexStore()` or reviewed equivalent. Sync replaces the visibility view using incremental posting updates; generation highwater rejects stale or changed same-generation snapshots, and a conflicting visible immutable revision quarantines the generation. Purge removes cached labels/postings. State is bounded to 32 scope/subject pairs and does not outlive the process. |
| P024 | Explicit locale only, on selected rows | Proposed adapter around `resolve_locale`. Exact recipe/model/source pins and scope/subject are echoed, with independent permission, no authority change, no native effect, exact coverage or explicit missing. Missing coverage uses the already permitted local source label; missing/denied/mismatched dependency blocks the requested localization operation. No fallback locale requested in this draft. |
| owner:<capability_id> | Optional, selected rows only | Five exact declared catalogue IDs. Request includes exact visible recipe model, version, pack/bindings pins, catalogue digest, evidence file locator/digest, reference-only mode and scoped principal. Valid responses contain an explicit state, independent fixture authorization and no native effect. No record payload or destination is accepted. |

### Owner review matrix

- `koa-digital-ecosystem.owner-contract-map`: use C0's authority map and coordination evidence only; no local replacement or deployment catalogue.
- `koa-wormhole.context-navigation`: the owner must resolve and recheck the admitted destination and preserve the return point; P002 neither opens nor navigates.
- `konnaxion-universe-worlds-manager.world-review`: separate owner-local preview, explicit confirmed Load Universe and activation; P002 never loads a World.
- `kristal-manager.federation-registry`: private pinned generation and owner-local policy; no federation mirror, private counts or copied canon.
- `koali-spaces.host-surfaces`: owner controls route admission, host surface lifecycle and activation. The observed route-contribution schema belongs to the reference contract set 1.0.0; it is not a P002 resolver contract.

Contract records all frozen evidence locators and bytes, plus relevant observed owner instructions. No matching adopted P002 reference-resolver profile is evidenced, so its native version/digest are null. The related Koali Spaces artifact contract has its actual version/digest recorded separately. Permission must be revalidated separately by each owner on use.

## I003 compatibility and staged integration

Frozen shared request/result schemas and ecosystem planner remain unchanged; the earlier P002 payload which accepted caller-supplied rows is incompatible. Review and version a facade instead of silently changing shared interfaces. P001 candidate's `list_revisions` and `resolve_revision` describe candidate records and exact bytes, not an independently authorized local-admission projection. I003 must construct/validate that projection with correct subject policy, stable model/recipe IDs, visibility-minimized facets, exact pack and binding version/hash checks, immutable revision registry and monotonic policy/content generation; it must not turn all candidate records into admitted recipes. P024 candidate `resolve_locale` takes exact source, locale, fallback and records, with P015/P009 dependencies; I003 must map to that actual operation and bind its result to this row, only after appropriate policy proof. P009 is unresolved; this branch does not import, implement or bypass it.

No sibling code is loaded, even when supplied as a review candidate. The fixture ports are **proposals** for I003 to reconcile. I004/I005 still require owner-approved exact native contract/version/digest, policy, qualification and independently verified scoped access. No IK profile inferred; DaaT external only and no connection declared. The assembly planner can consume an explicitly chosen recipe with exact source pins as a *separate* local design request; discovery never triggers it or an owner handoff automatically.

## Running

From repository root, Python 3.11+ and the existing `jsonschema` dependency:

```sh
python -m unittest discover -s workstreams/platform/discovery/tests -v
python -m unittest discover -s tests -v
python -m orkestra validate
node --test tests/launchpad.test.js
python tools/check_workstream_contract.py workstreams/platform/discovery/fixtures/request-query_models.json workstreams/platform/discovery/fixtures/result-query_models.json
```

Tests load only this reviewed module directly by path. For envelope fixture replay, pair each `request-*.json` with the corresponding `result-*.json`; `scenarios.json` defines the synthetic port setup. The test module also replays each pair through real code. The envelope tool alone does not execute the module. See `REVIEW.md` and `evidence/` for actual results and limitations.
