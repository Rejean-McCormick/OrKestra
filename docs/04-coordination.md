# Personal coordination and cross-Universe references

## Problem

One person may belong to a family, a company, a school, a city, a province, a country and communities. She may follow public sources without joining the issuing organizations. She may play different roles depending on context. She needs a coherent work and learning view, not a super-tenant combining all private data.

### Conceptual read model

```text
Person/account (owner-controlled identity)
  |-- affiliations: member of, role in (no inherited access)
  |-- follows: topic, public source, publication category
  |-- work refs: owner action/decision + exact context, when authorized
  |-- references: source artifacts and approved public projections
  `-- personal filters and local notes (private owner domain)
```

A topic may align several local dossiers via an exact approved subject mapping or candidate reviewed mapping. A personal page answers: what belongs to my selected context, what is actionable in my role, what changed, which source said it, what disagreement or dependency matters? It links to original owner UI. A follow preference is not a grant or an assertion of belief. Membership in an Universe is not permission to every World. Do not create a global relationship graph of all private affiliations.

## Transport and provenance

Current Konnaxion WorldRelation/WorldSubscription require the same Universe; use them only inside the appropriate native Universe with owner permission. Cross-Universe discovery and comparison must be a separate explicit reference/read contract. A permitted owner publication can contain a reviewed projection or artifact reference, stable instance + Universe + World + release, type/key/version/digest, access classification, dates and scope. Correct by new version or tombstone. The source owner remains authoritative; consumer may not mutate or bypass it.

For deployment, an owner-adopted service resolves identity and scopes, validates read requests against source ACL and release visibility, grants exact versioned reference, and responds fail-closed. Federation should never rely on ambient browser selection, user-supplied grants, origin hints, or direct DB joins. For cross-system writes or real deliveries require adopted profiles (where appropriate Interaction Kernel), idempotency, receipts, and exact owner policy. A coordination proposal is not execution authorization.

## Privacy requirements

Perform authorization before retrieval, indexing, sorting, counting or rendering. Do not reveal names, counts, timestamps, presence, hidden edges, summaries, failed authorization diagnostics, source paths or autocomplete suggestions for denied objects. Cache keys bind identity, policy, source origin and version; invalidate on revocation or policy change. A stale grant cannot authorize later reads. A consumer may not republish restricted content solely because it was readable. Distinguish unavailable/stale from denied in internal policy-aware logs; external results should not leak existence. Personal notes are not automatically exported. Users can filter, unfollow, revoke granted shares and inspect source provenance.

## Retained personal-view fixture behavior

[view-fixture.schema.json](../schemas/view-fixture.schema.json) and [personal-view.json](../examples/personal-view.json) contain only fabricated publications and fabricated exact grants. `python -m orkestra view examples/personal-view.json` demonstrates a restrictive projection: matching subject and exact origin (including release/revision) must be granted, explicit denial wins, revoked content omitted, duplicate origins rejected, no hidden counts or titles. Even public fixture publications need simulated read permission. Output only origin, title, summary, topic sorted deterministically. No auth service, real ACL, signed grant, revocation event pipeline, read adapter, user storage or UI shell implemented. Never export this API as a production authorization endpoint.

## Cross-scale mobility example

Region publishes a scoped synthetic transit notice; municipality supplies a synthetic notice for a street section; a company schedules delivery following its own authority. A resident can see permitted current publications across contexts without leaking company staffing or copying private municipal inspection records. A correction withdraws the old notice from active projection while the source owner preserves authorized history. Whether an item affects an individual task remains a candidate linkage, not an automatic task reassignment.

Future qualification: prove tenant isolation on two independently authorized native worlds, exact provenance and current permissions, denial secrecy including caches and metadata, explicit source revocation, replay/idempotency, deterministic failure on partial availability, and a real owner-authorized reading adapter.

## Owner-specific user experience

Wormhole already specifies destination search, exact resolution, return-to-origin preservation, revocation and role-based masking in an offline prototype. Koali Spaces owns admitted surfaces and routes; Kor owns filtered mobile projection. OrKestra supplies scope-bound PerspectiveSpec/design destination hints and links to owner references, not a second shell or global read store. Revalidate each native resolver and grant with the owner. Never move a private draft merely by changing contexts.
