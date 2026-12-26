# R028 — Social worker: A housing intake on the resident’s terms

**role-w028@0.1.0 · candidate_design_only · fictional administrative intake and minimum sharing**

This reusable capability records a resident-chosen intake request, verifies the exact fields and intended recipient in a permission preview, independently holds a slot using an anonymous enquiry code and time window, then checks the current permission and slot before a limited transfer and private appointment confirmation. It is not a consent authority, real referral, scheduling, housing eligibility, clinical or social-service decision system. All dates, contact tokens, desks, appointment types, choices and receipts are fictional. No real personal history, contact address, actual outreach or legal/clinical advice is included.

## Roles and responsibilities

| Role | Verified references / gap | Sees / receives | Owns / proposes / accepts in rehearsal |
|---|---|---|---|
| Social worker (focal) | W028 D01/D04/D06 | Restricted request, resident-approved preview and current permission, anonymous slot, limited intake receipt and confirmation | Records resident choice, maintains restricted history boundary, prepares preview and exact scoped transfer only after current approval, asks resident to confirm appointment and desk route. Does not confer actual authority or transfer data. |
| Resident | W028 D02/M07 and D06 confirming participant; W001 Resident is a contextual analogy only | Own request, intended desk, exact fields and contact limits, private appointment and desk contact | Explicitly approves, narrows or withdraws only their own choices, reviews replacement preview and confirms appointment/route. No consent inferred from title, silence or prior choice. |
| Intake coordinator | W028 D03/D05; W036 public service counter clerk and W022 family physician intake-context analogies only, no exact separate coordinator W mandate | First: anonymous enquiry code, named desk and time window only. After validated transfer: exactly authorized intake fields and scoped slot. | Proposes anonymous hold; records acceptance and private contact method in fictional intake receipt. Authority and real identity remain with owner. |

The alternative community-orientation variant uses analogical community support facilitator, participant and intake desk, not clinical roles. All roles have W references, but analogy does not grant real responsibility or data access.

## Source-to-local coverage

Native source `kOA-Workflow_Code_snapshot.zip/data/roles/W028.json`, SHA-256 `c2f30fb1ffb03a098e3323b2b428e1b05d4aa59f0a190ccbc79450f6e572ff51`. Source station strings are context labels, not an implemented API. Local step IDs are mappings, not upstream decisions.

| Native decision | Pattern | Actor and source station | Local step / original fixture | Guard and source needs |
|---|---|---|---|---|
| D01 | M01 | Social worker; Orgo housing support | step-01 / original-request.json | false; none; request H38, lunch contact window, no voicemail, history remains restricted |
| D02 | M07 | Resident; Kor sharing choices H38 | step-02 / original-permission-current.json, original-preview-current.json | true; D01; exact field/value preview, named desk, purpose, current permission revision |
| D03 | M10 | Intake coordinator; Orgo open times | step-03 / original-slot-current.json | false; D01 independent from D02; anonymous enquiry code and requested window, no contact/history |
| D04 | M25 | Social worker; Orgo H38 intake handoff | step-04 / original-transfer-current.json | true; D02 + D03; exact approved fields, named desk, purpose, permission pin, slot, contact limits |
| D05 | M26 | Intake coordinator; Orgo intake queue | step-05 / original-intake-receipt.json | false; D04; scoped acceptance, exact appointment and permitted private contact method/desk route |
| D06 | M37 | Social worker; Orgo resident follow-up | step-06 / original-resident-confirmation.json | true; D05; explicit resident confirmation of time, method and fallback desk contact |
| Exception before D04 | M07 | Resident; Kor review sharing | original-permission-initial.json → original-permission-revision.json → original-preview-current.json / original-permission-current.json | Remove alternate callback token, return draft for narrower preview and fresh permission. Reject original draft, preserve D01 and independent D03; invalidate D02, hold D04–D06 until current permission. |

False guard still requires ordinary evidence; true guard denotes explicit reviewed fixture proof, never real permission. The original source explicitly removes an alternate number; the fixture uses non-address opaque fictional preferred and alternate contact tokens to model it. W/M source refs and archive hashes in source-verification.json. Existing Kontexte `photo-ou-pas` frame is a choice/minimum-sharing analogy, not a new mission or adopted relationship.

**Source success measure: Days from the resident’s permission to their confirmation of an intake appointment.** Implementation measures calendar days from the *effective current permission that authorized the transfer*, not the withdrawn earlier draft. Report initial-permission elapsed days separately so the re-consent interval is visible and not silently removed.

## Scenario comparison

| Scenario / scope | Trigger and interruption | Retained independent evidence and recovery | Expected result |
|---|---|---|---|
| Original / fiction-housing-a / H38 | Housing appointment; lunch callback, shared phone no voicemail. Resident removes alternate callback token before transfer. | D01/D03 retained, D02 invalidated, D04–D06 blocked. Reject prior transfer draft, exact smaller preview (preferred token only), explicit resident permission revision 2, same anonymous slot. | Current permission 2030-08-04; confirmation 2030-08-06 = **2 days**, 4 from initial. |
| Different organizational context / fiction-community-b / C19 | Community orientation intake with private-message method and 16:00–17:00 window. First anonymous slot at 14:30 contradicts window. | D01 and exact D02 retained, D03–D06 held. Replace invalid provisional slot with 16:30 hold, no personal/contact fields shared to book it. | Permission 2030-08-02; confirmation 2030-08-05 = **3 days**, same from initial. |
| Correction / fiction-housing-c / H38 | Independent fictional housing context reuses H38 display label; resident withdraws private-call route entirely and selects opaque private-message token before transfer. | D01/D03 retained, D02 invalidated, D04–D06 held. Old draft rejected; repeat exact preview with explicit new method/token, same scope/desk/window. Old contact route never used. | Current permission 2030-08-04; confirmation 2030-08-08 = **4 days**, 6 from initial. |

Different context tests an invalid provisional time (not another field removal); correction tests withdrawal of an entire formerly accepted contact route and replacement, not merely smaller field set. In original/correction, explicit dated revision ties previous preview and permission to new preview and new permission before transfer; withdrawal invalidates old D02 even when its date would otherwise still be valid. Contact method/field selection are resident choices. The independently held anonymous slot has no dependency on contact-token or consent revision and remains valid when only the sharing choice changes. The old transfer draft is explicitly marked no actual transfer and remains historical rejected evidence.

## Concrete artifacts and reproducibility

From repository root:

```sh
python library/packs/role-w028/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w028/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w028/0.1.0/assembly.json
```

Replay.json provides initial state, per-step exact raw byte artifact pins, source guards/dependencies, interruption, owner, retained/invalidated/blocked steps and expected outcome. Fixtures include request and separate restricted placeholder, initial exact preview and permission, independent anonymous hold, rejected draft or slot, fresh preview/permission revision or corrected slot, current exact transfer, intake receipt and explicit resident confirmation. Each preview includes precisely the field/value map, named desk, purpose this-intake-referral-only and explicit slot-reference allowance; no broader purpose or onward sharing. The transfer body exactly equals effective approved preview; correlation envelope names scope/ref, named desk, anonymous enquiry, permission and slot references and contact limits. Internal raw-byte pins are evidence and not dereference rights.

The checker is a static evidence inspector. It enforces source prerequisites, exact raw pin/scope/purpose/desk, approved field/value subset and contact constraints, anonymous hold time/lifetime, no-voicemail, dates and explicit receipt confirmation. Negative tests cover cross-scope H38, wrong digest, stale/refused/expired/wrong-recipient permission, forbidden scope/purpose, invalid slot/time, attempted history or alternate-token exposure, voicemail, actual transfer/contact flags, wrong intake receipt or resident confirmation. It has no native form, scheduling, consent or messaging runtime. Numerical days are fictional date differences, not observed service metrics.

Authorized developers may open native source Workflow Studio standalone `kOA-Workflow-Studio.html`, choose **100 roles**, select W028, inspect Brief/Rehearse and M07 interruption. Pinned docs/roles.md documents this path. Studio not executed here; no native import adapter or owner-executed workflow.

## Recipe matrix and suggested reuse

| Model | Recipe | World model keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Three cooperating actors in one fictional resident-led intake context |
| capability | review-context | lab (default), review | Independent model instances; typed proposed reference to separately authorized minimal status receipt only, never shared history/permission/contact |

Both accept organization, territory and language. Composition fixture selects focused; assembly reuses model in independent fictional housing support and community-orientation organizations. Real boundaries: originating organization owns restricted file and originating request; resident defines exact sharing choice but actual owner app enforces grants; receiving organization owns intake acceptance and appointment lifecycle; Orgo owns operational request/coordination, Kor owns owner-filtered sharing interface, KeyFlow owns form preview/validation, Konfid and local apps authorize per their adopted contracts. No shared global identity, consent or case. Candidate combinations with reviewed W022 private follow-up, W036 receipt verification or W001 resident choice remain proposals only. No sibling pack admission assumed. Native effects require separate owner authorization and verified receipt, not cross-Universe data linking.

## Privacy projection

| Data | Private / authorized synthetic audience | Outside scope or public |
|---|---|---|
| Restricted history placeholder and private original request | Originating social-worker-only engineering fixture; no real history represented | Never transferred or included in slot |
| Enquiry code, named desk, time window | Anonymous slot-request projection to exact same-scope named intake-coordinator with explicit fixture permission | Empty for other scopes, absent permission or wrong principal |
| Only resident-approved field values (appointment type, callback window, preferred opaque contact token, contact method, no voicemail; alternate initially only where approved) | Validated exact effective permission at named desk for this referral only. Initial alternate removed before original transfer; revoked route never shared in correction. | No personal history, unapproved fields, unrelated referrals or broader grant |
| Exact permission and slot evidence, intake receipt and confirmation | Bounded review; actual raw pin/identity and contact authorization unresolved | No public or foreign-scope projection |

Slot artifact wrapper contains internal synthetic referral/scope correlation for review; the projected anonymous request body is only enquiry_code, named_desk, window. It contains no contact token, appointment history or permission reference. Prior preview/withdrawal kept within restricted synthetic audit evidence; transfer does not contain restricted file or superseded fields. The checker refuses projection to another scope (including reused H38 labels), wrong coordinator or absent fixture permission. Only the verified current permission is used to construct intake projection. Local fixture access and booleans do not establish real security, identity or authorization.

## Owner bindings and unresolved gaps

- Workflow source and Kontexte frame reference only. KeyFlow existing declarative local form preview as design reference for exact field selection; no native form run or new independent form engine.
- Required Orgo intake handoff proposal blocked: exact owner-supported anonymous slot and minimized transfer/acceptance interface, identity, bilateral adopted version/digest, scope/purpose permission semantics, expiry/freshness, revocation and receipt verification must be supplied. No state write, actual appointment or referral transfer.
- Optional Kor resident-choice proposal maps source Sharing choices/Review sharing stations; no native interface or authority. Konfid app-local policy reference only; production bridge remains unresolved, no universal grant.
- No Klinik, Pathos or clinical data; no DaaT or IK assumption, actual publication or cross-Universe native connection.

See REVIEW.md, test-results.json and digest-changes.json.
