# R061 — Road construction worker: The pipe missing from plan P1

**role-w061@0.1.0 | Revised candidate design only | Fictional documentation rehearsal**

A reusable multi-role capability model, not an application or a native World per role. It ties a discrepancy to the exact stopped task, plan and dependent task; records distinct holds; reviews a scoped plan reference; verifies fictional clearance evidence; and rehearses the return record for only the affected task. It does not prescribe field procedures or decide whether actual work is safe.

## Roles and authority boundaries

| Local role / source | Sees and receives | Owns or proposes in the fictional lab | Accepts or hands off to |
|---|---|---|---|
| road-construction-worker — W061 focal | Own scoped task, plan in use, both hold statuses and reviewed reference | Observation and stop-reference note; worker-view read-back; supervised-return documentation; separate private refusal record | Foreperson receives report; engineer receives reference query; worker acknowledges only own scope |
| construction-foreperson — W061 actor and exact W062 focal | Discrepancy, dependencies, review evidence | Two distinct hold entries, review/owner fields, link replacement proposal, verification of already supplied clearance and supervision reference | Engineer traces revision; worker reads back; designated authority owns actual release decision |
| civil-engineer — W061 actor and exact W063 focal | Exact report, approved revision reference and limited task list | Trace revision to report and identify covered tasks; no expansion or release inferred | Foreperson and worker receive scoped revision metadata |

The source names only these three decision actors. A designated restart-clearance authority, dependent-task reviewer and supervisor are material external participants/ports, not extra decision actors or invented W IDs. W062 is a handover analogy for coverage/supervision; W063 is an approval-scope analogy for reviewer boundaries. Neither establishes a real clearance mandate. Fictional identifiers in replay.json distinguish those authorities from the three modeled actors; local guard review is not a signature or grant.

## Verified source-to-local coverage

Source: workflow:W061, kOA-Workflow_Code_snapshot.zip / data/roles/W061.json (catalogue version 1.2.1). D IDs are decision IDs within the upstream exercise, not actual native Task IDs. Local steps are stable scenario-local IDs. The owner contract describes guard as explicit manual sign-off/confirmation, not authority. The true/false flag is carried into the fixture checker; a false guard still requires valid scoped evidence.

| Source ID | Pattern | Actor | Local fixture ref | Prerequisites | Guard |
|---|---|---|---|---|---|
| D01 | M40 | Road construction worker | step-01 / report and stop | None | true; fictional sign-off |
| D02 | M39 | Construction foreperson | step-02 / two hold records | D01 | true; fictional sign-off |
| D03 | M38 | Civil engineer | step-03 / reviewed plan and scope reference | D01 | true; fictional sign-off |
| D04 | M37 | Road construction worker | step-04 / worker-view plan and both holds acknowledged | D02, D03 | false; still requires correct link, reader, revision and evidence |
| D05 | M35 | Construction foreperson | step-05 / exact clearance reference verification | D04 | true; fictional sign-off plus separate designated authority evidence |
| D06 | M31 | Road construction worker | step-06 / supervised-return rehearsal and dependent hold | D05 | true; fictional sign-off |

Original interruption: before D04, M15, worker actor. The worker view still resolves to P1 although reviewed plan reference is P2. The foreperson replaces the fictional link; the worker-view proof must resolve to P2 in the A12 case scope. D01–D03 stay intact; only D04–D06 are blocked until replacement evidence matches. Scope verification is documentary, not a field restart procedure.

Source success measure: **Minutes from the first discrepancy report to the hold appearing on both task records.** The fixture uses minute zero at report and the maximum of both hold-record minutes, not actual latency. Original expected result: supervised return to A12 under P2 is rehearsed; A13 remains held with an owner.

Source crosswalk: W061 originates from the pinned case case:ksm-roadworks; the pinned world:koali-scenario-mosaic/ksm-roadworks is a related historical design. No copy or native import is performed. W062 and W063 are exact collaborators with separate exercises/decisions. Local scenarios only adapt W061's D/M graph.

## Three fictional scenarios

Each case includes initial stopped/waiting state, actual synthetic values for per-step evidence, independent holds, reviewed plan reference (not the drawing), interruption, recovery, private refusal compartment, expected result and calculated measurement.

| Scenario | Context and change | Before recovery | After recovery | Both holds recorded |
|---|---|---|---|---:|
| original | roadworks-a, pipe missing from P1 on A12; A13 depends on A12; stale shift link | D01–D03 retained; D04–D06 blocked; both held | A12 supervised-return rehearsed under P2; A13 held | 5 fictional minutes |
| transfer | campus-b, separate facilities contractor; C07 missing service-marker reference on C3; C08 waits; C4-labelled link points into another campus | D01–D03 retained; D04–D06 blocked even though label matches C4 | Correct campus scope and C4 read-back; C07 rehearsal only; C08 held | 7 fictional minutes |
| correction | roadworks-c, regional contractor; R21/Q7 conduit record, dependent R22; Q8 acknowledged but clearance withdrawn | D01–D04 retained; D05–D06 blocked; both held | Replacement clearance for R21/Q8; withdrawn record history only; R22 held | 4 fictional minutes |

Transfer and correction are analogies, not native W061 variants. The correction places its interruption before D05, unlike source M15 before D04; the original retains M15. No variant silently reassigns a task or publishes refusal reasons.

## Model, recipes and possible combinations

| Model | Recipe | Context keys and default | Intended use |
|---|---|---|---|
| capability | focused | lab (default) | One multi-role crew or contractor lab |
| capability | review-context | lab (default), review | Same design reused in separate compartments inside a candidate organization; review references a minimal owner-authorized status receipt only |

The typed reference edge is not a grant. Assembly reuses exact pack and binding bytes in two independent organization scopes, roadworks-a (English locale parameter) and campus-b (French locale parameter). This tests parameterized design reuse, not translated content or cross-scope data joining. All shipped text is English.

A real operational World follows the owning organization's independent authority, data classification and lifecycle. A separate municipality/contractor Universe can receive only an explicitly authorized receipt. Do not create a World for each person. Proposed combinations for maintainer review: R062 handover may accept scoped open-work status; R063 revision-scope review may consume a report reference; starter-civic public-works / communications may receive an approved notice in its own scope. E032 and E008/E009/E019/E013 are downstream design opportunities, not declared dependencies. Only local model IDs occur in recipes.

## Privacy projection

The private refusal record, reporter identity, raw field notes, plan/clearance contents, authority identity and source/document details remain restricted to appropriate owner compartments. No actual public fields are authorized in this capture.

| Projection | Fields | Authority boundary |
|---|---|---|
| Private fixture compartment | refusal reason, record owner, compartment/scope; raw stop/report/plan/clearance evidence also restricted | No crew-board publication; retention and policy unresolved |
| Minimal scoped reviewer rehearsal | fictional case_ref, review_status, both_holds_recorded, dependent_status | Matching fixture scope and designated fixture reader; exact allowlist and finite vocabulary |
| Public / unrelated organization | none | Denied; no publication, metadata or private refusal information released |

check_replay.py rejects foreign scope, incorrect reader, addition of private fields, refusal text injected into a status field and public requests. This finite local assertion harness demonstrates intended projection; it is not actual authentication/authorization. All fixtures are fictional; do not load real records into them.

## Owner references, unresolved contracts and optional alternatives

| Owner design reference | Binding decision and reason |
|---|---|
| kOA-Workflow / koa-workflow.role-rehearsal | Required reference: actual W/M, graph, guards, interruption and measure. Owner Studio owns rehearsal tooling; no recreated native engine. |
| Kontexte / kontexte.mission-frames | Optional reference: carte-incomplete exists in pinned frame index as incomplete school map; analogy for missing plan information, not a verified construction mission or dependency. |
| Orgo / orgo.operational-work | Required unresolved handoff: native Case/Task lifecycle, intake, separate holds and effects remain with Work owner and organization policy. No direct state writes. |
| Kor / kor.mobile-projection | Optional unresolved handoff dependent on Orgo: source D06 names worker shift surface. An authorized owner projection does not confer task authority or publish refusals. |
| Konnaxion / konnaxion.civic-context | Not bound: graph includes no finalized civic decision; if municipal notice review is needed, propose distinct scoped receipt. |
| Kristal / Manager | D03 names a source exercise plan-register station; catalogue Manager's private federation/revision inventory is not evidence of construction drawing authority or authorized plan-registry API. Exact owner/profile unresolved; no duplicate canon. |
| Worlds, Konfid, DaaT, IK | Native lifecycle/authorization remain owner-controlled; no new World, global grant, external connection or invented profile. |

Actual owner operation/version, scoped authorization, evidence authenticity, publication and acceptance receipts require separately reviewed adoption and verification. Catalogue entries are design-reference labels, not APIs. No live owner calls.

## Reproduce and inspect

Run from repository root in an isolated review copy with this candidate in the reserved directory:

    python -m orkestra validate
    python -m unittest discover -s tests -v
    node --test tests/launchpad.test.js
    python library/packs/role-w061/0.1.0/check_replay.py
    python -m orkestra preview library/packs/role-w061/0.1.0/composition.json
    python -m orkestra assembly library/packs/role-w061/0.1.0/assembly.json

The checkpoint's opt-in checker has been revised to validate finite documentary fixtures and mutation tests. It never executes owner workflows, modifies real task state, contacts owners or interprets pack data as code. Review this checker before running; do not auto-run untrusted pack files. The actual kOA-Workflow snapshot includes kOA-Workflow-Studio.html, docs/studio.md and docs/contract.md. An authorized reviewer can open Studio offline, select 100 roles → W061 → Brief → Rehearse the interruption; select D04 (or open the local HTML with hash #W061/D04), record synthetic proof and inspect History. Owner also supplies explicit composition and street-partial/refusal/correction examples; they are not imported. Studio was not executed; no native import/session compatibility asserted.

See REVIEW.md and validation-evidence.json for testing, source hashes, change digests, rights and open acceptance gaps. Changed bytes require maintainer review and an immutable-version decision.
