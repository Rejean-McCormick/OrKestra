# Parallel contributions and maintainer integration

The project is deliberately optimized for separate conversation branches. Every author starts from the **same** OrKestra baseline, SmartDump (if needed), and a single assigned prompt from the offline launchpad. Each branch owns a unique namespace and may write only inside `library/packs/<assigned-pack-id>/0.1.0/`. No remote repo access is needed. If missing the files, request the baseline ZIP instead of inventing schema or source refs.

## What to return

- pack.json conforming to schemas/library-pack.schema.json; exact upstream index digest.
- README.md with purpose, model/recipe catalog, source map and mapping caveats, role/workflow coverage, parameters, example rehearsal, realistic interruption, limitations.
- REVIEW.md with factual/source/rights review, no personal data, no actual deployment, known gaps, proposed contract changes (notes only), validation result and candidate maturity.
- Optional English design notes or synthetic plain JSON under the same pack directory; no executable payloads, real/private records, mirrored works or owner-specific runtime code.
- ZIP containing only `library/packs/<assigned-pack-id>/0.1.0/` (matching repository-relative layout), plus short summary listing files, pack SHA-256, suggested integration tests. Do not send the entire baseline back, alter shared files, or overwrite another namespace.

Contributions can complete in any order. Use only pinned upstream reference keys and local model IDs. Do not reference a sibling branch's pack until maintainer integration review; propose shared overlaps by notes. Existing starter packs are examples, not mandatory dependencies. Branch assignment targets breadth and quality, not fake comprehensive coverage.

## Expanded program

The 170-mission program in [docs/13-parallel-program-170.md](13-parallel-program-170.md) includes 100 role labs, 40 environment packs, 24 executable platform module workstreams and 6 integration gates. The data-pack contribution rules on this page apply to R/E; P/I use the explicitly assigned workstream paths and [platform envelope](14-workstream-contract.md). Never merge or execute unreviewed workstream code.

## Steps

1. Read AGENTS.md and referenced docs, schema and three starter packs. Inspect upstream index and actual archives only as needed; verify pinned IDs/hashes and rights before citing detailed material.
2. Reserve assigned pack ID and version by its unique prompt. Compute both frozen upstream and ecosystem catalogue digests from actual bytes. Write bindings.json per doc 16, exact pack digest, owner capability, evidence locator and local dependencies. Write JSON using English and source pointers.
3. Design multiple coherent reusable models (scope reasonably small) with appropriate roles/patterns, realistic fictional dossiers and scenarios. Every scenario has evidence and interruption/recovery; no redundant "Hello world" copy.
4. Provide recipe(s) for practical composition. Do not duplicate an upstream World because you can reference it; distinguish inspiration from dependencies. Keep the number of models finite; focus on realistic reusable boundaries. Recipe relations remain local to one candidate Universe.
5. If working in civic/current domains, source-backed dossier candidates must include verified primary/public source links, dates and review limitations. If external access unavailable, declare missing research and keep examples fictional/archival. Never fabricate real current facts. Branch outputs cannot claim production-level validity.
6. Run `python -m orkestra validate`; `python -m unittest discover -s tests -v`; if possible compile a local synthetic composition request with exact new pack digest. Also run a pinned synthetic assembly request under the new contract. No shared example edits; put request within own namespace if necessary. If dependency/install/runtime unavailable, report exactly which check is not run.
7. Return only the assigned files, exact SHA-256 and a summary. Do not push, deploy or promote.

## Merge protocol for maintainer

1. Review ZIP archive for path traversal, symlink/executable entries, unexpected shared modifications, private data and namespace/version conflicts. Stage outside target then copy only permitted files. Reject unsafe packages.
2. Compare both pinned source index and ecosystem catalogue digests; reject missing binding overlays for new R/E submissions. If baseline mismatch, stop and ask for rebase/review; do not globally replace index.
3. Validate each pack independently, then entire catalogue, including semantic graph and source references. Inspect source rights, factual statements and scenario quality. Require explicit review for overlapping functional models; do not silently merge IDs by name.
4. Handle two identical pack/version candidates by exact byte hash; conflicting bytes require separate version or owner decision. Record admission status outside closed draft format if needed.
5. Build combined preview using explicit selected pack refs and digests. Verify namespaced world keys, default, graph consistency, real dependencies still marked review required. Replay representative scenarios using appropriate kOA-Workflow owner tooling after validation.
6. Keep source and template versions auditable. Merge only validated reviewed candidates; do not infer qualification. Later native conversion requires owner's separate approved adapter.

### Reviewer checklist

- [ ] Identity/path/version/digest match and unique.
- [ ] English text, actual source IDs and evidence scope.
- [ ] Classification and rights, no false live status, no personal records.
- [ ] Rationale for World model boundaries and role workflows.
- [ ] Complete DAG, proof, interruption and recovery.
- [ ] Multiple reusable models and at least one useful recipe.
- [ ] No new undeclared fields, invented profiles or native import claims.
- [ ] Validation/test results or honest blockers; output scoped to namespace.
