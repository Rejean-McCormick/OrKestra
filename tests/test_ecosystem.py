import copy,json,unittest
from pathlib import Path
from orkestra.core import ROOT,read,digest,ValidationError,load_catalog
from orkestra.ecosystem import load_ecosystem,load_bindings,check_bindings,assembly

class EcosystemTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.eco,cls.caps,cls.pin,cls.overlays=load_bindings()
        cls.packs,_=load_catalog()
        cls.req=read(ROOT/"examples/assembly-municipal-personal.json")

    def test_catalog_exact_owners_and_no_active_claims(self):
        self.assertEqual(len(self.caps),55)
        self.assertEqual(sum(len(c["evidence"]) for c in self.eco["components"]),62)
        self.assertTrue(all(c["adopted_contract"] is None and c["availability"]=="snapshot_reference_only" for c in self.caps.values()))
        self.assertIn("Zero active connections",self.caps["daat.external-interop"]["boundary"])

    def test_all_starters_bind_all_models(self):
        # Historical starters remain present; campaign extensions must all bind.
        starters={(x,"0.1.0") for x in ("starter-civic","starter-personal","starter-education")}
        self.assertTrue(starters <= set(self.overlays))
        self.assertEqual(set(self.overlays),set(self.packs))
        for identity,overlay in self.overlays.items():
            self.assertEqual({b["model"] for b in overlay["rows"].values()},{m["id"] for m in self.packs[identity]["pack"]["models"]})

    def test_deterministic_scoped_assembly(self):
        result=assembly(self.req)
        reverse=copy.deepcopy(self.req);reverse["contexts"].reverse()
        self.assertEqual(result,assembly(reverse))
        self.assertEqual({c["scope"] for c in result["contexts"]},{"municipal","personal"})
        self.assertFalse(result["cross_scope_data_access"])
        self.assertFalse(result["native_effect"])
        for context in result["contexts"]:
            self.assertFalse(context["native_importable"])
            self.assertFalse(context["owner_approval"])
            self.assertEqual(context["handoff_state"],"blocked")
            self.assertTrue(context["required_unresolved"])
            self.assertTrue(all(b["native_contract"] is None and not b["permission_granted"] and b["live_available"] is None for b in context["bindings"]))

    def test_education_and_dependency_block(self):
        plan=assembly(read(ROOT/"examples/assembly-education.json"))["contexts"][0]
        b={i["binding_id"]:i for i in plan["bindings"]}
        self.assertEqual(b["assessment"]["state"],"dependency_unresolved")
        self.assertEqual(b["frames"]["state"],"design_reference_only")
        self.assertIn("learning",plan["required_unresolved"])
        self.assertIn("assessment",plan["optional_unresolved"])

    def test_bad_request_pins_fail(self):
        for field in ("pack_sha256","bindings_sha256"):
            req=copy.deepcopy(self.req);req["contexts"][0][field]="0"*64
            with self.assertRaises(ValidationError):assembly(req)
        req=copy.deepcopy(self.req);req["ecosystem_sha256"]="0"*64
        with self.assertRaises(ValidationError):assembly(req)

    def test_duplicate_context_scope(self):
        req=copy.deepcopy(self.req);req["contexts"][1]["scope"]=req["contexts"][0]["scope"]
        with self.assertRaises(ValidationError):assembly(req)

    def test_live_mode_and_implicit_grants_rejected(self):
        req=copy.deepcopy(self.req);req["mode"]="live"
        with self.assertRaises(ValidationError):assembly(req)
        req=copy.deepcopy(self.req);req["contexts"][0]["grants"]=["admin"]
        with self.assertRaises(ValidationError):assembly(req)

    def civic_overlay(self):
        path=ROOT/"library/packs/starter-civic/0.1.0/bindings.json"
        return read(path),self.packs[("starter-civic","0.1.0")]

    def test_unknown_binding_and_evidence(self):
        overlay,entry=self.civic_overlay();overlay["bindings"][0]["capability_id"]="fake.owner"
        with self.assertRaises(ValidationError):check_bindings(overlay,entry,self.caps,self.pin)
        overlay,entry=self.civic_overlay();overlay["bindings"][0]["evidence_locator"]="unverified/api.json"
        with self.assertRaises(ValidationError):check_bindings(overlay,entry,self.caps,self.pin)

    def test_model_coverage_and_dependency_cycles(self):
        value,entry=self.civic_overlay();value["bindings"]=[x for x in value["bindings"] if x["model"]=="public-works"]
        with self.assertRaises(ValidationError):check_bindings(value,entry,self.caps,self.pin)
        value,entry=self.civic_overlay();value["bindings"][0]["depends_on"]=[value["bindings"][1]["id"]];value["bindings"][1]["depends_on"]=[value["bindings"][0]["id"]]
        with self.assertRaises(ValidationError):check_bindings(value,entry,self.caps,self.pin)

    def test_no_binding_adoption_field(self):
        value,entry=self.civic_overlay();value["bindings"][0]["adopted_contract"]="fake"
        with self.assertRaises(ValidationError):check_bindings(value,entry,self.caps,self.pin)

    def test_every_prompt_on_exact_new_catalog(self):
        m=read(ROOT/"branch-prompts/manifest.json")
        self.assertEqual(m["ecosystem_sha256"],self.pin)
        self.assertEqual(set(m["capabilities"]),set(self.caps))
        observed=set()
        for b in m["branches"]:
            self.assertIn(self.pin,b["prompt"])
            self.assertIn("ECOSYSTEM OWNER REFERENCES",b["prompt"])
            for cap in b["ecosystem_capabilities"]:
                self.assertIn(cap,self.caps);self.assertIn(cap,b["prompt"]);observed.add(cap)
            if b["number"]<=140:self.assertIn("bindings.json",b["prompt"])
            self.assertIn("No",b["prompt"])
        self.assertEqual(observed,set(self.caps))
        self.assertEqual(len(m["branches"]),170)

if __name__=="__main__":unittest.main()
