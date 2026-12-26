# E039 — Media, research, library and cultural institutions

Candidate environment composition 0.1.0. **Fictional simulation only:** all counts, records, people, events, permissions, institutions and receipt values are synthetic. The pack does not publish, send mail, read private sources, acquire data, deploy Worlds or reproduce owner-owned software. The archived upstream catalogue is design evidence, not a deployment registry or current statement of authority.

## Models and boundaries

| Model | Local institutional work roles | Owner-local records | Proposed output and receiving role |
|---|---|---|---|
| editorial-workflow | Journalist proposes evidence-linked wording; box office manager supplies aggregate; copy editor independently reviews; news editor verifies; web and newsletter producers prepare distinct channel candidates; reader/witness limits sharing; reporter checks stop | Newsroom drafts, witness ticket, issue history; subscriber list stays with mailing owner; source proof remains with source owner | Scoped draft and separate correction to publication/mail owners after their review; private response to original ticket only |
| research-evidence | Data analyst defines and reconciles count, source producer and exception reviewer confirm exact rows, independent reviewer recomputes; researcher, lab assistant and independent lab reproduce placements | Raw scoped sources, exclusions, blind lab packet; authoritative bytes remain with documentary custodian | Version-bound aggregate and independently reviewed candidate to editorial owner, not truth or permission to publish |
| library-and-documentary-access | Records officer registers versions; clerk matches source review; administrator tests allowed views; librarian, assistant and volunteer lead arrange staffed clinic | Accepted source snapshots and receipts in proposed Médiathèque custody; restricted drafts, permissions, patron details and volunteer rota held by respective owners | Accepted-source pointer to research reviewer; approved current aggregate pointer to reader; limited appointment times to library release owner |
| cultural-event-coordination | Coordinator compares venues, attendant and performer confirm, greeter verifies signs; artist specifies credit, videographer verifies sequence, spectator proposes interval, editor prepares cut, archivist checks permission | Event bookings, contributor contacts, full recording and consent with respective event/media owners | Versioned notice to editorial review where authorized; approved restricted excerpt reference to foyer display owner only |

The exact local role IDs and source W refs are in `pack.json`. Collaborators are named actors observed in the specified W workflow, not invented standalone W IDs or native permission roles. Source W096 depot clerk, relief dispatcher and transit planner are reused **as analogies** for source producer, exception reviewer and independent tally reviewer; they are not roles assigned to a real newsroom. Institutional membership, actual service ownership, rights holder, approval authority, consent, access policy, measurement definitions, time, and source retention require local owner confirmation. Separate newsroom, research lab, library, archive, booking/ticket and cultural venue instances retain their own objects and access checks; even within one institution, sharing requires scoped authority. No global identity or grants.

## Recipe matrix

| Recipe | Model keys | Default | Typed relation intentions |
|---|---|---|---|
| lean-starter | editorial-workflow, research-evidence, library-and-documentary-access | editorial-workflow | research depends_on custody; editorial depends_on research; editorial references custody |
| full-environment | All four models | editorial-workflow | lean relations plus culture references custody and culture publishes_to editorial |

Edges are local planning metadata, not native edges or actual publication. The lean starter implements the complete evidence-to-correction review without needing a cultural booking or excerpt path. Full adds cultural event and media review with independent permissions. Organization, territory and language are parameters. The North Arts and Information Cooperative selects full in English; the South Arts and Information Cooperative selects lean in French, as an independent fictional organization and context with distinct world keys. Language is a requested locale, not a translated grant or delivered multilingual corpus. Reuse the same recipes in a different museum/library/news cooperative after checking its own membership, editorial rules, archive policy, source licenses and publication channels. No unauthorized cross-Universe reads; a future authorized publication reference must be negotiated by the specific owners. R081–R088, R096 and R097 are candidate references after I001, not dependencies.

Observed source World references are `world:koali-scenario-mosaic/ksm-news-evidence`, `world:konvergence-koali/media-network` and `world:unesco/unesco-culture-heritage`. No copy of a native World, institutional assertion or deployment. Verified Kontexte analogies: `bulletin-local`, `notice-ambigue`, `journal-exploration`, `ponts-a-tester`, `bibliotheque-vivante`, `reparer-pour-un-autre`, `spectacle-imprevu`, `photo-ou-pas`; the source index is pinned, and the mapping requires owner review. No replacement mission bank.

## End-to-end mandatory rehearsal

A fictional issued report (`issue-01`) claimed 18 admissions. Preserve the original claim `claim-r1` with its exact digest, explicit historical status, and separate authorization for the review audience. The original newsletter remains intact. Do not relabel the old reported figure as current or imply that historical authorization gives raw source access.

1. **Library and documentary access:** register immutable raw export r1 of 18 scan rows (source custody only) and the accepted r2 source bundle after the test-log alias is resolved. Distinguish original bytes, history and successor metadata. Reviewer can inspect authorized source; ordinary reader sees current aggregate pointer, not draft commentary. Fixture `custody-r2` identifies exact bundle digest, North claim scope, recipient, purpose, revision and fixture acceptance. It is not a native receipt.
2. **Research evidence:** reconcile every scan row with the accepted r2 bundle. Initially the second test row is an unconfirmed alias; keep draft held, but retain the independently completed unit definition and original export. Corrected log identifies s17 and s18 as tests. Accept 16 admissions from 18 raw rows; 12 distinct ticket tokens, not people. Re-entry is permitted; unique headcount **unknown**. Independent reviewer recomputes from admitted rows and checks exclusions, then prepares `research-r2` with exact aggregate and bundle digests, scope, purpose, recipient and fictional acceptance. Do not expose raw rows or token IDs.
3. **Editorial workflow:** independently retain private witness check, no permission to quote. Compare original reported count and accepted source/research revision; draft a dated correction and obtain exact draft-digest copy review. The correction states the counting limit explicitly. Page/listing candidate r2 acknowledged 09:10; separate follow-up for issue-01 at 09:13 references the page receipt. Final test-inbox and listing review at 09:14, after confirmed evidence at 09:00. No actual delivery/publication. The earlier issue stays authorized historical, immutable and available only in appropriate historical view. No invented or attributed quotations. No subscriber details. Candidate verification in fixture = 14 minutes, zero untraced rows and zero quotes.

Exact expected **public candidate** (not an owner grant):
```json
{"event":"festival-039","revision":2,"supersedes":"claim-r1","unit":"admissions","admissions":16,"distinct_tickets":12,"excluded_test_scans":2,"headcount":null,"evidence_ref":"research-r2","correction_note":"The earlier report included two test scans. The reviewed count is 16 admissions on 12 distinct tickets; unique people are unknown.","quotations":[]}
```

A source claim, an integrity digest, a reviewed count, a permission, and factual truth are different objects. Fictional digest serialization is documented in `test_rehearsal.py`; not Kristal JCS, signature or owner qualification. Scope mismatch (including South trying to consume North), missing/denied authority, wrong recipient/purpose, stale revision, altered bytes, missing or conflicting test row, missing independent review, unauthorized history, wrong publication draft digest or newsletter before page review block the affected chain. No audit history deletion, forced correction, raw private projection, quote fabrication or retry after unknown effects. Missing evidence stays unknown, not a contradiction; an actual new source revision invalidates dependent reviews until fresh approval. All permission flags in fixture are fictional and cannot be used to activate an owner system.

## Other reusable scenarios and dossier seeds

| Dossier (six total) | Scenario(s) and acceptance/exception | Measure / private boundary |
|---|---|---|
| Editorial claim correction | Count correction above | 18 reconciled, 16 admissions, 12 distinct, 2 tests, 0 quotations, 14 fixture minutes; contact, tickets and private drafts withheld |
| Editorial private witness | Same street two directions: report and private reply; hold verification until exact public stop B-17 eastbound at Lantern Square is identified; B-18 is opposite direction | One contact disclosure; no witness quote/name/routine or private ticket in public result |
| Research count evidence | Original export with ambiguous alias; hold join, confirm exact exclusions, review r2 | Zero untraced rows; independent tally; raw ticket tokens restricted |
| Research replication | Independent blind packet has ambiguous axes, clarify axes without expected counts; reproduce staircase perimeter 10 and square 8, fourth square tile shares two edges | Zero undocumented placement choices, no priority claim; learner drafts/answer key separate |
| Documentary custody | Preserve distinct originals and accepted bundle, correct restricted old bookmark; separate library clinic for staffed appointments, duplicate volunteer offer held until replacement | One current reader aggregate pointer, restricted history remains; six half-hour slots, zero overlaps, no patron or volunteer details |
| Cultural event and excerpt | Room B offers fictional 30 places/3 accessible places for 24/2; performer and room confirm r2, stale poster held and corrected; independent artist and archivist review exact 12-second contextual cut, foyer-only, no autoplay | All three notice channels r2; zero seconds outside interval; crowd, duet, whole recording, ticket and consent records stay private |

Each dossier is fictional/not_applicable, with question and scope; no actual institutional/regulated facts or external public source candidates are required by this fictional assignment. No archival record copied into the dossier or live assertion from partial snapshots. For adoption, source owner must establish date/edition, unit definitions, chain of custody/rights, correction policies, editorial responsibility, event availability and accessibility, patron booking rules, independent research and source verification. A public source candidate would need issuer, exact URL, dated authoritative evidence, license/provenance, applicability and review; none fabricated. Native source bytes verified separately in `source-verification.json` as design references, not reused as licensed production content.

## Source-to-local decision and role map

Native W/M patterns and actors serve as **analogies, not upstream decision IDs assigned to local steps**. `source-mapping.json` contains the original graph, guard booleans, measures and exception pattern anchors. All local DAGs are scoped fictional_simulation. Each interruption holds a named step and dependency closure while independent completed work survives; recovery evidence is in pack and replay-checkpoints. Native guard=true is neither an authorization nor an endorsement of the fictional assertion.

| Scenario / step | Source W / decision / M | Source actor | Native guard | Local role |
|---|---|---|---|---|
| count-correction/pin-claim | W081 D01 / M04 | Journalist | False | journalist |
| count-correction/source-tally | W081 D02 / M22 | Box office manager | False | box-office |
| count-correction/witness-check | W081 D03 / M17 | Journalist | False | journalist |
| count-correction/draft | W081 D04 / M23 | Journalist | True | journalist |
| count-correction/copy-review | W081 D05 / M33 | Journalist | True | copy-editor |
| count-correction/page | W082 D05 / M48 | Web producer | True | web |
| count-correction/mail-draft | W082 D03 / M18 | Newsletter producer | False | newsletter |
| count-correction/mail | W082 D06 / M47 | Newsletter producer | False | newsletter |
| count-correction/check | W082 D07 / M54 | News editor | True | editor |
| count-correction/interruption-before-draft | W081 exception before D04 / M38 | Box office manager | None | box-office |
| private-witness/report | W083 D01 / M40 | Reader and witness | False | witness |
| private-witness/rights | W083 D02 / M14 | Reader and witness | True | witness |
| private-witness/check-stop | W083 D03 / M38 | Local reporter | True | reporter |
| private-witness/revise | W083 D04 / M42 | Local reporter | False | reporter |
| private-witness/reply | W083 D05 / M52 | News editor | True | editor |
| private-witness/verify | W083 D06 / M54 | Reader and witness | True | witness |
| private-witness/interruption-before-check-stop | W083 exception before D03 / M04 | Reader and witness | None | witness |
| count-reconciliation/define | W096 D01 / M03 | Data analyst | False | analyst |
| count-reconciliation/source | W096 D02 / M38 | Depot clerk | True | depot |
| count-reconciliation/test-log | W096 D03 / M22 | Relief dispatcher | False | dispatcher |
| count-reconciliation/match | W096 D04 / M23 | Data analyst | True | analyst |
| count-reconciliation/calculate | W096 D05 / M21 | Data analyst | False | analyst |
| count-reconciliation/review | W096 D06 / M36 | Transit planner | True | planner |
| count-reconciliation/interruption-before-match | W096 exception before D04 / M04 | Relief dispatcher | None | dispatcher |
| geometry-replication/pin | W088 D01 / M16 | Researcher | False | researcher |
| geometry-replication/stair | W088 D02 / M22 | Researcher | False | researcher |
| geometry-replication/square | W088 D03 / M17 | Lab assistant | False | assistant |
| geometry-replication/packet | W088 D04 / M09 | Researcher | False | researcher |
| geometry-replication/replicate | W088 D05 / M57 | Independent researcher | True | independent |
| geometry-replication/record | W088 D06 / M48 | Researcher | True | researcher |
| geometry-replication/interruption-before-replicate | W088 exception before D05 / M56 | Researcher | None | researcher |
| document-custody/register | W097 D01 / M09 | Records officer | False | records |
| document-custody/approval | W097 D02 / M38 | Committee clerk | True | clerk |
| document-custody/scope | W097 D03 / M14 | Archive administrator | True | administrator |
| document-custody/file | W097 D04 / M58 | Records officer | True | records |
| document-custody/reader-view | W097 D05 / M49 | Records officer | False | records |
| document-custody/check-view | W097 D06 / M32 | Committee clerk | True | clerk |
| document-custody/interruption-before-reader-view | W097 exception before D05 / M51 | Archive administrator | None | administrator |
| library-clinic/rules | W087 D01 / M08 | Librarian | False | librarian |
| library-clinic/desks | W087 D02 / M10 | Branch assistant | False | branch |
| library-clinic/offers | W087 D03 / M26 | Volunteer lead | True | volunteer |
| library-clinic/roster | W087 D04 / M30 | Librarian | False | librarian |
| library-clinic/trial | W087 D05 / M32 | Librarian | True | librarian |
| library-clinic/calendar | W087 D06 / M48 | Librarian | True | librarian |
| library-clinic/interruption-before-roster | W087 exception before D04 / M34 | Volunteer lead | None | volunteer |
| cultural-relocation/compare | W085 D01 / M06 | Event coordinator | False | coordinator |
| cultural-relocation/room | W085 D02 / M10 | Hall attendant | True | attendant |
| cultural-relocation/performer | W085 D03 / M13 | Quartet leader | True | quartet |
| cultural-relocation/plan | W085 D04 / M29 | Event coordinator | True | coordinator |
| cultural-relocation/notice | W085 D05 / M47 | Event coordinator | False | coordinator |
| cultural-relocation/sign | W085 D06 / M19 | Courtyard greeter | False | greeter |
| cultural-relocation/credit | W084 D03 / M03 | Artist | False | artist |
| cultural-relocation/source | W084 D02 / M38 | Videographer | True | videographer |
| cultural-relocation/interval | W086 D01 / M03 | Spectator | False | spectator |
| cultural-relocation/permit | W086 D03 / M28 | Archivist | True | archivist |
| cultural-relocation/edit | W084 D04 / M20 | Video editor | False | video-editor |
| cultural-relocation/consent | W084 D05 / M07 | Artist | True | artist |
| cultural-relocation/excerpt-check | W086 D05 / M32 | Archivist | True | archivist |
| cultural-relocation/verify | W085 D07 / M54 | Event coordinator | True | coordinator |
| cultural-relocation/interruption-before-verify | W085 exception before D07 / M41 | Courtyard greeter | None | greeter |

## Binding matrix and policy gaps

| Model / binding | Capability | Need / mode | Local prerequisites |
|---|---|---|---|
| editorial-workflow / editorial-workflow-patterns | koa-workflow.role-rehearsal | required / reference | none |
| editorial-workflow / editorial-workflow-frames | kontexte.mission-frames | optional / reference | none |
| research-evidence / research-evidence-patterns | koa-workflow.role-rehearsal | required / reference | none |
| research-evidence / research-evidence-frames | kontexte.mission-frames | optional / reference | none |
| library-and-documentary-access / library-and-documentary-access-patterns | koa-workflow.role-rehearsal | required / reference | none |
| library-and-documentary-access / library-and-documentary-access-frames | kontexte.mission-frames | optional / reference | none |
| cultural-event-coordination / cultural-event-coordination-patterns | koa-workflow.role-rehearsal | required / reference | none |
| cultural-event-coordination / cultural-event-coordination-frames | kontexte.mission-frames | optional / reference | none |
| library-and-documentary-access / library-and-documentary-access-custody | mediatheque.evidence-custody | required / handoff_proposal | library-and-documentary-access-patterns |
| research-evidence / research-evidence-evidence | mediatheque.evidence-custody | required / handoff_proposal | research-evidence-patterns, library-and-documentary-access-custody |
| research-evidence / research-evidence-discovery | skope.source-discovery | optional / handoff_proposal | research-evidence-patterns |
| editorial-workflow / editorial-workflow-editorial | spek.editorial-recipes | required / handoff_proposal | editorial-workflow-patterns, research-evidence-evidence |
| cultural-event-coordination / cultural-event-coordination-excerpt | mediatheque.evidence-custody | required / handoff_proposal | cultural-event-coordination-patterns, library-and-documentary-access-custody |

Only meaningful capabilities selected. All nine owner catalogue evidence files/archives were checked, including all Kontexte evidence locators. Exact source locators/digests and supplemental contract paths are in `source-verification.json`. Owner capability decision rationale:

- Workflow Codex and Kontexte: required design pattern reference and optional frame reference respectively, no copied Studio or bank. The owner `docs/contract.md` distinguishes authorship proposals and native role decisions from grants; `docs/studio.md` describes native workshop/session authoring. A qualified owner can inspect original `data/roles/W*.json` and run its own Studio; no native run or incompatible session format invented.
- Médiathèque: durable accepted source, snapshots and receipts; research takes only an accepted scoped source reference. The captured engine 0.5.1 contract is distinct from UI 0.7.0 and Textometry 1.0 qualification. Those owner claims do not qualify E039. Source evidence custody does not arbitrate a claim or authorize release. Library appointment and event booking remain institution-local; no supported E039 booking connector or permission assumed.
- Skope: optional approved discovery of replacement source candidates, not unsanctioned scanning or durable custody. The owner-local source-evidence handoff 2.0.0 distinguishes discovery/acquisition from accepted durable ownership; no adopted E039 handoff. No live candidate necessary for synthetic supplied evidence.
- Spek: required **proposal** to use editorial templates/review, captured registry v0.8.0a1 and illustrative experimental layout contracts; not a publication authority or epistemic arbitration. Actual newsroom and channel owners must review.
- EncyKlopedia: rejected as unnecessary for the count/clinic/excerpt; admitted reading only, no rebuilt source indices or canon writes. Konstellation: rejected, private current ML6 reading and legacy C1 are separate; no native graph inferred. Iconik: rejected; no generated art or static graphic required for text-based candidate notices. Katalyse: optional future research-return path not selected; owner 0.3.0 requires authorized Keen context and reviewed return to existing owners, absent here. No Keen Konnect scope fabricated. Other ecosystem owner roles are preserved, not recreated; DaaT external-only, no active connection; no IK adoption asserted.
 
Future receipt expectations only as a proposal: exact operation/version/profile, owner and instance, actor identity, purpose/audience, current source/draft digest, review/permission decision and expiry, evidence reference, correlation/idempotency, supersedes, accepted/denied/unknown result, no-effect vs real effect, revision invalidation and separate output authorization. Actual interface, mutual adoption, resolver, grants, source/rights and publishing receipts, expiration and supported execution mode unresolved. OrKestra owns only recipe, configuration and local composition evidence; C0 owns architecture, each app authoritative objects. A local fixture receipt is not user data, native evidence or permission. Assembly must show all required custody/editorial handoffs blocked and optional Skope unresolved, with no permissions or cross-scope access.

## Offline reproduction

From repository root:

```sh
python -m orkestra validate
python -m unittest discover -s tests -v
node --test tests/launchpad.test.js
python library/packs/env-services-information-culture/0.1.0/test_rehearsal.py
python -m orkestra preview library/packs/env-services-information-culture/0.1.0/composition-request.json
python -m orkestra assembly library/packs/env-services-information-culture/0.1.0/assembly-request.json
```

The Python fixture assertions verify specific local examples and negative cases, not a competing workflow, truth or publication engine. See REVIEW and validation evidence for actual checks; no owner-native execution, authorized interoperability or operational deployment.
