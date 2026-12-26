# R045 — Customer service representative: Two messages about one broken handle

`role-w045@0.1.0` · Candidate design only · Offline fictional rehearsal

## Capability and authority

Preserve the customer's first account across an interrupted chat and a phone call, identify the exact complaint, and prevent two teams from promising different remedies. An order match alone is insufficient: the line, item tag, damaged part and complaint must agree. The result is one accepted response task, one scoped response and two protected references to the same case. Neither this model nor its fixtures issue remedies, verify real identities, read native records or send messages.

| Actor | Verified source and scope | Sees / receives | Owns or proposes locally | Accepts / hands off |
|---|---|---|---|---|
| Customer service representative | W045 exact focal role | Private verified phone contact, order/line, preferred channel, scoped chat evidence and rejection/correction receipt | Proposes one callback task; compares item and incident; proposes next-step response and tests references | Accepts scoped evidence from chat agent; proposes response to contact owner. Actual verification, merge, remedy and delivery authority remain unresolved. |
| Chat agent | W045 explicitly authored collaborator D03/D05; W036 Public service counter clerk is a verified analogy for attachment correlation and separation of private records from shared queues, not an exact chat-agent workflow | Verified order reference and private chat/photo observation; exact accepted case reference | Proposes retrieval, corrected attachment and marking chat covered by accepted case | Hands scoped attachment reference to representative and accepts a task receipt before covering chat. No transcript export or role-derived permission. |

The shopper/member appears only as a fictional subject, not as an application authority or an invented workflow ID. W036's distinct public-service mandate does not transfer into retail. Real identity, order/loan, contact, attachment, complaint, task and delivery owners must each qualify their own boundaries.

## Verified native decision coverage

Source: `kOA-Workflow_Code_snapshot.zip/data/roles/W045.json`. Native IDs are mapping notes only; the executable fixture uses local step IDs. Guard true requires scoped review evidence, not native authorization; guard false still requires actual fictional prerequisites and proof.

| W045 decision | Pattern | Actor | Local step in original, transfer and correction | Native prerequisites | Source guard / local proof |
|---|---|---|---|---|---|
| D01 | M04 | Representative | step-01 | none | true: private identity check then exact order lookup |
| D02 | M11 | Representative | step-02 | D01 | false: one callback task and private preferred channel |
| D03 | M38 | Chat agent | step-03 | D01 | false: retrieved private interrupted chat and attachment; retrieval does not prove complaint match |
| D04 | M23 | Representative | step-04 | D02, D03 | true: compare verified subject, order, line, tag, part, incident; refuse mismatch |
| D05 | M25 | Chat agent | step-05 | D04 | false: hand off exact attachment and mark chat covered only by accepted phone case |
| D06 | M52 | Representative | step-06 | D05 | true: one response receipt on selected channel and two scoped reopen checks |
| Before D04 | M37 | Representative | interruption | compare after independent D02/D03 | Two identical suitcases: if tags differ, find the chat for the other suitcase and keep both incidents separate. Proof: tag linked to the right complaint. |

The handoff model's local steps `retrieve-chat`, `compare-incident`, `accept-handoff` map respectively to D03/M38, D04/M23 with M37 interruption, D05/M25; this is a scoped subset, not reproduction of the whole upstream workflow. W045 remains authoritative for native wording, patterns and route.

## Rehearsal and measured outcome

Every value is fictional, including identity evidence, dates, messages, attachment references, receipts and organizations. No captured photo or real transcript is included. Fixture dates are scenario clocks, not source recency. In `replay.json` each scenario has initial state, separate scopes, identity evidence, candidate and corrected private chat revisions, refusal, tag confirmation, independent unrelated case, accepted links, delivery and reopen checks, account events, before/after requirements and queue projection.

| Scenario | Trigger and exception | Before recovery | Expected after recovery | Repeated damage descriptions |
|---|---|---|---|---:|
| original / trail-retail | A customer calls after disconnected chat about a broken handle; two identical suitcases on the order, retrieved chat has the other tag. | D01–D03 retained as historical work; D04–D06 blocked; no response | Find target tag's chat/photo at revised evidence, retain other case unchanged; one task/response, two protected reopens | 0 |
| transfer / gear-service | Fictional community equipment library member changes channels about a borrowed case's broken latch; same item but attachment unavailable. | D01/D02 retained; D03–D06 blocked until actual fictional attachment is supplied | Recover attachment in correct private scope, same incident, one task/response, two reopens | 0 |
| correction / harbor-service | Same tagged suitcase has separate zipper and wheel complaints; incorrect chat for zipper despite matching line/tag. Earlier incomplete account required one repeat. | D01–D03 retained; D04–D06 blocked; rejected incident remains independent | Locate correct wheel account/attachment, no merge of zipper incident; retain both histories, one response to target and two reopens | 1 |
| attachment-handoff | Handoff-model subset of correction, exact evidence comparison and accepted case receipt | Retrieve only; compare/handoff blocked | All three local steps complete; no delivery of its own | Inherits correction, not a new metric observation |

**Source success measure:** Number of times the customer repeats the damage description after switching channels. Count fictional account events, not every tag confirmation or retrieval. A value of one in correction records a modeled service shortcoming, not an asserted real customer outcome. Each full scenario also checks one response, one task, two authorized-in-fixture reopens and unchanged independent case.

### Reproduce from repository root

1. Inspect the graph and `scenarios[].interruption` in `replay.json`. Follow D01 before either D02 or D03; D02 and D03 are independent. Compare the candidate chat's item/part/incident (or missing attachment). The checker refuses D04 and all dependent effects. In the missing-attachment case D03 itself remains blocked.
2. Compare refusal evidence and corrected chat, item confirmation and exact scoped receipt. A revision is insufficient unless it matches the correct complaint. Retain independent completed work and the other incident. Review the single accepted link, task, delivery and two reopens in the fixture.
3. Execute local deterministic checks (Python standard library; no external service):
   ```sh
   python library/packs/role-w045/0.1.0/check_replay.py
   python -m orkestra preview library/packs/role-w045/0.1.0/composition.json
   python -m orkestra assembly library/packs/role-w045/0.1.0/assembly.json
   python library/packs/role-w045/0.1.0/check_assembly.py
   ```
   Replay tests exercise the three scenarios and handoff subset; negative tests include wrong scopes, actor/guard mismatches, invalid identity, missing evidence, duplicate effects and unauthorized reopen/queue projections. This checker is a narrow fixture verifier, not a workflow engine or an owner authority.

For source-native inspection, use the supplied kOA-Workflow owner archive (subject to owner permissions), `kOA-Workflow-Studio.html`, select 100 roles, W045, Brief and Rehearse; `#W045/D04` is the source decision reference. Consult owner `docs/roles.md` and its own tooling/instructions. Native execution, import and W045 replay qualification were not performed here; no adapter or mapping pretending to be native API is delivered.

## Privacy projections

Source boundary: Confirm the customer's identity through the approved private channel before linking any records. Keep transcripts out of shared queues. `approved_private_channel` and identity marker are fictional evidence, not credentials. The proposed shared queue has a closed allowlist and is denied unless the fixture scope/access is exact.

| Boundary | Private / not shared | Candidate allowed fields |
|---|---|---|
| Private contact and order/loan | Identity, subject, contact references, private notes, channel choice, order, line/tag, part, first account | No public release; only scoped owner-reviewed exact reference to accepting actor |
| Private chat / attachment | Transcript, attachment observation, contact, verification notes, part/incident details | No transcript or photo access by shared queue; scoped handoff reference only after review |
| Case and response | Exact incident and case references, response/receipt, reopen links, accepted identity | Protected same-case reopen via verified-in-fixture subject and scope; no public references |
| Shared work queue | All linked private content, case details and other organizations' data | Only opaque `queue_ref`, `status`, `assignment_ref` if approved in the fixture; no public release |

There are no actual authorized public fields. Reopen checks are modeled decisions, not permission grants or bearer URLs. The independent case must remain byte-equivalent. Cross-scope access and permission inheritance are denied.

## Models, dossiers and recipes

| Model | Dossiers | Scenarios | Boundary |
|---|---|---|---|
| capability | intake, review, revision | original, transfer, correction | Multi-actor complaint correlation and single scoped response |
| contact-handoff | private-handoff | attachment-handoff | Private evidence review, exact accepted case and minimal queue projection |

All four dossiers are fictional/not_applicable with scoped questions and evidence gaps. Missing evidence remains unavailable rather than contradicted; a different tag or part is an explicit mismatch, not proof that a complaint is false.

| Recipe | Local model(s) and default | Relation / suggested World boundary |
|---|---|---|
| focused | lab = capability (default) | No relation; bounded service laboratory supporting two actors |
| review-context | lab = capability (default), handoff = contact-handoff | handoff references lab, a typed candidate scoped handoff/receipt; independent contexts rather than shared record or global inbox |

Both parameterize organization, territory and language (English fixture, no translated-role grants). `composition.json` previews focused; `assembly.json` reuses the same pinned pack/overlay in independent trail-retail and gear-service contexts. No cross-Universe connection follows. R042/R043/R044 might provide separate item/order evidence or operational context and W036 a private intake analogy after qualification; no sibling pack imported, reviewed, changed or required. A future role or environment can compose this capability with its own order/loan and customer support context through explicit owner-mediated reference/receipt, never via shared private records. Actual World creation/lifecycle remains with its owner.

## Owner bindings

- Workflow `koa-workflow.role-rehearsal`: required reference for both models, preserving W045 and patterns, no Workflow Studio replacement.
- Kontexte `kontexte.mission-frames`: optional frame `reparer-pour-un-autre` (repair workshop) is an observed analogy, not an exact mission mapping or created frame.
- Orgo `orgo.operational-work`: required handoff proposals for case/task/response coordination in each model; no direct state write or message delivery. Actual identity, item/order, attachments, remedy and delivery remain with the respective owners.
- Konfid `konfid.policy-binding`: required design reference for fuller handoff model; app-local policy enforcement remains necessary and captured bridge specification decision is unresolved. No centralized identity/grant.
- KeyFlow `keyflow.parameter-forms`: optional future local form preview only; omitted as no separate form required here.
- Kamel `kamel.card-composition`: excluded; card composition not needed for this workflow, captured material does not establish a relevant adopted interface.

No owner adoption, access or applicable native contract identified. Required handoffs remain blocked in the offline assembly. See REVIEW.md for source pins, test results, rights and remaining qualification limits.
