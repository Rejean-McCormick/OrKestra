# R082 · News editor — version-aware multi-channel correction

**Pack:** role-w082@0.1.0 · **Status:** revised design candidate only · All dates, organizations, releases, references and receipts below are fictional.

The newsroom announced a Monday ferry restart. The operator confirms Monday is a test run and Thursday is the public date. Editing a webpage cannot edit the newsletter already sent or the cached station display. This reusable capability maintains a separate dated correction, stable article reference, exact review of changing versions, and test evidence of delivery after the corrected article is available. It is not a native publishing, mail or policy engine.

## Roles and authority boundaries

| Role | Verified source relation | Sees / receives | Owns / proposes / accepts in the exercise |
|---|---|---|---|
| News editor | W082 focal; D01, D04, D07 | Old/new operator notices, independently prepared web and mail previews, scope-bound preview confirmation and test receipts | Resolves public vs test date for the draft, reviews exact draft versions and their order, checks both links and elapsed time; no actual publication permission |
| Web producer | W082 D02/D05 and original exception actor; W081 reporting/copy-desk analogy, no exact standalone web-producer W | Confirmed notice, page/listing version, screen operator response | Owns draft update and requests cache removal; proposes listing/old-address check; screen owner confirms removal |
| Newsletter producer | W082 D03/D06; W081 editorial analogy, not an exact standalone mailing role | Confirmed notice, immutable sent issue reference and owner-provided audience reference | Owns separate correction draft; requests scoped delivery only after web confirmation; mailing service owns dispatch/receipt |
| Source operator | W085 event-coordination/venue-confirmation analogy; W082 operator supplies notices, no standalone exact W | Own notice history and public/test date distinction | Issues updated notice; newsroom evaluates it; no implied access to private operating records |
| Screen operator | W085 hall/greeter and event directions analogy; W082 exception collaborator, no exact standalone W | Its own stale card and proposed withdrawal/replacement | Owns cache and confirms removal/correction, not the newsroom's approval |
| Mailing service | W082 D06 recipient-scope context; W083 private-response analogy, not native service identity | Original issue and private audience data within its own service only; versioned request | Authoritative address scope, delivery, refusals and receipts; producer gets only scope reference and allowed receipt, not subscriber addresses |

No analogy confers permissions. W081, W083 and W085 bytes were verified directly in the frozen owner snapshot; no previously revised branch is imported.

## Source-to-local coverage

Source: kOA-Workflow_Code_snapshot.zip/data/roles/W082.json, SHA-256 48dec26f6dcb914265295b5696747b3624003020fa9a610f3ce85e72e9780d0f. W082's native decision identities are documentary keys, not the local step IDs or native operations.

| Decision | Pattern | Actor | Local step / replay proof | Prerequisites | Source guard and local review |
|---|---|---|---|---|---|
| D01 | M38 | News editor | step-01: source_notice_v1, source_notice_v2, source_review | none | true; dated notice editions, public vs test distinction, explicit fixture review |
| D02 | M42 | Web producer | step-02: web_draft, three corrected passages | D01 | false; headline, body, listing, dated correction and stable address |
| D03 | M18 | Newsletter producer | step-03: mail_draft, sent_issue digest, audience_ref | D01 | false; correct prior issue, dates, current scope, no address export |
| D04 | M35 | News editor | step-04: approval; cache/audience recovery | D02 and D03 | true; exact reviewed revisions and web-before-mail order |
| D05 | M48 | Web producer | step-05: publication_preview | D04 | true; listing target equals old stable article address, no actual live publication |
| D06 | M47 | Newsletter producer | step-06: dispatch_preview | D05 | false; original issue and allowed audience ref, two fixture test deliveries after web preview |
| D07 | M54 | News editor | step-07: final_review | D06 | true; both links resolve to new date and correction; measure last delivery time |
| Before D04 | M51 | Web producer | original display_v1 plus recovery | D02/D03 independent drafts | Screen owner confirms withdrawn obsolete Monday card; no actual display mutation |

Original source measure: **Time between confirmation from the operator and delivery of the last correction to a test inbox.** The local check uses timezone-aware invented timestamps; it subtracts the operator's confirmation from the maximum of the two expected test-inbox receipt timestamps. These are fixture values, not observed service performance. Missing, duplicated, early, mis-scoped or unconfirmed receipt evidence blocks completion. Neither a reviewed claim nor an integrity digest proves actual operation.

## Rehearsal cases

| Scenario | Trigger / interruption | Retained before D04 | Recovery and outcome | Fixture measure |
|---|---|---|---|---:|
| Ferry restart (fiction-a) | Monday 2026-07-06 is a test, public sailing begins Thursday 2026-07-09; station cache shows Monday | D01, D02, D03; only display branch remains held | Separate screen owner confirmation withdraws obsolete card; same article address and dated correction; new issue references original intact issue | 42 min |
| Museum reopening (fiction-b) | Bulletin confuses Tuesday 2026-09-15 staff training with Thursday 2026-09-17 public opening; foyer accessibility-card revision is outdated | D01, D02, D03; both independent drafts preserved | Replace only obsolete card with confirmed date and exact scope; separately dated follow-up | 26 min |
| Library service (fiction-c) | Monday 2026-11-02 is a staff test, Thursday 2026-11-05 public restart; mailing service refuses withdrawn audience reference before D04 | D01 and D02; D03 held, web draft remains intact | Replace audience ref only with explicitly reviewed original-issue scope revision; then web-before-mail preview | 73 min |

The variants are adaptations of the W082 route (not native source workflows). In the refusal variant the permission issue concerns the mailing branch, not the newsroom's article. No actual mailing addresses, real subscribers, operational authority, links, communications or external sends appear. All fixture links use a non-network fixture scheme; no browsing or link resolution over the Internet. Test delivery IDs are abstract markers, not real inboxes.

The original sent issue bytes remain the same throughout; its historical date belongs to that immutable artifact, not a current public instruction. The correction gets an independently dated link; both old and follow-up article links are rehearsed to resolve to the latest corrected article. Retain prior notice and issue history; do not retroactively edit dates. Missing notice confirmation is unavailable evidence rather than contradiction. A newer notice must establish which public date it actually covers.

## Models and local recipe matrix

| Model | Role boundary | Recipe/world key |
|---|---|---|
| capability | Newsroom core: editor, producers and external collaborators with scoped evidence/delivery proposals | focused / lab (default); review-context / lab (default) |
| mailing-receipt | Independently operated mailing owner; candidate request reference and receipt scope only, private audience data stays with the service | review-context / review (references lab) |

Both recipes declare organization, territory and language parameters. The richer recipe adds a distinct lifecycle boundary and not a duplicate newsroom model. Its separate scope-refusal scenario checks stale audience revision 1 against exact current reference revision 2; current correction digest, issue, fictional scope and rights are required. It cannot send mail. A typed references edge proposes an owner-reviewed correction/receipt reference; no global subscriber store, cross-Universe native edge or permission inheritance. Within a small newsroom choose the focused model; only create a real native World when authority/lifecycle separation requires it.

Possible future reviewed reuse with R081 journalist (source/unit precision), R083 reader and witness (privacy/private reply), R085 event coordinator (source owner notice updates), and media/cultural environment recipes. These are design candidates, not imported dependencies, integrations or admitted versions.

## Privacy, projection, rights and correction lifecycle

| Source-owner/private fields | Allowed fictional public candidate projection |
|---|---|
| Subscriber/contact addresses and audience membership lists, internal mailing service role/tenant IDs, test inbox identity or credentials | Corrected headline/body/listing, prior date labelled historic, confirmed public date, stable article reference, independently dated correction reference |
| Sent issue exact content / archived copy, source correspondence, policy records, internal test delivery receipts | Prior issue reference for authorized correction review, not an unrestricted copy of the issue or mailing data |
| Stale or revoked audience token and raw internal logs | No projection of denied/private metadata; current scope-bound audience ref used only as an internal fixture, no actual grant |

Preserve sent issue bytes/digest, source notice editions and correction time; do not edit mailed copies. Only the mailing owner can resolve audience membership, accept dispatch and issue actual receipts; the newsroom receives no addresses. Source owner determines notice rights and applicability. The fixed fixture tests use exact structured projection and no addresses; they do not certify arbitrary-input security or actual owner authorization. The configured language affects future authorized presentation only, not semantic identity or permissions. No certified translations.

## Owner bindings

| Capability | Need / mode | Rationale and remaining gap |
|---|---|---|
| koa-workflow.role-rehearsal | required / reference for both models | Original W082 decision/pattern/guard references; Studio and workflow execution remain owner-native |
| kontexte.mission-frames | optional / reference | Verified bulletin-local frame as educational analogy, not a native newsroom mission |
| spek.editorial-recipes | optional / reference | Reuse registry-first editorial designs for visibly dated correction; not truth arbitration or publication authority |
| mediatheque.evidence-custody | required / handoff_proposal | Real native custody would need exact notice/issue reference profile, permitted snapshots, rights and receipts. No adopted OrKestra contract. |
| konfid.policy-binding | required handoff proposal for mailing-receipt only | Independently qualified scoped policy and product-local enforcement required. Owner BRANCH08_POLICY_BRIDGE explicitly records SPEC_DECISION_REQUIRED; incompatible observed transport envelopes and expiry rules must not be inferred as a working bridge. No grant. |
| skope.source-discovery | excluded | Notices are supplied by fictional operator; discovery not needed; no approved scanning or source fetch interface |

All six owner's actual archives and catalogue evidence files verified; supplemental owner contract pointers included in source-verification.json. The fuller assembly has two independent org scopes, both blocked by unresolved custody handoff; richer mailing model additionally blocks on unresolved policy proposal. No live account, permission, service availability or native contract asserted.

## Reproduce the local checks

From repository root:

    python library/packs/role-w082/0.1.0/check_replay.py
    python -m orkestra preview library/packs/role-w082/0.1.0/composition.json
    python -m orkestra assembly library/packs/role-w082/0.1.0/assembly.json

replay.json has the exact decision mapping, initial states, fictional dated notices, sent issue, owner scope, web/mail drafts, cache/refusal evidence, review and ordered preview records, test inbox delivery times and expected results. The existing checkpoint checker was strengthened as a local assertion script, not a general workflow executor or native adapter; inspect before execution. Negative assertions cover stale/wrong scope or dates, wrong version, premature mail preview, altered issue, missing receipt, private fields and cross-context reuse.

When separately authorized, inspect owner Workflow Studio 1.2.1: open local kOA-Workflow-Studio.html; select 100 roles → W082 → Brief → Rehearse the interruption; inspect Layout and History. Source docs/contract.md and docs/studio.md document source guards and rehearsal behavior. The owner tool was not executed here; our fixtures are not claimed native sessions. See REVIEW.md and test-results.json for the validation record and remaining gates.
