"""Reviewer-invoked read-only source and assembly audit for R078.

Run from repository root: python library/packs/role-w078/0.1.0/check_evidence.py SMARTDUMP.zip
No native tooling, network, deployment or source extraction is performed.
"""
import copy
import hashlib
import io
import json
from pathlib import Path
import sys
import zipfile

PACK = Path(__file__).resolve().parent
ROOT = PACK.parents[3]
sys.path.insert(0, str(ROOT))
from orkestra.core import ValidationError
from orkestra.ecosystem import assembly


def sha(value):
    return hashlib.sha256(value).hexdigest()


def audit(smartdump):
    upstream = ROOT / "library/upstream/index.json"
    catalogue = ROOT / "library/ecosystem/catalog.json"
    assert sha(upstream.read_bytes()) == "b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f"
    assert sha(catalogue.read_bytes()) == "e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783"
    u = json.loads(upstream.read_text())["entries"]
    c = json.loads(catalogue.read_text())["components"]
    r = json.loads((PACK / "replay.json").read_text())
    pack = json.loads((PACK / "pack.json").read_text())
    with zipfile.ZipFile(smartdump) as dump:
        with zipfile.ZipFile(io.BytesIO(dump.read("smartdump/kOA-Workflow_Code_snapshot.zip"))) as workflow:
            raw = workflow.read("data/roles/W078.json")
            assert sha(raw) == r["workflow_sha256"] == u["workflow:W078"]["sha256"]
            source = json.loads(raw)
            local = {m["native_decision"]: m["local_step"] for m in r["decision_mapping"]}
            assert len(source["steps"]) == len(local) == 6
            for m, d in zip(r["decision_mapping"], source["steps"]):
                assert (m["native_decision"], m["pattern"], m["actor"], m["source_guard"],
                        m["scope_place_reference"], m["needs"]) == (
                    d["id"], d["pattern"], d["actor"], d["guard"], d["place"], [local[n] for n in d["needs"]])
            ex, x = source["exception"], r["source_exception"]
            assert (ex["before"], ex["pattern"], ex["actor"].lower().replace(" ", "-"), ex["title"],
                    ex["recovery"], ex["proof"]) == (x["native_before"], x["pattern"], x["owner"],
                                                     x["condition"], x["recovery"], x["proof"])
            assert source["measure"] == r["success_measure"] and source["boundary"] == r["privacy_boundary"]
            refs = sorted(set(pack["source_refs"]) | {"workflow:W077", "workflow:W079", "workflow:W080"})
            ref_evidence = []
            for ref in refs:
                entry = u[ref]
                assert sha(workflow.read(entry["locator"])) == entry["sha256"]
                ref_evidence.append({"reference": ref, "locator": entry["locator"], "sha256": entry["sha256"],
                                     "status": "verified_archive_member_bytes"})
        owners = []
        supplemental_locators = {
            "orgo": ["AGENTS.md", "docs/Technical-Reference/API_IMPLEMENTED.md", "docs/Technical-Reference/CONTRACTS.md"],
            "kontexte": ["AGENTS.md"],
            "ekole": ["AGENTS.md", "README.md", "docs/architecture-collaborative/05_PREUVES_EVALUATIONS_PORTFOLIOS.md"],
            "kompose": ["AGENTS.md", "docs/adr/0008-tandem-orgo-operational-authority.md"],
        }
        for owner in c:
            if owner["id"] not in {"koa-workflow", "kontexte", "orgo", "ekole", "kompose"}:
                continue
            raw = dump.read("smartdump/" + owner["archive"])
            assert sha(raw) == owner["archive_sha256"] and owner["adopted_contract"] is None
            with zipfile.ZipFile(io.BytesIO(raw)) as arc:
                for e in owner["evidence"]:
                    assert sha(arc.read(e["locator"])) == e["sha256"]
                if owner["id"] == "kontexte":
                    assert "photo-ou-pas" in arc.read(r["source_frame"]["evidence_locator"]).decode()
                supplemental = [{"locator": loc, "sha256": sha(arc.read(loc)),
                                 "status": "archive_digest_pinned_supplemental_member"}
                                for loc in supplemental_locators.get(owner["id"], [])]
            owners.append({"capability_id": owner["capability_id"], "archive": owner["archive"],
                           "archive_sha256": owner["archive_sha256"], "evidence": owner["evidence"],
                           "adopted_contract": None, "boundary": owner["boundary"],
                           "supplemental_owner_instruction_contract_members": supplemental})
    request = json.loads((PACK / "assembly.json").read_text())
    plan = assembly(request, ROOT)
    assert not plan["native_effect"] and not plan["cross_scope_data_access"] and not plan["native_importable"]
    assert all(ctx["handoff_state"] == "blocked" and set(ctx["required_unresolved"]) == {"learning-handoff","owner-handoff"}
               and ctx["optional_unresolved"] == [] and not ctx["owner_approval"]
               for ctx in plan["contexts"])
    assert all(not b["permission_granted"] and not b["native_effect"] and b["native_contract"] is None
               for ctx in plan["contexts"] for b in ctx["bindings"])
    rejections = []
    for field in ("pack_sha256", "bindings_sha256", "scope"):
        bad = copy.deepcopy(request)
        if field == "scope":
            bad["contexts"][1]["scope"] = bad["contexts"][0]["scope"]
        else:
            bad["contexts"][0][field] = "0" * 64
        try:
            assembly(bad, ROOT)
        except ValidationError as error:
            rejections.append({"field": field, "rejected": True, "error": str(error)})
        else:
            raise AssertionError("Invalid assembly accepted")
    return {"source_graph_verified": True, "source_exception_verified": True,
            "source_measure_and_boundary_verified": True, "workflow_and_pattern_evidence": ref_evidence,
            "owner_evidence": owners, "assembly_fingerprint": plan["sha256"],
            "independent_scopes": [ctx["scope"] for ctx in plan["contexts"]],
            "required_handoffs_blocked": True, "optional_native_handoffs": [],
            "negative_assembly_cases": rejections, "native_effect": False, "cross_scope_data_access": False,
            "scope": "Archive bytes, source graph and local assembly checks only; no rights, authority, owner qualification or operational evidence."}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: check_evidence.py SMARTDUMP.zip")
    print(json.dumps(audit(Path(sys.argv[1])), indent=2))
