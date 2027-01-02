import json
import unittest
from pathlib import Path
from ccro_cycle.matrix_3x1 import topology, audit, AXES, LABELS


class ThreeTests(unittest.TestCase):
    def setUp(self):
        self.graph=topology()
        self.all=set(self.graph)

    def test_ordered_axes_and_pairs(self):
        self.assertEqual(AXES,(("B","V","S"),("Sr","L","Sk")))
        self.assertEqual(LABELS,("B/Sr","V/L","S/Sk"))
        self.assertEqual(len(self.graph),27)
        for axis in AXES:
            for pole in axis:
                prev=()
                for face in axis:
                    key=face+"-em-"+pole
                    self.assertEqual(self.graph[key],prev)
                    prev=(key,)
        for label in LABELS:
            for a,b in zip(LABELS,LABELS[1:]):
                self.assertIn(label+"@"+a,self.graph[label+"@"+b])

    def test_each_omission_pauses_then_restarts(self):
        for scope in ["pole","pair","federation"]:
            complete=audit(self.all,scope=scope)
            self.assertEqual(complete["gamma"],[18,18])
            for node in self.graph:
                with self.subTest(scope=scope,node=node):
                    partial=audit(self.all-{node},scope=scope)
                    self.assertEqual(partial["state"],"PAUSED_CONFLICT")
                    self.assertEqual(partial["resume_at"],"B/Sr")
                    self.assertLess(partial["gamma"][0],18)
                    self.assertEqual(partial["missing"],[node])
                    self.assertEqual(audit(self.all,scope=scope),complete)
                    self.assertEqual(partial["cost"],sorted(set(partial["cost"]),reverse=True))
                    self.assertLessEqual(len(partial["cost"]),28)

    def test_unknown_or_duplicate_input(self):
        for value in [self.all|{"S-em-Sr"}, list(self.all)+["B-em-B"]]:
            with self.assertRaisesRegex(ValueError,"M3_UNKNOWN"):
                audit(value,scope="pair")
        self.assertEqual(audit(set(),scope="pair")["cost"],[27])

    def test_schema(self):
        import jsonschema
        s=json.loads((Path(__file__).parents[1]/"schemas/ro-ciclo-30.v2.schema.json").read_text())
        jsonschema.Draft202012Validator.check_schema(s)
        m=s["properties"]["matriz_3x1"]["properties"]
        self.assertEqual(len(m["registro_sandhi"]["required"]),9)
        self.assertEqual(set(m["matriz_1"]["required"]+m["matriz_2"]["required"]),self.all)


class AttributeGrowthTests(unittest.TestCase):
    def setUp(self):
        from ccro_cycle.sandhi_growth import seed, review
        from ccro_cycle.matrix_cycles import _digest
        self.groups = {o: seed(o, {k:o+k for k in "FPLR"})[o] for o in ("A","B","C")}
        self.evidence = {"p":"negative case", "g":"positive case"}
        self.base = _digest([self.groups, self.evidence])
        self.start = review(self.groups, self.evidence, [], anchor=self.base)
        self.event = {"id":"first", "from":"AF", "to":"BR", "direction":"descida",
                      "kind":"R", "attribute":"BR2", "definition":"check return",
                      "preventive":"p", "generative":"g", "prior":self.base}

    def test_every_direction_and_cross_class(self):
        from ccro_cycle.sandhi_growth import resume, DIRECTIONS
        for d in DIRECTIONS:
            for x in "FPLR":
                for y in "FPLR":
                    with self.subTest(d=d, x=x, y=y):
                        event = {**self.event,"direction":d,"from":"A"+x,"to":"B"+y}
                        r = resume(self.start,self.groups,self.evidence,[event],trusted_head=self.base)
                        self.assertEqual(r["reference_count"],13)
                        self.assertEqual(r["groups"]["B"]["R"],["BR","BR2"])
                        self.assertEqual(r["groups"]["C"],self.groups["C"])
                        self.assertEqual(r["pending_review"],["B"])
                        self.assertFalse(r["native_inheritance"] or r["canonical_promotion"])
        self.assertEqual(self.start["reference_count"],12)

    def test_revisit_without_rewriting(self):
        from ccro_cycle.sandhi_growth import resume
        r = resume(self.start,self.groups,self.evidence,[self.event],trusted_head=self.base)
        second = {**self.event,"id":"second","prior":r["head"],"direction":"subida",
                  "from":"BR2","to":"AF","attribute":"AF2","kind":"F"}
        s = resume(r,self.groups,self.evidence,[second],trusted_head=r["head"])
        self.assertEqual(s["groups"]["A"]["F"],["AF","AF2"])
        self.assertEqual(s["pending_review"],["A","B"])
        self.assertEqual(r["journal"],s["journal"][:1])
        for bad in (self.start, {**r,"pending_review":[]}):
            with self.assertRaises(ValueError):
                resume(bad,self.groups,self.evidence,[],trusted_head=r["head"])

    def test_no_empty_or_replaced_source(self):
        from ccro_cycle.sandhi_growth import resume, seed
        for field, value in (("kind",""),("direction",""),("prior","x"),("to","unknown"),
                             ("attribute","BR"),("preventive","g"),("definition"," "),
                             ("generative","absent")):
            with self.assertRaises(ValueError):
                resume(self.start,self.groups,self.evidence,[{**self.event,field:value}],
                       trusted_head=self.base)
        with self.assertRaises(ValueError):
            seed("A", {"F":"a","P":"b","L":"c"})

    def test_review_actual_catalogue(self):
        from ccro_cycle.sandhi_growth import catalogue_review
        r = catalogue_review()
        self.assertEqual((len(r["groups"]),r["reference_count"],r["ordered_questions"]),
                         (17,87,7569))
        self.assertEqual(len(r["source_gaps"]),8)
        self.assertEqual(sorted(sum(map(len,g.values())) for g in r["groups"].values()),
                         [4]*14+[9,11,11])

    def test_pause_preserves_findings_without_changing_coverage(self):
        from ccro_cycle.matrix_3x1 import review_growth
        from ccro_cycle.sandhi_growth import catalogue_review
        base = catalogue_review()["base"]
        event = {**self.event, "from":"01.01", "to":"02.04", "prior":base,
                 "attribute":"test-only", "preventive":"01.01","generative":"02.04"}
        kwargs = dict(scope="pair", events=[event], base=base)
        stopped = review_growth(set(), **kwargs)
        complete = review_growth(set(topology()), **kwargs)
        self.assertEqual(stopped["growth"],complete["growth"])
        self.assertEqual(len(stopped["pending_nodes"]),27)
        self.assertEqual(complete["pending_nodes"],[])
        self.assertEqual(complete["growth"]["reference_count"],88)
        self.assertFalse(complete["canonical_promotion"])


class OmniReviewTests(unittest.TestCase):
    def setUp(self):
        from hashlib import sha256
        from ccro_cycle.omni_review import examine
        raw = b"sample origin"
        anchor = sha256(raw).hexdigest()
        fields = {"A1":anchor,"A2":["A","B"],
                  "A3":{"stage":"B-Sr","mode":"abertura","phase":0},
                  "A4":{"partner":"B","gamma0":0}}
        self.kw = dict(fields=fields,classes={k:k for k in "FPLR"},original=raw,
                       anchor=anchor,minimum=.5,available=set(topology()),
                       evidence={k:k.encode() for k in "abcd"})
        self.e = dict(origin="case",pair=["A","B"],direction="dentro",gamma=.5,
                      prior=examine(events=[],**self.kw)["head"],
                      attributes=dict(V_prev="a",H_gen="b",R_Sandhi="c"))

    def test_axes_and_frontier(self):
        from ccro_cycle.omni_review import examine, reopen
        from ccro_cycle.sandhi_growth import DIRECTIONS
        self.assertEqual(len(set(DIRECTIONS)),10)
        for d in DIRECTIONS:
            ev = dict(self.e,direction=d)
            result = examine(events=[ev],**self.kw)
            self.assertEqual(result["candidate_count"],3)
            self.assertEqual(len(result["pending_directions"]),9)
            self.assertEqual(reopen(result,trusted_head=result["head"],events=[ev],**self.kw),result)
            self.assertFalse(result["canonical_promotion"])
        self.kw["available"] = set()
        ev["attributes"]["T_Jaco"]="d"
        result = examine(events=[ev],**self.kw)
        self.assertEqual(result["candidate_count"],4)
        self.assertEqual(result["coverage"]["state"],"PAUSED_CONFLICT")
        result["journal"][0]["event"]["direction"]="alterado"
        with self.assertRaises(ValueError):
            reopen(result,trusted_head=result["head"],events=[ev],**self.kw)

    def test_incomplete_or_unbound(self):
        from ccro_cycle.omni_review import examine
        for k in self.kw["fields"]:
            bad = {**self.kw["fields"]}
            del bad[k]
            with self.assertRaises(ValueError):
                examine(events=[],**{**self.kw,"fields":bad})
        for change in ({"gamma":True},{"gamma":float("nan")},{"gamma":.49},
                       {"attributes":{"V_prev":"a","H_gen":"b"}},
                       {"attributes":dict(self.e["attributes"],R_Sandhi="a")},
                       {"prior":"other"},{"pair":["B","A"]},{"gate":"PASS"}):
            with self.assertRaises(ValueError):
                examine(events=[dict(self.e,**change)],**self.kw)
        with self.assertRaises(ValueError):
            examine(events=[],**{**self.kw,"original":b"altered"})


class SituatedTests(unittest.TestCase):
    def setUp(self):
        case = OmniReviewTests()
        case.setUp()
        self.kw = case.kw
        self.ev = case.e
        self.sides = [dict(owner=o, nature="living",realm=realm, place="site",
                           time="observation",scale="individual",kind="case",degree="local",
                           fplr={k:o+k for k in "FPLR"},mechanism=o+"-mechanism",source=o+"-source")
                      for o,realm in (("A","animal"),("B","plant"))]
        self.kw["classes"] = self.sides[0]["fplr"]

    def test_context_changes_invalidate_prior_without_deleting_history(self):
        from ccro_cycle.omni_review import examine, reopen
        from ccro_cycle.domain_review import DIMENSIONS
        original = examine(events=[],profiles=self.sides,**self.kw)
        self.assertEqual(original["domain"]["comparison"],"ANALOGY_ONLY")
        self.assertEqual(len(original["domain"]["questions"]),2)
        self.assertFalse(original["domain"]["transfer_authorized"])
        legacy = examine(events=[],**self.kw)
        self.assertNotEqual(legacy["head"],original["head"])
        self.ev["prior"] = original["head"]
        result = examine(events=[self.ev],profiles=self.sides,**self.kw)
        self.assertEqual(reopen(result,trusted_head=result["head"],events=[self.ev],
                                profiles=self.sides,**self.kw),result)
        for field in (*DIMENSIONS,"source","mechanism"):
            with self.subTest(field=field):
                pair = [self.sides[0],{**self.sides[1],field:"new"}]
                with self.assertRaisesRegex(ValueError,"OMNI_ORDER"):
                    examine(events=[self.ev],profiles=pair,**self.kw)
        self.assertEqual(original["domain"]["profiles"],self.sides)

    def test_all_registered_rules_are_situated(self):
        from ccro_cycle.domain_review import bind, registry_rules
        rules = registry_rules()
        self.assertEqual(len(rules),8)
        for key,r in rules.items():
            with self.subTest(rule=key):
                refs = dict(F=r["foundation_ref"],P=r["principle_ref"],L=r["law_refs"][0],R=key)
                left = dict(self.sides[0],realm=r["scope"],fplr=refs,
                            mechanism=r["mechanism_refs"][0],nature="software")
                result = bind(["A","B"],[left,self.sides[1]],refs)
                self.assertEqual(result["known_rules"],[True,False])
                with self.assertRaisesRegex(ValueError,"DOMAIN_RULE_SCOPE"):
                    bind(["A","B"],[dict(left,realm="plant"),self.sides[1]],refs)

    def test_each_pole_required_and_same_realm_does_not_prove_transfer(self):
        from ccro_cycle.domain_review import bind
        refs = self.kw["classes"]
        right = dict(self.sides[1],realm="animal")
        self.assertFalse(bind(["A","B"],[self.sides[0],right],refs)["transfer_authorized"])
        for field in right:
            incomplete = right.copy()
            del incomplete[field]
            with self.assertRaises(ValueError):
                bind(["A","B"],[self.sides[0],incomplete],refs)
        with self.assertRaises(ValueError):
            bind(["A","B"],self.sides[::-1],refs)


class DirectionTests(unittest.TestCase):
    def setUp(self):
        case = SituatedTests()
        case.setUp()
        self.kw = case.kw
        self.kw.update(events=[],profiles=case.sides)
        self.kw["fields"]["A2"] = ["pessoa","madeira"]
        self.kw["fields"]["A4"]["partner"] = "madeira"
        case.sides[0].update(owner="pessoa")
        case.sides[1].update(owner="madeira",realm="material vegetal",nature="material")
        self.g = dict(magnitude=.85,direction=[1,0,0,0,0])

    def test_examples(self):
        from ccro_cycle.directional_v4 import classify
        for i,answer in enumerate([("escultura","arte_mineral",True),("mobília","doméstico",True),
                                   ("floresta","vegetal",True),("lenha → cinza","mineral",False)]):
            with self.subTest(i=i):
                g = dict(self.g,direction=[int(i==j) for j in range(5)])
                r = classify(gamma=g,**self.kw)
                self.assertEqual((r["fruto"],r["reino_fruto_emergente"],r["forma_preservada"]),answer)
                self.assertFalse(r["canonical_promotion"])
                self.assertIsNone(r["observed"])
                self.assertEqual(len(r["review"]["pending_directions"]),10)

    def test_limits(self):
        from ccro_cycle.directional_v4 import classify
        for v in ([2,0,0,0,0],[0]*5,[1],[True,0,0,0,0],[float("nan")]*5):
            with self.subTest(v=v), self.assertRaises(ValueError):
                classify(gamma=dict(self.g,direction=v),**self.kw)
        for v in ([-1,0,0,0,0],[0,0,0,0,1],[.5,.5,.5,.5,0]):
            with self.subTest(v=v):
                self.assertEqual(classify(gamma=dict(self.g,direction=v),**self.kw)["status"],"UNMAPPED")
        self.assertTrue(classify(gamma=.85,**self.kw)["_compat_mode"])
        self.kw["profiles"][1]["realm"]="plant"
        self.assertIsNone(classify(gamma=self.g,**self.kw)["fruto"])
        with self.assertRaises(ValueError):
            classify(gamma=self.g,**dict(self.kw,original=b"edited"))
