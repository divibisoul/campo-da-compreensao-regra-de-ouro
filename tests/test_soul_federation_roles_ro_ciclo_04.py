import json
import unittest
from pathlib import Path


class SoulFederatedRolesROCycle04Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        root = Path(__file__).resolve().parents[1]
        path = root / "data" / "soul-federated-roles.ro-ciclo-04.v1.json"
        cls.manifest = json.loads(path.read_text(encoding="utf-8"))
        cls.repos = {item["id"]: item for item in cls.manifest["repositories"]}

    def test_ten_repositories_are_accounted_for(self):
        self.assertEqual(self.manifest["repository_count"], 10)
        self.assertEqual(len(self.repos), 10)

    def test_only_seven_native_nuclei_are_active(self):
        self.assertEqual(
            self.manifest["active_nuclei"],
            ["N01", "N02", "N03", "N04", "N05", "N06", "N07"],
        )
        self.assertEqual(self.manifest["active_nucleus_count"], 7)

    def test_ccro_is_governance_not_mesh_peer(self):
        ccro = self.repos["CCRO"]
        self.assertFalse(ccro["active_nucleus"])
        self.assertFalse(ccro["mesh_peer"])
        self.assertFalse(self.manifest["invariants"]["ccro_is_mesh_peer"])

    def test_sara_is_transversal_not_an_eighth_nucleus(self):
        sara = self.repos["SARA"]
        self.assertFalse(sara["active_nucleus"])
        self.assertFalse(sara["mesh_peer"])
        self.assertFalse(self.manifest["invariants"]["sara_is_n08"])

    def test_jev_remains_external_and_outside_active_mesh(self):
        jev = self.repos["JEV"]
        self.assertFalse(jev["active_nucleus"])
        self.assertFalse(jev["mesh_peer"])
        self.assertNotIn("JEV", self.manifest["active_nuclei"])
        self.assertNotIn("JEV", self.manifest["mesh_peer_set"])

    def test_native_ownership_is_preserved(self):
        self.assertTrue(self.manifest["invariants"]["native_capability_ownership"])
        for nucleus in self.manifest["active_nuclei"]:
            self.assertTrue(self.repos[nucleus]["active_nucleus"])
            self.assertTrue(self.repos[nucleus]["mesh_peer"])

    def test_no_fake_global_execution_or_installation_claim(self):
        self.assertFalse(self.manifest["cycle_executed"])
        self.assertFalse(self.manifest["global_installation_verified"])


if __name__ == "__main__":
    unittest.main()
