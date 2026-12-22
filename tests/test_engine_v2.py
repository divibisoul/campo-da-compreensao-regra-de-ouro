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
        self.assertFalse(result["cycle_executed"])
        self.assertFalse(result["terminal_blocked"])
        self.assertEqual(result["finding_count"],19)
        reapp=json.loads((self.runtime/"reapplications"/(result["global_reapplication_id"]+".json")).read_text(encoding="utf-8"))
        self.assertEqual(reapp["target_count"],364)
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
    def test_global_scope_contains_full_known_manifest_and_placeholder_slots(self):
        targets=build_global_reapplication_targets(self.load("rules.index.v1.json"),self.load("manifestations.v1.json"))
        ids={x["target_id"] for x in targets}
        self.assertTrue({f"RG-{i:02d}" for i in range(135)}.issubset(ids))
        self.assertTrue({f"STATE-SLOT-{i:02d}" for i in range(1,9)}.issubset(ids))
        self.assertTrue({"CC","RO","INSTANCE-EXECUTOR","INSTANCE-OBSERVER","HABILIDADE","ENR","MRO","RE","CCRO-HORIZON-360"}.issubset(ids))
        self.assertTrue({f"RG-{i}" for i in range(135,139)}.issubset(ids))
        self.assertTrue({f"RG-{i}" for i in range(139,148)}.issubset(ids))
        self.assertEqual(len(targets),345)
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


    def test_external_manifest_adds_source_backed_targets_without_changing_internal_scope(self):
        external=self.load("soul-federation-targets.v1.json")
        internal=build_global_reapplication_targets(self.load("rules.index.v1.json"),self.load("manifestations.v1.json"))
        combined=build_global_reapplication_targets(self.load("rules.index.v1.json"),self.load("manifestations.v1.json"),external)
        self.assertEqual(len(internal),345)
        self.assertEqual(len(external["targets"]),65)
        self.assertEqual(len(combined),410)
        self.assertEqual(len({x["target_id"] for x in combined}),410)
        soul=next(x for x in combined if x["target_id"]=="SOUL-ORGANISM")
        self.assertEqual(soul["source_manifest_id"],external["manifest_id"])
        self.assertTrue(soul["source_refs"])

    def test_external_manifest_rejects_collisions_and_unknown_sources(self):
        external=self.load("soul-federation-targets.v1.json")
        collision=json.loads(json.dumps(external))
        collision["targets"][0]["target_id"]="CC"
        with self.assertRaisesRegex(ValueError,"EXTERNAL_TARGET_COLLIDES_WITH_GLOBAL_SCOPE"):
            build_global_reapplication_targets(self.load("rules.index.v1.json"),self.load("manifestations.v1.json"),collision)
        unknown=json.loads(json.dumps(external))
        unknown["targets"][0]["source_refs"]=["SOURCE-DOES-NOT-EXIST"]
        with self.assertRaisesRegex(ValueError,"EXTERNAL_TARGET_SOURCE_REF_UNKNOWN"):
            build_global_reapplication_targets(self.load("rules.index.v1.json"),self.load("manifestations.v1.json"),unknown)

    def test_cycle_enqueues_external_scope_without_claiming_execution(self):
        result=cycle("RG-109",DATA/"tocha.v1.json",DATA/"rules.index.v1.json",
            DATA/"engine-config.v1.json",DATA/"manifestations.v1.json",
            self.runtime,DATA/"rg109-demo.received.json",self.evidence,
            DATA/"soul-federation-targets.v1.json")
        self.assertFalse(result["cycle_executed"])
        self.assertEqual(result["external_target_count"],65)
        self.assertEqual(result["global_reapplication_target_count"],429)
        reapp=json.loads((self.runtime/"reapplications"/(result["global_reapplication_id"]+".json")).read_text(encoding="utf-8"))
        self.assertEqual(reapp["target_count"],429)
        self.assertEqual(reapp["external_manifests"][0]["manifest_id"],"SOUL-CCRO-FEDERATION-TARGETS-2026-12-22-v1")
        soul=next(x for x in reapp["targets"] if x["target_id"]=="SOUL-ORGANISM")
        self.assertTrue(soul["source_refs"])
        self.assertFalse(soul["cycle_executed"])
        self.assertEqual(soul["status"],"PENDENTE_DE_ENTRADA")


    def test_package_version_matches_engine_and_project_metadata(self):
        from ccro_cycle import __version__
        from ccro_cycle.engine_v2 import ENGINE_VERSION
        self.assertEqual(__version__, ENGINE_VERSION)
        project = (ROOT/"pyproject.toml").read_text(encoding="utf-8")
        self.assertIn(f'version = "{ENGINE_VERSION}"', project)


    def test_external_manifest_rejects_stale_counts_and_unverifiable_source_identity(self):
        external=self.load("soul-federation-targets.v1.json")
        stale=json.loads(json.dumps(external))
        stale["target_count"]-=1
        with self.assertRaisesRegex(ValueError,"EXTERNAL_MANIFEST_TARGET_COUNT_MISMATCH"):
            build_global_reapplication_targets(self.load("rules.index.v1.json"),self.load("manifestations.v1.json"),stale)
        invalid=json.loads(json.dumps(external))
        invalid["source_registry"][0]["blob_sha"]="not-a-git-blob-sha"
        with self.assertRaisesRegex(ValueError,"EXTERNAL_SOURCE_BLOB_SHA_INVALID"):
            build_global_reapplication_targets(self.load("rules.index.v1.json"),self.load("manifestations.v1.json"),invalid)

if __name__=="__main__": unittest.main()
