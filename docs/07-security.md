# Security, safety, privacy and truth boundaries

## Threat model

| Threat | Required control |
|---|---|
| Cross-tenant data leak through topology | No shared business schema, no inferred access from relation, scope and ACL checked by owner |
| Revoked publication still visible | Versioned source and grant resolution, cache invalidation, tombstone/revoke, fail closed |
| Hidden item metadata leak | Filter before count/render/search; suppress denied metadata/IDs and sensitive errors |
| Pack poisoning and unsafe source instruction | JSON schema, duplicate-key rejection, limited paths, exact digests, untrusted source text as data, non-executable pack content |
| Forged permission via blueprint/role | Fixture permissions never runtime tokens; actual authenticated principal and mandates resolved by owner |
| Silent pack or source replacement | Exact versions plus content digests, immutable revisions, explicit successor and reviewed updates |
| Source rights violation | Curated allowed fields and source pointers; source-level license/provenance review; reference-only default |
| Untrusted factual synthesis | No truth by similarity, no fabricated quotations, separate claim/observation/opinion/hypothesis/derived result |
| Scope contamination in personalization | User/tenant/context/version/policy binding; minimize data, enforce retention and independent consent |
| Unsafe promotion or execution | Review, owner preflight, lifecycle permissions, no effects from read/preview |
| Resource exhaustion | Admission quotas, file/size/depth bounds, dependency/graph limits, cost estimation, process isolation in production |
| Identity and political profiling | User-controlled follows, no inferred beliefs, no general social score, avoid aggregating affiliations into public graph |

## Reference baseline limits

CLI reads local JSON only; does not contact network, execute plan contents, mutate world state or alter inputs. It rejects invalid schema, duplicate object properties, unsafe nonfinite numeric constants, unknown references, many semantic conflicts and symlinked pack roots. It does not validate actual identities, rights, external URLs, content hashes against remote owners, source facts, real ACLs, signatures, production resource limits or watch source changes. Treat packs as untrusted and review before running; don't expose CLI to an untrusted public request surface. No data beyond synthetic examples and public/reference metadata in this repository. Do not store keys, transcripts, medical records, personal details or evidence from real restricted worlds in Git or prompts.

Actual integration must enforce closed schema at service edge plus payload limits, cryptographic origin verification where required, scope revalidation and audit without leaking denied metadata. Native operations remain under owner-approved API credentials and policy. Record capability scope and accepted version, do not claim full TCK conformance without running the authoritative tests.

### Sensitive domain guidance for library authors

Use fictitious people, institutions and records for training. No clinical diagnosis, treatment/dose recommendations, individualized legal or financial advice, real credentials, policing operational tactics, personal profiling, security exploitation or actionable proprietary procedures. Workflows may demonstrate evidence receipt, role accountability, review, consent, handoff and correction; real substantive decisions stay with qualified professionals. Avoid stigmatizing groups or fabricating political positions. For children: minimize data and use consenting fictional guardian/school workflow. Public status does not automatically permit republishing confidential or copyrighted material.

### Reporting and release

Report source issue, pack ID/version/hash, reproducible steps, scope and impact privately to maintainer. Keep factual claims and review status accurate. Never claim "secure", "compliant", "production-ready", "TCK passed" or "qualified" from local draft validation. Define retention, revocation, backup and recovery with the owner for any actual implementation.

## Expanded owner and scope rules

Konfid provides security/policy control-plane capabilities; IdP assertion and app-local authorization are distinct. Capability ID, digest, workflow role, curriculum, translated label, graph edge or source preference never creates an application grant. The design catalogue may contain private repository metadata; do not expose it as an end-user registry. Each binding/assembly scope is independent. Real policy, release qualification and effects require separate owner adoption; no source access or live routing from the baseline planner.
