# OrKestra delivery program — 170 coordinated assignments

This ecosystem edition supersedes the 13-repository campaign and retains all 170 task IDs. It preserves the original 401-entry index and adds a frozen 55-component source catalogue, a binding-overlay contract, a scoped assembly planner and a third (educational) starter pack. The new prompts specify concrete artifacts, executable tests and dependency gates, not completed work.

## Assignment lanes

| Lane | IDs | Count | First output |
|---|---|---:|---|
| Role laboratories | R001–R100 | 100 | grounded functional model, workflow replay fixture, reusable role-centered scenario and variants |
| Environment compositions | E001–E040 | 40 | multi-role World models, minimal and full recipes, dossier seed candidates |
| Platform workstreams | P001–P024 | 24 | isolated executable module, contract, tests and proposed integration wiring |
| Integration gates | I001–I006 | 6 | reviewed role catalog, environment composition, integrated substrate, native owner qualification, authorized read/reconciliation frontend, release candidate |

The first 164 missions can begin independently against the frozen baseline. This does **not** mean deployed subsystems have no dependencies. Platform workstreams implement independently using explicit mock ports and contract fixtures; real connections wait for integration. Environment teams reference existing W IDs and reserved R-branch intents as possible reusable roles, not as already available runtime packs. Do not refer to a not-yet-produced sibling pack as a required local dependency. Integration decides which candidate fragments and models can be reused without duplication.

The campaign is deliberately more granular than one branch per sector. Each role assignment analyzes the actual source scenario and pattern graph, including roles, decision identities, guards, proof and interruption. Role labs do not mechanically create one deployed World for one person. A role-centered reusable model is a design fragment, to be composed into realistic cross-role boundaries. World models may be instantiated only when isolation and authority call for a separate native World.

## Frozen contribution paths

- Rnnn: `library/packs/role-wNNN/0.1.0/`. Required pack.json, bindings.json, README.md, REVIEW.md, replay.json (synthetic), and a role mapping note. The pack references source W IDs and the locked index. The replay remains documentary/fixture; it must not claim native owner execution.
- Ennn: `library/packs/env-<slug>/0.1.0/`. Required pack.json, bindings.json, README.md and REVIEW.md; optional synthetic examples. Include minimal and richer organization recipes, scenario/rehearsal evidence, source research with rights/freshness qualification. No editing sibling files.
- Pnnn: `workstreams/platform/<slug>/`. Required executable module.py, tests/, INTERFACE.md, REVIEW.md, contract fixtures. Implement the real local algorithm/port boundary, not a description-only essay. See [workstream envelope](14-workstream-contract.md). Components are staged for central code review; no auto-discovery or automatic execution of untrusted branch code.
- Innn: `workstreams/integration/<slug>/` plus reviewed patches/archives in a staging location. Follow gates and only integrate approved contributions. Do not edit the baseline until required approvals and source checks are satisfied. The user receives an explicit reviewed change set.

Do not modify the shared core, existing registry index, schemas, or other branch namespaces in independent R/E/P tasks. If a missing shared contract blocks work, implement only your candidate extension in your own namespace, report the gap, and let integration reconcile versions. Actual Git branches are optional; each conversation can return a ZIP with repository-relative paths.

## Dependency gates

```text
R001..R100 ──> I001 role library admission ──┐
E001..E040 ────────────────> I002 environment integration <──┘
P001..P024 ──> I003 platform assembly and service contract review
                             │
            I002 + I003 ──> I004 owner-native compiler & lifecycle qualification
                             │
          I002 + I003 + approved read boundary ──> I005 personal view/reconciliation/UX
                             │
            I001 + I002 + I003 + I004 + I005 ──> I006 release/quality gate
```

I001 and I003 can run once their respective batches arrive; I002 needs role review and environment candidates. I004 cannot perform real build or promotion until explicit owner approval and authoritative native contracts; it must report a blocked gate if absent. I005 is independently testable with fixture ports but production read integration remains blocked until authorized adapter qualification. I006 consolidates accepted systems and reports what actually works. No task counts alone prove implementation or production maturity.

## Programme execution

1. Download the same revised repository ZIP. Retain the expanded 55-repository SmartDump for source verification where available.
2. Copy one assigned prompt into each branch, attach the same baseline ZIP where inherited files are unavailable. No branch silently invents source references or contracts. Each new pack uses a pinned capability sidecar and assembly request; each P module lists actual owner evidence and blocked ports.
3. Track returned packs and workstream archives by ID and digest. Keep each namespace independently reviewable.
4. Integrate by explicit gates, reject unsafe/unreviewed source content and competing bytes for the same identity.
5. Test combined scenarios: personal + municipality + regional/provincial/national/international source references; enterprise multi-role; independent permissions, source corrections, disagreement and fork. Native owner operations require approved actual adapters, not the simulator result.
6. Publish a traceable release candidate only after maintainer confirmation. Document remaining blockers, tested scope, version and deployment/resource limits.

The branch launchpad includes all prompts offline, categorized by lane and collection. Copy state is session-only and green only after a successful clipboard or browser-copy fallback; if blocked, the selected prompt remains available for manual copying. No persistence.
