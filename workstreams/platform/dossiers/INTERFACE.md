# P013 — Dossier reference and review planning

**Local draft 0.1.0, review candidate.** P013 owns local dossier seeds, immutable
review events, and exact subject-link proposals attached to a pinned recipe.
It owns no operational case, source bytes, editorial decision, canonical
semantic identity, grant, publication, owner state, or native handoff. All
fixtures are explicitly fictional. Success means only a local operation
completed through injected test ports; native handoff is always blocked.

## Invocation

`module.run(request: dict, ports: Mapping[str, Callable[[dict], dict]]) -> dict`
uses the frozen workstream envelope (doc 14), with closed local payload/result
schemas in contract.json. All valid request/result fixtures are under fixtures/.
Every operation takes scope, principal, role, identity_version, dossier_id.
Neither a request field nor a role label conveys authorization. A fixture policy
must echo the full command digest and scope, principal, role, identity version,
dossier ID, operation, request correlation and (when applicable) exact event hash.
The policy is called before storage access, and individually before projecting a
row. All failures have empty data and a sanitized issue. No real adapter is present.

| Operation | Additional payload | Result (local only) |
|---|---|---|
| create_candidate | exact recipe pin (pack/version/pack and binding SHA-256/recipe ID), exact reference (owner capability/ref/version/digest) | candidate event, revision_sha256, idempotent |
| revise_dossier | expected_revision, expected_digest (local event SHA-256), reason correction or stale, exact reference | new revision, revision_sha256, idempotent |
| link_subject | expected_revision, expected_digest, exact subject owner-ref/version/digest | immutable link proposal event, revision_sha256, idempotent |
| timeline | none | independently readable events, reference_freshness; no ordinal/count, predecessor hash, invisible-row indicator or owner content |

All successful responses contain native_handoff_state=blocked,
native_qualification=unresolved, operational_case=false. The envelope always
has simulation_only=true and native_effect=false. The module does not make a
public, epistemic, legal, clinical or organizational decision.

## Examples

Use the full request/result pairs in fixtures, executed in the explicit seed order
in cases.json. The example uses the captured P003 *design fixture* for the
starter-civic recipe municipal-mobility, scope fictional-composition-a; the
publication and semantic subject IDs and all permissions and revision digests
are fictional.

* create_candidate: request-create_candidate.json seeds fictional-dossier with
  fictional-notice version 1.0.0, digest a…a. The result creates revision 1
  (created, pending). Replaying the same latest command yields idempotent=true.
* revise_dossier: request-revise_dossier.json proposes version 1.0.1 digest b…b
  from revision 1. Both P010 independently visible predecessor/successor links
  must agree with the exact old and new pins; the correction-review event does
  not rewrite the old event. A stale signal, request-revise-stale.json, instead
  retains the same pointer and requires a positive *fictional* stale indication;
  stale-review is not a replacement, correction, or truth judgment.
* link_subject: request-link_subject.json proposes fictional-subject at
  Kristal-Manager with an exact revision/digest and separately checked design
  provenance and fixture eligibility. This is only a local proposal, not a
  semantic mapping, native graph edge or a publication projection. The previous
  event is unchanged; later revisions must explicitly re-propose any link.
* timeline: request-timeline.json reads the independently permitted historical
  publication pointers. Denied or unresolved records are removed as complete
  rows, before assembly of the output. A denied subject suppresses its entire
  link event. Current reference freshness is separate from historical event kind.
  The timeline omits internal ordinal and command digests; no denied row count,
  hidden IDs, digests, correction edges or placeholders are returned.

## State, replay, and bounds

The test caller supplies a dedicated per-scope/per-dossier store. It returns
bounded JSON rows and a fingerprint of the complete partition. P013 validates
row shape, scope, exact contiguous revision sequence, immutable recipe pin and
allowed event transitions. CAS compares the previous partition token and appends
one event; it does not persist a grant. The new event is separately authorized.
Writes require exact latest version and event digest. Replaying the latest
identical command is idempotent after current visibility checks. Earlier replay
after a newer event is a revision conflict; this is intentionally not a durable
global idempotency ledger. Unknown CAS outcome blocks, with no automatic retry.
The trusted fixture store is responsible for atomicity; hashes are stable local
sorted compact UTF-8 JSON, not JCS signatures. All reads recheck live fixture
policy rather than cached authorization. Maximum 128 events per partition, 32 KiB
request, 8 MB port JSON, depth 32 and bounded container/node counts.

## Installed predecessor contracts and proposed ports

No sibling module is imported or executed. P003/P010/P015 contract and module raw
SHA-256 values are pinned and checked from fixed repository-relative paths.
All child requests use the exact frozen envelope, exact installed operation
schemas copied into contract.json, and deterministic correlation over the full
child payload. Child success must be schema-valid, correlated, issue-free, and
native_effect=false. Missing/unsupported/incorrect child responses block.

- P003 model-graph/resolve_graph: a dedicated fixture-graph port provides the
  authorized P003 request including exact design artifact bytes and selection;
  it must affirm fictional review eligibility. P013 checks result scope,
  graph fingerprint, exact node pins, membership of the selected recipe, order
  coverage and edge correspondence. It stores only the recipe pin; it does
  not persist graph artifacts, inherit graph permissions or infer real admission.
  Test doubles replay the installed P003 design fixture without executing it.
- P015 provenance/resolve_ref: resolve every exact frozen catalogue evidence
  member of the requested owner (capability ID, locator, capture version
  2026-12-23, exact byte SHA-256, scope). Require the identical pointer and
  pinned-catalogue-member-reference-only. P015 does not establish runtime
  object identity, content truth, actual access or rights.
- P010 publications/get_revision: map the explicit principal to subject only
  for the fictional scope, with identity version, role, owner, ref, version,
  digest and source version. Require exact reference equality. Correction
  requires both independently authorized lineage edges. The installed P010
  path supports Konnaxion in its direct-owner fixture policy; Orgo is not a
  P010 owner and other requested owners are unresolved under the installed
  P009/P008 contracts. These publication paths fail closed without substituting
  another owner (subject-link proposals are separate, never a bypass).
- fixture-policy and fixture-review: exact echoed request plus current
  fixture-only authorization, non-revocation, review eligibility, reference
  rights and freshness. Rights are reference-only or licensed-for-reference;
  this never permits copying a source. Subject-purpose review is only a
  fictional exact owner-object linking proposal. Native subject resolution is
  unresolved. All proposals carry exact capability and evidence pins.
- fixture-graph and fixture-store: explicit candidate eligibility and typed
  graph request; dedicated local atomic CAS metadata store, respectively.
  Exact query acknowledgment and strict response shapes are required.

## Owner boundaries and I003 gap

Mediatheque owns source custody and receipts; Konnaxion owns civic context and
decisions; Orgo owns canonical organization Work/Case/Task state; Kristal-Manager
owns private federation review/routing, not a copied canon; Spek owns the editorial
recipe/review surface. The frozen catalogue is a design pointer, not a deployment
or entitlement catalogue. See owner_dependencies for the complete evidence list,
archive pins and related contract observations, none adopted for P013.
Exact native resolver versions/digests remain null because no verified adopted
P013 profile was found. IK export documentation is not an adopted P013 profile.
No DaaT connection or cross-Universe native edge exists here.

P013 proposes stricter operation shapes and a dedicated fixture store and review
port; I003 must version/review the local contract and integrate with P003/P015/P010,
a reviewed P009 scope facade, exact policy epochs, owner resolver capabilities
and independent rights/retention review. A graph's design-only successful result
does not establish role/environment admission or operational availability.
I004/I005 owner acceptance and real permission checks remain separate.

## Reproduction

From repository root (Python 3.11+, existing jsonschema, UTF-8):

```sh
python -B -X utf8 -m unittest discover -s workstreams/platform/dossiers/tests -v
python -B -X utf8 -m unittest discover -s tests -v
python -B -X utf8 -m orkestra validate
node --test tests/launchpad.test.js
python -B -X utf8 tools/check_workstream_contract.py workstreams/platform/dossiers/fixtures/request-create_candidate.json workstreams/platform/dossiers/fixtures/result-create_candidate.json
```

Run the envelope checker on every pair listed in cases.json. The module tests
also replay each pair through actual local code with explicit fixture doubles.
