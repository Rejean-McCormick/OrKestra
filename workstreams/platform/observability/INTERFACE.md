# P022 — Assembly observability and qualification evidence

**Draft 0.1.0 replacement review candidate; fictional, private and offline.** OrKestra owns a scoped assembly event log, a local diagnostic-evidence projection and review references. It does not own a diagnostic engine, owner acceptance, admission, live availability, security verdicts, global identity, publication or operational telemetry.

## Envelope and request identity

Python 3.11+ with the existing jsonschema dependency. Entry point: `run(request: dict, ports: Mapping[str, Callable[[dict], dict]]) -> dict`. The frozen workstream request/result envelopes are unchanged; operation-specific requests/results and fixture port shapes are closed in contract.json. Correlated results always have simulation_only=true and native_effect=false. Non-ok results contain no data and a sanitized issue. No network, shell, endpoint discovery, arbitrary path, sibling code loading, fabricated native receipt or native storage.

All requests have classification=fictional, scope, subject and exact plan pin {id, version, sha256}. The injected authority independently acknowledges the exact operation, scope, subject, plan, request ID, phase, version and complete payload digest. The acknowledgement contains a trusted fixture clock, policy digest, epoch and explicitly configured host owner/role/identity version. Caller-supplied policy, timestamps, grants, raw logs and private labels are rejected. The fixture policy is checked before source lookup and again before disclosure or local append; an epoch, policy or context change, clock regression or revocation blocks. Real authorization is not established.

## Operations

### append_audit

`fixtures/request-append_audit.json` and `fixtures/result-append_audit.json` demonstrate a redacted fictional observation event. Event fields are closed: id, kind (plan-reviewed, validation-observation, qualification-reference, interruption), outcome (observed, blocked, failed, passed-fixture). No message, endpoint, trace, raw payload, label, count or personal record field. The resulting entry holds event, sequence, previous_sha256 and sha256. Its hash binds classification, scope, subject, exact plan pin, sequence, previous hash and event; P015 verifies exact canonical local JSON bytes as integrity only. The first entry links to a 64-zero genesis value. Full log checks validate length/revision, contiguous sequence, uniqueness, scope-bound hash chain and previous digest.

The explicitly injected `FixtureAuditStore` is a dedicated in-memory test store with synchronized per-key compare-and-append; no default singleton, file or owner persistence. Read and compare_append requests carry the exact scoped key, request ID and payload digest, and acknowledge the exact request. Compare_append requires expected revision, expected head and next entry; a stale CAS blocks. Every append rechecks fixture authority and P009 action-intent preflight before store mutation. An identical event ID and contents is idempotent; reuse with differing content rejects. 128 entries maximum per scope/subject/exact plan. Same event ID in two scopes remains independent. The event's caller-reported passed-fixture outcome never constitutes qualification.

### derive_health

`fixtures/request-derive_health.json` / `fixtures/result-derive_health.json`. Each target is {owner, target: {id, version, sha256}, receipt: null or {id, sha256}}. Only the three independent diagnostic catalogue capability IDs are supported: KonnaxionDiag, LevelUpDiag-Orgo and KorDiag. Audit, public Graph and platform admission are excluded from diagnostic qualification even if referenced. Non-test, missing, denied, expired and unpinned are distinct. A configured diagnostic fixture can explicitly answer not-tested only when the request has no receipt pin. Missing/malformed/unavailable resolver, unknown owner, unauthorized request, missing pinned receipt, extra receipt, or wrong exact source/target version/digest/scope/subject/plan/issuer/policy blocks with no data.

A receipt is a fictional normalized diagnostic reference, not an owner document. It binds format p022.fictional-diagnostic/1, classification=fictional, independent=true, owner, scope, subject, exact target and plan, ID, source version 2026-12-23, current fixture policy digest/epoch, issued_at, expires_at and outcome. Exact source catalogue evidence is resolved via P015. The local SHA-256 and P015 verify_digest result must match the explicit expected receipt digest; these are integrity checks, not signatures. A fixture receipt must satisfy issued_at <= first clock <= last clock < expires_at and TTL <= 86400 seconds. The last clock is sampled after reads; no caller clock or clock implied by ID. This TTL is a local rehearsal policy cap, not a native owner profile. Receipt outcomes qualified-fixture, blocked and failed map to qualified-evidence, blocked and failed; explicit absence maps to not-tested. Mixed status priority: failed, blocked, not-tested, qualified-evidence. Stable ordering by diagnostic owner and target ID; duplicate owner/target rejects.

A positive local result means only that a fictional pinned evidence reference passed local checks. Return exact authorized scope, subject and plan plus evidence status and per-target pin. **live_health=null, native_qualification=unresolved, authorization_granted=false, publication_allowed=false, visibility=private-fixture** for every successful operation.

### report_validation

`fixtures/request-report_validation.json` / `fixtures/result-report_validation.json` (preseed a single append using the same test-local store). Resolve diagnostic references as above and read the exact authorized local log, validate its chain, recheck authority and P009, then return the entries/revision alongside diagnostic evidence. logs_are_qualification=false. No publication, aggregate across scopes, portfolio updates or native availability claim. A local passed-fixture event can coexist with not-tested or failed independent evidence. A denied scope returns no labels, counts, entries, target IDs or receipt pins.

## Injected ports, predecessor pins and I003 compatibility

The snapshot's exact P015/P009 contract and module byte digests are in contract.json and rechecked before dependency use. The predecessor payload schemas are copied from those installed contracts. All calls go through injected doubles using the frozen envelopes and deterministic request correlation (parent request ID, port, operation, phase and payload). Responses must have exact correlation, ok status, empty issues, simulation_only=true, native_effect=false and closed successful payload. No sibling imports.

| Port | Contract |
|---|---|
| P015 | resolve_ref for each selected private Audit or diagnostic owner's exact catalogue evidence locator/digest/capture date; expect pinned-catalogue-member-reference-only. verify_digest for canonical event body or fictional diagnostic receipt; expect exact digest and integrity_only=true. No source truth or authorization. |
| P009 | authorize_action_intent on append with projection={} and intent=append-fictional-audit; authorize_read on reads with projection={state: reference-only}. Resource is the pinned plan; identity mapping is explicitly fixture-configured. Require exact fixed safe marker and fixture_allow=true, native_action_approved=false, native_handoff_state=blocked and native_qualification=unresolved. P009 is called before and after resolution. |
| fixture-authority | Exact closed request echo including scope, subject, plan, operation/request ID, payload hash, version and phase; allowed=true/revoked=false, trusted fixture policy digest/epoch/clock and supported host context. Holds no real credentials. |
| fixture-store | Exact scope/subject/plan read or compare_append with expected revision/head/entry; fixture-only echoed response and closed coherent snapshot or conflict. No public projection, native storage or owner grant. |
| diagnostic-fixture | Exact private scope/subject/plan, target and expected receipt pin, operation/request ID/payload hash and source date. Explicit fictional receipt, not-tested or unavailable; allowed/revoked and exact acknowledgement required. No native signature, credential, endpoint or real acceptance receipt. |

P009's inspected P008 connection supports only Konnaxion, Orgo and Koali Spaces as direct host contexts. P022 therefore uses only those **plan-host** fixture contexts and requires a separate explicit private diagnostic-reference authority; it never pretends P009 directly authorizes diagnostic owners. I003 must review a genuine per-diagnostic owner read contract and binding to the real plan/receipt/subject, including disclosure policy, trusted clock, authenticated owner/session/grant epoch, qualified immutable receipt authenticity and retention. P015 currently provides source/integrity checks, not authority. P009's own P008/P015 and policy-state/receipt integration remain review candidates; the actual cross-workstream adapters were not executed. The P022 closed payload replaces permissive checkpoint shapes, so legacy requests reject. No change to shared schemas or modules.

The local CAS serializes append but is not a durable transaction with a real owner policy engine. A hostile store can omit records or falsely acknowledge a write; no trusted durable head or signature is established. A failure after a test store mutation can have an unknown local fixture state; re-read the authorized exact log and reconcile same-event idempotence rather than inventing an acceptance. There are no native effects and no hidden production retry. Real integrations need independent provenance anchors, atomic policy fencing, cancellation/recovery, retention and access control.

## Owner evidence

The six assigned catalogue entries and exact archive/member hashes are recorded in contract.json. Additional observed owner documents and schema pins preserve native identifiers; no adopted P022 native contract version/digest, permission, supported active connection or signature is evidenced.

- kOA-Audit: private passive ingestion and readiness observation, no auto-certification or public metadata.
- kOA-Graph: read-only public C0 projection, never receives private audit events, no publication authority here.
- KonnaxionDiag: exact measured ReleaseSet and fresh independently signed native proof; observed attestation v1 and release-verdict v5 are not adopted by P022.
- LevelUpDiag-Orgo: standalone scoped campaign summary v2 and evidence seals remain local; integrity is not signature or adoption.
- KorDiag: observed qualification binding schema separates exact subject/evidence/campaign/verdict digest; a local test is not device deployment or authorization.
- kOA-Linux-Koali: platform owner alone admits/activates; local contract/test status is not release admission.

No source facts, claims of actual operating health, native owner verdict, independent real qualification or right to redistribute upstream data inferred. All fixture records explicitly fictional; no owner content copied.

## Run and reproduce

From repository root, use Python 3.11+ with existing requirements (on Windows set PYTHONUTF8=1):

```sh
python -m unittest discover -s workstreams/platform/observability/tests -v
python tools/check_workstream_contract.py workstreams/platform/observability/fixtures/request-derive_health.json workstreams/platform/observability/fixtures/result-derive_health.json
python -m unittest discover -s tests -v
python -m orkestra validate
node --test tests/launchpad.test.js
```

Run the frozen envelope checker for each of the other thirteen fixture pairs too. The fixture pair replay test initializes fictional-scenario.json, explicit fixture ports and fresh per-test store; report and repeat fixtures preseed append_audit. Expired, denied and missing-port scenarios alter only the explicit fixture context, not the real clock or owner. The envelope checker alone does not execute module logic.
