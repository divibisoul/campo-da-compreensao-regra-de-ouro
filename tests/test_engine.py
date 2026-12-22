import json, tempfile, unittest
from pathlib import Path
from ccro_cycle.engine import audit_inventory, cycle

class CycleEngineTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.root=Path(self.tmp.name)
        self.tocha=self.root/"tocha.json"
        self.rules=self.root/"rules.json"
        self.config=self.root/"config.json"
        self.runtime=self.root/"runtime"
        self.tocha.write_text(Path("data/tocha.v0.json").read_text(encoding="utf-8"),encoding="utf-8")
        self.rules.write_text(Path("data/rules.index.json").read_text(encoding="utf-8"),encoding="utf-8")
        self.config.write_text(Path("data/engine-config.v0.json").read_text(encoding="utf-8"),encoding="utf-8")
    def tearDown(self): self.tmp.cleanup()
    def test_reconciles_127_ids_six_blocked_121_candidates(self):
        result=audit_inventory(json.loads(self.tocha.read_text()),json.loads(self.rules.read_text()))
        self.assertEqual(result["rg_total"],127)
        self.assertEqual(result["rg_blocked_count"],6)
        self.assertEqual(result["rg_unblocked_candidates"],121)
        self.assertEqual({x["id"] for x in result["issues"]},{"COUNT-001","BLOCKED-COUNT-001"})
    def test_cycle_blocks_when_canonical_definitions_missing(self):
        result=cycle("RG-109",self.tocha,self.rules,self.config,self.runtime)
        self.assertEqual(result["status"],"BLOQUEADO")
        self.assertFalse(result["cycle_executed"])
        codes={x["code"] for x in result["blockers"]}
        self.assertIn("GATE_CRITERIA_MISSING",codes)
        self.assertIn("SDTAN_DEFINITIONS_MISSING",codes)
        self.assertIn("AUDIT_DIMENSIONS_MISSING",codes)
        self.assertTrue((self.runtime/"events.jsonl").exists())
    def test_blocked_rule_never_executes(self):
        result=cycle("RG-31",self.tocha,self.rules,self.config,self.runtime)
        self.assertEqual(result["status"],"BLOQUEADO")
        self.assertFalse(result["cycle_executed"])
        self.assertIn("ITEM_SOURCE_BLOCKED",{x["code"] for x in result["blockers"]})

if __name__=="__main__": unittest.main()
