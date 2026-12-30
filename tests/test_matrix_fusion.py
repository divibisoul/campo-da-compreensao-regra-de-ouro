import copy
import json
import unittest
from unittest.mock import patch
from tempfile import TemporaryDirectory
from pathlib import Path
from importlib.resources import files

from ccro_cycle.matrix_fusion import (
    load_matrix_fusion, validate_matrix_fusion, review_plan, record_review,
    revisit_ladder,
)
from ccro_cycle.matrix_27 import load_27_position_matrix
from ccro_cycle.engine_v2 import inspect_cumulative_governance, cycle
from ccro_cycle.rung_ladder import create_ladder, validate_ladder, TRIAD_RULE_ID

ROOT = Path(__file__).resolve().parents[1]

class MatrixFusionTests(unittest.TestCase):
    def setUp(self):
        self.fusion = load_matrix_fusion()

    def test_same_matrix_two_lenses_with_exact_coverage_and_no_proven_equivalence(self):
        result = validate_matrix_fusion(self.fusion)
        self.assertTrue(result["valid"], result["findings"])
        self.assertEqual(result["structural_count"],27)
        self.assertEqual(result["operational_count"],27)
        self.assertFalse(result["semantic_position_equivalence"])
        self.assertFalse(result["semantic_execution"])
        self.assertEqual(result["state"], "PROJETADO")
        self.assertEqual(self.fusion["matrix_id"],load_27_position_matrix()["matrix_id"])
        canonical = (ROOT/"data"/"ccro-matrix-fusion.v1.json").read_bytes()
        self.assertEqual(canonical,files("ccro_cycle.data").joinpath("ccro-matrix-fusion.v1.json").read_bytes())

    def test_false_equivalence_missing_pair_and_duplicate_rejected(self):
        for mutation in (
            lambda x: x["structural_cells"].__setitem__(1,x["structural_cells"][0]),
            lambda x: x["structural_cells"][0].__setitem__("operational_position",1),
            lambda x: x["structural_cells"][18].__setitem__("right","BRAHMA"),
            lambda x: x["operational_positions"].pop(),
            lambda x: x["audit_laws"].pop(),
            lambda x: x["nuclei"][0].pop("law"),
            lambda x: x.__setitem__("state","REAL"),
            lambda x: x["source"].__setitem__("message_id","unknown"),
        ):
            x=copy.deepcopy(self.fusion);mutation(x)
            self.assertFalse(validate_matrix_fusion(x)["valid"])

    def test_predecessor_fruit_variants_and_sources_preserved(self):
        old=load_27_position_matrix()
        for received, previous in zip(self.fusion["cross_fruits"],old["cross_fruits"]):
            self.assertEqual(received["legacy"],previous)
        changed=copy.deepcopy(self.fusion)
        changed["cross_fruits"][0]["legacy"]["poles"]=["fake","other"]
        self.assertFalse(validate_matrix_fusion(changed)["valid"])
        self.assertEqual(self.fusion["ladder"]["return_edge"],[27,"1_PRIME"])
        self.assertEqual(self.fusion["source"]["message_id"],"Sentinel_6625812ea46081918e1e1c78a95988e5")

    def test_plan_is_bounded_and_covers_all_laws_and_operators_on_every_position(self):
        plan=review_plan(self.fusion)
        self.assertEqual(len(plan["tasks"]),648)
        self.assertEqual(len({(x["lens"],x["position"],x["kind"],x["id"]) for x in plan["tasks"]}),648)
        self.assertEqual(sum(x["lens"]=="STRUCTURAL" for x in plan["tasks"]),324)
        self.assertEqual(sum(x["lens"]=="OPERATIONAL" for x in plan["tasks"]),324)
        self.assertFalse(plan["semantic_execution"])
        self.assertTrue(all(x["state"]=="NÃO DEMONSTRADO" for x in plan["tasks"]))

    def test_report_preserves_lacunas_and_rejects_arbitrary_real_promotion(self):
        plan=review_plan(self.fusion)
        supplied=[{**x,"state":"PROJETADO","reason":"fixture: assessment only"} for x in plan["tasks"]]
        result=record_review(plan,supplied)
        self.assertEqual(result["assessed_count"],648)
        self.assertFalse(result["semantic_execution"])
        self.assertEqual(result["real_count"],0)
        for bad in (supplied[:-1],supplied+[supplied[0]],[{**supplied[0],"state":"REAL","evidence_refs":["arbitrary"]},*supplied[1:]]):
            with self.assertRaises(ValueError):record_review(plan,bad)

    def test_received_definition_mutation_cannot_hide_behind_source_reference(self):
        changed=copy.deepcopy(self.fusion)
        changed["nuclei"][0]["foundation"]="text changed without a new version"
        self.assertIn("FUSION_RECORD_DIGEST_MISMATCH",{x["code"] for x in validate_matrix_fusion(changed)["findings"]})

    def test_corrupted_extension_blocks_cycle_before_runtime_write(self):
        corrupted=copy.deepcopy(self.fusion)
        corrupted["structural_cells"].pop()
        data=ROOT/"data"
        with TemporaryDirectory() as t, patch("ccro_cycle.matrix_fusion.load_matrix_fusion",return_value=corrupted):
            runtime=Path(t)/"runtime"
            result=cycle("RG-109",data/"tocha.v1.json",data/"rules.index.v1.json",data/"engine-config.v1.json",
                         data/"manifestations.v1.json",runtime,data/"rg109-demo.received.json",ROOT,
                         require_cumulative_governance=True)
            self.assertEqual(result["status"],"BLOCKED_CUMULATIVE_GOVERNANCE_PREFLIGHT")
            self.assertFalse(runtime.exists())
            self.assertFalse(result["cycle_executed"])

    def test_uses_existing_preflight(self):
        check=inspect_cumulative_governance()
        self.assertEqual(check["status"],"PASS")
        self.assertIn("fusion",check["artifacts"]["matrix"]["validation"])
        self.assertTrue(check["artifacts"]["matrix"]["validation"]["fusion"]["validation"]["valid"])

    def test_return_records_existing_rung_only_and_preserves_prior_history(self):
        app={"rule_id":TRIAD_RULE_ID,"principle":"p","foundation":"f","purpose":"p",
             "mechanism":"m","effect":"e","source_ref":"fixture","epistemic_status":"PROJETADO","application_status":"APPLIED"}
        ladder=create_ladder(source_id="fixture",source_text="fixture",provenance="fixture",first_rung_rule_applications=[{**app,"rule_id":rid} for rid in [TRIAD_RULE_ID,"NOU-RGO-CORE","RG-77","RG-109","RG-110","CCRO-MEMORY-REINTEGRATION-01","RG-127","RG-128","RG-129"]])
        # create_ladder includes additional mandatory definitions; use its returned base applications.
        old=copy.deepcopy(ladder)
        plan=review_plan(self.fusion)
        report=record_review(plan,[{**x,"state":"PROJETADO","reason":"fixture only"} for x in plan["tasks"]])
        result=revisit_ladder(ladder, report, cycle_id="FUSION-TEST-1", reasons={ladder["current_rung_id"]:"Review documented, runtime not proven"})
        self.assertEqual(ladder,old)
        self.assertEqual(result["current_rung_id"],old["current_rung_id"])
        self.assertEqual(result["known_rung_count"],old["known_rung_count"])
        self.assertEqual(result["rungs"][0]["layers"][:len(old["rungs"][0]["layers"])],old["rungs"][0]["layers"])
        self.assertEqual(validate_ladder(result),[])
        self.assertEqual(result["retroactive_cycles"][-1]["evidence_scope"],"ASSESSMENT_RECORD_ONLY")
        with self.assertRaises(ValueError):revisit_ladder(ladder,report,cycle_id="missing",reasons={})
