import copy,hashlib,json,tempfile,unittest
from pathlib import Path
from orkestra.core import (ROOT, ValidationError, load_catalog, schema, read, digest,
                           check_pack, build_index, preview, personal_view, compare)
from jsonschema import Draft202012Validator

class OrKestraTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog,cls.upstream=load_catalog()
        cls.pin=digest(ROOT/"library/upstream/index.json")
    def sample(self,name):
        return read(ROOT/"examples"/name)
    def pack(self):
        return copy.deepcopy(self.catalog[("starter-civic","0.1.0")]["pack"])
    def checked(self,p):
        return check_pack(p,self.upstream["entries"],self.pin)
    def test_schemas(self):
        for p in (ROOT/"schemas").glob("*.json"):
            Draft202012Validator.check_schema(read(p))
    def test_registry(self):
        refs=self.upstream["entries"]
        expected={"universe":7,"world":68,"legacy_world":10,"workflow":100,"pattern":60,"operation":80,"principle":40,"legacy_dossier":13,"case":13,"recipe":5,"example":5}
        for kind,n in expected.items():self.assertEqual(n,sum(v["kind"]==kind for v in refs.values()))
        self.assertEqual(len(refs),sum(expected.values()))
    def test_pack_valid_and_path(self):
        self.assertGreaterEqual(len(self.catalog),2)
        for (k,v),entry in self.catalog.items():
            self.assertEqual(Path(entry["path"]).parts[-3:],(k,v,"pack.json"))
            self.assertEqual(entry["sha256"],digest(ROOT/entry["path"]))
    def test_source_drift(self):
        p=self.pack();p["upstream_sha256"]="0"*64
        with self.assertRaisesRegex(ValidationError,"pin"):self.checked(p)
    def test_missing_pattern(self):
        p=self.pack();p["models"][0]["scenarios"][0]["steps"][0]["pattern_ref"]="pattern:M99"
        with self.assertRaisesRegex(ValidationError,"Unknown upstream"):self.checked(p)
    def test_invalid_role_ref(self):
        p=self.pack();p["models"][0]["roles"][0]["workflow_refs"]=["workflow:W999"]
        with self.assertRaisesRegex(ValidationError,"Unknown upstream"):self.checked(p)
    def test_role_scope(self):
        p=self.pack();p["models"][0]["scenarios"][0]["steps"][0]["role"]="unknown"
        with self.assertRaisesRegex(ValidationError,"Unresolved scenario role"):self.checked(p)
    def test_workflow_cycle(self):
        p=self.pack();p["models"][0]["scenarios"][0]["steps"][0]["needs"]=["report"]
        with self.assertRaisesRegex(ValidationError,"cycle"):self.checked(p)
    def test_missing_step(self):
        p=self.pack();p["models"][0]["scenarios"][0]["steps"][0]["needs"]=["missing"]
        with self.assertRaisesRegex(ValidationError,"unresolved edge"):self.checked(p)
    def test_interruption(self):
        p=self.pack();p["models"][0]["scenarios"][0]["interruption"]["owner"]="invented"
        with self.assertRaisesRegex(ValidationError,"interruption"):self.checked(p)
    def test_recipe_cycle(self):
        p=self.pack();p["recipes"][0]["relations"].append({"from":"public-works","to":"communications","type":"depends_on","purpose":"cycle"})
        with self.assertRaisesRegex(ValidationError,"cycle"):self.checked(p)
    def test_dossier_freshness(self):
        p=self.pack();p["models"][0]["dossiers"][0]["freshness"]="review_required"
        with self.assertRaisesRegex(ValidationError,"freshness"):self.checked(p)
    def test_dossier_source(self):
        p=self.pack();d=p["models"][0]["dossiers"][0];d.update(classification="public_source_candidate",freshness="review_required")
        with self.assertRaisesRegex(ValidationError,"source"):self.checked(p)
    def test_excess_field_rejected(self):
        p=self.pack();p["native_importable"]=True
        with self.assertRaises(ValidationError):self.checked(p)
    def test_duplicate_role(self):
        p=self.pack();p["models"][0]["roles"].append(p["models"][0]["roles"][0])
        with self.assertRaisesRegex(ValidationError,"Duplicate role"):self.checked(p)
    def test_index_facets(self):
        res=build_index(self.catalog,self.upstream,domain="mobility",workflow="workflow:W035")
        self.assertTrue(res["models"])
        self.assertTrue(all("mobility" in m["facets"]["domains"] for m in res["models"]))
        self.assertEqual([],build_index(self.catalog,self.upstream,query="zzzz-no-match")["models"])
    def test_deterministic_preview(self):
        r=self.sample("composition.json")
        a=preview(r,self.catalog)
        r["selections"].reverse()
        b=preview(r,self.catalog)
        self.assertEqual(a,b)
        self.assertFalse(a["native_importable"])
        self.assertEqual(len(a["worlds"]),3)
        self.assertEqual(len({x["candidate_world_key"] for x in a["worlds"]}),3)
        self.assertEqual(a["default_world"],"demo-integration--city--public-works")
    def test_preview_drift(self):
        r=self.sample("composition.json");r["selections"][0]["sha256"]="0"*64
        with self.assertRaisesRegex(ValidationError,"digest mismatch"):preview(r,self.catalog)
    def test_duplicate_alias(self):
        r=self.sample("composition.json");r["selections"][1]["alias"]=r["selections"][0]["alias"]
        with self.assertRaisesRegex(ValidationError,"Duplicate selection"):preview(r,self.catalog)
    def test_bad_default(self):
        r=self.sample("composition.json");r["default_selection"]="missing"
        with self.assertRaisesRegex(ValidationError,"Default selection"):preview(r,self.catalog)
    def test_reject_real_mode(self):
        r=self.sample("composition.json");r["mode"]="production"
        with self.assertRaises(ValidationError):preview(r,self.catalog)
    def test_view_deny_revoke_no_metadata(self):
        result=personal_view(self.sample("personal-view.json"))
        self.assertEqual(len(result["items"]),2)
        all_text=json.dumps(result).lower()
        for blocked in ["restricted","staff-log","withdrawn","conflicting","denied"]:
            self.assertNotIn(blocked,all_text)
    def test_view_wrong_version_missing(self):
        f=self.sample("personal-view.json")
        f["grants"][0]["origin"]["version"]=2
        self.assertEqual(len(personal_view(f)["items"]),1)
    def test_view_duplicate_origin(self):
        f=self.sample("personal-view.json");f["publications"].append(f["publications"][0])
        with self.assertRaisesRegex(ValidationError,"Duplicate publication"):personal_view(f)
    def test_view_fixture_only(self):
        f=self.sample("personal-view.json");f["simulation_only"]=False
        with self.assertRaises(ValidationError):personal_view(f)
    def test_compare_context_and_conflict(self):
        f=self.sample("reconciliation.json");res=compare(f)
        classes={p["classification"] for p in res["pairs"]}
        self.assertTrue({"different_context_or_period","candidate_equivalent_value","candidate_factual_conflict"}<=classes)
        self.assertIsNone(res["truth_verdict"])
        self.assertTrue(all(p["review_required"] for p in res["pairs"]))
        self.assertEqual(f["assertions"],res["assertions"])
    def test_compare_opinion(self):
        f=self.sample("reconciliation.json");f["assertions"]=f["assertions"][:2]
        for x in f["assertions"]:x["kind"]="opinion"
        self.assertEqual(compare(f)["pairs"][0]["classification"],"divergent_opinion")
    def test_compare_missing(self):
        f=self.sample("reconciliation.json");f["assertions"]=f["assertions"][:2]
        f["assertions"][0]["value"]=None
        self.assertEqual(compare(f)["pairs"][0]["classification"],"not_directly_comparable")
    def test_json_duplicate_and_nonfinite(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/"x.json";p.write_text('{"x":1,"x":2}')
            with self.assertRaisesRegex(ValidationError,"Duplicate"):read(p)
            p.write_text('{"x":NaN}')
            with self.assertRaisesRegex(ValidationError,"Non-JSON"):read(p)
    def test_branch_prompts_cover_registry(self):
        m=read(ROOT/"branch-prompts/manifest.json")
        rows=m["branches"]
        self.assertEqual(170,len(rows))
        self.assertEqual(164,m["parallel"])
        self.assertEqual({"Role laboratory":100,"Environment":40,"Platform":24,"Integration":6},m["lane_counts"])
        self.assertEqual(len({x["id"] for x in rows}),len(rows))
        self.assertEqual(len({x["path"] for x in rows}),len(rows))
        self.assertEqual(len({x["task_id"] for x in rows}),len(rows))
        labs=[x for x in rows if x["lane"]=="Role laboratory"]
        self.assertEqual(100,len(labs))
        self.assertEqual(set(x for x in self.upstream["entries"] if x.startswith("workflow:")),{"workflow:"+r for x in labs for r in x["roles"]})
        self.assertTrue(all(len(x["roles"])==1 for x in labs))
        for line in rows:
            path=ROOT/"branch-prompts"/f"{line['number']:03d}-{line['id']}.md"
            self.assertEqual(path.read_text(),line["prompt"])
            self.assertTrue(all(r in self.upstream["entries"] for r in line["refs"]))
        self.assertEqual(m["baseline_upstream_sha256"],self.pin)
        platforms={x["task_id"]:set(x["dependencies"]) for x in rows if x["lane"]=="Platform"}
        from orkestra.core import graph_check
        graph_check(platforms,[(x,d) for x,ds in platforms.items() for d in ds],"platform mock port dependency graph")

    def test_workstream_envelopes(self):
        req={"format":"orkestra.workstream-request/1.0","workstream":"registry","operation":"resolve_revision","request_id":"demo-1","simulation_only":True,"payload":{"id":"fictional"}}
        res={"format":"orkestra.workstream-result/1.0","workstream":"registry","operation":"resolve_revision","request_id":"demo-1","simulation_only":True,"status":"blocked","data":{},"issues":[{"code":"port-unavailable","message":"Approved port unavailable."}],"native_effect":False}
        schema("workstream-request",req)
        schema("workstream-result",res)
        bad=copy.deepcopy(res);bad["native_effect"]=True
        with self.assertRaises(ValidationError):schema("workstream-result",bad)
        bad=copy.deepcopy(req);bad["simulation_only"]=False
        with self.assertRaises(ValidationError):schema("workstream-request",bad)

if __name__=="__main__":unittest.main()
