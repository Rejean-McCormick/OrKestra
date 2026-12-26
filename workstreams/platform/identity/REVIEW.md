# P008 — Review and qualification boundary

**Status:** validated local review candidate; owner qualification, central review/admission and deployment pending. Namespace: `workstreams/platform/identity/`, draft version 0.1.0.

## Baseline and source evidence

- Most recent staged attachment: `znapshot_OrKestra_12241344.zip`, SHA-256 `038628af9f5582043525743486d70ed8a96061bd369b897a1225a7dedc55ccc8`. The previous consolidated 24-candidate archive was available, but local installation and the E029 selection had not been confirmed; no variant was selected/applied in this isolated workstream.
- SmartDump: `kOA_SMARTDUMP_1d1c36b1-b34d-4a40-b3cb-7d60d19904db.zip`, SHA-256 `d3ed7545efe9d3caf6f46755e1acaa8d8bb6f474fc60beefcd333f1b0d73f526`. Exact expanded 55-repository capture dated 2026-12-23.
- Frozen upstream SHA-256 `b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f`; ecosystem SHA-256 `e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783`. Both files preserve their original bytes.
- All 401 upstream reference entries (196 unique source files) and all 55 owner snapshots (62 catalogue evidence members) verified with the frozen tools. All four P008 owner archive digests and five assigned catalogue member hashes verified. The consulted source file digests are recorded separately in the contract. This is documentary byte evidence, not live source accuracy, license grant, permission or adoption.
- P015 from this staged snapshot is a revised provenance candidate, module SHA-256 `b60e7bd790eeef007759280b0fddae42f1f8eede4f1d315c8fc4c38e7c285204`; contract SHA-256 `252315b936c7d3d7cc89344188b026bbdf24c45109c09434ed36295402ebf01a`. P008 uses only its documented envelope through an injected fixture double. No sibling code was loaded.
- Original P008 module SHA-256 `e29872577b2bb01beb22746ec92b6cdb500f7ac9e5f04b5c1313de20ffbdbbe1`; revised module SHA-256 `d6af58b40f2627fbacb56d80261b52de1125f717a71e8a1e8ac1e77ecdadd6cd`.

## Changes and expected benefit

The checkpoint used a single generic P015 response for all three operations. That shim conflated provenance, identity, local roles and policy, omitted explicit owner and documentary source selection, and returned identical proposal shapes for listing and explanation. The new module performs independently scoped reference planning, exact provenance verification, two fresh fixture policy checks, owner-local account validation and operation-specific minimized projections. It avoids carrying another organization's role proposal into the current context or leaking denied affiliations through counts or detailed errors. All records, roles, policy and account fixtures are fictional; source pins are documentary references only.

Intentional local API change: require explicit target owner, capture date and mapping version; the affiliation-list request no longer carries a role. Replace the old generic response with separate operation-specific results. Split P015 from the new clock, policy and account ports. The shared frozen envelope remains unchanged. These changes require I003 caller/schema reconciliation and updated reviewed digests; do not silently mark this version admitted nor bypass the reviewed-module manifest. The existing I003 static import and file allowlists are respected; evidence and logs are JSON in the fixture directory. Full I003 review was not run because it would review and execute other branch modules outside this assignment.

## Reproduced local evidence

| Check | Actual result |
|---|---|
| P008 test suite | 40/40 unittest methods; includes 18 paired-fixture replays |
| All fixture envelope checks | 18/18 (6 local successes, 11 blocked, 1 rejected) |
| Shared Python | 42/42 |
| Node headless launchpad | 5/5 |
| OrKestra validate | valid, 143 packs and 143 binding overlays |
| Two baseline assemblies | 2/2 commands passed; municipal, personal and school contexts all native-handoff blocked |
| Upstream and ecosystem indices | 401/401 references and 55/55 components verified |
| Out-of-scope snapshot files | 2646/2646 byte-identical, no new shared files |

Coverage includes role isolation across organization and owner, hidden vs missing affiliation equivalence, own-account checks, owner-local deny/revoke, ambiguous identity/duplicate roles, stale mapping and documentary versions, missing ports, exact P015 digest/version/correlation, bounded request/port sizes, false native receipt, input forgery, port exceptions and mutation, expiry, re-evaluation on changed grant or revocation during lookup, repeated deterministic requests and no stale cache. These are fixture and offline tests, not production security tests. Actual commands and outputs are in `fixtures/validation-evidence.json`.

## Remaining work and open questions

1. **I003:** negotiate exact scoped principal/reference semantics, the P015 fixture-authority wiring, explicit mapping revision and local port payload changes. Resolve how owner-local IDs are encoded (current bounded synthetic ASCII identifiers are intentionally narrow). Review static code and update reviewed digests only after approval. No release decision is implied.
2. **Owner review:** Konfid, IdP and application owners must choose the actual authority, native schema/profile versions and digests, authenticated service and actor binding, per-read permissions, obligations, freshness and revocation behavior. The observed native common-identity conventions and Konfid policy transport gap do not establish a P008 connector. No actual owner account lookup, native role mapping, secret, endpoint or receipt is asserted.
3. **I004/I005:** qualify native permission and owner-local projection with approved scoped adapters and independent evidence. Owner-side enforcement must recheck at its protected boundary; two fixture policy evaluations cannot prove atomic runtime revocation. The test double is trusted configuration, not a cryptographically validated identity/policy assertion. Production ingress needs strict parsing including duplicate-key rejection, actual authentication, rate limits, side-channel/retention review and owner-controlled filtering.
4. **Visibility:** the local list represents only independently allowed references in one scope and owner. No private counts or cross-tenant enumeration. Global resource budgets may block malformed oversized mock responses; owner adapters must minimize before transfer. No claim of constant-time noninterference.
5. **No native activation:** all local successes explicitly have authority_granted=false, native_handoff_state=blocked and native_qualification=unresolved. No actual deployment, publication, external generation, identity grant or route effect. No production data used and no redistribution of owner source text.

The maintainer alone reconciles candidate revisions, integration manifests and immutable release admission. No shared files, schemas or owner repositories have been changed.
