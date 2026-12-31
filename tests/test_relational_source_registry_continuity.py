"""Regression for the historical #41 source-pin drift, not a runtime effect."""
import hashlib
import json
from pathlib import Path
from unittest import TestCase,mock
from ccro_cycle.horizon import load_relational_core_preflight
from ccro_cycle import load_relational_core_model

ROOT=Path(__file__).resolve().parents[1]
MODEL=ROOT/"data/relational-core.v1.json"
PACKAGED=ROOT/"src/ccro_cycle/data/relational-core.v1.json"
PRESERVED_ANCESTOR={
    "src/ccro_cycle/relational_core.py":"7c4b6ad478bdf24c3dc15037ff73dab177fd1037",
    "tests/test_generative_genealogy.py":"6672452bb79a396b9f7fef7e65ecaa5ab6aea889",
    "docs/CCRO-FOUNDATION-GENEALOGY-2026-12-27.md":"07c223f9ff722ea187e10e8834c700348b1bdeec",
}


class RelationalSourceRegistryContinuityTests(TestCase):
    def test_all_declared_sources_match_both_model_views(self):
        self.assertEqual(MODEL.read_bytes(),PACKAGED.read_bytes())
        model=json.loads(MODEL.read_bytes())
        self.assertEqual(model,load_relational_core_model())
        self.assertEqual(len(model["source_refs"]),27)
        self.assertEqual(len({r["path"] for r in model["source_refs"]}),27)
        for ref in model["source_refs"]:
            with self.subTest(path=ref["path"]):
                raw=(ROOT/ref["path"]).read_bytes()
                actual=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
                self.assertEqual(ref["git_blob_sha1"],actual)
        p=load_relational_core_preflight()
        self.assertEqual(p["status"],"PASS",p["findings"])
        self.assertEqual(p["source_ref_count"],27)

    def test_changed_runtime_or_test_bytes_fail_closed_without_mutation(self):
        before=MODEL.read_bytes()
        actual_read=Path.read_bytes
        for relative in PRESERVED_ANCESTOR:
            target=(ROOT/relative).resolve()
            def changed(path):
                raw=actual_read(path)
                return raw+b"\n# fixture unauthorized source drift\n" if path==target else raw
            with self.subTest(path=relative),mock.patch.object(Path,"read_bytes",changed):
                p=load_relational_core_preflight()
                self.assertEqual(p["status"],"BLOCKED")
                self.assertEqual([(f["code"],f["path"]) for f in p["findings"]],
                                 [("RELATIONAL_CORE_SOURCE_HASH_MISMATCH",relative)])
        self.assertEqual(MODEL.read_bytes(),before)

    def test_ancestor_refs_are_not_reaccepted_as_current_identity(self):
        model=json.loads(MODEL.read_bytes())
        for ref in model["source_refs"]:
            if ref["path"] in PRESERVED_ANCESTOR:
                self.assertNotEqual(ref["git_blob_sha1"],PRESERVED_ANCESTOR[ref["path"]])
