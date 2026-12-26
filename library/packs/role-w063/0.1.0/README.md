# R063 — Civil engineer: The line at Market Street

**role-w063@0.1.0 | Revised candidate design only | Fictional revision-scope rehearsal**

Reusable multi-role documentation boundary, not an engineering design tool, approval authority, drawing registry or native World per role. Trace a request for a revision to an existing approved decision and exact sheet metadata. Include only assignments expressly authorized; require independent review of the identical scope note; test that excluded sector links remain unchanged. All decisions, signatures, issue dates, review dates, records and confirmation receipts in this pack are invented for the local exercise. No actual plan issue, construction instruction, expansion or register mutation occurs.

## Role boundaries

| Local role / verified source | Sees and receives | Owns or proposes in the fictional lab | Accepts / hands off to |
|---|---|---|---|
| civil-engineer — exact W063 focal | Request, project, existing decision and authorized sheet references, scope-limited link receipts | Match request; collect index; request correction; propose exact included/excluded assignments, record author review; inspect candidate register | Project officer supplies prior authority evidence; review engineer independently reviews the same note; each sector confirms only own links |
| city-project-officer — W063 actor | Exact revision query and existing signed decision | Locate current decision and approved limit; no decision expansion or new approval | Engineer receives authorized scoped reference, not all municipal records |
| review-engineer — W063 actor | Exact scope note/digest, decision and corrected index metadata | Independent match of every included and excluded assignment; dated countersignature fixture; reject privilege or scope expansion | Engineer receives verified review reference for proposed link test |

W063 explicitly names these three decision actors. There is no exact standalone focal W for city project officer or review engineer in the 100-role index. W035 (municipal project coordinator) is an analogy for coordinated municipal evidence; W064 (site inspector) is an analogy for bounded inspection issues; W070 (architect) is an analogy for drawing records and designated reviewer sign-off. These do not establish equivalence or mandates. Document control and two sector teams are material external evidence/receipt ports: named in source recovery and outcome, not invented W IDs or new decision actors. Document control owns the corrected source-index metadata; owner-qualified sector readers would confirm only their own links. A real authorized reviewer alone can expand a decision by a separate instrument.

## Verified source-to-local decision coverage

Source: kOA-Workflow_Code_snapshot.zip / data/roles/W063.json, source catalogue version 1.2.1. Upstream D IDs identify decisions scoped to the exercise, not native Task IDs. The local step IDs are scoped to each scenario. The owner contract describes guard as manual confirmation/sign-off, not application authorization; false still requires valid documentary evidence.

| Decision | Pattern | Actor | Local step / evidence | Prerequisites | Guard |
|---|---|---|---|---|---|
| D01 | M04 | Civil engineer | step-01 / CH17 revision query & street | none | false |
| D02 | M38 | City project officer | step-02 / D17 current signed fixture, boundary, explicit authorized assignments | D01 | true |
| D03 | M09 | Civil engineer | step-03 / collected sheet/task index including unresolved entry | D01 | false |
| D04 | M03 | Civil engineer | step-04 / corrected index and exact included/excluded scope note | D02, D03 | true |
| D05 | M33 | Review engineer | step-05 / separate dated review of same note/digest and decision | D04 | true |
| D06 | M16 | Civil engineer | step-06 / proposed register and separate sector confirmations | D05 | true |

Original interruption: M38 before D04, civil engineer actor. A13's index row has no sector code. Obtain corrected index from document control and repeat the match before including the sheet; compare exact project, issue version/date, signed source-title-block fixture and sector. D02's approved-limit reference stays intact; D03 is retained as collected but unresolved historical evidence (not an approved sheet match). D04–D06 remain blocked until recovery. A correction of the index can never broaden D17. An arbitrary assignment or another project label is not presumed equivalent. The independent review must reference the same note digest and expressly identify both included and excluded assignments; two reviews by the same fictional person are rejected.

Source success measure: **Number of assignments outside sector A that inherit P2 in a test of the revised register.** The fixture counts links to the candidate revision across the independently specified excluded assignment set. An intentionally contaminated candidate with one excluded assignment pointed at the revision gives count 1 and is rejected; validated proposals all give 0. These are synthetic assertions, not field measurements.

Original outcome: A12 and A13 reference P2 in sector A. Two invented sector B assignment records B21/B22 retain PB1; the separate B team confirms unchanged links. P1, PB1 and the B IDs are local fixture labels added for testing, not claims about the source's actual records. No change to clearance state or authority follows from a plan reference.

Related pinned case case:ksm-roadworks and world:koali-scenario-mosaic/ksm-roadworks provide historical design context only. W061 ties A12 to plan/hold evidence; W062 uses scoped P2 handover. Neither earlier candidate is merged or qualified.

## Scenario comparison

| Scenario | Context and interruption | Before recovery | After recovery | Outside assignments inheriting revision |
|---|---|---|---|---:|
| original | roadworks-a, CH17/Maple Street, D17 approves A; A13 sector absent | D01–D03 retained; D04–D06 blocked; original links unchanged | A12/A13 → P2; B21/B22 remain PB1; two sector confirmations | 0 |
| transfer | campus-b, FAC8 campus facilities, FAC-D4 approves east; E08 label forwarded from a foreign campus/project | Label match alone rejected, initial links unchanged; D02 authority evidence kept | E07/E08 → C4; W09/W10 remain CW2; each wing confirms own links | 0 |
| correction | regional-c, RC9 corridor, RC-D6 approves north; a revised index attempts to label S13 north despite signed south title block | Conflicting metadata is explicit, not missing evidence; no scope expansion, no new register accepted | N11/N12 → Q8; S13/S14 remain QS2 after corrected index and independent review | 0 |

Transfer and correction are analogical adaptations, not verified upstream W063 variants. Each has its own organization/project, initial register, request, prior authority, source-title-block fixture, collected index, corrected version, reviewed note, proposed register and team receipts. The checker distinguishes missing code, wrong project and actual contradictory sector metadata. Replacing an index or countersigning a scope note cannot substitute for a genuinely separate authorized scope expansion. No original document or plan geometry is copied or invented as an actual field record.

## Models, recipes, and reuse

| Model | Recipe | Context keys / default | Meaning |
|---|---|---|---|
| capability | focused | lab (default) | One multi-role revision-scope review context |
| capability | review-context | lab (default), review | Separate review compartment using the same model, only an owner-authorized scope/link receipt referenced |

Recipes carry organization/territory/language parameters. Assembly selects the same exact pack and overlay in roadworks-a (English locale parameter) and campus-b (French locale parameter), with independent scope and no cross-scope data access. No translated content is claimed. Actual World/Universe boundaries follow enterprise/municipal authority, project data and independent lifecycle; a different organization does not inherit records or approval.

Cross-pack reuse proposals: R061's scoped discrepancy and A13 hold, R062's plan handover, R064's bounded inspection, R070's drawing record and sign-off, and starter-civic public-works review, plus later environment tracks E032/E008/E009/E019/E013. These are proposals, not dependencies; integration must review exact authority and immutable versions before selecting. A team may obtain only an owner-authorized link/receipt and may not infer task release. Any separate civic decision/public notification stays with its owner.

## Privacy and scope projection

Source boundary: This exercise records the scope of an approved revision. Any expansion needs a separate decision from the authorized reviewer.

| Projection | Fields | Boundary |
|---|---|---|
| Restricted authority/index/review evidence | exact decision reference, signed source metadata, rows from all sectors, query, reviewer identities, restricted notes and digest-linked reviews | Project/document-control and independent review only, according to actual owner ACL (unresolved); not public |
| Sector team fixture | scope, project, own sector, only its own task-to-plan links | A team sees A12/A13 only; B team sees B21/B22 only. Exact fixture scope/reader needed, and both reviews plus full link test must succeed |
| Public / unrelated organization | none | Denied; no actual public-release authorization, no inferred metadata access |

The finite checker rejects wrong scope, forged/missing reviewer, stale or wrong revision, duplicate/incomplete index rows, unauthorized added assignments, changed outside links and mismatched team confirmations. Sector views never serialize private decision, reviewer or title-block fields; they deny cross-sector/organization and public access. An unauthorized scope request does not disclose the other team's rows. This is documentary projection verification, not real ACL enforcement or a signature system.

## Owner reference decisions

| Owner | Selection / boundary |
|---|---|
| kOA-Workflow / koa-workflow.role-rehearsal | Required reference to original W/M graph, flags and interruption. No substitute native Studio. |
| Kontexte / kontexte.mission-frames | Optional reference: carte-incomplete appears in the frame index as an incomplete school-map analogy; not an engineering review procedure or required dependency. |
| Konnaxion / konnaxion.civic-context | Required unresolved handoff for original D02 existing approved municipal decision reference; no new civic decision, approval, escalation or native state write. Nonmunicipal analog authority requires distinct reviewed owner contract. |
| Orgo / orgo.operational-work | Required unresolved handoff dependent on decision reference: project query and assignment links remain under operational Work/organization policy; no direct task state write. |
| Médiathèque / mediatheque.evidence-custody | Optional unresolved custody/version-receipt proposal for exact authorized source-index and title-block metadata. Custody proves neither engineering approval nor authority to distribute documents. |
| Katalyse / katalyse.research-return | Omitted: source exercise is exact known project evidence, not research synthesis. An authorized future candidate return cannot broaden decision scope. |
| Skope / skope.source-discovery | Omitted: no unscoped source acquisition or web scans; only known indexed source-document references in the fixture. |
| Kristal / Manager / diK | D03 and D06 name exercise drawing-index and plan-register stations; Manager's documented private federation/revision inventory is not proof of a construction plan-register contract. Actual native plan owner and supported profile remain unresolved; no duplicate canon or guessed adapter. |

No native handoff is adopted. Actual operation, owner authority, signed evidence authenticity, scoped authorization, data custody and receipt versions require separate owner review. Worlds, Konfid, Konductor, navigation and knowledge owners retain their respective responsibilities; DaaT external only, zero active connections declared on baseline date; IK only if adopted by exact profile. No new connectivity.

## Reproduction

Run from repository root in an isolated review copy with candidate placed in the reserved namespace:

    python -m orkestra validate
    python -m unittest discover -s tests -v
    node --test tests/launchpad.test.js
    python library/packs/role-w063/0.1.0/check_replay.py
    python -m orkestra preview library/packs/role-w063/0.1.0/composition.json
    python -m orkestra assembly library/packs/role-w063/0.1.0/assembly.json

The checkpoint's opt-in check_replay.py is revised to check finite fictional documents and mutation cases only, with no native execution or I/O other than reading local fixtures. Review before running; do not execute untrusted pack files or use real records. In the actual kOA-Workflow capture authorized reviewers may open standalone kOA-Workflow-Studio.html offline, select 100 roles → W063 → Brief → Rehearse the interruption (or local hash #W063/D04), compare retained D02/D03 evidence and record fictional M38 recovery proof. See owner docs/studio.md and docs/contract.md. Studio was not executed, and no native session/import compatibility is claimed.

See REVIEW.md and validation-evidence.json for exact pins, test and digest evidence, rights and unresolved qualification. Changed candidate bytes require maintainer review.
