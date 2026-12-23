# Sources, observed inventory and terminology

## Internal source basis

Partial SmartDump provided by project owner dated 2026-12-23. DELIVERY_MANIFEST.json is PARTIAL; documentary export excludes selected items. This edition retains the previously extracted source index from actual manifest and workflow files, plus a separately pinned 55-component catalogue from the expanded capture. It does not claim a live checkout, current DB visibility, completeness, or endorsed external institutional partnership.

`library/upstream/index.json` contains 401 reference entries, including:
- 7 canonical Universe manifests and 68 World manifests under Konnaxion-Worlds universes/;
- 10 legacy world pack manifests; 13 Canada–Quebec historical dossier selectors;
- kOA-Workflow 1.2.1: 100 roles, 60 patterns, 80 operations, 40 principles; 13 case references, 5 starter recipes, 5 example-file pointers.
Each entry has archive name, exact relative locator, SHA-256 of referenced **file bytes**, status snapshot_reference_only, optional source version or record id. For arrays like data/patterns.json, all entries pin the containing array file, not a separate digest per record. Some universe/world/dossier titles are stable technical keys rather than translations. The index is not a license grant or a copy of corpus contents. Verify exact original data when interpreting specific source content.

| Archive | Primary inspected paths |
|---|---|
| Konnaxion-Worlds_Code_snapshot.zip | README.md, README_UNIVERSES_NESTED_V3.md, universes/*/universe.yaml, worlds/*/world.yaml nested under each Universe, legacy-world-packs/, docs/Technical-Reference/Worlds/20_UNIVERSES.md, 21_UNIVERSE_PACKS.md, 23_KRISTAL_V7_BOUNDARY.md, 07_SEEDS_RELEASES_SNAPSHOTS.md, backend/konnaxion/worlds/models.py |
| Konnaxion-Universe-Worlds-Manager_Code_snapshot.zip | docs/KX_UNIVERSE_PACK_V1.md, docs/STANDARD_OVERVIEW.md |
| Konnaxion_Code_snapshot.zip | docs/Technical-Reference/KRISTAL_V7_INTEGRATION.md |
| kOA-Workflow_Code_snapshot.zip | README.md, docs/composition.md, data/roles/W*.json, data/patterns.json, operations.json, principles.json, cases.json, recipes.json, examples/, wiki/Mosaic-Integration.md |
| Katalyse documentary export | docs/08_CORPORA.md, docs/foundations/KNOWLEDGE_RETURN_LOOP.md |

The observed legacy Canada/Quebec dossier list contains historical debate topics. Do not reuse parties, views, scores, dates or votes as current states. The civic starter is fictional, anchored to existing design references rather than to a real present-day event. Real source candidates require dated retrieval, jurisdiction, actual authority and rights review.

## Expanded capture

55 nested code snapshots; 42 newly supplied, 13 common. File CRC/size comparison found only KonnaxionDiag source changes among those 13 apart from generated index files. Manifest PARTIAL: 4,886 included documentary files, 105 skipped. The old 401 source refs are kept immutable, new catalogue includes 62 exact file-byte evidence hashes across 55 owners. C0 baseline inventory has 55 owner records but only 39 names overlap the supplied snapshot; do not conflate the two. Verify `tools/verify_ecosystem.py`. See doc 17.

## Terms

- **Model**: reusable design grouping roles, dossiers and scenarios around a coherent work/data boundary.
- **Recipe**: composition of local model bindings and relationships; candidate source for review.
- **Pack**: immutable-by-admission versioned candidate library contribution.
- **Universe / World / WorldRelease**: owner-native grouping, isolated work boundary and exact versioned physical materialization; not synonymous with templates.
- **Affiliation**: relationship between person and context, not necessarily a storage boundary or read grant.
- **Dossier**: contextual topic/question or work subject requiring explicit ownership, source and lifecycle.
- **Reference**: versioned pointer to a source, not implicit access, identity or data copy.
- **Fixture**: synthetic input used in offline testing. Its claims, permissions and mandates are not real.
- **Projection**: authorized reduced read view linked to exact owner origin; not a copy of owner database.
- **Reconciliation**: scoped candidate comparison and human/owner review without erasing source provenance.
- **Qualification**: independently verified capability within named version, environment, operation and scope; never inferred from a documentary or schema validation result.
