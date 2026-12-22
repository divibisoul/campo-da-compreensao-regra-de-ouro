import json, tempfile, unittest
from pathlib import Path
from ccro_cycle.engine_v1 import audit_inventory, build_global_reapplication_targets, cycle
ROOT=Path(__file__).resolve().parents[1]; DATA=ROOT/"data"
class EngineV1Tests(unittest.TestCase):
 def setUp(self): self.tmp=tempfile.TemporaryDirectory(); self.runtime=Path(self.tmp.name)/"runtime"
 def tearDown(self): self.tmp.cleanup()
 def load(self,n): return json.loads((DATA/n).read_text(encoding="utf-8"))
 def test_counts_in_current_corpus_with_legacy_v1_auditor(self):
  result=audit_inventory(self.load("tocha.v1.json"),self.load("rules.index.v1.json"))
  self.assertEqual(result["rg_total"],144); self.assertEqual(len(result["missing_canonical_formulations"]),6)
  self.assertEqual(len(result["alternative_paths_active"]),6)
  self.assertEqual({x["id"] for x in result["issues"]},{"COUNT-003","COUNT-004"})
 def test_blockage_transmutes_and_queues_full_scope(self):
  result=cycle("RG-109",DATA/"tocha.v1.json",DATA/"rules.index.v1.json",DATA/"engine-config.v1.json",
    DATA/"manifestations.v1.json",self.runtime,DATA/"rg109-demo.received.json")
  self.assertEqual(result["status"],"TRANSMUTADO_REAPLICACAO_INTEGRAL_PENDENTE")
  self.assertFalse(result["cycle_executed"]); self.assertFalse(result["terminal_blocked"])
  self.assertGreater(result["finding_count"],0); self.assertGreater(result["global_reapplication_target_count"],130)
  self.assertTrue((self.runtime/"events.jsonl").exists())
  self.assertTrue((self.runtime/"reapplications"/(result["global_reapplication_id"]+".json")).exists())
  self.assertTrue(list((self.runtime/"recovery_routes").glob("*.json")))
  rule_cards=list((self.runtime/"recovery_rules").glob("*.json"))
  self.assertEqual(len(rule_cards),len(list((self.runtime/"recovery_routes").glob("*.json"))))
  reapp=json.loads((self.runtime/"reapplications"/(result["global_reapplication_id"]+".json")).read_text(encoding="utf-8"))
  target_ids={item["target_id"] for item in reapp["targets"]}
  self.assertTrue(set(result["alternative_rules_created"]).issubset(target_ids))
  self.assertEqual(reapp["target_count"],len(reapp["targets"]))
  events=[json.loads(x) for x in (self.runtime/"events.jsonl").read_text().splitlines()]
  self.assertIn("ALTERNATIVE_ROUTE_PERSISTED",{x["event_type"] for x in events})
  self.assertIn("GLOBAL_REAPPLICATION_ENQUEUED",{x["event_type"] for x in events})
 def test_missing_historical_rule_activates_alternative_route(self):
  result=cycle("RG-31",DATA/"tocha.v1.json",DATA/"rules.index.v1.json",DATA/"engine-config.v1.json",
    DATA/"manifestations.v1.json",self.runtime,DATA/"rg109-demo.received.json")
  self.assertEqual(result["status"],"TRANSMUTADO_REAPLICACAO_INTEGRAL_PENDENTE")
  self.assertIn("ITEM_SOURCE_FORMULATION_MISSING",{x["code"] for x in result["findings"]})
  self.assertNotEqual(result["status"],"BLOQUEADO")
 def test_target_scope_contains_all_known_elements_and_undefined_slots(self):
  targets=build_global_reapplication_targets(self.load("rules.index.v1.json"),self.load("manifestations.v1.json"))
  ids={x["target_id"] for x in targets}
  self.assertTrue({f"RG-{i:02d}" for i in range(130)}.issubset(ids))
  self.assertTrue({f"AUDIT-DIMENSION-SLOT-{i:02d}" for i in range(1,15)}.issubset(ids))
  self.assertTrue({f"STATE-SLOT-{i:02d}" for i in range(1,9)}.issubset(ids))
  self.assertIn("CC",ids); self.assertIn("RO",ids)
if __name__=="__main__": unittest.main()
