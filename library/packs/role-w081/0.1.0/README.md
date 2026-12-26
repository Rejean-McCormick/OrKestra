# R081 · Journalist — attendance claims and evidence

**Pack:** role-w081@0.1.0 · **Status:** revised candidate design only · **All exercises and dates are fictional.**

A reusable reporting capability for investigating what an event counted before a number becomes a headline. Preserve the difference between a statement in a release, an aggregate observation, a counting definition, an agreed illustration, an independent review, and a publication decision. A ticket code is not a person, and admissions are not unique visitors. No tool here retrieves, grants access to, edits or publishes real material.

## Model and recipe matrix

| Model | Roles and ownership boundary | Recipes |
|---|---|---|
| capability | Journalist coordinates evidence and drafts; box office manager owns source-export changes; copy editor reviews candidate wording; reader/witness controls whether their account may be used. One coherent reporting team, not one World per person. | focused (lab, default); review-context (lab, default) |
| editorial-receipt | Independent editorial desk receives only an allowlisted reference to a candidate edition; checks current revision, intended scope and rights. No access to source rows or interview notes. This boundary is useful when an editorial organization operates a genuinely separate review lifecycle. | review-context (review, references lab) |

Both recipes use organization, territory and language parameters. Focused is the minimal practical reporting lab. Review-context adds a distinct editorial receipt review, **not** another complete copy of the reporting workflow. Its typed references relation is only a proposed route to an owner-authorized candidate reference, not an access grant. Separate organizations are separate contexts; if they are in distinct Universes, there is no native cross-Universe relationship.

### Actor/source map

| Role | Verified source reference | Sees and receives | Owns, proposes or accepts (fictional exercise only) |
|---|---|---|---|
| Journalist | W081 focal role, D01/D03/D04/D05 | Dated release, aggregate export with definitions, scoped permission note, editor feedback | Owns draft and claim-to-field map, proposes corrected headline and review request; never owns the gate log or approves release |
| Box office manager | W081 D02 and M38 exception actor; no exact standalone W role. W085 event coordinator/hall-attendant analogue for operational count and venue scope, not an exact gate-log mandate. | Original export, test or wrong-period record, counting definitions | Owns aggregate correction and source revision; reporter accepts scoped aggregate for drafting, not raw private logs |
| Copy editor | W081 D06 actor; W082 news editor analogue (editorial review and correction; not the same role identity) | Allowlisted candidate draft and current evidence references; may examine an authorized review note in reporting context | Independently checks units, scope, consent and draft edition; may propose a reviewed preview. Actual authority and publication depend on the designated owner |
| Reader and witness | W083 focal role analogue for private response and withheld permission; W081 D03 party interviewed, not a native decision actor | Their own agreed account and scope of permission only | May allow a limited anonymous paraphrase or withdraw it. The journalist records it; no actor may infer permission from a role or a graph |

The W085 and W082 analogies are not verified equivalences or new native role IDs. All workflow/pattern source pointers are pinned in source-verification.json. W081's source context places (Kristal, Orgo, Konnaxion) are documentary references to the exercise, not deployed locations or API routes.

## Source-to-local coverage (original workflow)

| Native decision | Pattern | Actor | Local step and fixture evidence | Prerequisites | Source guard/review |
|---|---|---|---|---|---|
| D01 | M04 Identify the case | Journalist | step-01, release | None | false; date, edition, exact wording and attributed claim |
| D02 | M22 Document the work | Box office manager | step-02, aggregate_v1 or corrected gate-export revision 2 | D01 | false; scope, interval, units and versioned counts |
| D03 | M17 Record observations | Journalist | step-03, witness_v1 or revised consent | D01 | false; separate scoped witness permission; no role grant |
| D04 | M23 Match records | Journalist | step-04, draft | D02, D03 | true; exact current unit/value/source field and revision, headcount unknown |
| D05 | M33 Obtain a second review | Journalist requests; copy editor reviews | step-05, editor_review | D04 | true; independent reviewer, same draft and consent revisions |
| D06 | M48 Publish a version | Copy editor | step-06, candidate | D05 | true; preview-shaped output only, no actual publication |
| Before D04 | M38 Verify the source | Box office manager | recovery (gate-export revision 2) | Affected D02 branch | Dated corrected tally excludes all pre-opening tests; no native authority |

The mapping preserves source IDs as metadata; locally scoped step IDs are not native decision identities. The original source is kOA-Workflow_Code_snapshot.zip/data/roles/W081.json, SHA-256 9d1eb2a3a5a8074f4c03a9931a2ca2805d93558749d112f332f51a0a0c183726. The source workflow's outcome distinguishes 420 admissions from 307 distinct tickets. The **source success measure is: Number of claims about attendance that a second reader can trace to a source with a defined unit.** The local fixture check expects two traceable attendance claims, not a headcount, quality score or independent truth verdict.

## Rehearse the three reporting cases

Each case has its own scope, event date, source and work item. replay.json contains the invented dated release, aggregate histogram and export, consent note, versioned recovery evidence, draft, independent copy review, allowlisted candidate and expected checkpoints. Histogram groups are explicitly disjoint synthetic credential cohorts; never infer distinct people or combine arbitrary source summaries this way.

| Case | Trigger and interruption | Retained before recovery | Recovered candidate |
|---|---|---|---|
| Original festival (fiction-a) | An edition states 420 visitors; raw internal export includes 432 scans on 311 credentials (12 test scans across 4 test identifiers). The consented witness describes three entries on one ticket. | D01 and D03; affected D02 invalidated until replacement; D04–D06 held | Corrected export 420 admissions on 307 distinct tickets, no unique-person count. Anonymous repeat-entry illustration only. |
| Museum open house (fiction-b) | Release says 108 guests. Combined export includes 12 orientation check-ins from a previous date; same badge may be checked in twice. | D01 and D03; D02 stale/wrong-period; D04–D06 held | 96 check-ins on 72 distinct badges; period and units explicit; no inferred headcount. |
| Community theatre (fiction-c) | Release says 158 people. Aggregate supports 158 admissions on 113 distinct tickets; witness withdraws permission before drafting. | D01 and D02; D03 requires consent revision; D04–D06 held | 158 admissions on 113 distinct tickets; no witness paraphrase whatsoever. |

The museum and withdrawal cases adapt the W081 pattern graph as analogies, not new upstream workflows. Withdrawal is a different affected branch and explicitly tests refusal; absence of a permitted witness is not a contradiction of aggregate evidence. Do not change the original release to silently erase its claim. Corrected evidence is versioned and prior evidence remains a restricted fixture history. Before recovery no candidate projection is available. After recovery the second reviewer compares two count claims to current source field, unit and revision. In the original case the successful test result is a **fictional example** of measurement = 2, not a factual finding about any event.

The fuller recipe also has the stale-candidate independent desk scenario: an outdated revision-1 reference is blocked; an exact scope-matching revision-2 preview reference may be rehearsed. A mis-scoped, non-fictional or private-field-injected reference fails. This is a separate model fragment; the desk has no native receipt.

### How to inspect locally

From the repository root:

    python library/packs/role-w081/0.1.0/check_replay.py
    python -m orkestra preview library/packs/role-w081/0.1.0/composition.json
    python -m orkestra assembly library/packs/role-w081/0.1.0/assembly.json

The checkpoint's existing check_replay.py has been replaced by a local fixture assertion script (not a runtime component). It computes the invented aggregate totals, checks fixed W081 fixture gates and projections, tests invalid scope, wrong units, stale revisions and revoked consent. Like any contributed test source it must be inspected by the maintainer before execution. It does not implement or import Workflow Studio, verify signatures, simulate real permissions or accept native proof.

If separately authorized, inspect the original owner's version 1.2.1 snapshot offline: open the standalone kOA-Workflow-Studio.html, select **100 roles → W081 → Brief**, then **Rehearse the interruption** and inspect status/history. docs/contract.md and docs/studio.md describe the source guard/session behavior. That owner rehearsal was not executed here; the supplementary fixtures are OrKestra test data, not claimed Studio-importable sessions.

## Privacy projection and retention

| Restricted to the source or reporting scope | Eligible fictional candidate fields only |
|---|---|
| Ticket/credential code, contact, identity, raw log, restricted notes, consent record, private source locators, prior versions including withdrawn material | Fictional event subject/date, generated headline, two aggregate count values with explicit units, source label and aggregate edition, headcount unknown, limitation |
| Any disallowed or withdrawn quote/account | Anonymous fixture paraphrase only while current scoped permission permits it; no quote or illustration after withdrawal |
| Editorial review or custody receipt from another organization | No access merely by recipe selection; only an independently authorized audience-scoped versioned reference in a future owner contract |

The fixture includes only a deliberately synthetic marker, not actual ticket/contact data. In a real adaptation source-owner retention/withdrawal rules must be agreed and independently enforced. The producer never returns private records or even private metadata to the desk. The projection is a candidate allowlist; it is not actual permission to disclose. Local language labels and translations cannot transfer a mandate. Use the configured language for display only, preserve the original claim wording/units on the source pointer; no certified translation is claimed.

## Owner composition references

| Capability | Use in this pack | Boundary and unresolved contract |
|---|---|---|
| kOA-Workflow koa-workflow.role-rehearsal | Required design reference for both models | Native W/M graph and Studio retained. No adopted OrKestra session adapter; owner rehearsal requires qualification. |
| Kontexte kontexte.mission-frames | Optional frame reference bulletin-local, verified in frame index | Educational scenario analogy, not a newsroom mission or role system. No owner adoption; no mission bank copied. |
| Skope skope.source-discovery | Optional documentary discovery reference (release source only) | Can propose scoped discovery; no confirmed interface for a festival's gate records, no search or scan needed. |
| Médiathèque mediatheque.evidence-custody | Required candidate custody handoff if moving beyond local exercise | Would need owner-selected exact version, source/rights policy, accepted receipt format and qualification. Existing owner IK/export specs are not an OrKestra-adopted profile. |
| Spek spek.editorial-recipes | Optional editorial layout proposal for independent desk | Registry-first existing templates; no duplicated rendering; no owner-adopted layout or publication authorization. |
| EncyKlopedia encyklopedia.encyclopedic-read | Omitted | There is no need for an encyclopedic corpus to establish a dated fictional gate count; no canonical truth or scan assumed. |

The assembly selects the minimal lab in fiction-a and richer review recipe in fiction-b. Both block on the required unresolved custody proposal; desk Spek is optional and unresolved. Contexts are independent, use exact pack and overlay digests, and cannot inherit grants. Skope is deliberately no longer a required native handoff: the source-specific exercise has provided evidence and does not depend on discovery. See source-verification.json for source byte evidence and supplemental contract pointers.

Possible **review-only** reuse with R082 news-editor (corrections), R083 reader/witness (private response) and R085 event coordinator (attendance/venue scope) and suitable media/cultural environment compositions. No required sibling pack, imported model or runtime relationship. The reporting organization retains its draft and editorial lifecycle, the event source owner retains aggregate records, and a separate desk should receive only a permitted, immutable reference. Actual public-source acquisition, rights, publication, change propagation, signatures and retention all require designated owner contracts and receipts.

See REVIEW.md for validation results, revision identity, decisions and remaining gaps.
