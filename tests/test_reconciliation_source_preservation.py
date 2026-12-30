"""Bounded local reconciliation: preserve source identities, pins and package parity."""
import hashlib
import json
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]
REQUIRED_PATHS=frozenset(['data/ccro-rule-family-inventory.v1.json', 'data/engine-config.v1.json', 'data/manifestations.v1.json', 'data/manifestations.v6.json', 'data/shiva-shakti-trimurti-tridevi.v1.json', 'data/soul-dual-triad-fabric.v1.json', 'docs/CCRO-19-ORGAN-SEMANTIC-AUDIT-2026-12-27.md', 'docs/CCRO-DOMAIN-REGISTRY-v1.0.md', 'docs/CCRO-FOUNDATION-GENEALOGY-2026-12-27.md', 'docs/CCRO-P3-GATES-AND-30-MODES-2026-12-28.md', 'docs/CCRO-RECURSIVE-MECHANISM-AUDIT-2026-12-27.md', 'docs/CCRO-RELACAO-POLARIDADE-RESSONANCIA-SINGULARIDADE-FRUTOS-2026-12-26.md', 'docs/MANIFESTATION-EVIDENCE-GATE.md', 'docs/SOUL-DUAL-TRIAD-FEDERATED-RELATIONAL-FABRIC-v1.md', 'docs/superpowers/plans/2026-12-27-mechanism-recursivity.md', 'schemas/ccro-foundation-genealogy.v1.schema.json', 'schemas/soul-dual-triad-fabric.v1.schema.json', 'src/ccro_cycle/__init__.py', 'src/ccro_cycle/engine_v2.py', 'src/ccro_cycle/horizon.py', 'src/ccro_cycle/manifestation.py', 'src/ccro_cycle/relational_core.py', 'tests/test_engine_v2.py', 'tests/test_generative_genealogy.py', 'tests/test_global_horizon_inventory.py', 'tests/test_horizon.py', 'tests/test_horizon_semantic_cycles.py', 'tests/test_manifestation_capability.py', 'tests/test_packaged_model.py', 'tests/test_relational_core.py'])

class ReconciliationPreservationTests(unittest.TestCase):
    def test_historical_source_identities_and_exact_blobs_remain(self):
        raw=(ROOT/"data/relational-core.v1.json").read_bytes()
        self.assertEqual(raw,(ROOT/"src/ccro_cycle/data/relational-core.v1.json").read_bytes())
        model=json.loads(raw)
        refs=model["source_refs"]
        paths=[r["path"] for r in refs]
        self.assertEqual(len(paths),len(set(paths)))
        self.assertTrue(REQUIRED_PATHS.issubset(paths))
        for ref in refs:
            content=(ROOT/ref["path"]).read_bytes()
            digest=hashlib.sha1(b"blob "+str(len(content)).encode()+b"\0"+content).hexdigest()
            self.assertEqual(digest,ref["git_blob_sha1"],ref["path"])
