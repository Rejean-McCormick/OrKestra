from copy import deepcopy
from pathlib import Path
import json
import tempfile
import unittest
import review

class IndependentReview(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.evidence = review.review()
        cls.manifest = review.read_pinned(review.ROOT, review.MANIFEST, review.MANIFEST_PIN)
    def test_recorded_evidence(self):
        self.assertEqual(self.evidence, json.loads(Path(__file__).with_name("evidence.json").read_text(encoding="utf-8")))
    def test_repeat(self):
        self.assertEqual(self.evidence, review.review())
    def test_no_admission(self):
        self.assertEqual(len(self.evidence["cases"]),15)
        self.assertEqual(self.evidence["admitted"],0)
        self.assertEqual(self.evidence["native_qualified"],0)
        self.assertFalse(self.evidence["native_effect"])
        self.assertTrue(all(x["admission"]=="blocked" and not x["native_effect"] for x in self.evidence["cases"].values()))
    def test_pin_mismatch(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/"a.json"; p.write_text("{}")
            with self.assertRaisesRegex(ValueError,"Pin mismatch"):
                review.read_pinned(Path(tmp),"a.json","0"*64)
    def test_path_escape(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaisesRegex(ValueError,"Invalid pinned path"):
                review.read_pinned(Path(tmp),"../foreign","0"*64)
    def test_invalid_graphs(self):
        s={"steps":[{"id":"a","needs":["b"]},{"id":"b","needs":["a"]}],"interruption":{"before":"a"}}
        with self.assertRaisesRegex(ValueError,"Cyclic graph"):review.graph(s,False)
        s["steps"][1]["id"]="a"
        with self.assertRaisesRegex(ValueError,"Duplicate steps"):review.graph(s,True)
    def test_gate_blocks_transitive_dependents(self):
        s={"steps":[{"id":"c","needs":["b"]},{"id":"a","needs":[]},{"id":"b","needs":["a"]}],"interruption":{"before":"b"}}
        self.assertEqual(review.graph(s,False),{"completed":["a"],"blocked":["b","c"]})
        self.assertEqual(review.graph(s,True),{"completed":["a","b","c"],"blocked":[]})
    def test_all_cases_fail_undeclared_gate(self):
        for row in self.manifest["roles"]:
            a=row["assignment"]
            if a not in review.CASES:continue
            name,key,_,_=review.CASES[a]
            pack=review.read_pinned(review.ROOT,row["path"]+"/pack.json",row["pack_sha256"])
            replay=review.read_pinned(review.ROOT,row["path"]+"/replay.json",row["replay_artifact_sha256"])
            s=next(deepcopy(s) for m in pack["models"] for s in m["scenarios"] if s["id"]==name)
            s["interruption"]["before"]="foreign"
            with self.subTest(a=a), self.assertRaisesRegex(ValueError,"Gate differs"):
                review.verify_case(a,replay[key],s)
    def test_review_rejects_nonfictional_scenario(self):
        with self.assertRaisesRegex(ValueError,"Nonfictional scenario"):
            review.verify_case("R011",{},{"classification":"real"})
if __name__=="__main__":
    unittest.main(verbosity=2)
