# Master execution plan

## Baseline and boundaries

The supplied 170-branch baseline and expanded source capture are immutable reference inputs. The 401 upstream references and 55 owner records remain frozen. All new tests are local fictional simulations. Owner domain, permission, source custody and runtime authority remain external.

## Work allocation

| Batch | Exact assignments | Reserved work | Dependencies |
|---|---|---|---|
| A | R001–R100 | role packs | frozen inputs |
| B | E001–E040 | environment packs | frozen inputs; no sibling runtime imports |
| C | P001–P012 | platform | explicit injected fixture ports |
| D | P013–P024 | platform | explicit injected fixture ports |
| E | I001 | role admission | all R candidates |
| F | I002 | environment assembly | I001 and all E candidates |
| G | I003 | platform assembly | all P candidates |
| H | I004 | native qualification | I002, I003, explicit owner approvals |
| I | I005 | personal/knowledge interface | I002, I003, authorized read boundary |
| J | I006 | release gate | I001–I005, including documented blockers |

Every assignment retains its prompt, namespace, pin and independent artifact digest in ledger.json. A candidate may be locally tested but still require individual human domain review. A missing dependency or approval blocks qualification, not local design work. No live connections, credentials, publication or deployment.

## Admission workflow

1. Verify source capture, baseline, namespace allowlist and file types. Do not execute source snapshot code. Check additions only against frozen hashes.
2. For candidate packs, validate schemas, source and binding pins, scenario/role references, local recipes, and replay as available; run per-pack pinned previews, all recipes and cross-scope negative tests.
3. For platform modules, inspect source and contracts before running isolated tests; check envelope correlation, dependencies, denial and repeatability. Cross-port wiring requires explicit reviewed mappings, not implicit shared state.
4. Stage review manifests with exact file hashes and results; preserve incomplete requirements rather than admitting on count or schema alone.
5. Run consolidated baseline plus new tests. Record discrepancies, gate blockers and rollback guidance. Native qualification, publication and deployment require separate approval.
