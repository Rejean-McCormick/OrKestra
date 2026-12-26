# P010 review — owner publication reference lineage

**Status:** validated local review candidate; not admitted, native qualified,
published, activated or deployed. Review date: 2026-12-24. All operational
examples, identities, resource revisions, grants and data are fictional.

## Evidence baseline

- Current installed snapshot: `znapshot_OrKestra_12241729(2).zip`,
  SHA-256 `1be49b7edb0783697dd4b525195f0dc18f6ceb9842133e421ed810f355086c0b`.
  Contains the installed P009 revised candidate. No older launch repository
  substituted.
- Expanded SmartDump (55 repositories, 2026-12-23):
  `kOA_SMARTDUMP_1d1c36b1-b34d-4a40-b3cb-7d60d19904db.zip`,
  SHA-256 `d3ed7545efe9d3caf6f46755e1acaa8d8bb6f474fc60beefcd333f1b0d73f526`.
- Both frozen catalogue/index digests matched. All 401 upstream references
  (196 distinct source files), all 55 repository archives and 62 catalogue
  evidence member pins verified by the baseline tools. Five P010 owner
  archives, all six P010 catalogue member pins and 19 additional named
  documentary member pins checked directly. Source capture is partial;
  member-byte identity is not a fact, right, grant, qualification or source
  availability decision. No owner code was executed.
- P015 installed contract `252315b936c7d3d7cc89344188b026bbdf24c45109c09434ed36295402ebf01a`;
  module `b60e7bd790eeef007759280b0fddae42f1f8eede4f1d315c8fc4c38e7c285204`.
- P009 installed contract `4dfca08da93078058396db3b050c580485b54c5f683c6902ec2234e3f2880614`;
  module `f3d35d2235d93174c06d0887d1ec99e2329330908a5547f1836538beef265762`.
  Exact source and candidate pins are rechecked before module work; only
  injected fixture envelopes are exercised. No admitted contract is inferred.

## Implementation and decisions

The initial candidate treated P015 as a mutable publication store and P009
as an exact pointer grant response. Those shims are not the installed
predecessor interfaces. Replaced them with the actual frozen-envelope
P015 provenance resolution and P009 policy preflight proposal surfaces.
P010 itself computes locally scoped immutable state and correction chains,
and uses explicitly injected caller-owned CAS test storage. Empty P009
projection does not permit lineage metadata: independently bound fictional
publication permission and state are required, including for each link
and each local action.

The one supported direct-owner fixture path is Konnaxion. Kristal-Manager,
Kristal-Authoring-Kit, Médiathèque and Spek remain blocked by installed P009
and P008 direct-owner scope; their exact source evidence is preserved as
design references only. Do not impersonate an alternate owner or map
different authorities onto a shared ID. Native publication/release,
qualification, custody, editorial and activation responsibilities are
explicitly separate; contract.json pins the documentation (including
the Authoring Kit V10 boundary, Médiathèque IK 1.1 boundary, Manager
publication separation and Konnaxion's World ownership instructions).
None of these documents demonstrates adoption of P010.

Decisions made in this candidate: one root/one successor per scoped
publication reference, exact parent version+digest, bounded 128 revision
partition, local revocation tombstone applies across subjects in the one
scope and is irreversible, only the immediately adjacent individually
permitted edges are projected, no source body or title is copied. This
preserves old permitted lineage without exposing denied predecessor or
successor metadata. Forked native lineages and reinstatement require a
separate owner-reviewed local contract, not implicit merge/un-revoke.
Owner withdrawal always blocks reads while the fixture marks it withdrawn;
P010 does not own the owner's persistence or withdrawal authority.

## Actual validation

Executed from the extracted current snapshot using Python 3.12.16,
existing jsonschema, Node and PYTHONUTF8=1 / PYTHONDONTWRITEBYTECODE=1.

| Check | Result |
|---|---|
| P010 isolated unittest suite | 42/42 passed |
| Frozen request/result envelope validator | 19/19 pairs passed |
| Fixture replay | all 19 fixed expected result pairs, including rejection and blocked paths |
| Shared Python unittest suite | 42/42 passed |
| OrKestra validator | valid; 143 packs, 143 binding overlays, 401 upstream references, 55 ecosystem components |
| Node launchpad tests | 5/5 passed |
| Source pins | 401/401 upstream, 55/55 ecosystem, 6/6 P010 selected members, 19/19 supplementary documentary members |
| Namespace isolation | 3,049/3,049 unrelated snapshot files byte-identical; no extra or missing files outside P010 |
| P010-only I003 static import/file and distinct fixture-correlation precheck | passed; not a shared I003 admission run |

Required acceptance: digest/version mismatch rejects or blocks without
metadata, including same-version conflicting bytes; denied direct reads
and revoked/withdrawn neighboring edges are suppressed; old permitted
lineage stays explicit in both directions; locally revoked pointers
cannot be re-registered; withdrawal is rechecked for each read. Other
tests cover scope isolation, idempotent actions, reader/action separation,
missing/unsupported ports, malformed/native effect/correlation responses,
wrong reference digest, wrong source/identity versions, duplicate and
cyclic stored graph, unknown or forked predecessor, mixed/stale fixture
epochs, invalid store token, CAS failure and sanitized exceptions.
No destination side effect.

Initial module SHA-256:
`8205ee7b8d6e2b651fce5dc0579c5352ed76a0a8e31dedfce1515f8ee55fc24f`.

Revised module SHA-256:
`00c729e2ef8e7f8c2a9f2ec2fd8d8d9deb3101023ee59d2af34549fc6d77126a`.

## Open questions / review gates

- I003 must review the per-operation payload revisions, explicitly pinned
  P009/P015 ports, exact predecessor metadata, pointer-disclosure policy,
  changed store ownership and new fixture publication/store contracts.
  Related downstream workstreams need a versioned migration and explicit
  reviewed module digests; no silent compatibility claim. The I003 facade
  deliberately rejects unreviewed bytes.
- P009's currently supported metadata fields and direct-owner allowlist
  are insufficient for native publication pointer projection across all
  five owners. Do not broaden shared code from P010. Real cross-scope
  federation, owner-specific authorization/receipt and source identities
  remain unresolved. No live reads, signatures or receipt authenticity
  verified; no external paid generation, network, deployment or content
  custody.
- Local fixtures model a bounded linear version graph and caller-owned
  synchronous storage. Actual concurrency, authenticated session and
  policy epochs, cancellations, retention/deletion, atomic visibility,
  durable transactions, unknown write outcomes, projection invalidation
  beyond the local store, production quotas and multi-owner identity
  require explicit I003/I004/I005 review. There is no real distributed
  snapshot guarantee: synchronous checks and local CAS are evidence of
  local behavior only. Fixture-native effect=false cannot imply owner
  authorization; native handoff remains blocked regardless of local tests.
- No public-source claims or real private data are included. Documentary
  pins do not assert redistribution rights; owner contents remain in
  the supplied archives, not this contribution.
