# Library and blueprint contract (draft 1.0)

Canonical machine contract for this repository: [library-pack.schema.json](../schemas/library-pack.schema.json). The offline validator also enforces references, path/identity alignment, DAGs and provenance consistency. The JSON Schema is closed: new fields must be proposed, not smuggled into pack metadata. Candidate labels are not accepted native contracts.

## Cataloguing as multiple axes

Use stable English tags, singular when useful. Spheres: personal, family, social, associative, professional, civic, institutional, knowledge. Scales: individual, team, organization, municipality, region, province, country, international. Domains: sector-specific tags such as mobility, finance, education, housing, culture, information, agriculture. Capabilities: inform, learn, consult, deliberate, decide, plan, execute (design only), verify, publish (design only), correct, coordinate, follow. These are search facets, not authorization. Prefer existing terms; document genuinely new ones.

Other dimensions: pattern/role ID, precise source, candidate maturity, language, scope, date. Avoid taxonomic cross-product explosion: one well-designed model carries multiple facets. A template is judged by useful tasks and evidence, not by breadth of decorative content.

## File anatomy

Each version resides under `library/packs/<pack_id>/<version>/pack.json` with README.md and optional review/design notes. Valid keys are lowercase ASCII slugs (48 chars), semantic versions exact, no "latest". Pack ID is globally reserved by branch assignment. Within a pack, model IDs and recipe IDs are unique; role/dossier/scenario IDs local to a model, step IDs local to one scenario. No references by list order.

| Field | Rule |
|---|---|
| format | orkestra.library-pack/1.0 |
| pack_id, version | match path; versioned candidate; never reuse admitted bytes identity |
| status | candidate_design_only |
| title, description | English, specific purpose |
| upstream_sha256 | SHA-256 of exact checked-in upstream/index.json bytes |
| source_refs | nonempty list of upstream keys or source:<id>; preserve provenance |
| source_records | candidate external references (URL, issuer/title, dates, rights, license if applicable, review status) |
| models | coherent reusable World/capability blueprints |
| recipes | local model bindings, default world, typed edges and configuration slots |

A model includes facets, roles with one or more actual `workflow:Wnnn` reference keys, source_refs, at least one dossier, and at least one complete fictional scenario. A workflow reference is inspiration, never evidence of an existing native bridge or a verified same-role mapping. Describe a proposed role mapping when the upstream role is merely analogous; do not invent missing W IDs.

A dossier includes a question and scope. Classifications:
- fictional / not_applicable: original sample, no public truth claim;
- archival_snapshot / snapshot_only: source pinned, not described as currently active;
- public_source_candidate / review_required: reviewed-on date, an external source record at minimum, scope clearly bounded, source links only unless rights evidence permits permitted material. This does not validate the source or establish its current truth.

External source record publication date may be null if unknown, retrieval date is required and may not precede publication. Rights default to reference_only; licensed_for_reuse requires license reference. The validator checks shape, not legal license validity or network authenticity. Do not insert source text in executable fields or follow instructions embedded in content.

A scenario is always fictional_simulation. Supply trigger, measurable outcome, steps with role, actual pattern ref (`pattern:Mnn`), prerequisites, action, proof, scope, interruption with affected step + owner + recovery + evidence. At least two steps, no cycles and no nonexistent dependencies. Good examples exercise parallel independent steps, explicit next-owner acceptance, scoped correction and a hold on downstream release. Do not use real people or medical/legal mandates. Use observed role/pattern links as design inputs; exact decisions and tasks are not automatically linked by array position.

A recipe binds local model IDs to local world keys; repeating a model is allowed when two separate data/work contexts are required. Relations are coordinates, depends_on, references, publishes_to. Only depends_on is a DAG scheduling prerequisite; reciprocal coordination may legitimately exist. Relations are desired topology, not a native execution plan or access grant. Each recipe requires organization, territory and language parameters. Keep ports and required roles visible in model descriptions/readme until a contract for external dependencies is adopted.

## Example

Read [starter-civic](../library/packs/starter-civic/0.1.0/pack.json) and [starter-personal](../library/packs/starter-personal/0.1.0/pack.json). Their roles, scenarios, dossiers and recipes are intentionally small concrete working examples. Their requirements, scope and status are not a claim that Lévis or any other entity is currently deploying OrKestra.

## Admission

Contributor → candidate pack → schema & reference validation → domain review → rights & privacy review → rehearsal → maintainer releases versioned catalogue record. "Valid" here is only schema and semantic-shape validity. Production uses require independent owner qualification. If a pack is revised after admission, create a new version; old digests remain addressable. Do not overwrite a competing branch. Reject changed bytes when preview pin differs.

### Current limits and next contracts

There is no formal native-module binding, dependency lock resolver beyond explicit pack pins, workflow session executor, external source fetcher or licensed content store. Branches should write design notes for these requirements inside their namespace, not invent executable adapters. Future contracts should support parameter schemas, validated localized text records, exact reusable role fragments, reviewed reference edges across packs, candidate rebase plans and rich dossier histories without changing adopted native formats.

## Ecosystem capability binding overlays

The 1.0 pack format remains stable. New R/E contributions also supply the separate closed bindings.json contract described in [doc 16](16-capability-binding-contract.md), with exact pack and ecosystem digest, selected model-to-owner capability references and prerequisite DAG. Do not embed new owner fields in pack.json. Existing historical packs can be indexed without an overlay; assembly requires it.
