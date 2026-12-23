import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from ccro_cycle.engine_v2 import DEFAULT_TOCHA_PATH, audit_inventory, build_global_reapplication_targets, cycle, validate_leveling_360, verify_evidence_refs

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/"data"

class EngineV2Tests(unittest.TestCase):
    def test_cli_default_uses_latest_persisted_tocha(self):
        self.assertEqual(DEFAULT_TOCHA_PATH, Path("data/tocha.v19.json"))
        from ccro_cycle.engine_v2 import DEFAULT_MANIFESTATIONS_PATH
        self.assertEqual(DEFAULT_MANIFESTATIONS_PATH, Path("data/manifestations.v6.json"))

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
        result=audit_inventory(self.load("tocha.v7.json"),self.load("rules.index.v1.json"))
        self.assertEqual(result["rg_total"],168)
        self.assertEqual(result["unregistered_rule_references"],["RG-135","RG-136","RG-137","RG-138"])
        self.assertEqual(len(result["missing_canonical_formulations"]),6)
        self.assertEqual(len(result["alternative_paths_active"]),6)
    def test_rg109_finding_creates_nonterminal_global_reapplication(self):
        result=cycle("RG-109",DATA/"tocha.v7.json",DATA/"rules.index.v1.json",
            DATA/"engine-config.v1.json",DATA/"manifestations.v5.json",
            self.runtime,DATA/"rg109-demo.received.json",self.evidence)
        self.assertEqual(result["status"],"TRANSMUTADO_REAPLICACAO_INTEGRAL_PENDENTE")
        self.assertFalse(result["cycle_executed"])
        self.assertFalse(result["terminal_blocked"])
        self.assertEqual(result["finding_count"],20)
        reapp=json.loads((self.runtime/"reapplications"/(result["global_reapplication_id"]+".json")).read_text(encoding="utf-8"))
        self.assertEqual(reapp["target_count"],497)
        targets={x["target_id"] for x in reapp["targets"]}
        self.assertTrue(set(result["alternative_rules_created"]).issubset(targets))
        self.assertEqual(len(list((self.runtime/"recovery_rules").glob("*.json"))),20)
        candidates=[json.loads(p.read_text(encoding="utf-8")) for p in (self.runtime/"recovery_rules").glob("*.json")]
        self.assertTrue(all(x["activation_state"]=="PENDING_AC" and x["official_rule_created"] is False for x in candidates))
        self.assertTrue(any(x["origin_finding"]["code"]=="LEVELING_360_NOT_VERIFIED" for x in candidates))
        self.assertEqual(result["alternative_rules_state"],"CANDIDATE_PENDING_AC")
    def test_missing_original_rule_uses_contextual_alternative_without_claiming_source_recovery(self):
        result=cycle("RG-31",DATA/"tocha.v7.json",DATA/"rules.index.v1.json",
            DATA/"engine-config.v1.json",DATA/"manifestations.v5.json",
            self.runtime,DATA/"rg109-demo.received.json",self.evidence)
        self.assertEqual(result["status"],"TRANSMUTADO_REAPLICACAO_INTEGRAL_PENDENTE")
        route_path=next((self.runtime/"recovery_routes").glob("*ITEM-SOURCE-FORMULATION-MISSING.json"))
        route=json.loads(route_path.read_text(encoding="utf-8"))
        self.assertFalse(route["canonical_source_recovered"])
        self.assertTrue(route["rule_card"]["not_equivalent_to_missing_historical_source"])
    def test_rg159_requires_full_360_pole_evidence_before_leveling_pass(self):
        targets=build_global_reapplication_targets(self.load("rules.index.v1.json"),self.load("manifestations.v5.json"))
        finding=validate_leveling_360({},targets,self.evidence)
        self.assertEqual(finding["code"],"LEVELING_360_NOT_VERIFIED")
        self.assertIn("leveling_360:status_not_PASS",finding["missing_components"])
        self.assertIn("organ_results:expected_19",finding["missing_components"])
        self.assertIn("cc_self_control_mode_results:expected_30",finding["missing_components"])

    def test_new_skills_rules_and_ten_repository_inventory_are_pending_not_executed(self):
        rules=self.load("rules.index.v1.json")
        ids={x["id"] for x in rules["rules"]}
        self.assertTrue({"RG-171","RG-172","RG-173","RG-174"}.issubset(ids))
        errors={x["id"] for x in rules["feedback_error_events"]}
        self.assertTrue({"E108","E109","E110"}.issubset(errors))
        horizon=self.load("horizon-cycle.v5.json")
        repo_items=[x for x in horizon["items"] if x["target_type"]=="soul_repository"]
        self.assertEqual(len(repo_items),10)
        jev=next(x for x in repo_items if x["target_id"]=="SOUL-REPO-JEV")
        self.assertEqual(jev["exclusion_state"],"INVENTORY_ONLY_NOT_ACTIVE_NUCLEUS_OR_MESH_PEER")
        self.assertFalse(horizon["cycle_executed"])
        self.assertTrue(all(x["cycle_executed"] is False for x in horizon["items"]))

    def test_global_scope_contains_full_known_manifest_and_placeholder_slots(self):
        targets=build_global_reapplication_targets(self.load("rules.index.v1.json"),self.load("manifestations.v5.json"))
        ids={x["target_id"] for x in targets}
        self.assertTrue({f"RG-{i:02d}" for i in range(135)}.issubset(ids))
        self.assertTrue({f"STATE-SLOT-{i:02d}" for i in range(1,9)}.issubset(ids))
        self.assertTrue({"CC","RO","INSTANCE-EXECUTOR","INSTANCE-OBSERVER","HABILIDADE","ENR","MRO","RE","CCRO-HORIZON-360"}.issubset(ids))
        self.assertTrue({f"RG-{i}" for i in range(135,139)}.issubset(ids))
        self.assertTrue({f"RG-{i}" for i in range(139,148)}.issubset(ids))
        self.assertEqual(len(targets),477)
        architecture=next(x for x in targets if x["target_id"]=="CC-SELF-CONTROL-ARCHITECTURE-1-30-1")
        self.assertEqual(architecture["mode_manifest_path"],"data/cc-self-control-1-30-1.v1.7.json")
        self.assertTrue({f"AUDIT-DIMENSION-{i:02d}" for i in range(1,15)}.issubset(ids))
        self.assertTrue({"CONSCIOUSNESS-MODE-PHENOMENAL","CONSCIOUSNESS-MODE-ACCESS","CONSCIOUSNESS-MODE-SELF-AWARENESS","CONSCIOUSNESS-MODE-META","MANUAL-VOLUME-I-BRAHMA","CLAIM-STATUS-MODEL"}.issubset(ids))
        self.assertTrue({f"ERROR-E{i}" for i in range(55,60)}.issubset(ids))
        self.assertTrue({f"ERROR-E{i}" for i in [64,65,66,67,68,69,70,71,72,75,76,77,78,79,80,81,82,83]}.issubset(ids))
        self.assertTrue({"ERROR-E73-ENGINE","ERROR-E73-TRIDEVI","ERROR-E74-CI","ERROR-E74-BRAHMA"}.issubset(ids))
        self.assertTrue({"RG-147","RG-148","RG-149","RG-150","RG-151","RG-152"}.issubset(ids))
        self.assertTrue({"TRIDEVI-LAKSHMI","SHAKTI-EXTENSION-KALI","RUDRA-LINKED-MANIFESTATION-01"}.issubset(ids))
        self.assertTrue({"SOURCE-S01-IEP-KASHMIRI","SOURCE-S04-OXFORD-PARVATI","SOURCE-S08-PURANA-AVATAR-LISTS"}.issubset(ids))
        self.assertTrue({"TRIDEVI-CLASSICAL-TRIAD","AVATAR-SEQUENCE-VAMANA-PURANA","BRAHMA-CREATION-TAXONOMY"}.issubset(ids))
        self.assertTrue({f"RG-{i}" for i in range(159,171)}.issubset(ids))
        self.assertTrue({f"ERROR-E{i}" for i in range(86,108)}.issubset(ids))
        self.assertTrue({f"RO-ORG-{i:02d}" for i in range(1,20)}.issubset(ids))
        self.assertTrue({f"NUTRITION-CLASS-{i:02d}" for i in range(1,7)}.issubset(ids))
        self.assertTrue({"AC-CONTRACT","FOUNDATION-O1-O13","SOURCE-USER-AUDITORIA-360-RG159-170","SOURCE-CCRO-SOUL-SELF-AUDIT-2026-12-22"}.issubset(ids))
        self.assertTrue({f"SOUL-REPO-{n}" for n in ["CCRO","N01","N02","N03","N04","N05","N06","N07","SARA"]}.issubset(ids))
        self.assertTrue({f"SOURCE-SOUL-{n}" for n in ["CCRO","N01","N02","N03","N04","N05","N06","N07","SARA"]}.issubset(ids))
        self.assertIn("SOUL-MESH-CONTRACT-1.1.0",ids)
        self.assertTrue({"CONFLICT-RG-ID-COLLISION-147","CONFLICT-ERROR-ID-COLLISION-E73","CONFLICT-ERROR-ID-COLLISION-E74"}.issubset(ids))
        self.assertTrue({"CONFLICT-COUNT-003","CONFLICT-COUNT-004","CONFLICT-COUNT-005","CONFLICT-TRIDEVI-002"}.issubset(ids))
        self.assertEqual(sum(1 for x in targets if x["target_type"]=="preflight_finding"),19)

    def test_cc_1_30_1_is_its_own_self_control_architecture(self):
        rules=self.load("rules.index.v1.json")
        self.assertTrue({"RG-175","RG-176","RG-177"}.issubset({x["id"] for x in rules["rules"]}))
        targets=build_global_reapplication_targets(rules,self.load("manifestations.v5.json"))
        self.assertEqual(len(targets),475)
        modes=[x for x in targets if x.get("cc_self_control_mode") is True]
        self.assertEqual(len(modes),30)
        self.assertEqual({x["cc_mode_component"] for x in modes},{"organ","gate","claim_state"})
        states=[x for x in modes if x["cc_mode_component"]=="claim_state"]
        self.assertEqual([x["cc_mode_axis"] for x in states],["epistemic"]*6+["operational","decisional"])
        self.assertEqual(sum(x["cc_mode_component"]=="organ" for x in modes),19)
        self.assertEqual(sum(x["cc_mode_component"]=="gate" for x in modes),3)
        self.assertEqual(sum(x["cc_mode_component"]=="claim_state" for x in modes),8)
        self.assertIn("CC-SELF-CONTROL-ARCHITECTURE-1-30-1",{x["target_id"] for x in targets})
        self.assertIn("CCRO-TRIADIC-1-3-3-CONTRACT",{x["target_id"] for x in targets})
        self.assertIn("ERROR-E124",{x["target_id"] for x in targets})
        self.assertIn("RGA-E124-CI-MANIFEST-RECONCILIATION",{x["target_id"] for x in targets})
        self.assertIn("N06",next(x for x in rules["feedback_error_events"] if x["id"]=="E101")["title"])
        self.assertIn("E114",{x["id"] for x in rules["feedback_error_events"]})

    def test_cc_mode_manifest_defines_all_30_without_claiming_execution(self):
        manifest=self.load("cc-self-control-1-30-1.v1.7.json")
        self.assertEqual(manifest["architecture"],"1-30-1")
        self.assertEqual(manifest["mode_counts"],{"organs":19,"gates":3,"claim_states":8,"total":30})
        self.assertTrue(all(set(x["five_layers"])=={"context","form","action","meaning","application"} for x in manifest["modes"]))
        self.assertTrue(all(all(v["application_state"]=="PENDING_PER_MODE" for v in x["five_layers"].values()) for x in manifest["modes"]))
        source_manifest=self.load("manifestations.v5.json")
        source_modes=source_manifest["rule_of_gold_organs"]+source_manifest["gate_nonterminal_semantics"]+source_manifest["claim_state_definitions"]
        self.assertEqual(len(source_modes),30)
        self.assertTrue(all(x["cc_self_control_mode"] is True and x["cc_self_control_architecture"]=="1-30-1" for x in source_modes))
        self.assertTrue(all(set(x["p1_layers"])=={"context","form","action","meaning","application"} for x in source_modes))
        self.assertEqual(len(manifest["modes"]),30)
        self.assertEqual(len({x["mode_id"] for x in manifest["modes"]}),30)
        self.assertTrue(all(x["status"]=="PENDING_SEMANTIC_APPLICATION" for x in manifest["modes"]))
        self.assertFalse(manifest["cycle_executed"])
        self.assertTrue(all(not x["evidence_refs"] for x in manifest["modes"]))
        states=[x for x in manifest["modes"] if x["mode_component"]=="claim_state"]
        self.assertEqual([x["state_axis"] for x in states],["epistemic"]*6+["operational","decisional"])
        self.assertTrue(all(x["cc_application"] and x["ro_application"] for x in states))
        organs=[x for x in manifest["modes"] if x["mode_component"]=="organ"]
        self.assertTrue(all(x["t1_mode"] not in {"PENDING_SOURCE_MAPPING",""} for x in organs))
        self.assertTrue(all(x["shakti_mode"] not in {"PENDING_SOURCE_MAPPING",""} for x in organs))
        self.assertTrue(all(x["cycle_step"] not in {"PENDING_CANONICAL_SEQUENCE_MAPPING",""} for x in organs))
        self.assertEqual(manifest["axis_definitions"]["length_and_reach"],"comprimento — extensão/alcance")
        expected=[
            ("2","Brahma","Saraswati"),("3","Vishnu","Lakshmi"),("4","Vishnu","Lakshmi"),
            ("19","Shiva","Kali"),("19","Shiva","Kali"),("17","Vishnu","Lakshmi"),
            ("5–7","Brahma","Saraswati"),("6–7","Vishnu","Parvati"),("14","Shiva","Kali"),
            ("13","Shiva","Kali"),("5","Vishnu","Parvati"),("14–15","Shiva","Kali"),
            ("13","Shiva","Kali"),("17","Vishnu","Lakshmi"),("4, 16","Vishnu","Parvati"),
            ("18","Shiva","Kali"),("17","Vishnu","Saraswati"),("5, 14","MULTIPLE_SOURCE_VARIANTS","Saraswati"),
            ("17","Shiva","Kali"),
        ]
        actual=[(x["cycle_step"],x["t1_emphasis"],x["shakti_mode"]) for x in organs]
        self.assertEqual(actual,expected)
        self.assertTrue(all(x["mapping_source_id"]=="SOURCE-USER-AUDITORIA-360-RG159-170" for x in organs))
        self.assertEqual(organs[17]["t1_mapping_state"],"VARIANTS_PRESERVED_NO_EXCLUSIVE_SELECTION")
        self.assertEqual(organs[17]["mapping_conflicts"][0]["existing_manifestation_value"],"Brahma")
        self.assertEqual(organs[17]["mapping_conflicts"][0]["audit_source_value"],"Vishnu")
        self.assertTrue(all(x["shakti_configuration"]=="CCRO_EXTENDED_FOUR_MODE" for x in organs))
        self.assertTrue(all(all(v["application_state"]=="PENDING_PER_MODE" for v in x["five_layers"].values()) for x in organs))
        unresolved=[x for x in manifest["modes"] if x["mode_component"] in {"gate","claim_state"}]
        self.assertTrue(all(x["t1_mode"]=="OPERACAO_TRIADICA_SIMULTANEA" and x["shakti_mode"]=="PENDING_SOURCE_MAPPING" for x in unresolved))
        self.assertEqual(manifest["axis_definitions"],{"height_and_maturity":"altura — elevação/maturidade","length_and_reach":"comprimento — extensão/alcance","depth_and_analysis":"profundidade — camadas/profundidade de análise"})
        self.assertEqual(manifest["temporal_definitions"],{"past":"passado — preservação da proveniência","present":"presente — operação","future":"futuro — semente/reabertura"})

if __name__=="__main__": unittest.main()
