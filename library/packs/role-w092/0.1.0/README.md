# R092 | Food processing worker — The wrong run on the carton

`role-w092@0.1.0` — revised candidate design only. Simulated records and handoffs: a carton reads P8 while the issued order shows P9, several cartons are on an affected transfer cart, a quality reviewer must acknowledge the discrepancy and the next shift must locate the active hold. The worker can identify the cart and preserve observations before handoff. **No release, disposition, physical handling, food-safety instructions, real production operation or native World activation.** Actual quality staff decide scope and disposition under site procedures.

## Role and context boundary

| Actor | Sees / receives | Owns, proposes or hands off in this local rehearsal | Acceptance and source relationship |
|---|---|---|---|
| Food processing worker | Cart and visible labels, mismatch report, active hold reference, issued example retrieved by clerk, acknowledgment | Flags mismatch and cart (D01), records visible count/location (D03), attaches preserved references (D05), hands same active-hold review to incoming lead (D07) | Shift lead reviews reported scope; clerk supplies issued documents; quality reviewer acknowledges packet; incoming lead confirms visibility. Exact W092 focal role; no quality disposition authority |
| Shift lead | Mismatch, cart and linked transfer entries, unassigned packet and duty roster | Records active hold (D02), requests named reviewer assignment from site lead via designated duty contact (M44) | Site lead assigns, duty contact confirms, quality reviewer accepts; W092 authored actor, W062 construction foreperson shift-board analogy |
| Order clerk | Restricted issued order/version and label example | Retrieves exact current issued copy (D04), preserves superseded example if any | Worker attaches without altering either source; W092 authored actor, W097 records officer / W076 shipping and receiving clerk analogies |
| Quality reviewer | Scoped private packet and explicit current assignment | Acknowledges receipt **for review** and records follow-up contact while hold stays active (D06) | Only actual qualified staff decide real scope, disposition or release; no such decision here; W092 authored actor, W080 quality inspector analogy |
| Site lead | Assignment request and scoped roster | Provides named reviewer assignment for exact packet/hold | Designated duty contact confirms recipient; source M44 counterpart, W062 / W069 analogies |
| Duty contact | Exact site assignment and scoped duty roster | Confirms named assigned receiver will receive packet | Worker/lead and quality reviewer verify exact receiver; source M44 counterpart, W062 analogy |
| Incoming lead | Only prepared active-hold/cart and review owner/reference | Confirms visibility to worker, leaves hold active; no disposition | Source D07 counterpart, W062 incoming-shift analogy |

W092 authored decision actors preserved; site lead, duty contact and incoming lead are material source counterparts, not invented decision actors or native role IDs. Analogy references are not mandates; W079 first-sample production hold is a related reuse candidate, not W092 native source.

## Models and recipes

| Local model | Boundary | focused | review-context |
|---|---|---|---|
| `capability` | Private simulated cart/transfer hold, observations, issued references, named acknowledgment and handoff | lab (default) | lab (default) |
| `shift-handoff` | Separately prepared minimal incoming-shift review of cart, active hold and reviewer references; no raw packet access | — | review |

Organization, territory and language are explicit parameters. Fuller recipe uses typed `references` from review to lab for an owner-reviewed candidate reference only; no native edge, private source access or permission. The shift-handoff subset uses M26/M25 as a local review analogy, not a second native authored graph. Real site and quality organization own respective operational contexts and permissions, incoming team sees only a permitted projection after explicit owner review; if separate Universes, no native cross-Universe edge or global shared registers. Actual acknowledgments, contact and handoff need separately adopted contracts, recipient authority, verified scope and receipts. Do not instantiate native Worlds merely for individual roles.

Example `assembly.json`: reuse pinned pack and overlay in training-station-p9 (`focused`) and cooperative-training-q4 (`review-context`) with independent organizations/territories and language en. Both previews correctly retain blocked native handoffs. Localized language parameters do not grant rights. Candidate composition with W091 harvest reference, W075/W076 transfer and packing records, W079/W080 scoped quality observations, W062 shift coordination, W097 issued version review, E031/E034 if later integrators select appropriate reviewed models. These are proposals only, not sibling dependencies, admissions or data/runtime access.

## Source-to-local coverage

Exact source: `kOA-Workflow_Code_snapshot.zip / data/roles/W092.json`, SHA-256 `e494265982ee55ec6ac63bf1ffaa17c8ae425620dd2cc5dbe18913825e58d806`. Native D and M IDs are mapping keys, not newly created upstream IDs. Source place references (including Orgo and Kristal) describe authored exercise locations, not verified active connections.

| Native decision | Pattern | Actor | Local step / scoped proof in each full replay | Source needs | Source guard / local criterion |
|---|---|---|---|---|---|
| D01 | M40 | Food processing worker | step-01; dated mismatch report with first mismatch minute, visible carton run and order run, affected cart, shift-lead alert | none | false; observed label actually differs from expected run in fixture |
| D02 | M39 | Shift lead | step-02; active hold in cart record and every related transfer entry | D01 | true; exact cart and transfer scope, no release, unrelated record untouched |
| D03 | M17 | Food processing worker | step-03; observed carton labels, count, location, hold ref | D02 | false; preserve observations without rewriting visible runs |
| D04 | M38 | Order clerk | step-04; dated issued order and label example matching current order/ref/revision | D02 | true; mismatching superseded example cannot satisfy issued-copy check |
| D05 | M09 | Food processing worker | step-05; packet refs and SHA-256 of canonical fictional observation/order/example records | D03, D04 | false; packet preserves distinct observed and issued run references |
| D06 | M26 | Quality reviewer | step-06; named confirmed receiver acknowledgment, follow-up contact, active hold, no release and disposition not decided | D05 | true; exact current assignment and duty confirmation, packet consistency and receipt chronology |
| D07 | M25 | Food processing worker | step-07; incoming lead confirmation of same cart, active hold, reviewer owner and packet/ack refs | D06 | true; exact recipient, confirmed visibility, no release |
| Before D06 | M44 | Shift lead | interruption; unassigned queue, request, duty roster, current site-lead assignment, duty-contact confirmation | D05 | source interruption, not extra decision; keep hold active, confirm exact current named receiver |

False source guard does not bypass prerequisites or authorization. D03 and D04 independently depend on D02; if observations cannot be verified, the issued copy survives; if issued copy is superseded, observations survive unchanged. D01–D05 remain complete while quality queue has no assignee and D06–D07 are blocked. Request named reviewer from site lead; confirm exact receiver through designated duty contact. Prior declined assignment remains recorded, not active. No acknowledgment or shift confirmation changes the hold to released or disposition decided. Fixture only; do not use these records to authorize real actions.

Kontexte existing `stock-et-commande` (source-native **Le stock insuffisant / Les 24 invitations manquantes**) is a stock/record-completeness analogy, not a verified native W092 mapping, new frame or copy. Exact catalogue locators `docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md` and `docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md`. Owner source pins in replay.

## Compare fictional scenarios

All records, names, dates, count, references, minutes and acceptance markers are authored fictional data. Date 2031-06-06 and local minutes of day. No production or actual food safety assertion.

| Scenario | Trigger / recovery | Expected result | Source measure |
|---|---|---|---|
| original / training-station-p9 | P8 carton vs P9 order, cart C17, four observed cartons (three P8 and one P9); cart/related transfers marked active hold; no queue assignee, named site assignment plus duty confirmation | Packet preserves P8 and P9; Fictional Reviewer A acknowledges; incoming shift confirms same active hold; all four remain held | 08:00 → 08:25 = 25 fictional minutes |
| transfer / cooperative-training-q4 | Cooperative training exercise Q3 vs Q4, C26, five cartons across two transfer lists; first proposed hold misses linked entry in second list, D02 blocked until revised exact record; independent unrelated cart record untouched; queue assignment recovered | Fictional Reviewer B acknowledges fully scoped packet; incoming team finds same active hold and reviewer; five held | 10:00 → 10:35 = 35 fictional minutes |
| correction / training-station-r9 | Evening training exercise R8 vs R9, C39, three cartons; superseded R8 label example initially retrieved; preserve D03 observations while D04 obtains current issued R9 example; first reviewer declines; retain declined history and confirm current named assignment | Fictional Reviewer C accepts exact packet; incoming shift confirms same hold; three held; no release or disposition | 11:40 → 12:20 = 40 fictional minutes |
| shift-review / training-station-p9-review | Separate prepared minimal active-hold projection; recipient review missing | Only explicitly scoped reviewed reference; no actual access or release, no operational measure | not applicable |

**Source success measure: Minutes from the first mismatch to a named quality reviewer accepting the hold record.** The replay verifies the first mismatch minute, sequential evidence chronology and exact named reviewer acceptance time; reports recorded fictional elapsed minutes from initial mismatch to D06 acknowledgment, not D07, duty assignment or Python execution time. No real performance, product disposition or production readiness inferred. An observation or different visible run is not a determination of actual product condition.

## Scope and privacy projection

| Restricted within site/quality context | Candidate incoming-shift fields after explicit scope review | Public or unrelated context |
|---|---|---|
| Raw observation sheets, actual/fictional carton label refs, issued order/example and copies, transfer list, review packet, duty roster, assignment history, contact details, unrelated orders/carts and staff notes | Only cart_ref, hold_ref, hold_status (active), review_owner (fictional name), review_packet_ref and review_ack_ref. References do not resolve private objects or transfer access | None: public_release_authorized false; release_authorized false; no other scope reading |

The projection requires current named quality acceptance, exact incoming recipient and scope plus explicit fictional local review. The separate review context gets a pre-built candidate rather than querying the private register. Checks reject absent review, wrong scope/recipient, changed reviewer, unexpected contact fields and any released/nonactive status. No real identity, authorization, publication, operational disposition or disclosure. Only actual qualified site staff and owner policy may decide real scope or disposition.

## Owner binding decisions

- Required `koa-workflow.role-rehearsal` design reference for each model, native exercise IDs retained; no competing Studio or executor.
- Required `orgo.operational-work` handoff proposal for each model, local dependency on corresponding Workflow reference. Orgo owns WorkflowVersion, Signal, Case, Task, effects and reconciliation. No actual hold operation, release, review assignment, native state write, message or shift-board mutation; exact supported owner contract, authorization and effect receipts unresolved. Both assembly contexts must be blocked.
- Optional `kontexte.mission-frames` reference to existing stock/commitment analogy; no deployed mission dependency.
- Optional `orgo-worlds.operational-simulation` design reference on capability. Orgo-Worlds provides fixture/scenario/routing data; no operational runtime or IdP authority. FakePlant is an owner fixture, not copied or used as real site; no World load/activation. Owner contract/adoption not established.
- Médiathèque accepted source/snapshot custody can only provide owner-authorized integrity receipts, not operational hold acknowledgment, truth or release. No durable archive needed for local simulated evidence; not selected. D04's Kristal place label is source design reference; Kristal Manager private pinned federation and semantic review are not an issued-order retrieval API or canon/grant. No contract observed for the order, so local fixture only and no additional coupling. No Skope discovery, Katalyse research, generic bus, identity, competing engine or duplicated repository. Other ecosystem owners retain authority. DaaT external only (zero active connections declared 2026-12-12); IK only with adopted exact owner profile, absent here.

## Reproduce offline

From OrKestra repository root:

```sh
D=library/packs/role-w092/0.1.0
python "$D/check_replay.py"
python -m orkestra validate
python -m unittest discover -s tests -v
node --test tests/launchpad.test.js
python -m orkestra preview "$D/composition.json"
python -m orkestra assembly "$D/assembly.json"
python "$D/check_assembly.py"
```

Inspect `replay.json`: initial simulated cart/register, mismatching run, active hold on all related transfer records, visible count/location, order and label example, packet references and canonical-JSON local record hashes (sort keys, compact separators, UTF-8), unassigned queue, site request and named duty confirmation, D06 acknowledgment and D07 incoming confirmation. D03 and D04 independently verified; first five steps retained across M44 and D06–D07 blocked before recovery. Transfer incomplete draft blocks D02; correction stale example blocks D04 but preserves D03; declined reviewer blocks D06. Negative assertions cover wrong cart/scope, changed unrelated record, missing linked transfer, original reference rewrite, mismatched document revision/digest, absent assignment, unconfirmed or wrong reviewer, wrong acknowledgment time, changed hold/release/disposition, incoming recipient and data leakage. Local hashes verify fixture consistency only, not signatures, origin, truth or actual safety.

Native inspection path: from verified kOA-Workflow owner archive open saved `kOA-Workflow-Studio.html` locally; select **100 roles**, search W092, inspect Role brief, ordinary route and source interruption. Consult owner `docs/roles.md`, `docs/studio.md`, `docs/contract.md` for exact native methods and role-specific CLI plan/session. No native replay/import of these artifacts is qualified; manually compare source IDs and proofs or wait for adopted exact owner adapter. No owner tools or deployment utilities executed.

See REVIEW.md and digest-changes.json for actual checks, source rights, changed pins, limitations and admission status.
