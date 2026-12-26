# R097 — Records officer | Two files called final

**Review candidate, 0.1.0.** A local fictional rehearsal of records custody and date-only retrieval. The two files labelled final disagree about the next meeting room. The officer must retain both originals, distinguish the signed approval from filename/timestamp, protect the restricted draft, and let the clerk find the approved minutes. No native World, archive, authorization, publication or owner effect is created.

## Capability and actors

| Role / access persona | Inputs and own work | Decision and handoff | Source mapping |
|---|---|---|---|
| Records officer | Receives the two originals, exact approval evidence and separate-view test; registers immutable hashes and files both copies; prepares approved date index | Records status based on the verified motion, never grants approval; hands reader view to clerk after recovery | W097 focal role |
| Committee clerk | Receives approval log and reader view; verifies motion copy, room and current revision; searches by date alone | Accepts the reader-view test, not a real committee approval | W097 named actor; W051 administrative assistant is a calendar/reader-check analogy, not an identical authored role |
| Archive administrator | Receives sample access test and obsolete bookmark report | Tests distinct reader/reviewer views, revokes the fictional shared shortcut and supplies a scoped recovery receipt | W097 named actor; W086's Archivist actor supplies a visitor-view/permission-check analogy, not an identical authored role |
| Records reviewer | Separate fictional reviewer identity, retains and traces C and its motion link | Can inspect restricted original within its own scope only; not a decision actor or real permission grant | W097 outcome and privacy boundary; no separately authored exact W role found |

The source committee's signed motion is the approval record, not an officer-generated decision. Fixture approval and revision review are explicitly fictional. The reviewer is an access persona exercised by D03/D04/M51, rather than a new source decision actor. No role label confers access.

## Model and recipe matrix

| Model | Recipe | Candidate boundaries |
|---|---|---|
| capability | focused (default lab) | One isolated committee context, three source decision actors, independent reviewer persona |
| capability | review-context | Two model instances: archive lab and review context; proposed typed references relation carries only an approved-copy pointer and separately authorized review receipt |

Both recipes use organization, territory and language parameters. A deployed World would need owner-defined organization, membership, archive visibility and policy boundaries; the references relation does not imply cross-Universe access. Keep custody and the restricted reviewer context isolated from the committee reader view. Suggested future compositions: W051 administrative assistant for meeting scheduling, W086 visitor-view check as an analogy, R094 software developer for reviewed index changes, and R096 data analyst for bounded measurements; these are proposals, not sibling imports or claims of completed work.

## Source-to-local decision coverage

Source W097 is pinned in REVIEW.md. Local IDs are distinct from native IDs. All three fixtures share the following graph and source guards.

| Decision | Pattern | Actor | Local step / depends on | Source guard and fictional proof |
|---|---|---|---|---|
| D01 | M09 | Records officer | step-01 / none | false; distinct immutable originals under one meeting, date, source and room recorded |
| D02 | M38 | Committee clerk | step-02 / step-01 | true; current signed-motion fixture matches exact reference, record hash and room; withdrawn or altered motion blocks |
| D03 | M14 | Archive administrator | step-03 / step-01 | true; sample reader sees approved sample only, reviewer opens sample draft |
| D04 | M58 | Records officer | step-04 / steps 02, 03 | true; two retrievable original records, separate status and pinned reviewer motion link |
| D05 | M49 | Records officer | step-05 / step-04 | false in source; exception barrier nevertheless requires verified shortcut recovery before opening approved-only index |
| D06 | M32 | Committee clerk | step-06 / step-05 | true; date-only retrieval yields one approved copy, room matches the current motion and no draft link |

**M51 interruption before D05:** the fictional obsolete bookmark opens C (intentional simulated defect). Archive administrator removes the scoped shortcut, repeats the reader test, and proves the old bookmark gives the same generic denial as an unknown link while the reviewer retains C byte-for-byte. D01–D04 remain complete when unaffected; D05/D06 are blocked until recovery. An incorrect scope, actor, or receipt cannot recover the exception. No actual shared folder is opened or changed.

## Rehearsal cases

| Fixture | Trigger / distinct test | Final expected approved copy | Example elapsed clerk task time (fictional) |
|---|---|---|---|
| original | May committee minutes both called final; room disagreement, neighboring archived date and obsolete shortcut | D; Fictional Garden Room | 25 s |
| transfer | museum board; older approved file versus newer draft and two neighboring archive dates; filter by date, not capture time or filename | D; Fictional Gallery Room | 34 s |
| correction | training council; withdrawn motion names C, replacement names D; exact prior/current pins and independent review required | D; Fictional Cedar Room | 41 s |

All scopes reuse the same synthetic meeting date and C/D IDs deliberately, with different contents and scope hashes. Correction initially blocks D02 and its dependent steps, preserves independent D01/D03, then reviews the exact replacement motion; D01–D04 can complete while D05/D06 remain independently blocked by M51. Each scope requires its own recovery. The archival dossier case:ksm-news-evidence is a related evidence/custody analogy only; no factual current claim follows from it.

The source success measure is **Time how long the clerk takes to find the approved copy by meeting date alone.** The three elapsed values are fixture illustrations, not measured people or targets. For a manual rehearsal select the fictional context first; start a stopwatch before the clerk enters only the meeting date; stop when the clerk identifies the single approved minutes and independently matches the room against the motion; record elapsed seconds, result count, denied-link status and correctness separately. The CLI below also measures actual local machine date-index lookup time in nanoseconds, not human task time or production performance.

## Run locally (repository root, Python 3.11+)

    python library/packs/role-w097/0.1.0/check_replay.py
    python library/packs/role-w097/0.1.0/check_replay.py --scenario original
    python library/packs/role-w097/0.1.0/check_replay.py --scenario transfer
    python library/packs/role-w097/0.1.0/check_replay.py --scenario correction
    python library/packs/role-w097/0.1.0/check_replay.py --lookup original 2027-05-10
    python -m orkestra preview library/packs/role-w097/0.1.0/composition.json
    python -m orkestra assembly library/packs/role-w097/0.1.0/assembly.json

The checker is a bounded in-memory fixture replay, not an application or workflow engine. Its search actually filters an approved-only date index, checks the indexed record pins, and exercises direct access, old shortcut access, correction and independent scoped review. Inputs other than repository fixtures are limited to the scenario selector and date; fixtures are not real identities/permissions. Never load unreviewed contributor Python; verify the checker digest and inspect source first.

For owner review, inspect the frozen Workflow archive's data/roles/W097.json and data/patterns.json (see exact source pins in REVIEW.md) and contract in docs/contract.md. The captured standalone kOA-Workflow-Studio.html is owner tooling; a qualified owner may review W097 and the source pattern route there under its own rules. No native import mapping, supported execution bridge, or tool run has been established here. Do not import replay.json as a native exercise.

## Privacy projection

| Restricted archive and reviewer-only | Authorized fictional reader view after recovery |
|---|---|
| Copy C and all draft comments, file names/source locators, original hashes for C, review link and history including withdrawn motion, obsolete/revoked shortcut metadata, raw custody records | Exactly scope, meeting ID, meeting date, approved copy ID, approved room, approved minutes, approved record SHA-256, approved status |
| Across scopes, other organizations' records and permissions are not shared | Date search is confined to selected scope, unknown and denied requests return generic status with no record metadata |

A scope-specific exact fixture permit is required for the approved candidate projection. Even then public_release_authorized is false. No reader obtains draft comments, draft links, rejected records or hidden metadata after recovery. A SHA-256 identifies fixture bytes, not truth, authenticity or approval. A real handoff requires the owner's approved source custody, permissions, review and receipt; no public release is proposed.

## Owner bindings and unresolved authority

- koa-workflow.role-rehearsal: required design reference to verified W/M source route and owner review; no Workflow Studio recreation.
- kontexte.mission-frames: required design reference to the existing notice-ambigue frame, analogy for an ambiguous final label only; no native mission identity.
- konfid.policy-binding: required design reference for scoped app-local permissions; Branch 08 transport/profile decision unresolved; no policy service, identity mapping or grant.
- mediatheque.evidence-custody: required unresolved handoff proposal for exact source/snapshot custody, approved/restricted views and separately authorized receipts. Owner retains authority. Both synthetic assembly contexts correctly remain blocked for this handoff.
- spek.editorial-recipes: verified but omitted, because retrieving approved minutes does not require generation of editorial content or another review registry. It cannot authorize a motion or decide epistemic truth.

See REVIEW.md for exact source byte pins, contract gaps, tests, digest changes and release limitations.
