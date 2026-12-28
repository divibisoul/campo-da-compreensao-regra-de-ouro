import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from ccro_cycle.engine_v2 import audit_inventory, build_global_reapplication_targets, cycle, verify_evidence_refs

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/"data"

class EngineV2Tests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.root=Path(self.tmp.name)
        self.runtime=self.root/"runtime"
        self.evidence=self.root/"evidence"
        self.evidence.mkdir()
    def tearDown(self): self.tmp.cleanup()
    def load(self,name): return json.loads((DATA/name).read_text(encoding="utf-8"))
    def test_evidence_requires_real_file_and_matching_sha256(self):
        path=self.evidence/"source.txt"
        path.write_text("evidence from an inspectable source\n",encoding="utf-8")
        digest=hashlib.sha256(path.read_bytes()).hexdigest()
        self.assertTrue(verify_evidence_refs([{"path":"source.txt","sha256":digest}],self.evidence)[0])
        self.assertFalse(verify_evidence_refs([{"path":"source.txt","sha256":"0"*64}],self.evidence)[0])
        self.assertFalse(verify_evidence_refs([{"path":"missing.txt","sha256":digest}],self.evidence)[0])
        self.assertFalse(verify_evidence_refs([{"path":"../escape.txt","sha256":digest}],self.evidence)[0])
        self.assertFalse(verify_evidence_refs(["just-a-label"],self.evidence)[0])
    def test_rg_inventory_and_alternative_routes(self):
        result=audit_inventory(self.load("tocha.v1.json"),self.load("rules.index.v1.json"))
        self.assertEqual(result["rg_total"],149)
        self.assertEqual(result["unregistered_rule_references"],["RG-135","RG-136","RG-137","RG-138"])
        self.assertEqual(len(result["missing_canonical_formulations"]),6)
        self.assertEqual(len(result["alternative_paths_active"]),6)
    def test_rg109_finding_creates_nonterminal_global_reapplication(self):
        result=cycle("RG-109",DATA/"tocha.v1.json",DATA/"rules.index.v1.json",
            DATA/"engine-config.v1.json",DATA/"manifestations.v1.json",
            self.runtime,DATA/"rg109-demo.received.json",self.evidence)
        self.assertEqual(result["status"],"TRANSMUTADO_REAPLICACAO_INTEGRAL_PENDENTE")
        self.assertEqual(result["relational_core_preflight"]["status"], "PASS")
        self.assertEqual(result["relational_core_preflight"]["source_ref_count"], 16)
        self.assertFalse(result["cycle_executed"])
        self.assertFalse(result["terminal_blocked"])
        self.assertEqual(result["finding_count"],19)
        self.assertEqual(result["organ_inventory_audit"]["source_provenance_state"],"VERIFIED")
        reapp=json.loads((self.runtime/"reapplications"/(result["global_reapplication_id"]+".json")).read_text(encoding="utf-8"))
        self.assertEqual(reapp["target_count"],403)
        targets={x["target_id"] for x in reapp["targets"]}
        self.assertTrue(set(result["alternative_rules_created"]).issubset(targets))
        self.assertEqual(len(list((self.runtime/"recovery_rules").glob("*.json"))),19)
    def test_missing_original_rule_uses_contextual_alternative_without_claiming_source_recovery(self):
        result=cycle("RG-31",DATA/"tocha.v1.json",DATA/"rules.index.v1.json",
            DATA/"engine-config.v1.json",DATA/"manifestations.v1.json",
            self.runtime,DATA/"rg109-demo.received.json",self.evidence)
        self.assertEqual(result["status"],"TRANSMUTADO_REAPLICACAO_INTEGRAL_PENDENTE")
        route_path=next((self.runtime/"recovery_routes").glob("*ITEM-SOURCE-FORMULATION-MISSING.json"))
        route=json.loads(route_path.read_text(encoding="utf-8"))
        self.assertFalse(route["canonical_source_recovered"])
        self.assertTrue(route["rule_card"]["not_equivalent_to_missing_historical_source"])

    def test_engine_cycle_blocks_before_side_effects_when_relational_model_is_outside_repository(self):
        result=cycle("RG-109",DATA/"tocha.v1.json",DATA/"rules.index.v1.json",
            DATA/"engine-config.v1.json",DATA/"manifestations.v1.json",
            self.runtime,DATA/"rg109-demo.received.json",self.evidence,self.root/"outside-model.json")
        self.assertEqual(result["status"],"BLOCKED_RELATIONAL_CORE_PREFLIGHT")
        self.assertEqual(result["relational_core_preflight"]["status"],"BLOCKED")
        self.assertFalse(result["cycle_executed"])
        self.assertEqual(result["global_reapplication_state"],"NOT_ENQUEUED")
        self.assertFalse(self.runtime.exists())

    def test_engine_cycle_records_relational_preflight_pass(self):
        result=cycle("RG-109",DATA/"tocha.v1.json",DATA/"rules.index.v1.json",
            DATA/"engine-config.v1.json",DATA/"manifestations.v1.json",
            self.runtime,DATA/"rg109-demo.received.json",self.evidence)
        self.assertEqual(result["relational_core_preflight"]["status"],"PASS")
        self.assertEqual(result["relational_core_preflight"]["nucleus_count"],3)

    def test_global_scope_contains_full_known_manifest_and_placeholder_slots(self):
        targets=build_global_reapplication_targets(self.load("rules.index.v1.json"),self.load("manifestations.v1.json"))
        ids={x["target_id"] for x in targets}
        self.assertTrue({f"RG-{i:02d}" for i in range(135)}.issubset(ids))
        self.assertTrue({f"STATE-SLOT-{i:02d}" for i in range(1,9)}.issubset(ids))
        self.assertTrue({"CC","RO","INSTANCE-EXECUTOR","INSTANCE-OBSERVER","HABILIDADE","ENR","MRO","RE","CCRO-HORIZON-360"}.issubset(ids))
        self.assertTrue({f"RG-{i}" for i in range(135,139)}.issubset(ids))
        self.assertTrue({f"RG-{i}" for i in range(139,148)}.issubset(ids))
        self.assertEqual(len(targets),384)
        self.assertTrue({f"RO-ORG-{i:02d}" for i in range(1,20)}.issubset(ids))
        organs=[x for x in targets if x.get("target_type")=="ccro_organ"]
        self.assertEqual(len(organs),19)
        self.assertEqual({x["semantic_review_state"] for x in organs},
            {"ALL_19_FUNCTIONALLY_RECOVERED_AND_EXPLAINED; CYCLE_NOT_EXECUTED"})
        self.assertEqual({x["five_layers_state"] for x in organs},
            {"P1_CONCEPTUALLY_POPULATED_FOR_ALL_19_RUNTIME_VERIFICATION_PENDING"})
        self.assertEqual({x["source_provenance_state"] for x in organs},{"VERIFIED"})
        self.assertEqual({x["canonicality"] for x in organs},{"BLOCKED_SOURCE"})
        self.assertTrue(all(x["cycle_executed"] is False for x in organs))
        self.assertTrue({f"T{i:02d}" for i in range(1,15)}.issubset(ids))
        self.assertTrue({f"CLASS-SLOT-{i:02d}" for i in range(1,7)}.issubset(ids))
        organs=[x for x in targets if x.get("structure_id")=="CC-1-30-1"]
        self.assertEqual(len(organs),30)
        self.assertEqual(sum(x.get("component_role")=="organ" for x in organs),19)
        self.assertEqual(sum(x.get("component_role")=="gate" for x in organs),3)
        self.assertEqual(sum(x.get("component_role")=="claim_state_slot" for x in organs),8)
        self.assertTrue({f"AUDIT-DIMENSION-{i:02d}" for i in range(1,15)}.issubset(ids))
        self.assertTrue({"CONSCIOUSNESS-MODE-PHENOMENAL","CONSCIOUSNESS-MODE-ACCESS","CONSCIOUSNESS-MODE-SELF-AWARENESS","CONSCIOUSNESS-MODE-META","MANUAL-VOLUME-I-BRAHMA","CLAIM-STATUS-MODEL"}.issubset(ids))
        self.assertTrue({f"ERROR-E{i}" for i in range(55,60)}.issubset(ids))
        self.assertTrue({f"ERROR-E{i}" for i in [64,65,66,67,68,69,70,71,72,75,76,77,78,79,80,81,82,83]}.issubset(ids))
        self.assertTrue({"ERROR-E73-ENGINE","ERROR-E73-TRIDEVI","ERROR-E74-CI","ERROR-E74-BRAHMA"}.issubset(ids))
        self.assertTrue({"RG-147","RG-148","RG-149","RG-150","RG-151","RG-152"}.issubset(ids))
        self.assertTrue({"TRIDEVI-LAKSHMI","SHAKTI-EXTENSION-KALI","RUDRA-LINKED-MANIFESTATION-01"}.issubset(ids))
        self.assertTrue({"SOURCE-S01-IEP-KASHMIRI","SOURCE-S04-OXFORD-PARVATI","SOURCE-S08-PURANA-AVATAR-LISTS"}.issubset(ids))
        self.assertTrue({"TRIDEVI-CLASSICAL-TRIAD","AVATAR-SEQUENCE-VAMANA-PURANA","BRAHMA-CREATION-TAXONOMY"}.issubset(ids))
        self.assertTrue({"CONFLICT-RG-ID-COLLISION-147","CONFLICT-ERROR-ID-COLLISION-E73","CONFLICT-ERROR-ID-COLLISION-E74"}.issubset(ids))
        self.assertTrue({"CONFLICT-COUNT-003","CONFLICT-COUNT-004","CONFLICT-COUNT-005","CONFLICT-TRIDEVI-002"}.issubset(ids))
        self.assertEqual(sum(1 for x in targets if x["target_type"]=="preflight_finding"),19)

if __name__=="__main__": unittest.main()
