# Reproducible fictional rehearsal

Run from the repository root on Python 3.11+, after verifying pack and overlay bytes. All inputs are explicitly fictional, independent from the three public-source reference candidates. Do not adapt these synthetic grants into native access policies.

## Checkpoints and expected results

| Checkpoint | Initial state | Correction/recovery | Expected result |
|---|---|---|---|
| Source proposals | A1 and B1 separately authored observations of the same fictional crate, period and unit | Wrong organization or exact pin rejected; independent original references preserved | A1=14, B1=12; neither selected as truth |
| Fork | F2 separately authored fork of A1, matches A1 value | F3 corrects duplicated transcription entries after independent fixture review. F3 holds exact parent A1 and exact prior F2; F2 is revoked for ordinary reader | Four preserved observation records, F2 historical, F3=12; originals unchanged |
| Reader | Before: A1, B1, F2 and P1 available by exact fixture grants | After: F2/P1 revoked, F3/P2 available by exact fixture grants; conflicting deny, stale version and unrelated subject never expose metadata | Four current items: A1, B1, F3, P2; another scope has only independently permitted B1; denied-stale fixture empty |
| Appeal | P1 preference A1; comparison flags A1/B1 conflict | P2 preference B1; separate fictional review receipt and prior P1; no source mutation or truth vote | Both opinions retained in history, factual conflict unchanged, truth_verdict null |

The fictional fork is derivative, not a third independent source. Matching values are candidate equivalence, not a majority vote or validation. Every source record has a deterministic local content hash and exact fictional origin. Each receipt pins record, source and recipient model, scope and simulated review, not a live permission, accepted owner contract, signature or transaction. The owner-local fixture retains history; the authorized reader projection never contains old withdrawn, superseded or denied material. No private identity or note enters comparison. The actual shared core does not implement fork admission, lineage resolution or a policy runtime. The checks below validate the bounded fixture graph and exact conditional receipts, then exercise the existing shared compare/view algorithms. Nothing writes a source or publishes.

## Existing shared CLI

    python -m orkestra preview library/packs/env-international-commons/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-international-commons/0.1.0/assembly-request.json
    python -m orkestra view library/packs/env-international-commons/0.1.0/view-before.json
    python -m orkestra view library/packs/env-international-commons/0.1.0/view-after.json
    python -m orkestra view library/packs/env-international-commons/0.1.0/view-other-scope.json
    python -m orkestra view library/packs/env-international-commons/0.1.0/view-denied-stale.json
    python -m orkestra compare library/packs/env-international-commons/0.1.0/comparison-before.json
    python -m orkestra compare library/packs/env-international-commons/0.1.0/comparison-after.json

## Manual, read-only evidence checks

Review the following small assertion script before running it manually from the repository root. It is documentation, not a new application, packaged executable or auto-discovery hook. It reads only the supplied plain JSON fixtures and calls the reviewed baseline core. The ten named check groups include negative subcases and fail on mismatch.

```python
import json, hashlib
from pathlib import Path
from orkestra.core import personal_view, compare

p = Path("library/packs/env-international-commons/0.1.0")
read = lambda n: json.loads((p / (n + ".json")).read_text())
def h(x):
    return hashlib.sha256(json.dumps(x, sort_keys=True, separators=(",",":"),
        ensure_ascii=False, allow_nan=False).encode()).hexdigest()
f = read("rehearsal")
records = {x["record"]["id"]: x["record"] for x in f["records"]}
def ptr(r):
    return {"id":r["id"], "origin":r["origin"], "record_sha256":h(r)}
def okptr(v):
    return isinstance(v,dict) and v.get("id") in records and v == ptr(records[v["id"]])
def key(o):
    return tuple(o[k] for k in ("universe","world","release","publication","version"))
def ids(view):
    index = {key(r["origin"]):r["id"] for r in records.values()}
    return sorted(index[key(x["origin"])] for x in view["items"])
checks=[]
assert len(records)==len(f["records"])==6
assert len({key(r["origin"]) for r in records.values()})==6
assert all(r["classification"]=="fictional_simulation" and h(x["record"])==x["record_sha256"]
    for x in f["records"] for r in [x["record"]])
assert records["a1"]["origin"]["universe"] != records["b1"]["origin"]["universe"]
checks.append("immutable source identities")
assert records["f2"]["parent"]==ptr(records["a1"])
assert records["f3"]["parent"]==ptr(records["a1"]) and records["f3"]["prior_revision"]==ptr(records["f2"])
assert records["f3"]["origin"]["version"]==records["f2"]["origin"]["version"]+1
assert records["f3"]["origin"]["publication"]==records["f2"]["origin"]["publication"]
assert not okptr(dict(ptr(records["a1"]),record_sha256="0"*64))
assert not okptr(dict(ptr(records["a1"]),origin=records["b1"]["origin"]))
checks.append("exact fork and successor lineage, tamper rejected")
before,after=f["stages"]
assert all(okptr(v) for stage in f["stages"] for v in stage["history"]+stage["accepted_references"])
assert before["history"]==[ptr(records[i]) for i in ["a1","b1","f2","p1"]]
assert all(v in after["history"] for v in before["history"])
assert len(after["history"])==6
assert {x["id"] for x in after["withdrawn"]}=={"withdraw-f2","retire-p1"}
assert all(x["record_sha256"]==h(records[i]) and x["replacement"]==ptr(records[j])
    and x["origin"]==records[i]["origin"]
    for x,i,j in zip(after["withdrawn"],["f2","p1"],["f3","p2"]))
checks.append("historical withdrawal and immutable prior pins")
assert before["preference"]==ptr(records["p1"]) and after["preference"]==ptr(records["p2"])
assert records["p1"]["kind"]==records["p2"]["kind"]=="opinion"
assert records["p2"]["prior_revision"]==ptr(records["p1"])
assert records["p1"]["value"]=="a1" and records["p2"]["value"]=="b1"
assert records["a1"]["value"]==14 and records["b1"]["value"]==12
checks.append("preference changes independently of observation")
routes={"a1":("commons-coordination","source-stewardship"),
    "b1":("commons-coordination","source-stewardship"),
    "f2":("source-stewardship","knowledge-access"),
    "f3":("source-stewardship","knowledge-access"),
    "p1":("review-and-appeal","knowledge-access"),"p2":("review-and-appeal","knowledge-access")}
def receipt_matches(r,stage,target,scope):
    return (scope==f["scope"]==r.get("scope") and r.get("recipient_model")==target
        and okptr(r.get("reference")) and r["reference"] in stage["accepted_references"]
        and (r.get("source_model"),target)==routes[r["reference"]["id"]]
        and r.get("classification")=="fictional_simulation" and r.get("reviewed_fixture") is True
        and all(r.get(k) is False for k in ["native_effect","authorization_granted","owner_approval"]))
rs={x["receipt"]["reference"]["id"]:x["receipt"] for x in f["receipts"]}
assert len(rs)==len(f["receipts"])==6
assert all(h(x["receipt"])==x["receipt_sha256"] for x in f["receipts"])
for stage in f["stages"]:
    for v in stage["accepted_references"]:
        r=rs[v["id"]]
        assert receipt_matches(r,stage,r["recipient_model"],f["scope"])
assert not receipt_matches(rs["f2"],after,"knowledge-access",f["scope"])
assert not receipt_matches(rs["f3"],after,"knowledge-access","fictional-other-scope")
assert not receipt_matches(rs["f3"],after,"review-and-appeal",f["scope"])
assert not receipt_matches(dict(rs["f3"],reviewed_fixture=False),after,"knowledge-access",f["scope"])
assert not receipt_matches(dict(rs["f3"],reference=dict(ptr(records["f3"]),record_sha256="0"*64)),after,"knowledge-access",f["scope"])
checks.append("scoped receipts, stale/wrong-scope/wrong-recipient/tampered/unreviewed denied")
views={name:personal_view(read("view-"+name)) for name in ["before","after","other-scope","denied-stale"]}
assert ids(views["before"])==sorted(f["expected"]["before_visible"])
assert ids(views["after"])==sorted(f["expected"]["after_visible"])
assert ids(views["other-scope"])==f["expected"]["other_scope_visible"]
assert views["denied-stale"]["items"]==[]
assert set(views["denied-stale"])=={"format","simulation_only","items"}
checks.append("scope/version/revocation/deny filtered by shared core")
for v in views.values():
    blob=json.dumps(v)
    assert "restricted curator identity" not in blob and "Fictional private curator note" not in blob
    assert "denied internal source" not in blob and "deny-precedence" not in blob
    assert all(set(x)=={"origin","title","summary","topic"} for x in v["items"])
checks.append("no hidden metadata in projected views")
results={}
for stage in ["before","after"]:
    fixture=read("comparison-"+stage)
    assert sorted(x["id"] for x in fixture["assertions"])==ids(views[stage])
    for x in fixture["assertions"]:
        r=records[x["id"]]
        assert all(x[k]==r[k] for k in ["origin","subject","kind","context","value"])
        assert x["evidence_refs"]==["fixture-sha256:"+h(r)]
    result=compare(fixture)
    assert result["truth_verdict"] is None and result["simulation_only"] is True
    assert all(x["review_required"] is True for x in result["pairs"])
    results[stage]={(x["left"],x["right"]):x["classification"] for x in result["pairs"]}
checks.append("comparison inputs exactly match permitted view and source hashes")
assert results["before"][("a1","b1")]==results["after"][("a1","b1")]=="candidate_factual_conflict"
assert results["before"][("a1","f2")]=="candidate_equivalent_value"
assert results["after"][("b1","f3")]=="candidate_equivalent_value"
assert all("not_directly_comparable"==c for (a,b),c in results["after"].items() if "p2" in (a,b))
checks.append("competing sources and fork preserved, no opinion/observation truth merge")
assert views["after"]==personal_view(read("view-after"))
assert compare(read("comparison-after"))==compare(read("comparison-after"))
checks.append("deterministic repeat")
print(json.dumps({"assignment":"E028","passed":checks,"native_effect":False},indent=2))
```

The check script is intentionally not a shipped runtime. It models fixed local evidence and verifies expected conditions only. A real reader must resolve exact owner grants before comparing source contents. The baseline compare function assumes inputs are already permitted; it is not a permission engine and must never be invoked on unfiltered actual owner records. Unknown or absent source evidence remains unknown, not false. Real conflict, fork/withdrawal, correction and appeal governance require qualified publisher, custody, semantic validation and publication contracts with separate consent/receipt and applicable rights.
