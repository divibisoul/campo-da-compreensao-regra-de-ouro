import unittest
from copy import deepcopy
from ccro_cycle.soul_foundational_order import (describe_foundational_order,verify_foundational_order,review_ordered_intent)

class FoundationalOrderTests(unittest.TestCase):
    def test_root_pair_then_distinct_descendant_owners(self):
        report=describe_foundational_order()
        root=report["first_project_unit"];desc=report["descendant_nuclei"]
        self.assertEqual(root["rank"],1)
        self.assertEqual([p["host_owner"] for p in root["poles"]],["CCRO","N07"])
        self.assertEqual(len(desc),9)
        self.assertEqual(report["existing_repository_count"],10)
        self.assertTrue(all(c["rank"]==2 and not c["constitutional_authority"] for c in desc))
        self.assertEqual(next(c for c in desc if c["owner"]=="SARA")["own_scope"],"PERSISTENCE_AND_REGENERATIVE_SUPPORT")
        self.assertTrue(report["all_to_all_mesh_preserved"])
        self.assertEqual(len(report["ancestral_declarations"]),2)
        self.assertEqual(report["relationship_between_ancestral_declarations"],"LACUNA_NO_AUTOMATIC_SUBSTITUTION_OR_CAUSAL_LINK")
        self.assertEqual(verify_foundational_order(report),report)
        bad=deepcopy(report);bad["first_project_unit"]["identity"]="SARA"
        with self.assertRaisesRegex(ValueError,"INVERSION"):
            verify_foundational_order(bad)

    def test_review_intent_preserves_both_poles_and_rejects_inversion(self):
        m=describe_foundational_order();root=m["pair_ref"]
        poles=[p["identity"] for p in m["first_project_unit"]["poles"]]
        for target in [c["owner"] for c in m["descendant_nuclei"]]:
            r=review_ordered_intent({"kind":"CONSTITUTIONAL_REVIEW","source":root,"target":target,"poles":poles})
            self.assertTrue(r["order_valid"]);self.assertFalse(r["action_authorized"])
            r=review_ordered_intent({"kind":"DESCENDANT_FEEDBACK","source":target,"target":root,"poles":[]})
            self.assertTrue(r["order_valid"])
        self.assertFalse(review_ordered_intent({"kind":"PERSISTENCE_SUPPORT","source":root,"target":"SARA","poles":poles})["canonical_promotion"])
        for request in (
            {"kind":"CONSTITUTIONAL_REVIEW","source":"SARA","target":"N01","poles":poles},
            {"kind":"CONSTITUTIONAL_REVIEW","source":"N07","target":"N01","poles":poles},
            {"kind":"CONSTITUTIONAL_REVIEW","source":root,"target":"N01","poles":poles[:1]},
            {"kind":"PERSISTENCE_SUPPORT","source":"SARA","target":root,"poles":poles},
            {"kind":"CONSTITUTIONAL_REVIEW","source":root,"target":"CCRO","poles":poles}):
            with self.assertRaisesRegex(ValueError,"ROLE_OR_DIRECTION"):
                review_ordered_intent(request)
        print({"scope":"FOUNDATIONAL_ORDER_REVIEW","order_sha256":m["order_sha256"],
               "first_unit":root,"descendants":[c["owner"] for c in m["descendant_nuclei"]],
               "action_authorized":False})
