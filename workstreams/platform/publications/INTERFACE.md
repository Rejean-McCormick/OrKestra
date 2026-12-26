# P010 — Owner publication reference lineage

**Local review candidate, 0.1.0.** P010 owns scoped, immutable pointers and correction
edges to approved *fictional* owner revisions. It is not a publication authority,
content store, owner resolver, World publication/subscription engine, global policy
service, epistemic arbiter or native adapter. `run(request: dict, ports: Mapping[str,
Callable[[dict], dict]]) -> dict` uses the frozen envelope. Closed payload and
success-result schemas are in contract.json. Non-success returns empty data and
sanitized issues. All success is local: simulation_only=true, native_effect=false,
native_handoff_state=blocked and native_qualification=unresolved.

## Examples and operations

All revision identifiers, digests and permissions in these examples are fictional.
See the complete request/result pairs and `fixtures/fixture-cases.json` for their
explicit seed sequences; no pairs require a native service.

| Operation | Input (payload fields) | Local result |
|---|---|---|
| register_reference | scope, subject, owner capability ID, ref, exact version and digest, identity_version, source_version, role, supersedes (null or exact predecessor version/digest) | exact reference pointer; idempotent; native flags |
| get_revision | same except supersedes | exact reference; optional independently authorized supersedes and superseded_by pins; native flags |
| revoke_projection | same as get_revision | revoked=true; idempotent; native flags, no pointer |

- Registration: `fixtures/request-register_reference.json` proposes version 1.0.0
  of fictional-notice in fictional-a; no predecessor. The paired result is the
  local reference only. `request-register-correction.json` registers 1.0.1 after
  the first revision. An identical registration is idempotent; different bytes or
  predecessor at the same scoped identity are rejected.
- Read: `request-get-old-lineage.json` resolves the original revision with a
  separately authorized successor pin. `request-get-new-lineage.json` resolves
  the correction with its separately authorized predecessor pin. Both versions
  remain immutable; a newer permitted version does not erase an older permitted
  version. If a neighboring revision is denied, withdrawn, unavailable, out of
  epoch or locally revoked, the edge key is absent entirely.
- Revocation: `request-revoke_projection.json` creates a local projection
  tombstone after the initial registration. `request-revoked.json` then blocks
  the same exact pointer; repeated revoke is idempotent. No source deletion,
  publication withdrawal, remote cache invalidation or owner effect is attempted.

## Model and security invariants

1. Scope + owner capability + publication reference form a storage partition;
   version identifies an immutable revision inside that partition. Each row
   stores only version, digest and optional exact predecessor pin, never
   content, labels, grants, author identity, public claims or storage paths.
2. Require one linear correction chain per partition: one root, existing
   exact predecessor, at most one successor, no duplicate versions, cycles,
   missing parents or hidden cross-scope edges. Divergent branches need a
   reviewed distinct reference or lineage extension; semantic equivalence is
   not inferred. Numeric version ordering is not assumed to establish authority.
3. All operations require current source and installed predecessor pins.
   Recheck P009 and the independent publication fixture at each projection/action;
   never trust a role, owner label, source hash or caller-supplied allow flag.
   Source snapshot pins and publication revision digests are different objects.
4. No storage read before current scoped fixture preflight. The P010 fixture
   policy controls pointer disclosure (the installed P009 result only filters
   title/summary/state). Every neighboring revision receives independent
   get_revision permission and exact current owner-state checks. A denied item
   never adds an ID, digest, edge indicator, label or count. Negative results
   contain no reference metadata. All local projections reread the relevant
   owner fixture epoch and store token. No cached grant is used.
5. A local tombstone permanently suppresses projection of that revision for all
   subjects in its exact scope/owner/reference; the identical reference in an
   independent scope is not affected. Withdrawal in the owner fixture blocks
   disclosure on every read, even if the local immutable reference survives.
   Revocation authorization is separately checked; withdrawal does not authorize
   a request to perform a local action. There is no un-revoke operation.
6. Caller-injected dedicated fixture store supports atomic compare-and-swap
   over one partition. P010 implements graph validation, immutable insertion,
   idempotency, filtered lineage/revocation and proposed state calculation. The
   store token is a stable local JSON SHA-256, not a signature or IK JCS. No
   process-global business state. A malformed/failed acknowledgement blocks; an
   unknown local commit outcome must be inspected by the trusted test caller,
   not automatically retried.
7. All inputs and responses are bounded plain JSON; no request paths, endpoints,
   content strings, credentials, publication receipts or executable objects.
   32 KiB request, 256 KiB port response/request, depth 16, 128 revisions per
   partition. This reference model is synchronous and not a production
   distributed transaction: reviewed actual owners must supply atomic policy,
   visibility, durability and invalidation semantics at a real service edge.

## Injected ports and integration compatibility

No sibling module is imported or executed; only the reviewed frozen core envelope
validator is reused. Exact installed dependency contract/module SHA-256 values
are pinned and checked from repository-relative paths. The operation schemas
copied into this contract are from the current staged candidates.

- **P015 provenance/resolve_ref**: exact owner capability ID, catalogue
  evidence locator, capture-date version, scope and file SHA-256. Require
  correlated `pinned-catalogue-member-reference-only`. This is a design source
  pointer, not verification of the fictional publication bytes or publication
  permission. P015 no longer owns a publication store.
- **P009 access-policy/authorize_read and authorize_action_intent**: exact
  scope, subject, owner, reference, version, resource digest, identity version,
  capture date, nominal role; empty projection; explicit local intent for
  register/revoke. Require correlated closed result, fixture_allow=true,
  native_action_approved=false, blocked handoff and unresolved qualification.
  The P009 envelope is not a publication grant. In particular, no permission
  is inferred for arbitrary metadata.
- **fixture-publication** (new I003 proposal, not a P009 extension adopted by
  anyone): exact operation/request ID/payload binding, fictional decision,
  revision-level state, record, and monotonic partition epoch. A valid
  available revision must match its exact version/digest and predecessor.
  The port is independent of P009 and explicitly approves pointer disclosure
  or the particular local action; reread before return/commit, with the same
  scope/owner/ref epoch across participating revisions. Denial, unknown,
  unresolved publication state or mismatched record fails closed. Withdrawn
  can be acknowledged solely for the separately authorized local revoke action.
- **fixture-store** (new I003 proposal): exact request ID and partition key;
  snapshot returns bound state and digest token; compare_and_swap receives
  that token and the proposed new state; commit response echoes the exact
  request and committed boolean. No state outside the isolated caller-owned
  store. The test implementation in tests/test_module.py is a test double,
  not an adopted data service.

**Installed contract gap:** P009/P008 directly support Konnaxion as the only
one of P010's five candidate owners. All other P010 owner IDs explicitly block
with owner-policy-unsupported, even if an injected callback claims allow.
Do not route through Konnaxion on another owner's behalf. I003 must review
exact scoped identity/authorization, allowed pointer fields, withdrawal
protocol, correction semantics and retention before considering broader local
compatibility. I004/I005 must separately negotiate authentic owner contract
version/digest, supported mode, receipt or independently verifiable read
authorization, scope, qualified adapters, policy epoch, revocation, consent,
expiry, retention, failure and access-control behavior. No native calls or
publication path exist.

## Owner source and authority boundaries

- Konnaxion owns its civic domain, not native World publication/subscription
  infrastructure (its sibling Konnaxion_Worlds owns that). Its qualification
  ledger and cross-product IK specification are not authorization for P010.
- Kristal-Manager federates exact private revisions; observation, correction,
  approval, publication and activation are separate. No candidate comparison
  is a selected canon; no GitHub synchronization or publication is triggered.
- Kristal-Authoring-Kit owns local semantic authoring/build; its V10 publication
  and activation boundaries distinguish C1/C2/C3, synchronization, immutable
  release and activation. Neither build nor a derived read surface is
  publication permission.
- Médiathèque owns sources/snapshots/representations and custody. A source
  hash or its narrow IK 1.1 export contract is not a P010 publication profile.
- Spek owns editorial recipes and review/proposal surfaces. Layout and
  realization checks, including the experimental contract examples, are not
  editorial or epistemic acceptance. Publisher remains separate.

All six catalogue evidence members and additional reviewed documentary
source pins are in contract.json. Native P010 contract pins remain null:
no captured owner adopts a P010 operation or supplies a qualified adapter.
The revised payload (explicit owner and identity/source pins, exact
predecessor pin rather than version-only string, optional independently
filtered edge fields), new store/publication ports and blocked owner cases
require I003 caller and reviewed-module-manifest update; no shared schema or
planner modification was made. Compatible with docs/16 and the baseline
planner's design-reference/owner-contract-unresolved distinction. No P010
native assembly binding is introduced.

## Reproduction (repository root)

```sh
python -m unittest discover -s workstreams/platform/publications/tests -v
python tools/check_workstream_contract.py workstreams/platform/publications/fixtures/request-register_reference.json workstreams/platform/publications/fixtures/result-register_reference.json
python -m unittest discover -s tests -v
python -m orkestra validate
node --test tests/launchpad.test.js
python tools/verify_upstream.py PATH_TO_EXPANDED_SMARTDUMP.zip
python tools/verify_ecosystem.py PATH_TO_EXPANDED_SMARTDUMP.zip
```

Use PYTHONUTF8=1 on Windows; run from root with Python 3.11+ and the existing
pinned jsonschema dependency. No new dependency; no production credentials.
