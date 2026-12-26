# P009 — Policy prerequisite and disclosure preflight

**Local draft 0.1.0, revised review candidate.** Owns preflight of a proposed local composition, not identity, policy decisions, grants, enforcement, native action dispatch or a global entitlement system. The only public entry point is `run(request: dict, ports: Mapping[str, Callable[[dict], dict]]) -> dict`. No sibling code import, persistence, network, endpoint selection or real receipts.

## Operations and input/output examples

The complete closed payload schemas, including the installed candidate dependency request/result shapes, are in `contract.json`. The frozen envelope is unchanged. Every example uses fictional input only. The shared scope/resource example is a fictional Orgo document at 0.1.0, in `fictional-org-a`, with a pinned resource digest. All request/result pairs are available in `fixtures/`.

| Operation | Request payload | Example successful fixture result |
|---|---|---|
| `authorize_read` | Exact scope, subject, target owner, resource, version, resource_digest, identity_version, source_version, proposed role, proposed projection (title/state plus hidden label/count/summary) | `view: {"title":"Fictional draft","state":"draft"}`, `fixture_allow: true` |
| `redact_projection` | Same shape, independent operation-bound policy fixture | Same minimal view; no existence indication for suppressed fields |
| `authorize_action_intent` | Same references, explicit intent ID (`submit-review`), empty projection | `view: {}`, `fixture_allow: true`, `native_action_approved: false` |

Each positive result additionally has `native_handoff_state: "blocked"` and `native_qualification: "unresolved"`; top-level `native_effect: false` and `simulation_only: true` are constant. The result is correlated to the request ID and operation. Missing, blocked or rejected cases return empty data and sanitized issue codes/messages. A valid intent only completes a fixture preflight; it never approves, dispatches or executes a real action.

## Evaluation sequence and scope invariants

1. Validate exact frozen envelope and closed operation payload schema; bound plain JSON depth, object/array size, aggregate work and UTF-8 bytes. Reject caller-supplied clocks, grants, authority fields, unknown operations, native mode and malformed action payloads.
2. Check both frozen source digests and the exact installed P008/P015 candidate contract and module bytes. No code execution or dynamic load. A changed/missing pin requires reviewed rebase. Reject unknown capture versions and block unsupported direct target owners before calling ports.
3. Ask injected P008 `resolve_context` with the exact owner/scope/subject/identity version/capture date/proposed functional role. Validate correlation and its closed result; require a non-authoritative owner-local account/affiliation proposal. That proposal is not an authorization.
4. Ask injected P015 `resolve_ref` for the exact target owner and Konfid catalogue source pointers, at the exact capture date and scope. Require exact evidence and correlation; source-byte provenance is not identity or permission. Direct target contexts are limited to the three owners supported by installed P008 (Konnaxion, Orgo, Koali-Spaces). Kor/Konfid as direct targets remain explicitly unsupported; neither gains authority through the other.
5. Construct a binding containing exact resource, digest, scope, owner, subject, mapped account/affiliation, identity and source version, functional role, operation and request ID. Include a stable SHA-256 of the complete proposed payload. Raw proposed projection/intent content is not sent to P008, P015 or policy ports; the fixture policy knows the exact expected digest. This local JSON digest is not a native signature, IK JCS or evidence that supplied resource bytes exist.
6. Read current fixture policy state from injected `fixture-policy-state` (trusted synthetic clock, policy revision/digest, grant epoch and revoked status). Call injected `fixture-policy` for a fictional decision bound to the exact proposal. Re-read current state; require unchanged revision, digest and epoch; no revocation, monotonic clock, valid issued/expiry interval no longer than 60 seconds, decision allow and no unresolved obligations. Unknown/deny/expired/future/malformed/stale/ambiguous dependency outputs fail closed. No cache or replay-based permission; each invocation repeats every check.
7. Only after all checks, copy the intersection of explicitly approved fields and the fixed local schema (title, summary, state). Title and summary are bounded strings; state is a closed design-state enum. Reject an invalid value in an approved field. Ignore all other proposed fields, even if nested, and never return counts, hidden labels, IDs, omitted field names or denial details. Action intent cannot disclose fields. Returned views are local fictional proposals, not owner source data.

## Proposed integration ports

The following are explicit caller-injected test doubles, not adopted interfaces. P008/P015 request/result envelopes and operation schemas are copied from the pinned current installed contracts without importing sibling modules. `P015` is provenance only, not the policy receipt port (unlike the checkpoint shim). All callback exceptions are sanitized; callback values are isolated as bounded JSON copies.

- **P008**: exact `identity/resolve_context`; proposal only and `authority_granted=false`. The installed candidate supports the three direct owner IDs listed above, not a global identity directory. It may itself depend on P015 and fixture policy/identity ports; their reviewed integration is pending.
- **P015**: exact `provenance/resolve_ref`, `verification=catalogue_reference`; must echo the pinned reference and `pinned-catalogue-member-reference-only`. Source member bytes are independently checked from the supplied SmartDump at review, not fetched in P009.
- **fixture-policy-state**: exact binding -> fictional, current clock and grant epoch/revision/digest/revoked; read twice per invocation. State store is owned by the injected test caller. No local grant state.
- **fixture-policy**: exact binding -> fictional allow/deny/unknown decision, expiry, policy revision/digest, epoch, revocation, allowed fields, and obligations. Require all fields and exact binding. No positive return from an unsupported obligation. No authorization receipt is generated by P009.

Fixture records in `fictional-policy-scenario.json` explicitly enumerate the only allowed fictional request digests, owner mapping, source references and grant state. Tests modify the simulated state in isolation to exercise denials. Actual clock, grant epoch/revocation and receipt authenticity must be bound by independently qualified owner contracts; these ports are not sufficient against malicious trusted integration code.

## Owner boundaries and compatibility

- Konfid documents a SPEC_DECISION_REQUIRED transport mismatch between its access bridge and kOA governance policy runtime; a local evaluation does not replace app enforcement. A fresh Konfid allow cannot override a stricter local owner decision.
- Konnaxion owns civic context and domain authorization. No local role/grant inference, label-based authority or finalized decisions.
- Orgo owns tenant membership, business authorization, case/task/workflow effects. No authority from OIDC/host projection alone.
- Koali-Spaces controls admitted host routes/surfaces, not product-local business authorization. Its route contribution schema does not constitute a P009 policy contract.
- Kor owns mobile experience and receives owner-authorized projections. No cross-tenant inbox or independent owner authority; offline delivery is not execution/approval.

The owner references carry every selected catalogue evidence locator and file-byte pin for the five owners, plus relevant native-document pins. Native P009 contract version/digest remains null for each; available native documentation does not demonstrate P009 adoption. Compatible with docs/16 and the planner's design-reference/owner-contract-unresolved separation; no new profile, catalogue changes or effects. I003 must review the stronger payloads, ports and reviewed-module digests before updating callers/manifests. I004/I005 must negotiate exact native owner authorization/disclosure, scope, trusted subject, receipt verification, obligations, expiry, revocation, retention, exclusion and independent end-to-end qualification.

## Reproduction

From repository root (Python 3.11+, existing pinned jsonschema):

```sh
python -m unittest discover -s workstreams/platform/access-policy/tests -v
python tools/check_workstream_contract.py workstreams/platform/access-policy/fixtures/request-authorize_read.json workstreams/platform/access-policy/fixtures/result-authorize_read.json
python -m unittest discover -s tests -v
python -m orkestra validate
node --test tests/launchpad.test.js
python tools/verify_upstream.py PATH_TO_EXPANDED_SMARTDUMP.zip
python tools/verify_ecosystem.py PATH_TO_EXPANDED_SMARTDUMP.zip
```

Use PYTHONUTF8=1 on Windows for the shared prompt-reading test. All fixture request/result pairs should be checked, not only the example; tests replay each fixed expected result with explicit doubles.
