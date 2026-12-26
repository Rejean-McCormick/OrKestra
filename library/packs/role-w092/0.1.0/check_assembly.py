"""Reproduce R092 pinned assembly isolation checks using the baseline offline planner."""
from copy import deepcopy
from pathlib import Path
import json
import sys
import unittest

ROOT=Path(__file__).resolve().parents[4]
sys.path.insert(0,str(ROOT))
from orkestra.ecosystem import assembly
from orkestra.core import ValidationError

REQUEST=json.loads(Path(__file__).with_name("assembly.json").read_text())


class AssemblyTests(unittest.TestCase):
    def test_isolated_contexts(self):
        p=assembly(REQUEST,ROOT)
        self.assertFalse(p["cross_scope_data_access"])
        self.assertFalse(p["native_effect"])
        self.assertFalse(p["native_importable"])
        self.assertEqual(len(p["contexts"]),2)
        for c in p["contexts"]:
            self.assertEqual(c["handoff_state"],"blocked")
            self.assertFalse(c["owner_approval"])
            self.assertIn("owner-handoff",c["required_unresolved"])
            self.assertTrue(all(not x["permission_granted"] and x["native_contract"] is None and not x["native_effect"] for x in c["bindings"]))
            self.assertEqual("shift-handoff-proposal" in c["required_unresolved"],c["scope"]=="cooperative-training-q4")
            self.assertEqual(len(c["model_preview"]["worlds"]),2 if c["scope"]=="cooperative-training-q4" else 1)
        print("Assembly fingerprint:",p["sha256"])
        print([(c["scope"],c["required_unresolved"]) for c in p["contexts"]])

    def test_tampered_pack_or_overlay_pin(self):
        for key in ("pack_sha256","bindings_sha256"):
            with self.subTest(pin=key):
                req=deepcopy(REQUEST);req["contexts"][1][key]="0"*64
                with self.assertRaises(ValidationError):assembly(req,ROOT)

    def test_duplicate_scope(self):
        req=deepcopy(REQUEST);req["contexts"][1]["scope"]=req["contexts"][0]["scope"]
        with self.assertRaises(ValidationError):assembly(req,ROOT)


if __name__=="__main__":
    unittest.main(verbosity=2)
