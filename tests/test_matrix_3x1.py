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


class ReturnTests(unittest.TestCase):
    def setUp(self):
        case = DirectionTests()
        case.setUp()
        self.data = dict(**case.kw,gamma=case.g,capabilities={"pessoa":[],"madeira":["madeira"]},
                         receipts=[],sources={})

    def add(self,phase,direction):
        from hashlib import sha256
        from ccro_cycle.review_return import DIMENSIONS
        from ccro_cycle.directional_v4 import revisit
        head = revisit(**self.data)["return"]["head"]
        effects = {}
        n = len(self.data["receipts"])
        for owner in self.data["capabilities"]:
            state = {d:owner for d in DIMENSIONS}
            effect = dict(before=dict(state,function=str(n)),
                          after=dict(state,function=str(n+1)))
            binding = dict(prior=head,phase=phase,direction=direction,owner=owner,**effect)
            raw = json.dumps(binding,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()
            ref = sha256(raw).hexdigest()
            self.data["sources"][ref] = raw
            effects[owner] = dict(**effect,source=ref)
        self.data["receipts"].append(dict(prior=head,phase=phase,direction=direction,effects=effects))

    def test_ordered_returns(self):
        from ccro_cycle.review_return import PHASES,DIRECTIONS
        from ccro_cycle.directional_v4 import revisit
        for p in PHASES:
            for d in DIRECTIONS:
                self.add(p,d)
        r = revisit(**self.data)["return"]
        self.assertEqual(r["pending"],[])
        self.assertFalse(r["canonical_promotion"])
        self.assertEqual(r["learning_status"],"BLOCKED")
        self.assertEqual(len({x["head"] for x in r["history"]}),30)
        self.assertFalse(r["history"][0]["preserved"]["pessoa"]["function"])
        self.data["receipts"].append({})
        with self.assertRaisesRegex(ValueError,"RETURN_BUDGET"):
            revisit(**self.data)

    def test_partial_and_conflict(self):
        import sqlite3
        from ccro_cycle.directional_v4 import revisit
        db = sqlite3.connect(":memory:")
        self.add("B-Sr","subida")
        root = self.data["receipts"][0]["prior"]
        first = revisit(db=db,expected=root,**self.data)["return"]
        self.assertEqual(len(first["pending"]),29)
        self.add("B-Sr","descida")
        with self.assertRaisesRegex(ValueError,"RETURN_CONFLICT"):
            revisit(db=db,expected=root,**self.data)
        revisit(db=db,expected=first["head"],**self.data)
        self.data["receipts"][1]["effects"]["madeira"]["before"]["function"]="new"
        with self.assertRaisesRegex(ValueError,"RETURN_CONTINUITY"):
            revisit(**self.data)
        self.assertEqual(db.execute("select count(*) from ro30_returns_v1").fetchone()[0],2)
        db.close()

    def test_bad_receipts(self):
        from ccro_cycle.directional_v4 import revisit
        self.add("B-Sr","subida")
        self.add("B-Sr","subida")
        with self.assertRaisesRegex(ValueError,"RETURN_ORDER"):
            revisit(**self.data)
        self.data["receipts"].pop()
        e = self.data["receipts"][0]["effects"]
        e["madeira"]["source"]=e["pessoa"]["source"]
        with self.assertRaisesRegex(ValueError,"RETURN_SOURCE"):
            revisit(**self.data)
        del e["madeira"]
        with self.assertRaisesRegex(ValueError,"RETURN_POLES"):
            revisit(**self.data)

    def test_context_and_windows(self):
        from ccro_cycle.review_return import windows
        from ccro_cycle.directional_v4 import revisit
        for x,a,b in ((.55,True,False),(.84,False,True),(.6,True,False),(.8,False,True)):
            self.assertEqual((windows(x)["by_coupling"],windows(x)["by_ratio"]),(a,b))
        self.data["capabilities"]={"pessoa":["madeira"],"madeira":[]}
        self.assertIn("MATERIAL_OWNER_UNSUPPORTED",revisit(**self.data)["return"]["reasons"])
        self.data["gamma"]["direction"]=[0,0,1,0,0]
        self.assertIn("REQUIRES_LIVING_CONTEXT",revisit(**self.data)["return"]["reasons"])

    def test_owner_binding_and_replay(self):
        import sqlite3
        from ccro_cycle.directional_v4 import revisit
        self.add("B-Sr","descida")
        e = self.data["receipts"][0]
        db = sqlite3.connect(":memory:")
        head = revisit(**self.data,db=db,expected=e["prior"])["return"]["head"]
        db.execute("UPDATE ro30_returns_v1 SET body='alterado'")
        db.commit()
        with self.assertRaisesRegex(ValueError,"RETURN_REWRITE"):
            revisit(**self.data,db=db,expected=head)
        db.close()
        a,b = e["effects"].values()
        a["source"],b["source"]=b["source"],a["source"]
        with self.assertRaisesRegex(ValueError,"RETURN_BINDING"):
            revisit(**self.data)


class SelfReviewTests(unittest.TestCase):
    def setUp(self):
        from ccro_cycle.review_return import FOCI, LENSES, PHASES
        case = ReturnTests()
        case.setUp()
        self.data = case.data
        self.ref = dict(source=self.data["anchor"],quote="sample origin")
        self.note = dict(id="r1",operation="ROxCC",focus={k:k for k in FOCI},
                         lenses={k:k for k in LENSES},modes={k:k for k in PHASES},
                         prior="sequential",revision="also simultaneous",
                         counterexample="a schedule is not an observed process",
                         reopen="new text",evidence=[self.ref])
        self.packet = dict(notes=[self.note],documents={self.ref["source"]:self.data["original"]})

    def test_simultaneity_does_not_consume_old_slots(self):
        from ccro_cycle.directional_v4 import revisit
        old = revisit(**self.data)
        fresh = revisit(**self.data,reflection=self.packet)
        overlay = fresh.pop("self_review")
        self.assertEqual(old,fresh)
        self.assertEqual(len(overlay["pending"]),9)
        self.assertEqual(len(old["return"]["pending"]),30)
        self.assertEqual(overlay["return_head"],old["return"]["head"])
        self.note["modes"].clear()
        self.assertEqual(len(overlay["notes"][0]["modes"]),3)

    def test_refuse_relabelling_or_missing_observer(self):
        from ccro_cycle.directional_v4 import revisit
        self.packet["notes"].append(dict(self.note,id="r2",operation="CCxCC"))
        with self.assertRaisesRegex(ValueError,"SELF_RELABEL"):
            revisit(**self.data,reflection=self.packet)
        del self.note["focus"]["observer"]
        with self.assertRaisesRegex(ValueError,"SELF_SCOPE"):
            revisit(**self.data,reflection=self.packet)

    def test_no_commit_for_unlocated_quote(self):
        import sqlite3
        from ccro_cycle.directional_v4 import revisit
        db=sqlite3.connect(":memory:")
        self.ref["quote"]="never present"
        with self.assertRaisesRegex(ValueError,"SELF_SOURCE"):
            revisit(**self.data,reflection=self.packet,db=db)
        self.assertEqual(db.execute("SELECT count(*) FROM sqlite_master").fetchone()[0],0)
        db.close()

    def test_no_automatic_authority(self):
        from ccro_cycle.review_return import self_review,OPERATIONS
        self.packet["notes"]=[dict(self.note,id=op,operation=op,revision="reading "+op)
                              for op in OPERATIONS]
        result=self_review(**self.packet,anchor=self.data["anchor"])
        self.assertEqual(result["pending"],[])
        self.assertFalse(result["canonical_promotion"] or result["training_authorized"])
        self.packet["documents"][self.data["anchor"]]=b"other"
        with self.assertRaisesRegex(ValueError,"SELF_ANCHOR"):
            self_review(**self.packet,anchor=self.data["anchor"])
