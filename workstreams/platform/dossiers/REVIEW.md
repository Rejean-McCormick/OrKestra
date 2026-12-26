# P013 review — dossier reference and review planning

**Status:** local 0.1.0 review candidate; not admitted or native-qualified.
No owner application or shared repository file was modified. This is an
implementation of local candidate metadata and a fictional review rehearsal,
not a second operational or semantic dossier service.

## Source and predecessor verification

Snapshot: znapshot_OrKestra_12241805(2).zip, after the installed P006/P010/P021/P022
batch. Source snapshot SHA-256 and SmartDump SHA-256 are in contract.json.
The expanded 2026-12-23 SmartDump SHA-256 is
`d3ed7545efe9d3caf6f46755e1acaa8d8bb6f474fc60beefcd333f1b0d73f526`.
Both frozen reference-index hashes match the prompt. The existing upstream
verifier found 401 entries (196 unique files), and the ecosystem verifier
found 55 components (62 evidence files), without mismatches. The five exact
owner capability catalogue entries were checked against their actual archive
members, including both Kristal-Manager evidence files. Owner AGENTS instructions
and related source contract/documentation pointers were inspected; exact
supplemental document hashes are recorded as observations, not adoption proofs.
The native interface needed for P013 was not established by those sources.

Installed predecessor pins (raw file SHA-256):

| Port | Contract | Module |
|---|---|---|
| P015 | 252315b936c7d3d7cc89344188b026bbdf24c45109c09434ed36295402ebf01a | b60e7bd790eeef007759280b0fddae42f1f8eede4f1d315c8fc4c38e7c285204 |
| P010 | c67007aae2965f4a0a19708b768534f617a75f8da1436839f982d4ce424225fe | 00c729e2ef8e7f8c2a9f2ec2fd8d9deb3101023ee59d2af34549fc6d77126a |
| P003 | 49ac084de5e9f60b9c87b48d461da9784facffc75b16320ebbbd357a5953093a | 673cd4c2c0d843ff4ba806f1032fa2447e7dfe44e4a2f213c5dda88eb75f7ac6 |

No sibling code was imported or executed by P013. The installed P003
design fixture request/result are pinned in fixture-ports.json and replayed
as explicit test-port data; those design artifacts remain in their owning namespace.

## Decisions and acceptance evidence

The checkpoint used caller-supplied records and generic allowed booleans,
which did not establish an immutable local lineage or row visibility. The
replacement owns only append-only scoped review metadata in an injected CAS store.

- Corrections/stale references are distinct: bilateral P010 exact correction
  edges required, original event unchanged; a stale event is same exact pointer,
  requires separate fictional stale evidence, and does not create a successor.
- No source/state copy: closed reference/event schemas reject arbitrary content
  fields, native case state, and ambiguous labels. Graph artifacts are processed
  only as injected design inputs and never persisted by the dossier module.
- Missing/admission/rights blockers: missing expected dependencies, bad pins,
  graph/candidate review ineligibility, absent rights, unsupported owner paths,
  stale source and wrong lineage block local change. Actual admission and native
  qualification remain unresolved even on local success.
- No unauthorized timeline metadata: scope policy before storage lookup,
  per-event policy, graph and reference checks, subject checks separately. A
  denied/unresolved event is omitted entirely. No total count, internal revision
  ordinal, previous digest, hidden subject or hidden reference is returned.
  Timeline freshness describes the current synthetic reference fixture, not a
  source fact. A wholly denied timeline command blocks; denied individual rows
  are indistinguishable from absence.

## Executed validation

Environment: Python 3.11+ compatible implementation, existing jsonschema and
Node; UTF-8 and bytecode disabled. Tests performed on the supplied snapshot
with the revised P013 namespace only.

| Command/check | Actual result |
|---|---|
| python -B -X utf8 -m unittest discover -s workstreams/platform/dossiers/tests -v | 44 passed |
| python tools/check_workstream_contract.py REQUEST RESULT (all cases.json pairs) | 17 passed |
| python -m unittest discover -s tests -v | 42 passed |
| python -m orkestra validate | valid, 143 packs, 401 refs, 55 components, 143 overlays |
| node --test tests/launchpad.test.js | 5 passed |
| verify_upstream.py / verify_ecosystem.py | 401 / 55 verified |
| SHA-256 inventory outside P013 | 3,154 / 3,154 files unchanged |

The 44 procedure tests include 17 replayed fixture pairs as subtests; coverage
is behavioral, not a measured line-coverage percentage. All examples are
fictional, with no real private source contents, actual rights, native receipts,
credentials, publication, owner writes, or deployment.

## Limitations and integration review

- P010 presently supports only Konnaxion through the installed direct-owner
  fictional policy path. Orgo has no P010 owner entry; Mediatheque, Spek and
  Kristal-Manager are blocked for publication reads by the installed P009/P008
  direct-owner boundary. Their identifiers are usable only in separately
  eligible fictional subject-link proposals, not live native subject resolution.
- P003 does not determine admission. The fixture eligibility check rehearses a
  missing/approved-for-test review prerequisite only. I001 remains blocked;
  do not declare any real role, recipe or owner admitted.
- The fixture store is trusted dedicated metadata storage, not a production
  persistence design or global authority. Stable local hash tokens are not
  signatures; the module depends on a reviewed store for CAS integrity.
  Policy/store consistency under concurrency, retention, audit, stable service
  identity and revocation epochs need actual owner-approved contracts. A CAS
  failure/unknown outcome is blocked, never silently retried.
- Stale pointers can remain reviewable as historically authorized references.
  Corrections require both exact pointers and independently visible lineage;
  if the old pointer is withdrawn, an explicitly reviewed owner correction path
  is needed, not inferred success. Historical stale events are not rewritten.
- Do not expose private catalogue metadata or owner file paths in an end-user
  service. Owner evidence metadata is developer-only. No legal rights review of
  actual source content was attempted; P013 stores no source content.
- I003 must review the changed closed local operation payloads, fixture graph
  eligibility, policy/review ports, current contract/module pins, scope and row
  projection, CAS semantics and owner-supported P010/P009 wiring. I004/I005 must
  resolve exact native owner versions/digests, current operation support,
  authorization, receipts, and adoption; no profile is assumed.

**Module SHA-256:** `7f5f24803a949dcdb41314f18f344cde3601a50af612827653a0e5f71f1f2eec`
