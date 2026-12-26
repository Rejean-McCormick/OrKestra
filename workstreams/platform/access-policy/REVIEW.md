# P009 review — policy prerequisite and disclosure preflight

**Status: validated local review candidate, not admitted or native qualified.**

## Source and predecessor evidence

- Latest supplied staged repository: `znapshot_OrKestra_12241548(1).zip` (SHA-256 `78d07e246030a222cb507c5b1aef879bff36b1d6deca58b39bb79a647c3e0ad3`), after five candidate consolidation.
- Expanded 55-repository SmartDump SHA-256: `d3ed7545efe9d3caf6f46755e1acaa8d8bb6f474fc60beefcd333f1b0d73f526`, capture 2026-12-23.
- Both frozen index pins verified. All selected evidence files and archive bytes for the five owners match their catalogue pins. Additional owner instructions, identity/authorization/contract documents and Konfid policy implementation were consulted; exact locators and hashes in contract.json. Konfid's branch 08 describes a SPEC_DECISION_REQUIRED bridge, not adoption. No actual live service or permission inspected.
- P008 and P015 current installed contract and module bytes pinned in contract.json, treated as review candidates, not qualified interfaces. P008 supports direct identity context mapping only for Konnaxion, Orgo and Koali-Spaces. Kor/Konfid direct target remains unsupported; their documentary references remain relevant for integration.
- Source-native documents remain in their respective archives; no owner files or current source facts were copied or modified; no redistribution/right, authentic signature or live availability claimed. All scenario content and policy records are fictional.

## Changes, decisions and acceptance

The checkpoint used P015 as if it returned policy grants and accepted a request-supplied timestamp; it did not invoke P008. Revised preflight separates identity mapping, exact source evidence and owner-policy fixtures. Receipt binding covers scope, exact owner/account/affiliation/subject, resource/version/digest, operation and complete payload digest. A trusted fixture clock and current policy revision/digest/grant epoch are reread before disclosure. Revocation, stale/unknown grants, unsupported obligations, bad correlation/missing port and stale source or predecessor pins block. No cached authorization or request-supplied time/authority. Allowed view is fixed schema title/summary/state intersected with explicit disclosure fields; no private label/count/hidden field metadata, even on denial. Action intent receives no view or native approval. It remains a fixture-only preflight with a blocked native handoff.

Design decisions: only three direct P008 target owners supported; maximum receipt duration 60 seconds (consistent with Konfid observed access TTL, but not adoption); unresolved obligations block rather than executing a follow-up; whole-payload binding uses deterministic local JSON SHA-256, not JCS or a signature. Revisions and current grant epoch must come from trusted fixture integration configuration. The revised per-operation shape intentionally strengthens the checkpoint; I003 must reconcile versioned contracts and manifest before use. No shared schema or planner modifications.

## Validation (actual local execution)

| Check | Result |
|---|---:|
| P009 unit suite | 61/61 |
| Fixture request/result envelope pairs | 15/15 |
| Shared Python suite | 42/42 |
| Node launchpad suite | 5/5 |
| OrKestra offline validate | 143 packs and 143 binding overlays valid |
| Upstream source references | 401/401 |
| Ecosystem components | 55/55 |
| Unrelated snapshot files unchanged | 2973/2973 |
| Unrelated snapshot files added | 0 |

Unit tests cover positive read/action/redaction, exact replay without cache, field subset, zero disclosure, unauthorized nested fields, malformed allowed values, denied/unknown/revoked grants, expiry/future/clock drift, policy revision/digest/epoch drift, invalid scope/subject/owner/role/resource/version/digest, unsupported direct owner, malformed or extra request/receipt fields, noninteger clock, missing/invalid ports, wrong correlation and identity claims, sanitized errors, immutable request and fixture replay. Tests verify the actual frozen and predecessor pins. Only local synthetic behavior was tested; no native TCK or production access tests executed.

Checkpoint module SHA-256: `f50f81871375ed9756acd30320c86c3dd790bc94941e43ba6352b52578376057`.

Revised module SHA-256: `f3d35d2235d93174c06d0887d1ec99e2329330908a5547f1836538beef265762`.

## Remaining qualification and integration questions

I003 must review the revised schemas, port signatures, owner source references, explicit fixture state/receipt semantics, and approve a new reviewed-module manifest. Native adapters cannot be inferred. I004/I005 need actual application policy enforcement and authenticated principal, exact adopted contracts/version/digest, trusted current resource/projection/policy/grant state and clock, independently verified receipt authenticity/expiry/revocation, obligations and policy freshness guarantees, disclosure field semantics and retention, and fail-closed end-to-end owner tests. No native identity or policy receipt is issued; a positive fixture result is not permission. Real enforcement must handle races beyond the local double-read design and prevent arbitrary content substitution; P009 only binds the proposed payload, not the actual native object bytes. No authorization to read privately, no action effect, no deployment or admission. Python 3.11+ and existing pinned jsonschema only; tests ran on Python 3.12 in Linux, with UTF-8 enabled for the shared suite.
