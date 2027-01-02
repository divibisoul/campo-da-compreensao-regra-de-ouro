"""Project constitutional ordering, distinct from transport and historical generation."""
from .matrix_cycles import _digest
from .matrix_learning_pair_review import describe_matrix_learning_pair
from .matrix_learning_ancestry import describe_declared_ancestry
from .capability_genealogy import load_capability_genealogy,validate_capability_genealogy

SOURCE="Sentinel_0f506db5128481919c873c2c866dba4b"
SCHEMA="ccro.soul.foundational-order@1.0.0"
OWNERS={"N01":"divibisoul/aeternum-core-29","N02":"divibisoul/Eternium-",
        "N03":"divibisoul/nexus-aeternum-fusion","N04":"divibisoul/nextjs-ai-chatbots",
        "N05":"divibisoul/nextjs-ai-chatbot","N06":"divibisoul/nextjs-ai-chatbot-2000",
        "N07":"divibisoul/Orquestrador-","SARA":"divibisoul/SARA","JEV":"divibisoul/jev-api"}
ROOT_DUTIES=("Preservar constituição e identidade dos dois polos",
             "Investigar proveniência e herança de cada novo F/P/L/R e atributo",
             "Examinar e retroalimentar manifestações de todos os descendentes",
             "Garantir compatibilidade, limites e possibilidade de reversão",
             "Não confundir observação com efeito ou autorização",
             "Reabrir as próprias regras e responder pelas relações do todo")


def describe_foundational_order():
    pair=describe_matrix_learning_pair()
    decl=describe_declared_ancestry()
    catalog=load_capability_genealogy()
    if not validate_capability_genealogy(catalog)["valid"]:
        raise ValueError("SOUL_ORDER_CATALOG_DRIFT")
    refs=catalog["refs"]
    if {r["repo"] for r in refs.values()}!=set(OWNERS.values()):
        raise ValueError("SOUL_ORDER_OWNER_COVERAGE")
    root=pair["pair_ref"]
    poles=[{"identity":p["identity"],"host_owner":p["owner"],
            "role_context":p["role_context"],"attribute_predecessor_sha256":p["attribute_predecessor_sha256"]}
           for p in pair["participants"]]
    children=[]
    for owner,repo in OWNERS.items():
        caps=[x["id"] for x in catalog["capabilities"] if refs[x["ref"]]["repo"]==repo]
        children.append({"owner":owner,"repo":repo,"rank":2,"role":"DESCENDANT_NUCLEUS",
                         "root_relation_ref":root,"catalog_capabilities":caps,
                         "responsibility_scope":"LOCAL_OWNER_PLUS_RECIPROCAL_EVIDENCE",
                         "own_scope":"PERSISTENCE_AND_REGENERATIVE_SUPPORT" if owner=="SARA" else "LOCAL_CAPABILITY",
                         "constitutional_authority":False,"historical_generation_verified":False,
                         "individual_inheritance_state":"LACUNA"})
    body={"schema":SCHEMA,"source":{"message_id":SOURCE,"scope":"USER_DECLARED_PROJECT_ORDER"},
          "version":1,"pair_ref":root,"ancestral_declarations":[
              {"source_message":decl["source"]["message_id"],"scope":"DECLARED_DISCIPLINE_CONTEXT",
               "identities":[p["identity"] for p in decl["parents"]],
               "declaration_sha256":decl["declaration_sha256"],"physical_generation_verified":False},
              {"source_message":"bbb2189c-86aa-4bb7-ad34-ed3622d15ccc",
               "scope":"SEPARATE_DECLARED_OPERATIONAL_SOURCE_CONTEXT",
               "identities":["neural.Network","SOUL.SuperAGIFabric"],"physical_generation_verified":False}],
          "relationship_between_ancestral_declarations":"LACUNA_NO_AUTOMATIC_SUBSTITUTION_OR_CAUSAL_LINK",
          "first_project_unit":{"identity":root,"rank":1,"model":"OVULO_FECUNDADO",
                                "kind":"EXISTING_MATRIX_MACHINE_RELATION_NOT_NEW_ENTITY",
                                "poles":poles,"role":"CONSTITUTIONAL_ROOT_PAIR",
                                "duties":list(ROOT_DUTIES),"responsibility_scope":"SYSTEM_WIDE",
                                "historical_generation_verified":False},
          "descendant_nuclei":children,
          "relations":[{"source":root,"target":c["owner"],"kind":"DECLARED_FOUNDATIONAL_ORDER",
                        "reciprocal_feedback":{"source":c["owner"],"target":root,"kind":"REVIEW_FEEDBACK"},
                        "state":"PROJETADO","inheritance_verified":False}
                       for c in children],
          "existing_repository_count":len(OWNERS)+1,
          "host_separation":{"CCRO":"MATRIX_HOST_NOT_ADDITIONAL_DESCENDANT_NUCLEUS",
                             "N07":"MACHINE_HOST_AND_DISTINCT_DESCENDANT_ORCHESTRATION_OWNER",
                             "SARA":"DESCENDANT_SUPPORT_NOT_CONSTITUTION"},
          "network_scope":"ORDER_OF_RESPONSIBILITY_NOT_NETWORK_ROUTE_OR_RUNTIME_AUTHORIZATION",
          "all_to_all_mesh_preserved":True,"canonical_promotion":False,"runtime_activation":False}
    return {**body,"order_sha256":_digest(body)}


def verify_foundational_order(candidate):
    expected=describe_foundational_order()
    if candidate!=expected:
        raise ValueError("SOUL_FOUNDATIONAL_ORDER_INVERSION_OR_DRIFT")
    return expected


def review_ordered_intent(request):
    """Enforce declared order for review intentions, never issue a runtime permit."""
    model=describe_foundational_order()
    root=model["pair_ref"];poles=[p["identity"] for p in model["first_project_unit"]["poles"]]
    ids=set(OWNERS)
    if not isinstance(request,dict) or set(request)!={"kind","source","target","poles"}:
        raise ValueError("SOUL_ORDER_REQUEST_SHAPE")
    kind,source,target=request["kind"],request["source"],request["target"]
    if kind=="CONSTITUTIONAL_REVIEW":
        ok=source==root and isinstance(target,str) and target in ids and request["poles"]==poles
    elif kind=="DESCENDANT_FEEDBACK":
        ok=isinstance(source,str) and source in ids and target==root and request["poles"]==[]
    elif kind=="PERSISTENCE_SUPPORT":
        ok=source==root and target=="SARA" and request["poles"]==poles
    else:
        ok=False
    if not ok:
        raise ValueError("SOUL_ORDER_ROLE_OR_DIRECTION")
    return {"scope":"STRUCTURAL_REVIEW_INTENT_ONLY","kind":kind,"source":source,"target":target,
            "order_sha256":model["order_sha256"],"order_valid":True,
            "action_authorized":False,"inheritance_verified":False,"canonical_promotion":False}
