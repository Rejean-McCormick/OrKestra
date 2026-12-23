# Architecture and authority

> Ecosystem edition: [the complete owner map](17-ecosystem-owner-map.md) and [capability assembly plane](15-ecosystem-composition.md) extend this retained pack model. C0 remains the architectural authority; no runtime state is copied.

## Purpose

Konnaxion already has versioned Universe/World seed packs, and kOA-Workflow has scenario patterns and role workflows. OrKestra is the missing design and coordination layer: discovery, configuration, composition, preview, controlled cross-domain reference planning, and portable library contributions. The catalogue can grow without forcing every blueprint to become an active World. Actual deployments remain finite, tenant-scoped and owner-controlled.

The primary user journeys are:
- a person selects a role and obtains a useful workspace blueprint;
- an integrator combines departments, professions and activities into a client-specific draft;
- a municipality, region, province, country or institution begins with a structured foundation, then maintains dated public dossiers;
- a participant follows multiple independent Universes and sources; she can inspect authorized publications and responsibilities through her own lens;
- a reader compares complementary or divergent accounts of a topic without silently replacing either source.

## Layers

```mermaid
flowchart TD
 A[Upstream source registry: exact versions and digests] --> B[OrKestra library packs]
 B --> C[Faceted discovery]
 C --> D[Composition request]
 D --> E[Deterministic candidate preview]
 E --> F[Owner-reviewed native conversion and preflight]
 F --> G[Worlds build / release / promotion]
 G --> H[Owner-approved versioned publications]
 H --> I[Authorized personal view]
 H --> J[Kristal / Kristall comparison proposals]
 J --> I
```

Steps A–E are offline in the reference implementation. The ecosystem-edition assembly planner adds pinned per-context capability bindings (doc 16), with unresolved owner-native handoffs. F–H are integration targets, not implemented connections. I and J have synthetic, local fixtures only.

## Authority matrix

| Concern | Owner | OrKestra responsibility |
|---|---|---|
| Universe membership, topology, World isolation, physical Release | Konnaxion Worlds | Draft desired bindings, no mutation |
| Shell, user context and owner-readable views | Koali Spaces / Wormhole / Kor and respective owner apps | Propose projection contracts and navigation |
| Workflow designs, role IDs, simulation decisions and patterns | kOA-Workflow | Pin and adapt design references; never certify actor mandates |
| Task execution/assignment | Orgo where adopted | Link to exact owner reference, no assignment |
| Kristal state, subjects, semantic IDs, Mesh, provenance | Kristal/Kristall and mapping owners | Draft comparison using exact references, preserve source semantics |
| Cross-system effect protocol | Interaction Kernel profile owners | Require adopted profile and tests, never invent profile |
| Identity, membership, policy, source licensing | Konfid / IdP, local applications and source owners | No independent grant, must resolve permissions on use |
| Research and evidence synthesis | appropriate owner; Katalyse may propose results | Include candidates, preserve qualification |
| Agent mission runs | Konductor | Pin proposed run request; no execution or effect ledger |
| Frames and educational simulation | Kontexte / Kompose | Reference mission/frame and rehearsal artifacts |
| C0 portfolio and owner contracts | kOA-Digital-Ecosystem | Reference owner map, not a second architecture registry |
| Catalogue/recipes/composition intent | OrKestra | Own versioned draft structures and provenance |

## The separation of concepts

A pattern describes a repeatable transition. A workflow is a role-centered route of decisions and evidence. A World model groups coherent roles and scenarios. A recipe binds several models into a blueprint. A Universe Pack is a native Konnaxion composition artifact and a World Pack is a native seed artifact. A WorldRelease is a physical isolated materialization. An affiliation is not a World. A source of knowledge is not necessarily an Universe. A personal view is a projection, not a tenant with a shared business-data schema.

A single role participates in many worlds; a world can include many roles. New Worlds only where work/data authority or independent lifecycle requires it. Similarity between model names does not establish identity. Model sharing at design time means referencing immutable designs, not reading another tenant's rows.

## Invariants

1. A catalogue preview cannot build, promote, activate, authorize or publish.
2. All library selections identify pack_id + exact version + exact bytes SHA-256. Upstream references pin an exact index digest; index record IDs and source hashes do not grant rights.
3. Composition combines designs, not live data. No SQL/ORM cross-World join or universal business schema.
4. Runtime origin, when used, includes stable instance/Universe/World/exact Release/publication type-key-version and digest as appropriate. Display names alone cannot resolve identity.
5. Cross-Universe relations are proposals/references, never native WorldRelation or WorldSubscription. Current owners enforce same-Universe constraints.
6. No authority by similarity, role label, simulation evidence, graph edge, source popularity, or inherited consent.
7. Data, decisions, and evidence remain with owners; unauthorized content and metadata do not travel.
8. Source claims, derived statements, normative positions, observations, hypotheses and semantic links remain distinguishable.
9. Native conversion and deployment are separate, explicit reviewed phases, not a side effect of choosing a model.
10. English repository language; source text and language/version retained as source metadata.

## Why a separate repository?

The new shared concern is a catalogue and coordination planning domain, not a rewrite of the supported native engines. This allows branches to write data-only contributions in a common convention without competing over upstream runtime code. Any owner-specific adapter should be introduced separately with approved versioned contracts and proof. The attached snapshot is partial; adoption and production qualification must be checked in the actual owner repositories before integration.
