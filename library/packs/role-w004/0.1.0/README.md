# R004 — Tenant: A kitchen drawer that sticks

**role-w004@0.1.0 · revised candidate design only.** A bounded multi-actor repair coordination and evidence-review laboratory, not a property management service, contractor mandate, access-control system, or repair manual. All units, items, appointments, notes, entry placeholders and confirmations are fictional. No real repair action or access instruction is provided.

## Role and work boundaries

| Role | Sees / receives | Owns or proposes in the exercise | Handoff and acceptance | Source basis |
|---|---|---|---|---|
| Tenant | Own original ticket, agreed visit and work-note candidate for the relevant item | Identify item and meeting window; acknowledge appointment; confirm ordinary full movement with normal insert in place, or refuse until current evidence | Coordinator receives private appointment request; worker receives scoped item/meeting details; tenant confirms on original ticket only | W004 exact focal role D01/D03/D05 |
| Building coordinator | Scoped repair request and private meeting window, authorized assignment context | Propose visit booking for assigned worker; keep meeting details in private ticket | Tenant acknowledges visit; assigned worker receives appropriate work scope; owner retains booking and authorization | W004 exact collaborating actor D02; W069 Building superintendent is a related focal-role analogy, not an equivalence |
| Repair worker | Assigned item, scoped appointment, private meeting acknowledgement and applicable work order | Submit observation; if wrong item/version, revisit with tenant and append corrected note linked to original ticket | Coordinator/owner receives permitted work evidence; tenant independently checks the same item before fictional acceptance | W004 exact collaborating actor D04/M04; W066 Carpenter analogous focal role, not the same mandate or repair qualification |

Functional roles do not establish lawful access, real tenancy, professional qualification, legal acceptance or rights; native owner must resolve the actual participant and scoped authorization.

## Source-to-local decision coverage

Verified source: kOA-Workflow_Code_snapshot.zip / data/roles/W004.json. See REVIEW for source hashes and scope. D IDs are upstream references, not local operations.

| Decision | Pattern | Actor | Local checkpoint / concrete proof | Guard / prerequisites |
|---|---|---|---|---|
| D01 | M01 | Tenant | step-01: original ticket, exact item, visit window and private meeting context | false; none |
| D02 | M10 | Building coordinator | step-02: assigned worker booking correlated to original ticket/version and first appointment | false; D01 |
| D03 | M26 | Tenant | step-03: in-person lobby meeting acknowledged on same booking | true; D02 |
| D04 | M22 | Repair worker | step-04: submitted original note with item, movement result and attended visit reference | false; D03; submission alone is not item match or closure |
| D05 | M36 | Tenant | step-05: corrected note, original ticket, normal-condition check and fictional confirmation | true; D04 plus explicit recovery |

Original M04 interruption before D05: the work note names the pantry drawer. Compare the note with the tenant ticket; revisit the cutlery drawer with the tenant, then submit a corrected work note. Both records must identify the correct drawer. The fixture preserves D04 as **disputed historical submission**, not accepted evidence; D01–D03 stand. Recovery must identify the same original ticket and current ticket revision, cite the earlier record, name the correct item, verify a distinct attended joint revisit, retain the original note and await the tenant's own confirmation. The original source graph is linear; there is no independent parallel decision branch to invent. Missing or invalid D04 leaves completed booking and meeting acknowledgement unchanged.

## Scenario matrix

| Scenario | Context | Distinct interruption and recovery | Fictional visit count |
|---|---|---|---:|
| original | Apartment building; cutlery drawer sticks halfway out; Thursday lobby meeting | Pantry drawer mistakenly named in note; jointly revisit cutlery drawer and submit corrected note; tenant checks with tray in place | 2 |
| transfer | Community craft cooperative; shared supply drawer does not close; host-desk meeting | First booking cancelled, later attended note identifies display drawer instead of supply drawer; correct shared asset match and check with supply insert | 2 |
| correction | Housing cooperative; hall linen drawer and current ticket revision 2 | Correct item but stale ticket revision 1; tenant refuses closure at second visit; third joint revisit with current note/version, then check with organizer | 3 |

Variants are distinct fictional analogies; cooperative occupant, host coordinator and worker are role proposals, not verified additional native roles. Refusal is explicit in the third fixture. Unavailable proof (missing work note) is not the same as contrary evidence (wrong item or revision).

**Source success measure:** Count visits between the first appointment and the tenant’s successful drawer check.

This lab interprets the window inclusively from the first scheduled appointment to the fictional successful check, counting distinct attended encounters only. Cancelled appointments, duplicate records, note edits, and after-check visits do not count. Duplicate fixture visit IDs or sequences are rejected instead of inflating the measure. The final count is withheld until the corrected note and tenant check both match. Counts are invented examples, not operational performance.

## Rehearsal

From repository root:

```sh
python library/packs/role-w004/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w004/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w004/0.1.0/assembly.json
```

Inspect replay.json: each case has explicit initial state, source mapping, private ticket/booking/acknowledgement, visit history, disputed note, correction and expected results. Compare pre-recovery completed D01–D04 historical records and blocked D05 with the recovered result. The checker validates exact item and ticket revision, original note link, joint visit and refusal, guard and actor, and stable evidence scope. It does not perform a repair, operate a booking calendar, authenticate evidence or close a real ticket.

Authorized reviewers may inspect the actual kOA-Workflow-Studio.html in the supplied owner snapshot: choose 100 roles, search W004, open Brief and rehearse the interruption. The source docs/contract.md distinguishes authorship and decision checkpoints from operational rights or mandates. No native replay or connector executed.

## Model and recipe matrix

| Model | Recipe | Boundary |
|---|---|---|
| capability (tenant + building coordinator + repair worker) | focused | One bounded private-service lab |
| capability (reused design) | review-context | Local work context and independent review model instance; only future authorized minimal receipt reference, never private access details or direct data transfer |

Both recipes specify default lab, organization, territory and language. The isolated assembly request selects focused for rental-building and review-context for cooperative-workroom. A possible real boundary is the property/service organization's work context, distinct units/tenants and review permission scopes under owner policy. Do not create a native World for each tenant merely because an individual role is focal. Candidate integration with starter-personal, starter-civic, R069/W069 building superintendent, R066/W066 carpenter and later housing environment compositions is a proposal, not a declared dependency or permission grant. No cross-Universe native edge.

## Privacy and projection

| Boundary | Candidate permitted content | Excluded |
|---|---|---|
| Private original ticket / assigned meeting | item, symptom, private visit window, meeting point, ticket and booking references | never forwarded wholesale to repair log or shared view |
| Owner-scoped repair log candidate | item_ref, record_revision, movement_checked, result, work_summary, record_state (disputed-historical or corrected-candidate) | all door codes, entry instructions, meeting point, appointment window, unit/person identifiers, private ticket/booking identifiers, tenant check |
| Tenant check | exact original ticket/version, correct item, corrected note link, normal condition, full movement result and confirmation | not public, does not authorize access or native closure |
| Public | none | no release or publication |

A fictional door-code string is explicitly not a code; an entry placeholder is intentionally non-actionable. The checker creates repair-log records by allowlist, never copies private fields, and tests injected private-field leakage. It detects structural field leakage in these fixed fixtures, not arbitrary sensitive text classification. Item aliases and summaries in the supplied exercise are fictional and generic. Real tenant consent, owner-local scoped access, entry process, retention, rights and publication policy require independent owner approval. Native release authorization is always false.

## Owner reference rationale

| Owner | Need/mode | Reason and limit |
|---|---|---|
| kOA-Workflow | required reference | verified W004/M graph; no replacement Studio |
| Kontexte | optional reference | existing reparer-pour-un-autre repair-for-another frame, analogy only |
| Orgo | required native handoff proposal | appointment/Case/Task/work-note and correction operational authority; native contract, admission and scoped grants missing |
| KeyFlow | optional reference | declarative form design for private appointment fields and minimal repair note; existing local preview is not an adopted form bridge |

The checkpoint's Konnaxion civic handoff was replaced with Orgo's operational work owner: a private repair appointment and check do not require a finalized civic action. A civic surface could be proposed separately if an owner adopts it. Mediatheque not selected because no external source ingestion or owner-accepted media receipt is required. Kor's source place labels are narrative projection references; no mobile adapter or automatic access needed for this lab. No DaaT connection, IK profile, live activation or actual form service. Catalogue and source snapshots are partial, not owner authorization.

See REVIEW and validation-evidence.json.
