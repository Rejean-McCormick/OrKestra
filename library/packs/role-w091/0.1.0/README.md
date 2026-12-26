# R091 | Farmer — Two buyers for one apple harvest

`role-w091@0.1.0` — revised candidate design only, offline fictional simulation. The carrier moves Friday's farm pickup to noon. The school orders 12 crates from harvest H7 and the farm shop orders eight. The farmer reconciles changed timing, distinct crates, two accepted manifests, two private dated receipts and exact traceability. No real pickup, commodity transaction, transport instructions, product safety certification or native World activation.

## Roles and responsibility

| Actor | Sees / receives | Owns, proposes, hands off in this rehearsal | Acceptance and source relationship |
|---|---|---|---|
| Farmer | Private farm register, carrier time, both orders, individual replies, packing records and receipts | Allocates distinct crates (D01), seeks separate timing acceptance (D02), verifies held crate's exact packing entry and issues fictional replacement (M41), proposes separate manifests (D04), reconciles/locally closes both orders (D06) | Buyers accept own terms; packing lead verifies groups and releases held crate; driver accepts manifests; real closing authority remains owner. Exact focal W091 |
| Packing lead | Approved scope and packing entries, physical labels and groups | Verifies harvest/label/group (D03), sets unreadable crate apart, presents secondary tag to farmer; records return to verified group after replacement | Farmer verifies original packing entry and issues replacement; Packing lead observes release; W091 actor, W075 warehouse material handler / W076 shipping and receiving clerk analogies |
| Driver | Two separate accepted manifests for the fictional run, each buyer's receipt | Accepts manifest IDs, obtains buyer-issued dated receipts with actual crate list (D05), returns receipts to private farm register | Farmer reconciles receipts; W091 authored Driver, W071 truck driver / W072 delivery courier analogies, not exact collaborator IDs |
| Carrier dispatcher | Own carrier schedule and fictional pickup timing request | Provides revised Friday pickup notice | Farmer records current time; W091 carrier counterpart, W074 transport dispatcher analogy |
| Buyer A (school/institution) | Its own crate list and timing only | Confirms current arrangement, issues its own fictional received-crates receipt | Farmer receives reply and driver collects receipt; W091 school buyer counterpart, W060 procurement officer analogy |
| Buyer B (farm shop/community) | Its own crate list and timing only | Confirms or refuses timing for its own allocation; issues/corrects its own receipt | Farmer/driver review exact evidence; W091 shop counterpart, W041 Shopkeeper analogy |

No invented native role ID or authority. Buyer and dispatcher are material source counterparts, not additional native decision actors. Role analogies do not assert identity, rights, professional mandate or actual acceptance.

## Model and recipe matrix

| Local model | Boundary | focused | review-context |
|---|---|---|---|
| `capability` | Private multi-role harvest allocation, packing evidence, manifests and reconciliation | lab (default) | lab (default) |
| `buyer-handoff` | Independent prepared recipient-specific list/timing review; no private register access | — | review |

The second recipe uses a typed `references` relation from review to lab for a candidate owner-reviewed reference, not native data access, edge or grant. Organization, territory and language are parameters. The buyer-handoff subset uses M12/M47 as a review analogy; it is not a second native authored graph. Actual farm and carrier organizations retain separate private operational scopes; each buyer has its own scope, possibly separate Universe. Individual buyer notices, manifests to authorized driver and returned receipts require an adopted owner contract, exact recipient, scope, authorization and receipt. No common/global register.

Example `assembly.json`: reuse identical pinned bytes in Orchard H7 with `focused` and independent Grower Cooperative H9 with `review-context`; distinct organizations and territories, language en. Two contexts and separately scoped model previews; no shared private objects. Future composition candidates: role W041 shop receiving / W044 stock, W071–W076 carrier and labels, W060 procurement, W092 food processing lot traceability, E031/E034 if reviewed integration selects relevant boundaries. These remain conceptual proposals, not dependencies or assertions of sibling implementation. Language localization needs owner review and does not grant rights.

## Verified source mapping

`kOA-Workflow_Code_snapshot.zip / data/roles/W091.json` SHA-256 `a82a968bcf59126866386a9c4cc4f1bb383c82ee678d00318f997edf34f36801`. Source-native IDs retained only as mapping keys, not created native objects. Source places are design references.

| Native decision | Pattern | Actor | Local step / proof in each replay case | Source needs | Source guard / local criterion |
|---|---|---|---|---|---|
| D01 | M12 | Farmer | step-01; current carrier notice and load plan allocating unique harvest crates | none | false; current pickup, exact two disjoint orders account for harvest list |
| D02 | M47 | Farmer | step-02; two private attributable buyer replies accepting own crate list and timing revision | D01 | true; current plan and buyer-specific timing revisions, no refused/stale reply |
| D03 | M21 | Packing lead | step-03; separate original legible crate groups and one packing entry/secondary tag per crate | D01 | false; exact harvest, physical identity, order and distinct groups |
| D04 | M23 | Farmer | step-04; two driver-accepted manifests post M41, each exact reply, current label group and plan | D02, D03 | true; held crate released only after verified match and legible replacement; no gap/overlap |
| D05 | M53 | Driver | step-05; two dated receipts issued by respective buyers, exact actually received crate lists | D04 | true; scope, issuer, date, own accepted timing, manifest and exact crate correspondence; disputed receipt blocks closure |
| D06 | M59 | Farmer | step-06; reconciled private trace map and both orders closed; trace_query | D05 | true; one buyer, one receipt, one harvest per crate, seeded random query resolves correct result |
| Before D04 | M41 | Packing lead | interruption; hold, secondary tag, original packing-entry verification, farmer replacement and release | D02, D03 | source interruption; not a seventh decision; hold only affected crate |

False source guard never bypasses prerequisites or policy. D02 and D03 are independent. D03 records the original legible groups; after completion one label becomes unreadable in the rain. D01–D03 historical evidence remains intact; only one affected crate is held and current D04–D06 cannot progress before recovery. Match the secondary tag against exactly one original packing entry (harvest and order), obtain farmer verification and a distinct legible replacement superseding the old tag, confirm release by packing lead. All other labels and both replies stay unchanged. If a buyer refuses timing in the transfer case, D03 and the other reply survive; if a later receipt is disputed, the other valid receipt survives without premature closure.

Kontexte `stock-et-commande`, source-native **Le stock insuffisant / Les 24 invitations manquantes**, is an existing stock/commitment analogy only, not a W091 native map or duplicated frame. Exact catalogue locators: `docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md`, `docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md`. All source pins retained in replay.json.

## Synthetic scenarios

All dates, names, counts, identifiers, events, labels, communications and evidence are fictional. Friday 2031-06-06, local minutes of day; no actual trip, food-handling procedure, quality or safety determination.

| Scenario | Trigger and distinct recovery | Expected local result | Seeded random lookup |
|---|---|---|---|
| original / orchard-h7 | H7: pickup 09:00 → 12:00; school 01–12, shop 13–20; rain smudges 07 after packing check; match second tag to original H7 entry and obtain farmer replacement | 20 distinct crates, two accepted manifests and two receipts, both orders reconciled | seed 53, crate 20, 3 fictional minutes |
| transfer / cooperative-h9 | Cooperative H9: pickup 11:00 → 14:00; kitchen 01–08, member point 09–14; member point refuses first 14:30–15:00 window because volunteers unavailable, accepts revised 15:15–16:00 window; kitchen reply intact; smudged 11 recovered from original cooperative packing entry | 14 distinct crates, both buyers accept current own timing, two receipts, both orders reconciled | seed 19, crate 11, 4 fictional minutes |
| correction / orchard-h11 | H11: 10 programme crates, 7 shop crates; pickup 10:00 → 13:00; smudged 15 recovered, then second receipt disputed (includes 01 rather than 17); farmer requests correction; first receipt preserved, second buyer's new revision explicitly supersedes dispute and matches only own crates | 17 distinct crates after receipt correction; no premature closure; both orders reconciled | seed 71, crate 11, 5 fictional minutes |
| buyer-review / orchard-h7-review | Prepared fictional projection; no recipient review yet | only own crate list and timing, explicit scope/recipient check, no release or operational measurement | not applicable |

**Source success measure: Minutes needed to identify the buyer and pickup receipt for a crate selected at random.** The checker reproduces each seeded uniform selection over the sorted unique crate list with `random.Random(seed).choice(...)`; verifies the recorded query began after both receipts and ended with exactly the reconciled buyer and receipt for that chosen crate; reports recorded fictional elapsed minutes (identified minus started). It does not substitute execution latency, claim real performance or expose identity. Every crate, not only the selected one, must match the trace map. Dates and durations are authored test data, not actual results.

## Privacy and disclosure

| Farm register / restricted operational context | Candidate buyer-facing projection | Public/unrelated scope |
|---|---|---|
| Harvest packing entries, secondary tags, load plan, both orders, other buyer's list/timing, contacts, manifest IDs and receipts, correction/trace/closure record | Only own crate numbers and own timing: date, carrier pickup minute and own receiving start/end. Explicit same-farm exact buyer + review marker in local fixture before preparation | No publication; public_release_authorized false; no other scope access |

Driver's separate manifests contain only authorized trip data for the two groups in the private carrier context; buyer output never includes another manifest, reply, order, contact, or internal receipt data. The farmer can receive the respective buyer replies and receipts within an actual owner-authorized boundary, not through a shared database. Fixture projection validates D01 before preparing separately for a buyer; its distinct review context receives only a prepared candidate and checks recipient/scope, allowlisted fields and precise expected terms. Unknown recipient, wrong scope, absent review, unexpected nested fields or altered list fail. No actual message, owner approval, physical pickup or release. Local evidence consistency is not truth, signature verification, actual traceability or a grant.

## Owner bindings

- Required `koa-workflow.role-rehearsal` references on both models; use W/M decisions, no replacement Workflow Studio.
- Required `orgo.operational-work` handoff proposal on both models depends on its matching Workflow reference; native operational case/task/effect lifecycle belongs to Orgo. No actual manifest, notice, closure, transfer or record mutation. Adopted contract, authorization, supported exact request/receipt and owner qualification absent. Assembly must block.
- Optional Kontexte frame analogy, no dependence on a deployed mission.
- Optional `kor.mobile-projection` reference on buyer-handoff, corresponding to D02's source place. Kor projects authorized owner-filtered surfaces (and delivery/capture where qualified); no cross-tenant inbox, no message delivery or implicit grant. Real owner scope and delivery contract absent.
- Skope source discovery is for sanctioned source acquisition candidates; not required for supplied label/order evidence, no scans. Médiathèque accepts source/snapshot custody and integrity receipts, not operational pickup receipt authority or publication rights; no durable archive needed for synthetic fixture. Katalyse authorized research return with Keen Konnect retaining authority is unnecessary for this rehearsal. No gratuitous coupling. No DaaT connection (external only, zero active declared 2026-12-12), IK only with exact owner adoption (absent). Existing Worlds Manager, Konductor, Konfid, Wormhole/Koali Spaces, Kristal Manager/diK retain responsibilities; no substitute engine.

## Reproduce and inspect

From OrKestra repository root:

```sh
D=library/packs/role-w091/0.1.0
python "$D/check_replay.py"
python -m orkestra validate
python -m unittest discover -s tests -v
node --test tests/launchpad.test.js
python -m orkestra preview "$D/composition.json"
python -m orkestra assembly "$D/assembly.json"
python "$D/check_assembly.py"
```

Read `replay.json`: initial harvest and crate inventory; revised carrier notice; each scoped allocation and reply; original labels and secondary tags; held crate, verification, replacement, release; manifests with driver acceptances; separate dated receipts (including disputed/revised history in correction); closure and seeded trace query. Before M41 recovery D04–D06 remain blocked; after recovery all six locally pass when each subsequent proof is valid. In the transfer case, absent revised buyer acceptance D02 blocks while D03 survives. In correction, D05–D06 block until corrected receipt and first receipt preserved. Mutations exercise wrong scope, duplicate allocation/secondary tag, stale/refused reply, ambiguous hold, wrong replacement/release, wrong manifest, wrong receipt issuer/date/crates, stale revision, impossible trace, and privacy leakage. This is local fixture verification, not a native executor.

Native inspection: from verified owner archive open local `kOA-Workflow-Studio.html`, select **100 roles**, search W091, inspect Role brief and exercise ordinary path and the source interruption. Consult `docs/roles.md`, `docs/studio.md`, `docs/contract.md` for owner-supported semantics. The source supports role-specific `plan` / `session` CLI and local HTML hash links as documented by the owner; no native replay/import of this pack is qualified. No owner tools executed here, no GitSink or deploy utilities. Match source-native IDs manually unless exact owner-supported adapter is adopted.

See REVIEW.md and digest-changes.json for actual tests, source rights, pins, limitations and admission status.
