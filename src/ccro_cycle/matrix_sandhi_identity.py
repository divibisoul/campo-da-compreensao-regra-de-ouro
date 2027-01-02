"""Versioned structural review of the existing matrix identity, not a new ledger.

The matrix is the project’s nucleus of nuclei in the user's model. This
projection resolves its actual F/P/L/R records and their existing preflight.
It establishes neither ontology nor the native manifestation of a Sandhi.
"""
from __future__ import annotations
import json
from hashlib import sha256
from importlib.resources import files

from .matrix_27 import (load_27_position_matrix,validate_27_position_matrix,
                        validate_matrix_fplr_binding,MATRIX_FPLR_CHAINS)
from .matrix_fusion import load_matrix_fusion
from .matrix_cycles import load_cycle_foundations,validate_cycle_foundations,_digest
from .genealogy_graph import load_genealogy_graph
from .regenerative_contract import describe_regenerative_contract

SCHEMA="ccro.matrix.sandhi-identity-review@1.0.0"
IDENTITY="CCRO-27-POSITION-UNIFIED-001"
BASE="f2be2d1372e4b7f20a75aefe5656463c99c74104"
BASE_TREE="9c659dad15d4b9bcbbaeb42e5acb66925b58cf09"
SOURCE_MESSAGE="Sentinel_ffdfad2f5bb08191b3511e4ed1fbd404"

# Immutable base artifacts, not replacement definitions. Review v1 pins this
# snapshot; a later revision must preserve these references as ancestry.
SOURCES=(
    ("data/ccro-27-position-matrix.v1.json","748b6a2076e6262d2f55fb675333a3849bd21c4a","68796532d6fa01c744fe7a8f90c0b6fc7c85b1050d78a1f879b74ad55cea27a8"),
    ("data/ccro-matrix-fusion.v1.json","b523004f73fb93bbb1d39d9b7ab5fcba6cf79a5c","f41f4f102063baea984044ac6de14a82dd15bd6bd766bb259badec0e78bdcfae"),
    ("data/ccro-matrix-cycles.v1.json","4bde01b66cbc4fd7ece26c2a1f4ddcd512d2d5dc","020fef2e419c9c5a53332f7a06601178e31fc5e5dcc862c3bc33010388a21a58"),
    ("data/ccro-prompt-v4-candidate-genealogy.v1.json","32684c02e5b8dd73bec3f350c5a5cf652614e289","32a99202a597b08cbccda2f3d292a1d70f22be467effe79cb3dcdf81f99a7a39"),
    ("data/ccro-sandhi-network.v1.json","4cfa718aee8314d0d623cc7bf6288da0b30f46ac","b919fca8f01dcb48968aa74368c39d45fe6336ea21a89e44df910f4c0b42c6cc"),
    ("regenerative_contract.py","fbb8710e379671b2a820017b2737251a1bea5f45","30fef5016be6996f23763ccf54c0bd98bfa4d324bf11a03e30be5143f46a25d9"),
)
CONTRACT_DIGEST="d5c5fa143a4087e45df68d4453960e20c79af9593295cd73c7223c8577489273"

def _need(ok,code):
    if not ok:raise ValueError(code)

def _source_refs():
    result=[]
    for path,blob,digest in SOURCES:
        raw=files("ccro_cycle").joinpath(path).read_bytes()
        _need(sha256(raw).hexdigest()==digest,"MATRIX_IDENTITY_SOURCE_DRIFT")
        result.append({"path":"src/ccro_cycle/"+path,"commit":BASE,"tree":BASE_TREE,"blob_sha1":blob,
                       "sha256":digest,"verification":"LOCAL_ARTIFACT_SHA256_MATCH"})
    return result

def _relation(target,kind,target_refs,matrix_refs,source):
    return {"source":IDENTITY,"target":target,"kind":kind,"matrix_fplr_refs":matrix_refs,
            "target_candidate_refs":target_refs,"source_ref":source,
            "directions":[{"from":IDENTITY,"to":target,"role":"ENVIA"},
                          {"from":target,"to":IDENTITY,"role":"RECEBE_RETORNA"}],
            "state":"LACUNA","native_communication_verified":False,"causal_generation_verified":False,
            "reopen":"Obtain actual owner-authorized dual evidence, measured fruit and canonical genealogy linkage."}

def describe_matrix_sandhi_identity():
    """Resolve one review of the existing ID; no caller-supplied authorities."""
    refs=_source_refs()
    matrix=load_27_position_matrix();fusion=load_matrix_fusion()
    foundations=load_cycle_foundations();graph=load_genealogy_graph()
    _need(matrix["matrix_id"]==fusion["matrix_id"]==foundations["matrix_id"]==IDENTITY,"MATRIX_IDENTITY_DRIFT")
    check=validate_27_position_matrix(matrix,genealogy=graph)
    _need(check["valid"] is True,"MATRIX_IDENTITY_PREFLIGHT")
    cycle_check=validate_cycle_foundations(foundations)
    _need(cycle_check["valid"] is True,"MATRIX_IDENTITY_CYCLE_SOURCE")
    binding=validate_matrix_fplr_binding(graph)
    _need(binding["valid"] is True and binding["verified_chain_count"]==2,"MATRIX_IDENTITY_FPLR_BINDING")
    ids=[];cycles=[]
    for c in foundations["cycles"]:
        fplr=[]
        for field,kind in (("foundations","FOUNDATION"),("principles","PRINCIPLE"),("laws","LAW"),("rules","RULE")):
            for row in c[field]:
                ids.append(row["id"])
                fplr.append({"id":row["id"],"kind":kind,"record_sha256":_digest(row),
                             "source_ref":refs[2]["path"],"state":row["epistemic_state"]})
        cycles.append({"cycle":c["cycle"],"matrix_id":c["matrix_id"],"phase":c["phase"],"owner":c["owner"],
                       "positions":c["positions"],"fplr_refs":fplr,"fruit_refs":[f["id"] for f in c["fruits"]],
                       "native_manifestation_verified":False,"state":"LACUNA"})
    _need(len(ids)==len(set(ids))==33,"MATRIX_IDENTITY_DUPLICATE_FPLR")
    _need([p for c in cycles for p in c["positions"]]==list(range(1,28)),"MATRIX_IDENTITY_POSITION_COVERAGE")
    learning=fusion["learning"]
    poles=[learning["matrix_pole"],learning["learning_pole"]]
    _need(poles==["PURUSHA_CONSTITUTION","PRAKRITI_MANIFESTATION"],"MATRIX_IDENTITY_POLES")
    policy=describe_regenerative_contract()
    _need(policy["contract_sha256"]==CONTRACT_DIGEST,"MATRIX_IDENTITY_CONTRACT_DRIFT")
    candidates={c["identity"]:c for c in policy["candidate_identities"]}
    def candidate_refs(target):return [{"id":r["id"],"record_sha256":_digest(r)} for r in candidates[target]["fplr"]]
    relationships=[
        _relation(poles[1],"LEARNING_POLE_BINDING_NOT_RUNTIME_INSTANCE",[],["F1.E","F1.M","R3.3"],refs[1]["path"]+"#learning"),
        _relation("SANDHI-DATA","CANDIDATE_FOUNDATION_AFFINITY",candidate_refs("SANDHI-DATA"),["F1.M","P1.1","L3.2","R3.3"],refs[5]["path"]),
        _relation("SANDHI-ENG","CANDIDATE_FOUNDATION_AFFINITY",candidate_refs("SANDHI-ENG"),["F1.E","P3.1","L3.1","R3.1"],refs[5]["path"]),
    ]
    _need(all(set(r["matrix_fplr_refs"])<=set(ids) for r in relationships),"MATRIX_IDENTITY_RELATION_ORPHAN")
    network=json.loads(files("ccro_cycle.data").joinpath("ccro-sandhi-network.v1.json").read_bytes())
    network_records={r["id"]:r for field in ("laws","rules") for r in network[field]}
    conflict_reviews=[
        {"original_refs":["L2.3","R3.2"],"later_ref":"SANDHI-NETWORK:L3",
         "boundary":"Contextual reuse only; no automatic axiom or canonical promotion."},
        {"original_refs":["L3.2","R2.1"],"later_ref":"SANDHI-NETWORK:R6",
         "boundary":"Logical supersession proposal only; no factual or genealogical deletion."},
    ]
    for conflict in conflict_reviews:
        later=network_records[conflict["later_ref"]]
        _need(later["inherits"]==conflict["original_refs"],"MATRIX_IDENTITY_CONFLICT_GENEALOGY")
        conflict["later_record_sha256"]=_digest(later)
        conflict["state"]="PROJETADO"
    body={"schema":SCHEMA,"identity":IDENTITY,"version":1,"owner":"CCRO",
          "identity_kind":"USER_MODEL_MATRIX_SANDHI_STRUCTURAL_REVIEW",
          "source":{"message_id":SOURCE_MESSAGE,"scope":"USER_REQUIREMENT_PARAPHRASE_NOT_EVIDENCE",
                    "paraphrase":"Matriz como núcleo dos núcleos e identidade relacional Sandhi; SARA apoia sem substituir."},
          "predecessor":{"kind":"EXISTING_MATRIX_IDENTITY_AND_EXTENSION","identity":IDENTITY,"extension_id":fusion["extension_id"],
                         "source_sha256":refs[1]["sha256"],"previous_identity_review":None},
          "artifact_refs":refs,"poles":poles,"cycles":cycles,"return_edge":foundations["return_edge"],
          "preflight":{"mechanism_id":binding["mechanism_id"],"verified_chain_count":binding["verified_chain_count"],
                       "chains":[list(x) for x in MATRIX_FPLR_CHAINS],"state":"STRUCTURAL_CHECKED_ONLY"},
          "relationships":relationships,"conflict_reviews":conflict_reviews,
          "cross_candidate":{"identity":"SANDHI-DATA-X-ENG","fplr_refs":candidate_refs("SANDHI-DATA-X-ENG"),
                             "state":"PROJETADO","generated_by_matrix_verified":False},
          "state":"LACUNA","native_manifestation_verified":False,"canonical_promotion":False,"herdada":False,
          "position_manifestation":[{"position":i,"state":"LACUNA"} for i in range(1,28)],
          "record_mutated":False,"authority_changed":False,
          "boundary":"Structural source/identity verification only; not a runtime fruit, causality, ontology or authority.",
          "reopen":"Prove bounded native per-position effects and record their authentic Sandhi identities with existing mechanism."}
    return {**body,"review_sha256":_digest(body)}

def validate_matrix_sandhi_identity(review):
    """Recompute exact projection; reject forged promotions, aliases and drift."""
    try:
        expected=describe_matrix_sandhi_identity()
        valid=isinstance(review,dict) and _digest(review)==_digest(expected)
        return {"valid":valid,"state":"STRUCTURAL_CHECKED_ONLY" if valid else "BLOQUEADO",
                "identity":IDENTITY,"canonical_promotion":False,"native_manifestation_verified":False}
    except (ValueError,TypeError,KeyError,OSError,RecursionError):
        return {"valid":False,"state":"BLOQUEADO","identity":IDENTITY,
                "canonical_promotion":False,"native_manifestation_verified":False}
