# R035 — Municipal project coordinator

**Candidate design only · fictional simulation · version 0.1.0.**

The permit says open but the gate is shut. Reconcile a civic reopening authorization, a reported obstruction, a field observation, a corrected delivery-gate marker and the vendor's view. Authorization does not prove physical access. A candidate notice does not constitute publication, and a verified reader view does not constitute acceptance. This pack is a reusable capability, not a native single-role World, operational access service or routing engine.

## Model and recipe matrix

| Local model | Functional boundary | Roles | Scenarios | Dossiers | Recipes |
|---|---|---|---|---|---|
| `capability` | Discrepancy intake, independent permit and field evidence, reconciliation and candidate notice | Coordinator, permit clerk, site supervisor, vendor | `original`, `transfer`, `correction` | `ticket`, `timeline`, `map-correction`, `campus-scope`, `evidence-revision` | `focused`, `review-context` |
| `delivery-notice-review` | Scoped, minimized, version-specific candidate reader projection and confirmation | Coordinator, vendor | `projection-review` | `notice-review` | `review-context` |

Both recipes default to `lab` and accept organization, territory and language parameters. The focused recipe uses one bounded multi-actor laboratory. The review-context recipe adds the separate `review` model with typed candidate dependency and publication-reference relations; the latter is not an authority or data-transfer grant. Real operational ticket/field work, civic decision/notice authority and vendor-specific reader context remain independently owned. No shared private records or native cross-Universe links.

## Role responsibility and source coverage

| Role | Sees / receives | Owns or proposes in this rehearsal | Acceptance or boundary | Verified source association |
|---|---|---|---|---|
| Municipal project coordinator | Private discrepancy, permit extract, site observation and scoped reader feedback | Ticket reconciliation, request for corrected marker, candidate status notice | Clerk confirms authorization, supervisor provides field evidence, owner decides real release, vendor confirms usability | W035 focal role |
| Permit clerk | Scoped authorization record and discrepancy reference | Dated extract naming gate and authorization time | Coordinator compares it; clerk does not certify physical access | W035 named collaborator; W036 Public service counter clerk is an analogy, not the same authority |
| Site supervisor | Discrepancy and relevant gate description | Dated observation of physical gate, corrected site marker and revision | Coordinator reviews matching gate; supervisor does not publish the civic notice | W035 named collaborator; W064 Site inspector is an analogy, not an exact role |
| Vendor | Only eligible notice projection for own context | Scoped reader observation and usability confirmation or refusal | Coordinator receives confirmation; vendor has no permit, ticket or publication authority | W035 named collaborator; W071 Truck driver is an analogy, not the same mandate |

W035 source is `kOA-Workflow_Code_snapshot.zip` / `data/roles/W035.json`, SHA-256 `1c3dac8514f85f56e30e8aaeeede78482b43e6b24429af89852a8759f01d8e1b`. W035 originates in `case:ksm-roadworks`. Kontexte frame `carte-incomplete` is a candidate analogy only, verified in the existing frame catalogue, not an adopted mission or native binding. No separate exact lead-role IDs were found for permit clerk, site supervisor or vendor. The analogous W references aid review, not grant permissions. Source-native IDs below are mapping references; local step IDs are not native decision IDs.

## Original decision coverage (W035)

The original case and two variants retain this graph. See `replay.json` → `decision_mapping` and `scenarios[].evidence`. The source guard means that the source flags review; it does not confer authority. Every proof below is fictional.

| Native decision | Pattern | Actor | Local step / prerequisites | Source guard and review |
|---|---|---|---|---|
| D01 | M40 | Municipal project coordinator | step-01 / none | false: report conflicts with authorization; closed pending field report |
| D02 | M38 | Permit clerk | step-02 / step-01 | false: dated authorization, exact gate |
| D03 | M17 | Site supervisor | step-03 / step-01 | false: dated observed opening, exact target gate and verification |
| D04 | M23 | Municipal project coordinator | step-04 / step-02, step-03 | true: compare exact IDs/labels; preserve authorization vs observation/verification times |
| D05 | M48 | Municipal project coordinator | step-05 / step-04 | true: hold until matching reviewed marker, field revision, exact audience and minimized notice; check fictional vendor view |
| D06 | M36 | Vendor | step-06 / step-05 | true: match notice digest/revision and delivery marker; confirm usable route independently |

Source interruption, **before D05, M42**, coordinator: “The map pin sits on the pedestrian entrance.” Request a corrected location from the site supervisor and rebuild the map preview. Proof: delivery marker matches the gate on the site record. Local recovery requires the old and revised marker references/digests, site evidence and supervisor confirmation; D01–D04 remain completed while D05–D06 block. Original source place names in the map are Orgo, Konnaxion and Kor design references, not installed addresses, native navigation or access.

## Rehearse and compare

Run the local checker from the repository root:

```sh
python library/packs/role-w035/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w035/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w035/0.1.0/assembly.json
```

Inspect each case's `initial`, `evidence`, `interruption`, and expected blocked/recovered/final states in replay.json. Start with closed-pending-field-report revision 1, process D01, then D02 and D03 independently, check D04, pause on the scoped exception, recover only the impacted branch, review D05 candidate notice revision 2 and finally request the independent D06 confirmation. If a field report is missing or wrong-gate, D04 onward cannot conclude; a missing report is not contrary evidence. The local checker checks supplied data and negative fixtures, not a workflow executor, authorization policy service or real map.

| Fictional case (UTC) | Distinct interruption and evidence | Verified gate access | Corrected notice first seen in candidate vendor view | Result |
|---|---|---|---|---|
| `original` · Mill Borough market, 2030-04-03 | Wrong pedestrian pin; retain permit and valid field proof; supervisor provides delivery marker revision 2 | 09:12 | 09:19 | 7 minutes; fictional usable-route acknowledgment 09:22 |
| `transfer` · Cedar Campus receiving team, 2030-05-14 | Wrong organization/audience request; return no payload; restrict reader to receiving context. Retain valid permit and field evidence. Not a public campus notice. | 10:05 | 10:13 | 8 minutes; fictional acknowledgment 10:16 |
| `correction` · Quay Borough depot, 2030-06-07 | Wrong service-side gate observation refused; old record retained as history; retain permit/ticket, block D04–D06 until new target-gate field revision 2 and corrected marker | 14:20 | 14:29 | 9 minutes; fictional acknowledgment 14:31 |
| `projection-review` | Private contact in draft; refuse exact draft, other scope and stale revision; admit only minimized candidate for own context | Uses market evidence | Uses same market observation | Projection-only check, no additional completion or metric |

**Source success measure:** Minutes between verified gate access and the corrected notice appearing in the vendor’s view.

Subtract the verified-access instant of the matching eligible field revision from the first corrected candidate view instant, not the authorization, first reported obstruction, preview-build time or vendor acknowledgment. Undefined while a correct view is absent. Refusal of D06 does not erase already observed D05 metric but prevents a complete rehearsal. All times, point labels, evidence, sites, views and receipts are invented for this local fixture, not reports about actual locations or approvals.

If the owner qualifies its own environment, inspect W035 in the captured `kOA-Workflow-Studio.html` using its 100 roles view, W035 role brief, decision route and interruption rehearsal (R1 before D05). Compare D01–D06, pattern references, guard flags and recovery proof against the source; use owner's supported tooling and qualified boundary, not OrKestra step IDs as native execution inputs. Studio/native execution was not performed here.

## Privacy projection and owner boundaries

| Restricted, never projected | Eligible fictional notice fields only |
|---|---|
| Vendor contact stub, vendor private message, private ticket ref/case note, internal permit record, superseded wrong-gate observation, internal acceptance note, operational case and unrelated context data | Fictional label, notice ref/revision, audience, context, gate ID and label, observed opening time, verified-access time, field reference/revision, candidate status, delivery marker reference/revision/gate ID/label/schematic point/digest |

Projection is allowlisted, bound to a matching context, audience, field/notice revision and digest. No permit issuance authority, credentials or identity is inferred. A schematic point is not a real coordinate; no actual routing performed. Reader request and acceptance remain separate scoped fixture records. Original and correction public-*candidate* notices are not public releases; transfer is receiving-only. Any eventual public fields require owner's separate access, release and receipt review. All data is fictional, with no real names, contact addresses or permission.

## Composition and reuse

`composition.json` previews `focused` with exact pack bytes; `assembly.json` assembles the same pinned pack in two explicitly distinct contexts, Mill Borough and Cedar Campus, using focused and review-context recipes. Candidate world keys are distinct. Incorrect pins and duplicate scopes reject. Required native handoffs are **blocked** in both contexts; no native effects, imports, owner approvals or cross-scope access.

Suggested future recipes: combine with R033 public delivery commitments, R034 conflict/access disclosure, R036 counter-service handling, or environment-level municipal delivery and public information models after maintainer and owner review. These are proposals, not dependencies or knowledge sharing. Real civic decisions and release belong to Konnaxion and its qualified owner controls; real operational case/task/effect belong to Orgo. Kor vendor view and any publication interface require separate owner-qualified contracts, rights and actual reader receipts. Katalyse research-return is optional and never operational truth, canonical decision or publication; KeyFlow parameter forms are reference only. Workflow and Kontexte retain native definitions. No Worlds Manager activation, DaaT, IK, navigation resolver, real permit check or native work mutation. Exact evidence locators, local dependency order and required/optional classification are in bindings.json; approval, deployment, source rights and interface applicability remain unresolved (see REVIEW.md).
