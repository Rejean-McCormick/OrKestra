# Working in OrKestra

- Read README.md, docs/01-architecture.md, docs/02-library-contract.md, docs/07-security.md, docs/10-contributing.md.
- OrKestra is a new design layer. Do not modify or vend Konnaxion Worlds, kOA-Workflow, Orgo, Kristal/Kristall, Da'at, or Interaction Kernel. Do not invent adopted contracts or qualified capabilities.
- A branch-specific library assignment may create files only beneath `library/packs/<assigned-pack-id>/<version>/`. Do not edit the shared upstream registry, schemas, engine, fixtures, prompt files, or other packs. Propose shared changes as an issue/note in that branch's own folder.
- Verify source identifiers, paths, exact versions/digests in library/upstream/index.json. Distinguish candidate recommendations, fictional examples, sourced statements, and incompletely verified claims. Never claim live civic status from an archive.
- Use English for repository text and schema labels; retain original source IDs/paths and quote/translate sources only if admitted and rights permit. Mark translations and review state.
- Pack IDs and revision numbers are immutable once admitted. Do not overwrite or silently update an admitted revision.
- Local validate/index/preview are read-only for library sources. Run `python -m orkestra validate` and `python -m unittest discover -s tests -v` before handoff. Report exact results, not imagined qualification.
- No remote execution, real-data ingestion, publish, deployment, promotion, external pack activation, personal data access, or writes to other repositories without explicit approval.
- The maintainer alone resolves cross-branch conflicts and version changes. No political truth arbitration by OrKestra; compare and propose without rewriting source.

## Extended 170-mission campaign

The prior data-only branch rule applies to R and E assignments. For P platform assignments, write real local code, tests, INTERFACE.md, REVIEW.md and fixture contract exclusively under the assigned `workstreams/platform/<slug>/` directory. See docs/13-parallel-program-170.md and docs/14-workstream-contract.md. No sibling imports or shared core changes until integration review. Integration I assignments use their own staging/review folders and may propose a reviewed patch to shared code only at their documented gate. Do not auto-run or deploy unreviewed contributions. Native effects and production authorization remain owner-approved.
