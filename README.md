# OrKestra

**Design-time composition and assembly layer for the kOA Digital Ecosystem.**

Turn independent software capabilities, roles, mission frames, knowledge references and reusable work environments into versioned, testable assembly recipes — without replacing their owners. Build a library of work bases, not copies of applications.

## Master implementation checkpoint · 2026-12-23

The 170-assignment campaign has been staged as a local integration checkpoint. The new library contains 100 role laboratories and 40 environment compositions alongside the original three starters; all 24 platform workstreams have executable local candidates and scoped test evidence. The six integration namespaces document their actual gate progress, unresolved prerequisites and qualification limits.

- [Master execution plan](workstreams/program/PLAN.md) and [per-assignment implementation ledger](workstreams/program/ledger.json)
- [Current validation evidence](VALIDATION.md) and [release checkpoint](workstreams/integration/release-candidate/REPORT.md)
- [Role admission](workstreams/integration/role-admission/) · [Environment assembly](workstreams/integration/environment-assembly/) · [Platform assembly](workstreams/integration/platform-assembly/)
- [Native qualification readiness](workstreams/integration/native-qualification/READINESS.md) · [Personal knowledge UI readiness](workstreams/integration/personal-knowledge-ui/READINESS.md)

Run the original offline commands below, then `python workstreams/program/run_local_checks.py` for the campaign's local regression checks. To reproduce reserved branch archives, run `python tools/package_assignments.py ../assignment-archives`. Verify source pins with the separately supplied expanded SmartDump (not included in this distribution).

**Not a production release or a claim of 170 completed assignments.** The local implementations have been staged and tested at the recorded scope; full domain review, some operation acceptance criteria and cross-workstream contract wiring remain open, and I004/I005 need owner-authorized native contracts/receipts. No owner service is called or deployed. The original ecosystem-edition description below is historical baseline context.

## Ecosystem edition · 0.3.0 (draft)

This edition incorporates the expanded 55-repository SmartDump dated 2026-12-23 and supersedes the earlier 13-repository campaign. It retains all 170 assignment IDs and the 401-entry pinned role/World source index, adds a separate 55-component design reference catalogue and capability-binding contract, a runnable offline scoped assembly planner, three illustrative starter packs, and a revised 170-prompt launchpad.

**OrKestra is not a runtime or authority aggregator.** C0 owns the architecture/portfolio; Konnaxion Worlds owns native World releases; Orgo owns operational work; Konductor owns agent runs; Kristal/diK/Manager own native semantic and reconciliation work; Konfid and local applications own identity/policy; Wormhole/Koali Spaces/Kor own appropriate navigation and presentation. DaaT is the external interop boundary (zero active connections declared on 2026-12-12). IK applies only to owner-adopted profiles.

### Start here

- [Architecture and authority](docs/01-architecture.md) · [Ecosystem composition](docs/15-ecosystem-composition.md) · [55-owner map](docs/17-ecosystem-owner-map.md)
- [Library contracts](docs/02-library-contract.md) · [Capability bindings and assembly](docs/16-capability-binding-contract.md) · [Composition lifecycle](docs/03-composition-lifecycle.md)
- [Personal perspectives](docs/04-coordination.md) · [Knowledge divergence](docs/05-reconciliation.md) · [Civic portfolio](docs/06-civic-portfolio.md)
- [Security](docs/07-security.md) · [Owner integration gates](docs/08-integrations.md) · [Offline and multilingual operation](docs/09-operations.md)
- [Contribution process](docs/10-contributing.md) · [Roadmap](docs/11-roadmap.md) · [Source register](docs/12-source-register.md) · [ADRs](docs/adr/README.md)
- [170-assignment program](docs/13-parallel-program-170.md) · [Platform contracts](docs/14-workstream-contract.md) · [Branch launchpad](OrKestra_Branch_Launchpad.html)
- [Local validation record](VALIDATION.md)

## Run locally

Python 3.11+ and jsonschema. The CLI is read-only and entirely offline; dependencies are installed before use.

```sh
python -m venv .venv
# Activate the environment for your OS.
python -m pip install -r requirements.txt
python -m orkestra validate
python -m orkestra ecosystem
python -m orkestra index
python -m orkestra preview examples/composition.json
python -m orkestra assembly examples/assembly-municipal-personal.json
python -m orkestra assembly examples/assembly-education.json
python -m orkestra view examples/personal-view.json
python -m orkestra compare examples/reconciliation.json
python -m unittest discover -s tests -v
node --test tests/launchpad.test.js
python tools/check_workstream_contract.py examples/workstream-request.json examples/workstream-result.json
```

Source verification (read-only): `python tools/verify_upstream.py PATH_TO_EXPANDED_SMARTDUMP.zip` and `python tools/verify_ecosystem.py PATH_TO_EXPANDED_SMARTDUMP.zip`. Source bytes establish identity, not factual accuracy, permission, legal rights or implementation qualification. The capture is PARTIAL; it is not the entire C0 portfolio or a live status inventory.

## What works now

- Offline schema and semantic validation, facet indexing and deterministic recipe preview from exact pack versions/digests.
- Closed ecosystem catalogue referencing 55 source snapshots with verified evidence file locators and hashes. The catalogue is a **design reference index**, not a competing C0 or deployment registry.
- Capability binding sidecars referencing pack bytes, catalogue bytes, exact owner capability and source path, required/optional mode and local dependency DAG.
- Scoped assembly preview across independent contexts. Required owner-native handoffs remain blocked when contracts/adoption are unverified; reference plans and optional unavailable capabilities remain distinguishable. No inherited access or effects.
- Fictional municipal, personal and educational starter packs with sidecars; sample multi-context plans, local comparison and grant fixtures. The comparison algorithm is illustrative, not native Kristal adjudication.
- 170 independent or gated branch assignments: 100 role labs, 40 environment packs, 24 local platform workstreams, 6 integration gates. All 55 owner references appear across the campaign. At the baseline this remaining library and runnable workstream work was not implemented. The master checkpoint above stages local contributions and reports their actual acceptance gaps.

## Architecture

```
C0 + owner contracts      Workflow Codex / Kontexte frames
             \                 /
           OrKestra library + capability refs
                     |
           deterministic assembly plan
              /      |       \
 owner candidate    evidence   perspective hints
 handoffs           references Wormhole / Spaces / Kor
 Worlds / Orgo       Manager/diK
 / specialized apps
                     |
             independent owner gates
```

All connections above are conceptual/fixture-only so far. A recipe is not an actual WorldRelease; a reference is not a right; a version pin is not approval. No code in this repository modifies another application's state, activates environments, retrieves private information or adjudicates truth.

## Repository map

```
orkestra/              offline reference core and ecosystem planner
schemas/               closed draft JSON contracts and branch envelopes
library/upstream/      retained 401 role/World/etc. refs
library/ecosystem/     55-owner source reference catalogue
library/packs/         three starters + future namespace-bound contributions
examples/              synthetic plans, view, compare, envelopes
docs/                  architecture, contracts, evidence and planning
branch-prompts/        170 exact Markdown prompts + manifest
tools/                 source verifier, launchpad generator, envelope validator
tests/                 local validation and DOM/clipboard-double tests
workstreams/           staged independent implementation/review namespaces
```

No license grant for upstream code/corpora is asserted. The project owner chooses OrKestra's license and approves adopted integrations independently. Source archive is not included; the pinned capability index contains abbreviated owner descriptions and file-byte pointers only.
