"""Candidate definition expansion: preserve all identities, states and history."""
import hashlib
import json
from pathlib import Path
import unittest
from ccro_cycle.genealogy_graph import validate_genealogy_graph
ROOT=Path(__file__).resolve().parents[1]
def digest(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode()).hexdigest()
class ROOperationalExpansionTests(unittest.TestCase):
    def test_latest_predecessor_graph_prefix_is_immutable(self):
        graph = json.loads((ROOT/"data/ccro-prompt-v4-candidate-genealogy.v1.json").read_text())
        # PR #54 HEAD before reconciliation; includes the PR02 documentary evidence.
        for key, length, expected in (
            ("nodes", 376, "5ae745c22b6860e6260bfa543dc78ee157a06dbba537f285ca3636cde49d562b"),
            ("edges", 1050, "914ee979678bfe69fd78c1f3263c8cc4320246edc0821f472a865f58f6bf46c3"),
            ("layers", 17, "b5d363364496e7fd87dd80e786178d8c9d494f4e17d983471764af0d505f95fd"),
            ("source_refs", 23, "062ff206470552cd00d87011567559694639bd36e42c45f0fee5ee0351f5f83f"),
        ):
            with self.subTest(key=key):
                self.assertEqual(digest(graph[key][:length]), expected)

    def test_prefix_preserved_and_each_alias_has_one_noncanonical_expansion(self):
        graph=json.loads((ROOT/"data/ccro-prompt-v4-candidate-genealogy.v1.json").read_text())
        self.assertEqual(digest(graph["nodes"][:329]),"6419c82e4d6d3cf353e19e3f04b0a5e6807aae0fc4100196c449b80ef54cd51c")
        self.assertEqual(digest(graph["edges"][:616]),"3b06cf31a6b661af827b21596e4d756cf8656206e1c1e0cc4940c084a12cb7d9")
        self.assertEqual(digest(graph["layers"][:16]),"9043d7989f8bfcdab93e202572128654b660e3ede4f63c307b64206299e1ba03")
        aliases={n["id"]:n for n in graph["nodes"] if n["id"].startswith(("F_ro-","P_ro-","L_ro-","R_ro-"))}
        expansions=[n for n in graph["nodes"] if n["id"].startswith("RO-EXPANSION-20261229-")]
        self.assertEqual(len(expansions),25)
        self.assertEqual({n["source_record"]["original_record_id"] for n in expansions},set(aliases))
        for n in expansions:
            record=n["source_record"]
            origin=aliases[record["original_record_id"]]
            self.assertEqual(record["original_definition"],origin["label"])
            self.assertEqual(n["status"],"CANDIDATE")
            self.assertEqual(record["observed_fruit"],"NOT_OBSERVED")
            self.assertEqual(record["test_execution"],"NOT_RUN_FOR_THIS_SEMANTIC_EXPANSION")
            self.assertTrue(all(record[field] for field in ("expanded_definition","purpose","inputs","mechanism","outputs_or_expected_fruit","limitations_failure_modes","acceptance_tests_proposed","reopen_trigger","provenance")))
            self.assertTrue(any(e["source_id"]==n["id"] and e["target_id"]==origin["id"] and e["relation"]=="EXTENDS" and e["status"]=="PROPOSED" for e in graph["edges"]))
        self.assertEqual(aliases["R_ro-5"]["status"],"BLOCKED_SOURCE")
        self.assertTrue(validate_genealogy_graph(graph)["valid"])
