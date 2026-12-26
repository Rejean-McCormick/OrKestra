# R041 — Shopkeeper: A truckload of pots on Market Lane

**Candidate design only · role-w041@0.1.0 · revised checkpoint proposal**

This role laboratory helps a shopkeeper arrange a complete, staffed delivery interval after a street closure, without treating a pedestrian reopening as truck access. It is an offline assembly foundation, not a booking engine, a city notice service, or a native World for each actor. All times, businesses, contacts, loads and notices in the rehearsal are explicitly fictional; UTC is used to make calculations reproducible.

## Actors, information and acceptance

| Local role | Verified source / mapping | Sees or receives | Owns or proposes in the exercise | Accepting boundary |
|---|---|---|---|---|
| Shopkeeper | W041 focal role, D01/D04/D06 | Own order/entrance, scoped city notice, staffed intervals, carrier receipt | Links entrance; proposes earliest full slot; verifies calendar entry | Carrier accepts the proposal; shop checks the receipt. Cannot confirm street access. |
| Street coordinator | Actor D02/M38 in W041; W035 Municipal project coordinator is an analogy (field observation vs public access update) | Block, entrance and crew report; no private order, load, staff or driver contact | Confirms and corrects access evidence; no booking | City owner reviews any actual access notice/publication. W035 is not proof of an exact role mandate. |
| Receiving clerk | Actor D03 in W041; W076 Shipping and receiving clerk is an analogy (scoped receiving document review) | Own receiving schedule and handling duration, relevant order | Lists complete windows; cannot give city permission or reserve truck | Shopkeeper receives availability; roster remains private. W076 is not an exact native role mapping. |
| Carrier dispatcher | Actor D05 in W041; W074 Transport dispatcher is an analogy (replace a scoped booking without duplicate active bookings) | Proposed entrance, interval and necessary private delivery coordination | Rejects stale slot or accepts matching slot and issues receipt | Carrier owns real booking; shop receives only its receipt. W074 is not an exact carrier mandate. |

W035, W074 and W076 role file bytes match frozen index entries. No actor title, role workflow, alias or translation confers rights. The city report is not a shop record. No private data is projected by design-time topology.

## Source-to-local coverage

| Source decision | Pattern | Actor | Local step / fixture value | Source guard review | Needs |
|---|---|---|---|---|---|
| D01 | M04 | Shopkeeper | step-01: order ID, block, loading entrance | true: fictional actor-reviewed entrance match | — |
| D02 | M13 | Street coordinator | step-02: original dated truck notice v1 | true: fictional city review; historical after interruption | D01 |
| D03 | M17 | Receiving clerk | step-03: private staffed windows | false: still requires scoped evidence | D01 |
| D04 | M06 | Shopkeeper | step-04: earliest complete slot referencing v3 | false: require current truck access and sufficient staffing | D02, D03 |
| D05 | M10 | Carrier dispatcher | step-05: accepted receipt for exact interval/entrance/v3 | true: fictional carrier review, not permission | D04 |
| D06 | M32 | Shopkeeper | step-06: calendar verification with matching receipt | true: fictional shop review | D05 |

W041 source exception before D04 is M38, Street coordinator: a later notice mentions pedestrians only. Keep the booking pending and obtain a truck access update from the crew. Proof: current truck access entry with timestamp. D01 and D03 are retained independently; D02's old evidence is retained as history only, not treated as current access. D04–D06 remain blocked until a current, scope-correct truck notice supersedes the ambiguous record. The correction variant additionally records an explicit refusal without a booking number.

The exact authored W/M IDs, actor, place, prerequisite graph, guard flags and exception are preserved in `replay.json`. Step IDs, models, notices and receipts are local design identifiers, not native IDs. W041 source is a pinned design exercise, not a certified procedure.

## Concrete rehearsal cases

| Scenario | Trigger and evidence | Tested final fictional slot (UTC) | Measurement |
|---|---|---|---|
| original | Garden shop; 24 crates of clay pots; Market Lane block A; v2 concerns pedestrians only; v3 restores truck access at 12:15 | 12:15–12:55, two staff available until 13:00; receipt 10:27 | 12 min (v3 issued 10:15 → receipt 10:27) |
| transfer | Community pantry with short volunteer shifts; one shift has only one person; event notice is footpath-only; v3 truck reopening at 11:00 | 11:30–12:00, valid two-person shift; receipt 09:15 | 15 min (notice 09:00 → receipt 09:15) |
| correction | Ceramics repair shop; old rear-gate slot refused after city withdraws notice attributed to front gate; v3 corrected rear-gate opening at 13:10 | 13:10–13:45, within 13:00–13:50 shift; receipt 10:18 | 18 min (notice 10:00 → receipt 10:18) |

Source success measure (verbatim): **Minutes from the notice of restored access to the carrier’s booking receipt.** Measure the issuance-to-receipt interval, not the delay until unloading. These are calculated fixture values, not performance observations. Notice issuance can precede the effective reopening; the entire delivery slot must be after effective reopening and end by closing/shift end. An unavailable notice is missing evidence; a wrong-gate notice or conflicting revision is a contradiction. Neither permits booking.

For each case, inspect `replay.json` initial state, private order, three notice revisions, six timestamped evidence records and expectations. All use independent private and city scopes. Run `python library/packs/role-w041/0.1.0/check_replay.py`. The test checks graph/source guards, precedence, held and recovered steps, earliest full slot, refusals, wrong scope/case/version/actor, invalid notice, insufficient staff, wrong receipt and redaction. It is a test of fixed fixtures, not a native workflow executor. The city-model scenario is an access-only analogue of D01/D02/M38 with a separate projection check; it does not recreate the original six-step route.

Native inspection, if authorized: the pinned kOA-Workflow README and docs/contract.md describe the standalone `kOA-Workflow-Studio.html`. Open the supplied owner HTML locally, select 100 roles, search W041 (or use its documented #W041/D04 hash), inspect the Brief and rehearse the source interruption. The source CLI documents plan/session for role cases; use only the exact owner version and supported procedure after qualification. No owner binary, utility, service or native Studio replay was executed here.

## Model and recipe matrix

| Model / recipe | Model(s) selected | Default | Boundary |
|---|---|---|---|
| focused | capability | lab | Minimal private shop coordination with city notice and carrier evidence fixtures; all four roles represented. |
| review-context | capability + access-notice | lab | Fuller design: city-side access-only inquiry/review model separate from private booking; lab references a candidate owner-reviewed notice, never private cross-context data. |

The city-only model uses an access query (block + entrance), not the order. Its source D01/D02/M38 analogy is recorded separately. The second model does not introduce a parallel civic runtime or require a dedicated native World; a real city and shop typically belong to independent authority/lifecycle contexts. The recipe is a design preview only. If separate Universes are selected, the relation becomes a reviewed external reference proposal rather than a native WorldRelation. Do not publish or build from it.

The three typed recipe parameters are organization, territory, language (example English, locale-specific labels can be supplied by owners without changing IDs). `composition.json` previews focused on the Market Lane shop. `assembly.json` selects focused and review-context in independent fictional organizations with exact pack and overlay pins. Candidate reuse: R035 municipal access, R074 carrier dispatch, R076 receiving, R050 small-business operations; no sibling pack dependency, grant or native adapter is implied. Review E031/E034/E029 for possible commerce/logistics context reuse only after their actual artifacts are inspected.

## Privacy projection and owners

| Data category | City candidate access projection | Private owner/recipient |
|---|---|---|
| Block, entrance, vehicle mode, notice status/version, issue and effective reopening timestamps | Allowlisted only in explicitly reviewed, scope/version-matched **fictional candidate** view | City owner must authorize real release |
| Load, order and case IDs, driver contact, unloading duration, staff schedule/closing times | Never projected | Shop and minimum necessary authorized carrier recipients |
| Full proposed slot, booking/receipt ID, calendar result, refusal history | Never projected into city notice | Shop and carrier only, subject to owner policy |
| Denied scope/version/review, missing evidence | Empty projection, not even denied record metadata | Existing owner handles denied access; no publication |

No public release is authorized. Projection tests return an empty object on missing simulated review, wrong city scope, wrong version or different context and suppress injected private fields. Fictional contact labels are not real contact details. Candidate rights and review markers are simulation data, not tokens.

## Owner capability bindings

- Required design reference: `koa-workflow.role-rehearsal` (W041 source and city adaptation); the owner retains workflow design/rehearsal.
- Optional reference: `kontexte.mission-frames`, existing `transport-commande` transport/supply frame. Useful analogy, not needed to establish access validity; no mission bank or adoption.
- Required unresolved handoff: `orgo.operational-work` (private booking/case/task proposal); owner retains state/effects. No direct state write. Depends on workflow reference, not optional Kontexte.
- Required unresolved handoff for fuller city model: `konnaxion.civic-context`; source W041 D02 names the Konnaxion access surface. Konnaxion owns civic state and publication; no exact notice/receipt interface or permission established.
- KeyFlow and Kor omitted from binding selection: possible later form/projection review, not necessary for source-specific rehearsal. KeyFlow's local preview and Kor's authorized projection contracts do not create grants. No unnecessary form engine, mobile shell, workflow runtime, identity, event bus, or native publication.
- Every selected capability is pinned to catalogue evidence file bytes. Catalogue adoption fields are null. The supplied capture is partial. No live availability or native effect.

Run from repository root:

```sh
python -m orkestra validate
python -m unittest discover -s tests -v
node --test tests/launchpad.test.js
python library/packs/role-w041/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w041/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w041/0.1.0/assembly.json
```

See REVIEW.md for exact pins, scope, evidence, test outcomes and admission limitations.
