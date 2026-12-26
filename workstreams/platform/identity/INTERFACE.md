# P008 — Scoped identity binding resolution

**Local revision candidate, draft 0.1.0.** This module is a scoped identity-reference planner, not an IdP, account directory, grant store, authenticator, authorization server, role administration surface or owner adapter. It has no persistent state or ambient principal. It never provisions accounts, changes roles, links identities, navigates a host route or calls any network service.

## Local envelope and operations

From the repository root, invoke `module.run(request: dict, ports: Mapping[str, Callable[[dict], dict]]) -> dict` through reviewed integration dispatch. The shared `orkestra.workstream-request/1.0` and `orkestra.workstream-result/1.0` envelopes remain unchanged. The exact closed payload contracts and the four port contracts are in `contract.json`. Caller identifiers only describe the requested scope; they are not proof of authority.

Every operation requires the exact organization/context `scope`, opaque local `subject` reference, target `owner` capability ID, mapping `version`, and documentary `source_version` (capture date). Role-oriented operations also require an exact functional `role` ID. The role is not an authorization claim. No fallback by name, email, label, language, context hierarchy, common IdP or shared provider.

All examples are explicitly fictional. The following are payloads and successful data excerpts from the complete request/result pairs under `fixtures/`. The envelope always correlates the operation and valid request ID, and sets `simulation_only=true`, `native_effect=false`. All successes additionally include `authority_granted=false`, `native_handoff_state="blocked"`, `native_qualification="unresolved"`.

### resolve_context

Input:

```json
{"scope":"fictional-org-a","subject":"fictional-reader","owner":"orgo.operational-work","version":"0.1.0","source_version":"2026-12-23","role":"editor"}
```

Result excerpt:

```json
{"scope":"fictional-org-a","owner":"orgo.operational-work","account_ref":"fictional-orgo-a-account","proposal":{"affiliation_ref":"fictional-a-team","functional_role":"editor","native_role_proposal":"fictional-orgo-a-editor"}}
```

A single mapping must be both policy-visible and owner-local. Zero or multiple matching proposals block with identical safe issue text. A second organization has an independent account and a reviewer mapping, not an inherited editor role.

### list_affiliations

Input:

```json
{"scope":"fictional-org-a","subject":"fictional-reader","owner":"orgo.operational-work","version":"0.1.0","source_version":"2026-12-23"}
```

Result excerpt:

```json
{"scope":"fictional-org-a","owner":"orgo.operational-work","affiliations":[{"affiliation_ref":"fictional-a-board"},{"affiliation_ref":"fictional-a-team"}]}
```

This is a single owner and single scope read projection, not a cross-organization affiliation inventory. It returns only explicitly permitted active references, sorted by reference. No account ID, native role labels, hidden records, hidden counts, totals, pagination tokens or suppressed-item explanations are returned. Empty and entirely hidden authorized projections have the same empty list; a denied scope returns the generic blocked result and empty data.

### explain_role

Input:

```json
{"scope":"fictional-org-a","subject":"fictional-reader","owner":"orgo.operational-work","version":"0.1.0","source_version":"2026-12-23","role":"editor"}
```

Result excerpt:

```json
{"scope":"fictional-org-a","owner":"orgo.operational-work","proposal":{"affiliation_ref":"fictional-a-team","functional_role":"editor","native_role_proposal":"fictional-orgo-a-editor"},"explanation":"owner-local-mapping-proposal-only"}
```

The explanation covers only the authorized mapping and never includes account binding details. Missing, denied, hidden, revoked and ambiguous role mappings have the same generic identity-unavailable issue with no data. No reason codes from owner policy, raw port errors or hidden affiliation metadata are copied.

## Algorithm and invariants

1. Bound JSON size, depth, width, and scalar types before serialization; validate the frozen envelope and operation schema. Reject undeclared fields, native-mode requests and caller-supplied time, grants, credentials or account references.
2. Resolve the fixture clock and scoped policy independently of request authority. Bind every port response to the exact scope, owner, subject, operation, role (where applicable), mapping version, capture date and request ID. Require explicit allow, not revoked, not ambiguous, a bound account reference and a fresh interval of at most 60 seconds. This is a synthetic local rehearsal constraint, not an adopted Konfid wire protocol.
3. Read and hash the frozen reference indexes. Call P015's existing `resolve_ref` interface for every catalogue evidence member of Konfid and the requested owner, with the precise capture-date version, source digest and scope. Require exact matching envelope, correlation, reference and documentary evidence level. Source integrity never establishes authorization or fact.
4. Call the independent owner-account fixture for the exact binding. Deny/revoke/ambiguity and mismatched account fail closed. Consider only the same scope, subject, owner, account and policy-approved affiliation references. Ignore unrelated rows before interpreting their private fields. Visible current records must meet their exact schema and mapping version. Duplicate affiliation records or duplicate functional-role rows fail closed; the owner's explicit denial overrides role intent.
5. Re-evaluate policy and clock at the output boundary. Revoked, expired, ambiguous, chronologically inconsistent or changed account/affiliation set blocks. No cache survives an invocation. For role operations require exactly one owner-local allowed mapping. Output only the operation's allowlisted fields. An authorized list is sorted for deterministic replay.
6. All non-success envelope data is empty. Missing ports return dependency-unavailable; missing/mismatched documentary references return source-unresolved; policy, account and role denial/absence share identity-unavailable. Malformed caller input is rejected; unexpected local errors are sanitized. No real owner receipt or success is returned.

The local module does not guarantee a production atomic authorization interval; a native owner PEP must independently authenticate and recheck current policy at its own read/effect boundary. Test clocks, acknowledgments and local policy flags are not assertions or credentials. Caller-supplied correlation is echoed in the envelope, not interpreted as authentication.

## Proposed integration ports

| Port | Input and output expectations | Ownership |
|---|---|---|
| P015 | Existing frozen workstream envelope: `resolve_ref`, scoped exact catalogue reference, expected digest and `verification=catalogue_reference`. Exact successful correlation and `pinned-catalogue-member-reference-only` data required. | P015 resolves provenance; does not authenticate or grant a role. |
| fixture-clock | Exact query binding; fixture-only response, integer synthetic time in seconds. Called at entry and before output. | Trusted integration/test configuration; no request time or network. |
| fixture-policy | Exact query binding; allow/revoke/ambiguity, account ref, issued/expires times, permitted affiliation refs. Called before and after owner read. | Proposed local test port; Konfid/policy owner and app-local permission remain authoritative. |
| fixture-account | Exact query binding; ambiguity/revocation status, exact account ref and scoped affiliation rows with mapping revision and owner-local visibility and explicit role allowance. | Mock owner-scoped read; no global directory or credential. |

The separately supplied snapshot contains the revised P015 provenance contract. No sibling implementation imports or execution are necessary: the tests inject its exact response double, using the locally pinned catalogue reference. The real P015 port will additionally require its own reviewed fixture-authority adapter when wired by I003. The existing P008 checkpoint shim incorrectly expected P015 to deliver policy and role mappings; the new distinct fixture ports deliberately supersede it.

All port payload schemas (including the authorized affiliation row schema) are local draft proposals. An account adapter must filter denied affiliations at the owner before any transfer; the module's filtering of deliberately adversarial fictional rows is defense in depth, not authorization to fetch private rows. I003 must approve the new request fields, list operation without a role, distinct result schemas, and port separation; existing manifest file hashes must be explicitly re-reviewed. No shared contract or file changed. The module uses only the allowed standard library imports, pinned baseline jsonschema, and the frozen core envelope validator. No extra dependency or endpoint is introduced.

## Owner evidence and authority

The full source archive and selected member byte pins are listed in `contract.json`; supplementary consulted file digests are documented separately from the frozen catalogue entries. In this capture the selected owner capability IDs are design-reference labels, not APIs.

- **Konfid** (`konfid.policy-binding`): `docs/BRANCH08_POLICY_BRIDGE.md` describes incompatible Konfid and kOA Governance Policy Runtime envelopes and a required production transport decision. Its bounded positive-decision freshness supports the local rehearsal constraint. `docs/AUTH.md` distinguishes IdP authentication, independent app sessions, policy obligations and owner enforcement. No native bridge is adopted by P008.
- **Konnaxion** (`konnaxion.civic-context`): `docs/Technical-Reference/AUTH_COMMON_IDENTITY_IMPLEMENTATION.md` preserves `users.User`, external `issuer + subject (sub)` linking and Konnaxion-local authorization. No OIDC claim automatically grants admin/domain rights; no finalized civic decision or write is proposed.
- **Orgo** (`orgo.operational-work`): `docs/Technical-Reference/COMMON_IDENTITY.md` preserves organization-scoped `SsoIdentity` linkage and local RBAC; conflicting links are not silently merged. `docs/Technical-Reference/CONTRACTS.md` makes caller tenant input and Koali capability projection insufficient for authorization. Orgo owns Case/Task/Workflow state and effects.
- **Koali-Spaces** (`koali-spaces.host-surfaces`): `docs/02-architecture/01-authority-boundaries.md` and `contracts/koa/route-contribution.schema.json` separate host routing from business authorization. The observed `koa-common-oidc-v1` profile in the SSO documentation is a shared authentication design, not a P008 role-mapping contract. No route activation, app grant or host shell is added.

Native contract version and digest remain null for this P008-specific integration. Existing source-native profiles and descriptions do not settle the version/digest of an adopted P008 owner adapter. No native read, effect, acceptance, deployment or IK/Da'at connection has been established. DaaT remains external only; no active connection is declared by this branch.

## Reproduction

From repository root with Python 3.11+ and the existing `requirements.txt` (jsonschema==4.26.0):

```sh
python -m unittest discover -s workstreams/platform/identity/tests -v
python tools/check_workstream_contract.py workstreams/platform/identity/fixtures/request-resolve_context.json workstreams/platform/identity/fixtures/result-resolve_context.json
python -m unittest discover -s tests -v
python -m orkestra validate
node --test tests/launchpad.test.js
python tools/verify_upstream.py PATH_TO_EXPANDED_SMARTDUMP.zip
python tools/verify_ecosystem.py PATH_TO_EXPANDED_SMARTDUMP.zip
```

Run the fixture checker for every matching `request-*.json`/`result-*.json` pair. The test suite replays all pairs with `fixture-cases.json` and `fictional-owner-bindings.json`. Machine-readable actual results are recorded in `fixtures/validation-evidence.json`. On Windows set `PYTHONUTF8=1` before shared tests to avoid the legacy default encoding.
