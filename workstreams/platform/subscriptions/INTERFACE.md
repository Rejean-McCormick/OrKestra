# P011 — Personal selection and permitted reference watches

Draft 0.1.0, local review candidate. P011 owns **saved reference intents** and
a deterministic, permission-filtered change suggestion. It is not an
entitlement store, owner subscription service, navigation surface, event bus,
notification queue, outbox, profile/interest classifier, truth authority or
delivery service. No native subscription or cross-Universe edge is created.

## Local entry point and example

`run(request: dict, ports: Mapping[str, Callable[[dict], dict]]) -> dict`
uses the unchanged workstream request/result 1.0 envelopes. The closed
per-operation schemas, fixture prerequisites and exact predecessor module and
contract byte pins are in contract.json. All identifiers and records in examples
are fictional. The role is a selection hint, not an entitlement.

Every operation uses this payload (full request in
`fixtures/request-follow_topic.json`):

~~~json
{
  "scope": "fictional-org-a",
  "subject": "fictional-reader",
  "owner": "konnaxion.civic-context",
  "topic": "fictional-notice",
  "role": "fictional-reviewer",
  "identity_version": "0.1.0",
  "source_version": "2026-12-23",
  "seen_version": "1.0.0",
  "seen_digest": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
}
~~~

`topic` is an exact P010 reference key, not a label, search query or claim about
a topic's meaning. `source_version` pins the documentary capture; `seen_version`
and `seen_digest` separately pin the publication revision.

| Operation | Complete input / output fixtures | Local behavior |
|---|---|---|
| follow_topic | request-follow_topic.json / result-follow_topic.json | After exact identity and read checks, insert the immutable preference with a caller-local compare-and-set. The same intent is idempotent. No suggestions, count 0, saved_intent true, native_subscription false. |
| resolve_follow | request-resolve_follow.json / result-resolve_follow.json | Recheck the saved intent and follow one independently authorized reciprocal P010 successor. The example changes version 1.0.0/digest a…a to 1.0.1/digest b…b and returns exactly one suggestion. |
| propose_delivery | request-propose_delivery.json / result-propose_delivery.json | Same filtered local suggestion and stable suggestion_id. delivery_state is unsupported-no-watch-profile; delivered=false, native_effect=false, native_handoff_state=blocked. No message, route, profile, receipt, queue or destination is created. |

Both read operations require a previously saved exact preference in the
same isolated fixture store. If no visible immediate successor exists, the
authorized anchor returns suggestions=[] and suggestion_count=0. This does
**not** assert that no later, hidden or unavailable publication exists. If
the anchor itself is not readable or other required dependencies fail, the
result is blocked with empty data. No unauthorized identifier, label, count,
reason from an owner, account reference or pointer is returned. A malformed
request is rejected. All results preserve a valid incoming correlation ID.

## Ports and staged integration

Every runtime callback is injected by trusted integration/test code. The
test suite supplies fictional doubles reproducing installed payload shapes;
it does not execute or import any predecessor or owner code. Every invocation
reads and hashes both frozen indexes plus the four installed predecessor
contracts and module files. Exact predecessor payload schemas and correlated
result envelopes are checked before using fixture output.

- **P008 / identity / resolve_context:** request scope, subject, owner, role,
  source_version and version=identity_version. Require matching scope, owner,
  role, fictional account reference, and no authority granted. Recheck the
  complete mapping proposal at the end; remapped accounts do not inherit pins.
- **P009 / access-policy / authorize_read:** request scope, subject, owner, role,
  source_version, identity_version, resource=topic, version and resource_digest
  for the exact pointer, projection={}. Require fixture_allow=true, view={},
  native_action_approved=false, and blocked/unresolved native state. Do not
  pass labels, document data, or use authorize_action_intent as read permission.
- **P010 / publications / get_revision:** request the same exact identity/source
  pin and scope, owner, subject, role, ref=topic, version and digest. Require
  the returned reference to equal all requested pointer fields. Only read the
  permitted superseded_by edge and confirm it against a separate successor
  get_revision with independently checked read policy and matching supersedes.
  No broad query of revisions, fallback by name, P010 mutation or copied text.
- **P021 / kernel-delivery:** an exact installed documentary dependency. None of
  its prepare_envelope, verify_receipt or retry_intent operations is a
  personal-watch storage/read/delivery interface. The observed three active
  Konnaxion–Orgo tandem profiles are unrelated. Do not invent a profile or
  substitute one of them; never invoke P021 for a watch. A local candidate
  proposal is usable for review only, with structured unsupported delivery
  and blocked native handoff.
- **fixture-preferences:** separate caller-isolated, fictional state adapter.
  Request is {fictional:true, action:get|put-if-absent, binding:{scope,
  subject,owner,topic,account_ref}, request_id, [record]}. With put-if-absent
  record is {intent:<exact input payload>, account_ref:<exact fictional account>}.
  Response is {fixture_only:true, request:<exact echoed query>, record:null or
  the exact saved record}. The test-local store atomically inserts if absent
  and returns the existing record on collision. It has no enumeration,
  cross-scope access, overwrite, event or delivery path. A mismatch blocks.

## Security and deterministic state

1. Validate bounded plain JSON (32 KiB, depth 12, 2048 nodes, width 128),
   exact envelope, closed payload, fictional IDs and exact pin syntax. Reject
   caller-grants, destination overrides, arbitrary URLs, native mode and
   extra fields. Never read an arbitrary caller-specified file.
2. Resolve fresh fixture identity and policy for the exact initial reference;
   require an exact P010 read before reading or writing preference state.
   Scope, subject, owner, topic and mapped account identify one isolated
   preference. A new role/version/pin conflicts rather than silently replacing it.
3. The only update signal is a visible immediate successor with a strictly
   higher numeric version, exact digest and reciprocal supersedes edge. No
   label search, same-version drift, inferred existence, or scanning later
   revisions. If successor policy/read is denied, return no suggestion;
   a malformed or unavailable callback blocks rather than furnishing data.
4. Re-read the preference, identity, policy and visible lineage before output.
   If only the successor becomes unavailable, no hint remains; changes during
   resolution may block the entire response. Revoked anchors produce no data
   at all. No policy or suggestion cache exists across invocations.
5. Suggestions are at most one per exact watch, and their sorted-key SHA-256
   ID binds subject, scope, owner, account, topic, source and identity version
   and the previous/current pins. A repeat returns the same local ID, not
   another event. This is local hashing, not an IK semantic fingerprint.
6. Saving a local intent can complete even if policy changes immediately
   afterwards; a recheck hides the result in that case. The intent remains
   inert. A real owner PEP must enforce atomic access, freshness and
   revocation at the actual read boundary. This local design cannot guarantee
   real-time revocation after output. No owner subscription, cross-tenant
   push, event, content transport, permission or receipt exists in this module.

## Owner review boundaries

- **kOA-Wormhole**: pinned offline navigation/personal pin demo; destination
  revalidates permissions and preserves return point. P011 never invokes
  navigation or returns owner routes.
- **Kor**: product-owned authorized mobile projections and human delivery;
  owner-specified surfaces and transport are different from permission or
  domain outcome. No P011 mobile projection/delivery adapter is established.
- **Konfid**: owner-local identity and policy; capture documents unresolved
  production bridge, not a universal grant. P009 fixture results are no
  proof of native access.
- **Konnaxion**: civic owner; Worlds sibling owns release/publication/subscription
  infrastructure. Local exact reference watches do not finalize decisions,
  mutate civic data or instantiate native subscriptions.
- **Interaction-Kernel**: distributed bilateral profile authority; captured
  profile index/lock do not establish a P011 watch profile or live connectivity.

All catalogue evidence and supplemental source-byte pins are in contract.json.
Native P011 contract versions/digests are null because no exact adopted native
watch contract or adapter is demonstrated in this capture. Kor's stated
native surface versions and the observed IK wire/profile versions are not
P011 interfaces. No owner source text or code is redistributed.

## I003 compatibility and limits

The frozen envelope, catalogue and assembly planner remain unchanged. The
new exact scoped payload replaces the initial loose scope/subject/topic-only
payload. I003 must review the closed request/result schemas, immutable
preference CAS interface, read correlation and policy recheck contract,
version pin migration, consent, expiry, retention, deletion and acknowledged
seen-version updates. This candidate deliberately rejects conflicting
preferences; changing a saved baseline or removing an intent requires a
reviewed local store transition rather than inventing a fourth operation.

Only Konnaxion is in the intersection of the five assignment owner references
and the installed P008/P009/P010 supported read interfaces; the four other
owner targets are blocked/unresolved, not silently substituted. P021's
documentary dependency is pinned, but delivery is not supported. The module
exposes no currently qualified native owner path. I004/I005 must negotiate
exact owner interfaces and rights, native source/World/release pins, scope
authentication, revocation/retention, independently verified access, actual
adopted delivery profile and TCK, direct owner routing, and qualified receipts.
P011 neither creates nor observes an event receipt.

## Reproduction

From repository root (Python 3.11+, existing pinned jsonschema dependency):
set PYTHONUTF8=1 and PYTHONDONTWRITEBYTECODE=1, especially on Windows.

~~~sh
python -m unittest discover -s workstreams/platform/subscriptions/tests -v
python tools/check_workstream_contract.py workstreams/platform/subscriptions/fixtures/request-follow_topic.json workstreams/platform/subscriptions/fixtures/result-follow_topic.json
python -m unittest discover -s tests -v
python -m orkestra validate
node --test tests/launchpad.test.js
python -m orkestra assembly examples/assembly-municipal-personal.json
python tools/verify_upstream.py PATH_TO_EXPANDED_SMARTDUMP.zip
python tools/verify_ecosystem.py PATH_TO_EXPANDED_SMARTDUMP.zip
~~~

Validate every listed request/result pair (15), not only the example.
