import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from importlib.resources import files
from ccro_cycle.engine_v2 import cycle, inspect_cumulative_governance
from ccro_cycle.genealogy_graph import load_genealogy_graph

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/"data"
class CumulativeGovernanceTests(unittest.TestCase):
    def execute(self, runtime, **kwargs):
        return cycle("RG-109",DATA/"tocha.v1.json",DATA/"rules.index.v1.json",
                     DATA/"engine-config.v1.json",DATA/"manifestations.v1.json",
                     runtime,DATA/"rg109-demo.received.json",runtime.parent,**kwargs)
    def test_package_is_mirror_not_second_authority(self):
        path="ccro-prompt-v4-candidate-genealogy.v1.json"
        self.assertEqual((DATA/path).read_bytes(), files("ccro_cycle.data").joinpath(path).read_bytes())
        self.assertEqual(load_genealogy_graph()["state"],"PROPOSED_NOT_CANONIZED")
    def test_enabled_cycle_records_both_candidate_artifacts_without_promotion(self):
        with tempfile.TemporaryDirectory() as temp:
            runtime=Path(temp)/"runtime"
            result=self.execute(runtime,require_cumulative_governance=True)
            check=result["cumulative_governance_preflight"]
            self.assertEqual(check["status"],"PASS")
            self.assertFalse(check["semantic_execution"])
            self.assertEqual(check["artifacts"]["matrix"]["validation"]["position_count"],27)
            self.assertIn("GAP-RO-GATE-1-2-UNIVERSES",check["artifacts"]["genealogy"]["unresolved_frontier"]["gap_ids"])
            self.assertFalse(result["cycle_executed"])
            stored=json.loads((runtime/"cycles"/(result["cycle_id"]+".json")).read_text())
            self.assertEqual(stored["cumulative_governance_preflight"],check)
    def test_invalid_preflight_blocks_affected_cycle_without_writes(self):
        with tempfile.TemporaryDirectory() as temp:
            runtime=Path(temp)/"runtime"
            with patch("ccro_cycle.genealogy_graph.validate_genealogy_graph",return_value={"valid":False,"findings":[]}):
                result=self.execute(runtime,require_cumulative_governance=True)
            self.assertEqual(result["status"],"BLOCKED_CUMULATIVE_GOVERNANCE_PREFLIGHT")
            self.assertFalse(result["cycle_executed"])
            self.assertFalse(runtime.exists())
    def test_existing_default_is_preserved(self):
        with tempfile.TemporaryDirectory() as temp:
            result=self.execute(Path(temp)/"runtime")
            self.assertNotIn("cumulative_governance_preflight",result)

    def test_matrix_corruption_blocks_affected_cycle(self):
        with tempfile.TemporaryDirectory() as temp:
            runtime = Path(temp)/"runtime"
            with patch("ccro_cycle.matrix_27.validate_27_position_matrix",
                       return_value={"valid": False, "findings": [{"code": "POSITION_CONNECTIONS_INVALID"}]}):
                result = self.execute(runtime, require_cumulative_governance=True)
            self.assertEqual(result["status"], "BLOCKED_CUMULATIVE_GOVERNANCE_PREFLIGHT")
            self.assertFalse(runtime.exists())
