# R020 — Vocational instructor: A second apron for the workshop

Version 0.1.0, revised **candidate design only**. A reusable instructor/apprentice learning boundary, not a trade-training provider, certification system, assessment service, or native World. All records, sample markings, dates, sample measurements, help events and identity reviews are authored fictional. No actual garments, photos, learners, institution, equipment or grades are represented. The numeric tolerances use fictional grid units solely to exercise the evidence checker; they are not real sewing instructions or standards.

## Source and role coverage

The exact W020 source (SHA-256 `764bff531440bc7a71148d5533b5bec58e1c7145791fceceb8d8f27de7c26a15`) and all seven M references match the frozen index and expanded SmartDump. `source-verification.json` records the byte evidence, native stations, source guards and mappings. The local IDs are distinct from native decision IDs. W020 explicitly names both roles; neither has a native role grant here. The source origin references `ksm-ekole-secondary` and `ksm-credentials` are historical design references, not access or credential mandates.

| Role / source | Sees and receives | Owns or proposes locally | Acceptance and handoff |
|---|---|---|---|
| Vocational instructor / workflow:W020 | Agreed criteria, guided help record, individual apprentice note, dated sample identity cards and scoped observations | Agrees criteria with apprentice; documents demonstration; reviews distinct identity, observed criteria, prompt tally, and final fictional record | Apprentice reviews own observations and selects goal; instructor checks record and labels. Any real workspace/assessment or institution action requires owner-authorized review and receipt. |
| Apprentice / workflow:W020 actor | Own attempts, criteria and instructor's individual feedback, own assistance notes | Records help for second sample, flags detached tags, proposes identity match or fresh sample; explains unaided work and selects next practice goal | Instructor checks evidence; no peer's private attempts or authority. |
| Both in generic example review | Generic criteria wording only | Instructor proposes generic text; apprentice inspects it | Separate owner audience/rights review before materialization; no real publication. |

## Source-to-local decision coverage

All three capability scenarios use the same six-step graph, scoped independently; their local evidence payloads are located in `replay.json` cases original, transfer, correction. The transfer is explicitly an analogy, not a verified native conversion.

| Native decision | Pattern | Actor | Local step / fixture evidence | Guard review |
|---|---|---|---|---|
| D01 | M08 | Vocational instructor | step-01 / initial_state.criteria | false; instructor and apprentice agree observable fictional criteria |
| D02 | M20 | Vocational instructor | step-02 / guided, photos[0] | false; guided sample and direct help/prompt history preserved |
| D03 | M19 | Apprentice | step-03 / original_second, original_note, photos[1] | false; own note references exact sample, held during identity ambiguity |
| D04 | M57 | Vocational instructor | step-04 / interruption, recovery, reviewed_note, observation | true; distinct identities, correct scoped revision, instructor review, per-criterion results and separate prompt count |
| D05 | M37 | Apprentice | step-05 / explanation | true; exact observation, only unaided criteria and chosen improvement linked to observed need |
| D06 | M58 | Vocational instructor | step-06 / record | true; exact reviewed labels/evidence digests, date, separate records and no certification or grade |

D01 → D02 → D03 → D04 → D05 → D06. Before D04: M04, apprentice, **The sample tags came loose**. Source recovery: match each apron to its dated work photo and ask instructor to check labels; if the photos are inconclusive, make a fresh independent sample and document it separately. The fixture uses deliberately authored *photo observation cards*, not photographic evidence; they simulate visible distinct marks and dates. No inference of genuine sample origin is made. Before recovery D01 and D02 remain complete; D03 evidence is retained but held; D04–D06 cannot proceed. On conclusive match D03 is available as reviewed; on inconclusive match the original remains held/unresolved, and a separate fresh attempt satisfies the local rehearsal prerequisite without altering the original evidence. The two confirmed identities then refer to guided and fresh, not to an invented identification of the old second apron. The correction output explicitly distinguishes unavailable original evidence from a failed criterion on the fresh sample.

## Rehearsal and measurement

**Original success measure:** Record the number of prompts needed on the second apron and the criteria met without help.

All examples have three pre-agreed fictional criteria: position offset at most 3 grid units; alignment offset at most 2; usable opening true. A criterion is recorded as met without help only when it passes its observation and has no associated assistance event. Each unique prompt event counts once, even if it references multiple criteria. Direct help prevents an unaided claim but does not increase prompt count. Demonstration assistance never contributes to the second sample's measure. No numeric grades or competency decisions.

| Case | Trigger and evidence | Expected fictional result | Private fields |
|---|---|---|---|
| original / sewing-a | Guided and second apron cards have stripe-A and dot-B; tags detached; second (2,1,true), one alignment prompt; instructor checks distinct dated cards | 1 prompt; position and opening met without help; next goal alignment | Both identities, observed values, notes, feedback, goal |
| transfer / library-b | Community library volunteer makes a paper label sleeve; second (1,2,false), two position prompts; distinct markers matched | 2 prompts; alignment met without help; next goal usable opening | Volunteer attempts, help, observed values, private feedback |
| correction / sewing-c | Original two cards share stripe-A; old second and assistance retained, instructor refuses identity match; fresh star-C sample (1,5,true), no prompts | Original second-apron measure unavailable (null); separately fresh sample 0 prompts, position/opening met unaided, alignment goal | Old and new identities/evidence, original unresolved status and goal |
| summary-review | Generic board draft includes individual assistance note | Reject draft; reconstruct exact generic criteria wording and guided/independent distinction | All private attempt and observation details |

Reproduce the local inspection from the repository root:

```sh
python library/packs/role-w020/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w020/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w020/0.1.0/assembly.json
python -m orkestra assembly library/packs/role-w020/0.1.0/negative-binding-pin.json
```

The last command must reject an incorrect overlay digest. The checker inspects only authored fixture evidence; it does not create decisions, verify actual photographs, perform owner authentication, or execute owner workflow. In the qualified kOA-Workflow snapshot, inspect W020 in `kOA-Workflow-Studio.html` (role brief, Rehearse, interruption). Consult `wiki/Command-Line.md` and `docs/contract.md` in that snapshot; with the owner's supported Node version, its documented commands include `node tools/cli.js rules W020`, `node tools/cli.js plan W020 R1`, `node tools/cli.js session W020 R1 > W020-session.json`, and `node tools/cli.js replay W020-session.json`. Check the actual rule/plan and owner session format first; OrKestra's replay is NOT that session format. No native command is claimed executed here.

## Models, recipes and reuse

| Local model | Roles / scenarios | Recipe |
|---|---|---|
| capability | Instructor and apprentice; original, transfer, correction | focused (lab), review-context (lab) |
| practice-summary-review | Instructor and apprentice; summary-review | review-context (review; typed references to lab, not a data edge) |

Both recipes default to lab and parameterize organization, territory and language. The exact assembly fixture reuses the same pack and overlay in three distinct fictional scopes; the fuller recipe adds a separate example-only boundary. A real World may include a learning workshop's bounded team and private individual attempts, and a separate generic training-material view, subject to Worlds Manager and real owner policies. Candidate context combinations: R016 secondary school teacher, R017 early childhood educator or R018 school principal only after their actual models and admitted versions are reviewed; E036/E037 possible educational environments, not dependencies. No sibling pack assumed to exist or imported. A real handoff needs exact owner-supported contract/version/mode, permission, scope, payload and receipt; no automatic publication, native World, role grant, shared observation record or real learner assessment.

## Privacy and receipts

| Field group | Instructor | Apprentice | Generic example / candidate public projection |
|---|---|---|---|
| Criteria sheet | Own scoped session | Own scoped session | Only generic criteria titles, not individual agreement |
| Sample IDs, markers, dated cards, offsets, help events, note/record digests, unresolved evidence | Scoped instructional review only | Own individual attempt and feedback | Never |
| Prompt measure, criterion results, private next goal | Scoped individual review only | Own individual review only | Never |
| Generic criteria titles, guided/independent distinction, generic instruction | Propose | Inspect | Example-only candidate; no authorized public release |
| Grade, certificate, identity, privilege | Not granted | Not granted | Not included |

The allowlisted example is reconstructed rather than blindly forwarding source fields. The checker refuses both additional private fields and modified generic text. This is local fixture-level separation, not a substitute for owner access control or projection contracts. No owner receipt, delivery, publication, or grant exists.

## Owner bindings and unresolved authority

The Kontexte neutral catalogue contains `tuteurs-temporaires` (differentiated support) and `costumes-recycles` (material/garment fabrication); these are closest candidate frames, suggested primary levels, not actual vocational program, institution or curriculum adoption. Preserve native W/M station references in the mapping; Akor is an optional design reference. The EkoH station label is not proof of an Ekole mapping. Ekole owns learning state; Kompose educational rehearsal is not operational Tandem; Orgo owns actual case/task/effect and operational Tandem; Inkuisite owns rubrics, attempts and feedback; Akor owns collaborative participation. Required Ekole and Inkuisite proposals and generic view proposal remain unresolved/blocked. No actual teaching or learner role, tenancy, rubric, assessment attempt, delivery receipt, curriculum approval, credentials, permissions or native workflow contract is established. DaaT has no active connection in the capture; no IK profile adoption. Review owner contracts and institutional scope/rights before any actual use. See REVIEW.md and source-verification.json.
