# P011 — Review evidence (2026-12-24)

**Status:** validated local review candidate; not admitted, adopted, connected,
deployed or native-qualified.

## Exact inputs and changes

- Fresh installed snapshot: znapshot_OrKestra_12241805(1).zip.
  SHA-256 5498abe236e20d614ff9802b3a8a1165993448a5d0c523e3daba2797052ea9d6.
- Expanded SmartDump 2026-12-23: SHA-256
  d3ed7545efe9d3caf6f46755e1acaa8d8bb6f474fc60beefcd333f1b0d73f526.
- Both frozen source pins match. Verified 401 upstream reference entries
  (196 unique source files) and 55 ecosystem components (62 evidence files).
  Consulted all five named owners' catalogue evidence and supplementary
  documented owner/contract boundaries. Source archive members and pins
  establish byte identity only; no assertion of present service, fact,
  signature, redistribution rights or authority.
- P008, P009, P010 and P021 exact installed contract and module digests recorded
  in contract.json; no predecessor implementation imported or executed.
- Replaced initial weak topic echo/store and revision-list protocol with
  exact scoped P010 lineage, current identity/read rechecks, dedicated local
  preference CAS, closed inputs/outputs and one deduplicated local suggestion.
  No sibling or shared file changed; 3,156 unrelated snapshot files compared
  by SHA-256 and unchanged.

Module SHA-256:
b90e971e58c369529cf6ec8458efb134153bad09c4bb2d840be9cfd1c2bf90bf

## Actual local tests

| Check | Observed result |
|---|---|
| P011 suite | 43/43 unittest methods pass, including 15 fixture replay subtests |
| Frozen request/result fixture checker | 15/15 pairs valid |
| Shared Python suite | 42/42 pass |
| Node launchpad suite | 5/5 pass |
| OrKestra validate | valid; 143 packs, 143 binding overlays, 401 upstream refs, 55 components |
| Municipal/personal assembly | simulation_only=true, native_effect=false, cross_scope_data_access=false; both scopes remain blocked for unresolved required owner contracts |
| Snapshot preservation | 3,156/3,156 unrelated file hashes match |

Required acceptance:

- **Follow does not grant access:** deny initial follow without state write;
  deny after saved follow, including on propose_delivery. No access_granted.
- **No native cross-Universe subscription:** two independent fictional scopes
  save separate records; same actor/topic in another scope does not inherit
  preference or rights. Native subscription and handoff remain false/blocked.
- **Revocation removes suggestions and counts:** successor revocation returns
  the same empty list/count as no visible successor. Revoked anchor returns
  blocked and no data. Scope-local revocation does not affect another scope.
  Simulated policy drift, identity remap, forged responses, wrong pin,
  reciprocal lineage failure and stale preference also fail closed.
- **No event delivered:** repeated proposals return one stable suggestion ID;
  P021 is not invoked even if an arbitrary callback is supplied. Delivered,
  native_effect and native_subscription are always false.

Other tests cover malformed/native input, newline-alias, bounds, missing
ports, unknown operation/correlation, unsupported owner, bad policy projection,
wrong source/identity versions, mismatched or forged storage, cross-scope
pointer, same-version digest drift, duplicate follow, dependency-pin drift,
safe error text and revocation between fictional store insertion and output.

The fixture doubles enforce explicit fictional state and exact read policy
conditions, not actual owner service behavior. No real identities, private
records, endpoints, content, network calls or owner receipts were introduced.
No predecessor integration or owner TCK was executed. Local tests and baseline
assembly are not authoritative security or deployment qualification.

## Decisions and open gates

- The initial P011 payload and generic store/P021 interface were insufficient
  for the installed predecessors. Exact role/source/identity/owner pins and
  new dedicated store CAS are proposed for I003. P021's installed profiles
  do not describe personal watches; native delivery is unsupported even
  when a local suggestion succeeds. No unsupported profile is proposed as
  an adopted one. Four of the five assignment owner targets lack compatible
  installed read interfaces.
- A watch is immutable per scope, subject, owner, topic and mapped account.
  Only the immediate reciprocal successor is examined. No listing, bulk
  subscription management, multi-hop search, background processing, change
  acknowledgement or automatic advancement. Existing three operations are
  retained; store deletion and baseline replacement need I003 review.
- The injected caller-local store has no production durability, consent,
  retention, cryptographic identity or transaction isolation proof.
  Revocation mid-call is rechecked; an inert local preference can persist
  after a late denial. A real owner PEP must separately enforce current access,
  retention and atomicity. Repeated suggestions are deduplicable local
  references, not a durable delivery ledger or event idempotency guarantee.
- I003 must independently review exact predecessor payloads and store contract,
  owner-specific policy mappings, scope/identity/source/version migration and
  the stronger payload. I004/I005 must establish authorized native profiles,
  exact source/World/release, privacy and genuine read/effect receipts before
  network, subscription or delivery. Native contract pins remain null.
