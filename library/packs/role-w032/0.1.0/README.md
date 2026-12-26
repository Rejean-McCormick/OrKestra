# R032 · W032 · Member of the National Assembly — The unanswered transit pass enquiry

**Candidate design only | role-w032@0.1.0 | fictional private status enquiry.**

This role laboratory rehearses getting a service office to identify who owns an overdue reply and when to expect it. It does not decide eligibility, issue a pass, promise a service result, adjudicate a case, provide legal advice, or exercise political authority. All organizations, aliases, receipts, dates, desk indexes, consent records, channels and replies in replay.json are invented demonstration data. The source title is retained; there is no live transit connection.

## Functional boundary and collaborating roles

| Actor | Verified source references | Receives / sees | Owns, proposes, approves or hands off in the rehearsal |
|---|---|---|---|
| Member of the National Assembly | workflow:W032 exact focal role | Constituent's minimal overdue receipt and private status question, narrow permission, desk commitment | D01 records follow-up; D03 prepares status-only request to named liaison; D05 relays exact commitment and prepares reminder. Never grants a pass or changes underlying decision |
| Constituent | workflow:W032 named collaborator; workflow:W001 Resident analogue | Own receipt, intended contact and permission scope; private update | D02 explicitly grants fictional narrow status-only consent; may refuse or revoke. If lookup collision needs header, separately consents to desk code/date only. D06 confirms receipt and open state, not service approval |
| Service liaison | workflow:W032 named collaborator; workflow:W036 Public service counter clerk and workflow:W045 Customer service representative analogues | Authorized minimal receipt and missed date, internal fixture desk metadata; supplemental header only if separately consented | D04 correlates exact open receipt and returns own designated contact alias and next date; M04 verifies origin after ambiguity. Desk remains authoritative for underlying service decision; member only receives status |
| Independent private reviewers | Same W032/W001/W036/W045 source roles and analogies | Own separately invented private update only; no foreign record | Refuse foreign recipient, channel, scope or public audience. Check own minimal field set; no actual permission or disclosure |

W001 “The crossing by the book return” provides analogy for resident reporting with protected contact details; W036 “A receipt for two of three attachments” for receipt-specific service communication; W045 “Two messages about one broken handle” for private-channel correlation. These are not exact independent focal constituent or liaison IDs or proof of authority. W032 explicitly names both collaborators. Any real mapping and role assignment needs owner review.

## Source-to-local decision coverage

Local step IDs below map to authored source decision IDs, not native execution identifiers. Source guards are fictional review checkpoints, not app permission.

| Decision | Pattern | Actor | Local step / evidence | Source needs | Guard review |
|---|---|---|---|---|---|
| D01 | M01 | Member of the National Assembly | step-01: T64 receipt, missed date, minimal private question, follow-up ticket and source digest | — | false; exact open receipt and overdue date |
| D02 | M07 | Constituent | step-02: explicitly scoped status permission digest, exact two fields, intended contact and channel | D01 | true; same scope, status only, no actual or revoked permission |
| D03 | M44 | Member of the National Assembly | step-03: fictional status request containing only receipt_reference and missed_update_date; ask for reply owner/date | D02 | false; same-scope designated contact, exact permission, no actual send |
| D04 | M26 | Service liaison | step-04: lookup candidates and earliest complete dated commitment, unique exact receipt/desk/submission date | D03 | false; refusal on ambiguity or undated/wrong-scope response, exact scoped acknowledgement |
| D05 | M52 | Member of the National Assembly | step-05: private update linked to exact first commitment and unscheduled reminder on next date | D04 | false; intended constituent only, no decision or reminder activation |
| D06 | M26 | Constituent | step-06: private acknowledgement of contact/date and underlying enquiry still open | D05 | true; exact same recipient and update, open state, no claim of service result |

Original interruption **before D04, M04, Service liaison:** two service desks use the same receipt prefix. Recovery: ask the constituent office for the receipt header and repeat lookup with the desk code. Proof: one matching desk and submission date. In the original fiction, two minimal desk-index rows share the same symbolic T64 reference. The initial lookup is ambiguous and D04 is withheld. The constituent's initial D02 permission allows only reference and missed date, so this pack deliberately requires a separate explicit fictional supplemental permission for the two-field header (issuing desk code and submission date) to the same designated contact/channel. The member sends only that header candidate; a repeated lookup must match both origin and date. No broadening of consent or copying either desk's private case. D01–D03 remain complete. All source steps are sequential; the interruption holds descendants only.

## Scenarios and working-day metric

**Working days from permission to follow up to the desk’s first dated commitment.** Use UTC offsets in these fixtures and a declared fictional calendar of Monday–Friday with explicit invented exclusions; exclude permission date, include commitment date if a working day. Same-day = 0. No assumption about actual Quebec holidays or desk service calendars. The measured endpoint is the first valid dated reply *received* (not the future due date, latest reply, reminder or constituent acknowledgement). Invalid/undated replies don't count. Until there is a valid scoped unique match and first commitment, the metric is undefined. Subsequent acknowledgement does not change it.

| Case | Trigger / distinct concern | Held checkpoints and recovery | Synthetic result |
|---|---|---|---|
| Original — fiction-transit | T64 transit pass enquiry overdue; two desks use duplicate prefix/reference | D01–D03 retained, D04–D06 held. Narrow header consent and repeat lookup select unique issuing desk and submission date | Permission Friday 2031-05-02; first valid commitment Tuesday 2031-05-06; next date 2031-05-09. **2 working days**, exact private update and acknowledgement, underlying enquiry open |
| Transfer — fiction-library | Fictional library member card enquiry F-L22 overdue; proposed permission targets foreign contact and seeks internal question | D01 retained, D02–D06 held. Refuse without payload; obtain explicit narrow consent for own receipt/date and designated liaison only | Permission and first complete commitment 2031-05-05, next date 2031-05-08. **0 working days**, open status, no membership decision |
| Correction — fiction-community | Fictional community centre room booking enquiry F-Q83 overdue; first reply lacks next update date | D01–D03 retained, D04–D06 held. Keep incomplete evidence privately; select first valid dated acknowledgement, not later reply | Permission 2031-05-08, fictional excluded date 2031-05-09, first complete commitment Monday 2031-05-12, next date 2031-05-15. **1 working day**, open status, no booking decision |
| Recipient review — fiction-private-review | Foreign scope/recipient and public audience ask for private status update | Inspect/confirm blocked without payload; then check own independently authored update | Private-only four-field update; no service timing case |

All scenarios and timestamps are synthetic. Transfer and correction use the same graph as pattern analogies, not native workflow maps. The fixture includes actual structured candidate records, narrow authorization evidence, deduplication/correlation inputs, private recipient proofs, per-step statuses, exact digests, accepted and rejected replies, earliest valid selection and reminder linked to first commitment. The source pattern is preserved without creating an operational engine.

From repository root:

    python library/packs/role-w032/0.1.0/check_replay.py
    python -m orkestra preview library/packs/role-w032/0.1.0/composition.json
    python -m orkestra assembly library/packs/role-w032/0.1.0/assembly.json

The finite checker verifies local data and chronological constraints, status-only projection, supplemental permission, unique lookup, first valid response, calendar interval, exact private relay and reminder, guard review and no closure. It tests refusal and retained checkpoints. It cannot authenticate real people, authorize transport, make requests, schedule actual reminders, decide applications or guarantee real working-day deadlines.

Native inspection if separately authorized: docs/roles.md directs opening supplied kOA-Workflow-Studio.html, choosing **100 roles**, then W032 to inspect the source graph and rehearse the interruption. docs/contract.md distinguishes source workshop patterns and native tasks. This fixture is not a Studio-native import or adapter; the owner UI was not run.

## Models, recipes and context reuse

| Model | Recipe | Candidate keys | Work boundary |
|---|---|---|---|
| capability | focused (default lab) | lab | One coherent collaboration with constituent, office and designated service liaison |
| capability + private-review | review-context (default lab) | lab, review | Separate recipient-bound review context; typed references relation proposes only explicit owner-authorized private receipt |

Both recipes accept organization, territory and language. Example assembly plans two isolated contexts and three distinct preview keys; no global records or native cross-Universe access. Real Worlds should follow independently authorized constituency/member support and service desk operational boundaries. A constituent receives a private filtered owner projection; no role grants another context's records. R036 (counter-service receipt), R039 (private document handling), R033/R034 (civic context) and related environment compositions could be considered by the maintainer. These are candidate combinations, not dependencies or previously admitted contracts.

## Privacy and projection

| Data | Boundary |
|---|---|
| Receipt reference and missed update date | Only the exact status-only enquiry to the same designated liaison after fictional permission; no private question or other content |
| Issuing desk code and submission date | Supplemental separately consented header only in the collision case; same designated recipient/channel |
| Receipt reference, contact alias, next update date, open state | Exact four-field private relay to intended constituent, no public projection |
| Internal question, ticket link, consent and header proof, lookup candidates, reply history, reminder | Restricted synthetic work/review evidence; no shared queue or public payload |
| Actual eligibility or service result, other person's details | Outside scope and unobserved; never infer decision, rejection, approval or closure from status reply |
| Foreign scope, recipient, channel, public audience, denied/revoked assent | No candidate payload; no real access, transfer, task, publication or reminder |

Desk index fixture contains only symbolic origin metadata; it is not shared between organizations or exposed to the constituent. Names are invented opaque aliases, not personal data. No actual public source used; unavailable source/rights/policy evidence remains unresolved, not contradiction or consent. Receipt identity and integrity are not proof of authenticity or permission.

## Owner bindings and unresolved authority

- kOA-Workflow owns exact W/M source and native rehearsal. Kontexte existing frame message-fragmente (incomplete message / fragmented invitation) is a reference analogue, no new mission bank.
- Orgo owns operational follow-up tasks and service work effects. Exact receipt lookup, service desk response, reminder and underlying service decision interfaces are not qualified for this composition.
- Kor owns authorized personal projections of Orgo/Konnaxion surfaces and offline attention experience; W032 names Kor for D02/D06. No parallel navigation, IK profile adoption, recipient transport or action grant inferred.
- Konfid/app-local owners own authorization, narrow purpose and recipient rights. No inherited identity or permission.
- Konnaxion civic context is optional design reference only; no finalized civic decision, public work or native state write.
- Skope source discovery candidate boundary only, no unsanctioned scan; Médiathèque candidate evidence custody, no truth/permission; Spek existing editorial recipes/review are reference-only (not a new template engine, publication plan, language or truth authority).

Required handoffs remain blocked, including the independently reviewed private projection. All effects would require qualified scope, policy, versioned contracts and owner receipts. See REVIEW.md for source verification, actual tests, exact digest changes and limitations.
