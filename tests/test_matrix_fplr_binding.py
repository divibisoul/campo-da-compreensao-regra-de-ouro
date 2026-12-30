"""Contract regressions for the real matrix/graph binding."""
from copy import deepcopy
import unittest

from ccro_cycle.genealogy_graph import load_genealogy_graph
from ccro_cycle.matrix_27 import load_27_position_matrix, validate_27_position_matrix


class MatrixFPLRBindingTests(unittest.TestCase):
    def setUp(self):
        self.matrix = load_27_position_matrix()
        self.graph = load_genealogy_graph()

    def test_real_canonical_resource_requires_both_chains(self):
        result = validate_27_position_matrix(self.matrix, genealogy=self.graph)
        self.assertTrue(result["valid"], result["findings"])
        self.assertEqual(result["fplr_binding"]["verified_chain_count"], 2)

    def test_removing_precise_genealogical_edge_blocks_intact_matrix(self):
        graph = deepcopy(self.graph)
        graph["edges"] = [edge for edge in graph["edges"]
                          if edge["id"] != "E-LRO5-P4"]
        result = validate_27_position_matrix(self.matrix, genealogy=graph)
        self.assertFalse(result["valid"])
        self.assertIn("MATRIX_FPLR_CHAIN_INVALID", {x["code"] for x in result["findings"]})

    def test_blocked_evidence_edge_cannot_authorize_structural_acceptance(self):
        graph = deepcopy(self.graph)
        next(edge for edge in graph["edges"] if edge["id"] == "E-CCRO-UE-L1-P1")["status"] = "BLOCKED_SOURCE"
        result = validate_27_position_matrix(self.matrix, genealogy=graph)
        self.assertFalse(result["valid"])
        self.assertIn("MATRIX_FPLR_CHAIN_INVALID", {x["code"] for x in result["findings"]})

    def test_missing_mechanism_blocks_independent_matrix(self):
        graph = deepcopy(self.graph)
        graph["nodes"] = [node for node in graph["nodes"]
                          if node["id"] != "MECH-MATRIX-FPLR-PREFLIGHT-20261229"]
        result = validate_27_position_matrix(self.matrix, genealogy=graph)
        self.assertFalse(result["valid"])
        self.assertIn("MATRIX_FPLR_MECHANISM_MISSING", {x["code"] for x in result["findings"]})

    def test_error_when_graph_is_malformed(self):
        result = validate_27_position_matrix(self.matrix, genealogy={"nodes": [{}], "edges": None})
        self.assertFalse(result["valid"])
        self.assertIn("MATRIX_FPLR_GRAPH_INVALID", {x["code"] for x in result["findings"]})

    def test_malformed_provenance_or_state_does_not_raise_or_pass(self):
        for field, value in (("status", {"bad": "value"}), ("provenance_refs", "not-a-list")):
            with self.subTest(field=field):
                graph = deepcopy(self.graph)
                next(node for node in graph["nodes"] if node["id"] == "F_ro-4")[field] = value
                result = validate_27_position_matrix(self.matrix, genealogy=graph)
                self.assertFalse(result["valid"])

    def test_real_engine_blocks_when_installed_graph_loses_chain(self):
        """Run the real engine in an isolated filesystem; do not mock a validator result."""
        from pathlib import Path
        import os
        import json
        import shutil
        import subprocess
        import sys
        import tempfile

        root = Path(__file__).resolve().parents[1]
        name = "ccro-prompt-v4-candidate-genealogy.v1.json"
        graph = deepcopy(self.graph)
        graph["edges"] = [edge for edge in graph["edges"] if edge["id"] != "E-LRO5-P4"]
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            shutil.copytree(root/"src"/"ccro_cycle", target/"src"/"ccro_cycle",
                            ignore=shutil.ignore_patterns("__pycache__"))
            # The relational-core preflight verifies existing pinned source
            # artifacts; preserve all source files, not only the matrix input.
            for directory in ("data", "docs", "tests", "schemas", "records"):
                shutil.copytree(root/directory, target/directory,
                                ignore=shutil.ignore_patterns("__pycache__"))
            for path in (target/"src"/"ccro_cycle"/"data"/name, target/"data"/name):
                path.write_text(json.dumps(graph), encoding="utf-8")
            # Actual engine, actual mutated files; both mirrors identical.
            code = """import json
from pathlib import Path
from ccro_cycle.engine_v2 import cycle
d=Path('data')
r=cycle('RG-109',d/'tocha.v1.json',d/'rules.index.v1.json',d/'engine-config.v1.json',d/'manifestations.v1.json',Path('runtime'),d/'rg109-demo.received.json',Path('.'),require_cumulative_governance=True)
print(json.dumps(r))
"""
            run = subprocess.run([sys.executable, "-c", code], cwd=target,
                                 env={**os.environ, "PYTHONPATH":str(target/"src")},
                                 capture_output=True, text=True, check=True)
            result = json.loads(run.stdout)
            self.assertEqual(result["status"], "BLOCKED_CUMULATIVE_GOVERNANCE_PREFLIGHT", result.get("findings"))
            self.assertFalse(result["cycle_executed"])
            self.assertFalse((target/"runtime").exists())
            findings = result["cumulative_governance_preflight"]["artifacts"]["matrix"]["validation"]["findings"]
            self.assertIn("MATRIX_FPLR_CHAIN_INVALID", {item["code"] for item in findings})

    def test_previous_published_genealogy_is_preserved(self):
        import hashlib
        import json
        def digest(value):
            return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()).hexdigest()
        for key, count, expected in (
            ('nodes', 404, '3d643731f419ca36e2d69dd5c72a76a99aa76ac171f2f9c34fc1cdacff30c0ac'),
            ('edges', 1093, 'ec3bd86147bd2333d6e260ddd8a8c31b12beb49075b2727ca4d210cbe042afb3'),
            ('layers', 19, 'c4f25faacab6703aa5b4c7c0ac5111496bcf5633ba67c2c1b114d8e30fd87d8e'),
            ('source_refs', 25, 'd73fbf62c2013ad8e1cd38ca0630879b44ce2635b8a1f38fdc86aaf63c2ed563'),
        ):
            with self.subTest(key=key):
                self.assertEqual(digest(self.graph[key][:count]), expected)
