"""Read-only source projection: six historical profiles, 24 open F/P/L/R slots.

A verified repository byte string establishes source provenance, not the truth
of an ontological assertion, authenticated owner authority, or execution.
No profile definitions are duplicated into another canonical catalogue.
"""
from __future__ import annotations
from copy import deepcopy
from hashlib import sha1,sha256
import json
from pathlib import Path
from .sandhi_fruit import _digest

SCHEMA="ccro.pole-source-projection@1.0.0"
SOURCE_COMMIT="cb07e57e14d0b6d9bfda76025a8c4284bfb3fe57"
SOURCE_TREE="49525f6233ef729ffc27531a77d6d096246c5137"
MAX_SOURCE_BYTES=2_200_000
PROFILE="data/shiva-shakti-trimurti-tridevi.v1.json"
MANIFEST="data/manifestations.v1.json"
MANUAL="data/manual-volume-i-brahma.v1.json"
RULES="data/rules.index.v1.json"
GENEALOGY="src/ccro_cycle/data/ccro-prompt-v4-candidate-genealogy.v1.json"
CYCLES="src/ccro_cycle/data/ccro-matrix-cycles.v1.json"
NESTED="src/ccro_cycle/data/ccro-nested-template.v1.json"
PROFILE_DOC="docs/SHIVA-SHAKTI-TRIMURTI-AVATARES-TRIDEVI-RECEBIDO.md"
MANUAL_DOC="docs/MANUAL-VOLUME-I-O-INICIO-BRAHMA-RECEBIDO.md"
AUDIT_DOC="docs/AUDITORIA-SHIVA-SHAKTI-TRIMURTI-AVATARES-TRIDEVI-2026-12-22.md"
SOURCE_FILES={
    PROFILE:"03d2356a3b6b38b989261f88f6266199f965cb3b4308045d86976a29eeb47b61",
    MANIFEST:"741c43706c36ad49d6373715527326b9984873557527f13751b6d5979edbe69d",
    MANUAL:"0b60edcb1f6edb9d17e83786b6c0635c6a5379f4e1776475a2ffadc789b29eb1",
    RULES:"c2621e76028a523f3d9aa06b6b4bcc4d7a5337e0f8816898ccafae552b8788f0",
    GENEALOGY:"32a99202a597b08cbccda2f3d292a1d70f22be467effe79cb3dcdf81f99a7a39",
    CYCLES:"020fef2e419c9c5a53332f7a06601178e31fc5e5dcc862c3bc33010388a21a58",
    NESTED:"8a4938a24cd3d2b16fe456726a99ee8b94c4f076cdd67713ef2dfbee0950abe6",
    PROFILE_DOC:"fdac93f6ec62e31e6d5134db3c627bc04badec9061cdb4c917e152f98aa91240",
    MANUAL_DOC:"3bbdc9a37742954f7af9d33238c6d6227f3b506a1b8835b4e14c18810cc2338c",
    AUDIT_DOC:"0ab444821ca96f809a372fe20734d070fec80e8debf30c48c3c746c1288f8f35",
}
# Stable source-ID crosswalk only, not new identity definitions.
PROFILE_IDS={
    "BRAHMA":"BRAHMA","SARASWATI":"SARASWATI","VISHNU":"VISHNU","LAKSHMI":"LAKSHMI",
    "SHIVA":"SHIVA-ULTIMATE-REALITY","SHAKTI":"SHAKTI-DYNAMIC-POWER",
}
KINDS=("F","P","L","R")


def _need(condition, reason):
    if not condition:raise ValueError(reason)


def _load(root):
    root=Path(root).resolve()
    data={};refs={}
    for path,digest in SOURCE_FILES.items():
        source=(root/path)
        resolved=source.resolve()
        _need(resolved.is_relative_to(root) and resolved==source and source.is_file(),
              "POLE_SOURCE_MISSING_OR_PATH_ESCAPE")
        try:
            with source.open("rb") as stream:raw=stream.read(MAX_SOURCE_BYTES+1)
        except OSError as exc:raise ValueError("POLE_SOURCE_UNAVAILABLE") from exc
        _need(len(raw)<=MAX_SOURCE_BYTES and sha256(raw).hexdigest()==digest,"POLE_SOURCE_HASH_MISMATCH")
        refs[path]={"path":path,"sha256":digest,"git_blob_sha1":sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest(),
                    "source_commit":SOURCE_COMMIT,"source_tree":SOURCE_TREE,"byte_count":len(raw)}
        if path.endswith(".json"):data[path]=json.loads(raw)
    return data,refs


def _one(rows,key,value):
    found=[(i,r) for i,r in enumerate(rows) if r.get(key)==value]
    _need(len(found)==1,"POLE_SOURCE_IDENTITY_CONFLICT")
    return found[0]


def _record(path,pointer,body,refs):
    return {"source_path":path,"source_file_sha256":refs[path]["sha256"],
            "source_blob_sha1":refs[path]["git_blob_sha1"],"json_pointer":pointer,
            "record_sha256":_digest(body),"source_commit":SOURCE_COMMIT}


def _project(data,refs):
    history=data[PROFILE];graph=data[GENEALOGY];nested=data[NESTED];cycles=data[CYCLES]
    profiles=[];slots=[]
    # Roles are declared by the nested template in pair order. This is not
    # proof of an individual's FPLR or an assignment of an agent to deity.
    for pair in nested["pairs"]:
        ci,cycle=_one(cycles["cycles"],"owner",pair["nucleus_ref"])
        for offset,identity in enumerate(pair["identity_refs"]):
            _need(identity in PROFILE_IDS and offset in (0,1),"POLE_TEMPLATE_IDENTITY")
            pi,profile=_one(history["deity_profiles"],"id",PROFILE_IDS[identity])
            gi,node=_one(graph["nodes"],"id","DIVINE-"+identity+"-IDENTITY")
            _need(node["kind"]=="PERSPECTIVE" and node["status"]=="RECEIVED" and not node["evidence_refs"],
                  "POLE_GENEALOGY_SCOPE")
            profile_ref=_record(PROFILE,f"/deity_profiles/{pi}",profile,refs)
            related=[_record(GENEALOGY,f"/edges/{i}",e,refs) for i,e in enumerate(graph["edges"])
                     if node["id"] in (e.get("source_id"),e.get("target_id"))]
            context=[]
            if identity=="BRAHMA":
                context.append(_record(MANUAL,"",data[MANUAL],refs))
                context.append(_record(MANIFEST,"/brahma_creation_taxonomy",data[MANIFEST]["brahma_creation_taxonomy"],refs))
            elif identity=="VISHNU":
                context.append(_record(MANIFEST,"/avatar_sequences",data[MANIFEST]["avatar_sequences"],refs))
            elif identity in ("SARASWATI","LAKSHMI"):
                mi,m=_one(data[MANIFEST]["tridevi"],"name",profile["name"])
                context.append(_record(MANIFEST,f"/tridevi/{mi}",m,refs))
                if identity=="LAKSHMI":context.append(_record(MANIFEST,"/lakshmi_parallel",data[MANIFEST]["lakshmi_parallel"],refs))
            else:
                key="shiva_manifestations" if identity=="SHIVA" else "shakti_extension_modes"
                context.append(_record(MANIFEST,"/"+key,data[MANIFEST][key],refs))
            profiles.append({"identity_ref":identity,"historical_profile_id":profile["id"],"pair_id":pair["nucleus_ref"],
                "source_assertion_state":"SOURCE_ASSERTION_BOUND_NOT_SEMANTIC_VERIFICATION",
                "historical_record":profile_ref,"historical_source_state":profile["status"],
                "historical_schema_version":history["schema_version"],"historical_record_id":history["record_id"],
                "tradition_scope":profile.get("tradition_scope"),"claim_ids":deepcopy(profile["claims"]),
                "external_claim_verification":"NOT_EXECUTED",
                "profile_fields":sorted(profile.keys()),"claim_to_external_source_mapping":"NOT_INFERRED_FROM_GLOBAL_REFERENCE_LIST","graph_identity":_record(GENEALOGY,f"/nodes/{gi}",node,refs),
                "graph_edges":related,"contextual_refs":context,
                "owner_binding":{"state":"LACUNA","reason":"NO_EXPLICIT_AUTHENTICATED_OWNER_TO_PROFILE_BINDING"},
                "execution":{"state":"NOT_EXECUTED","agent_assigned":False}})
            expected_ref=pair["foundation_refs"][offset]
            fi,f=_one(cycle["foundations"],"id",expected_ref)
            for kind in KINDS:
                role=None
                if kind=="F":
                    role={"ref":expected_ref,"state":"CANDIDATE_ROLE_CROSSWALK",
                          "role":"STRUCTURING" if offset==0 else "MANIFESTING",
                          "source":_record(CYCLES,f"/cycles/{ci}/foundations/{fi}",f,refs),
                          "individual_attribution_verified":False}
                slots.append({"identity_ref":identity,"kind":kind,"state":"LACUNA",
                    "reason":"NO_EXPLICIT_VERSIONED_INDIVIDUAL_FPLR_SOURCE",
                    "individual_fplr_ref":None,"role_context":role,
                    "profile_source_sha256":profile_ref["record_sha256"],
                    "owner_evidence":{"state":"LACUNA","reason":"OWNER_E2_IS_NOT_INDIVIDUAL_FPLR_OR_ONTOLOGICAL_PROOF"}})
    _need([p["identity_ref"] for p in profiles]==list(PROFILE_IDS) and len(slots)==24,"POLE_CARDINALITY")
    pf=history["tridevi"]
    conflicts={"parvati":{"state":pf["parvati_conflict"]["status"],"source":_record(PROFILE,"/tridevi/parvati_conflict",pf["parvati_conflict"],refs)},
        "prior_tridevi":{"state":pf["prior_configuration"]["status"],"source":_record(PROFILE,"/tridevi/prior_configuration",pf["prior_configuration"],refs)},
        "classical_and_extended":{"state":"DISTINCT_SOURCE_CONFIGURATIONS_PRESERVED",
            "classical":_record(PROFILE,"/tridevi/classical",pf["classical"],refs),
            "extended":_record(PROFILE,"/tridevi/extended_ccro_shakti_modes",pf["extended_ccro_shakti_modes"],refs)},
        "rule_migration":{"state":"HISTORICAL_IDENTIFIER_MIGRATION_PRESERVED",
            "source":_record(PROFILE,"/rule_identifier_migration",history["rule_identifier_migration"],refs)}}
    governance=[]
    for rg in ("RG-03","RG-42","RG-44","RG-98","RG-130","RG-131","RG-132","RG-140","RG-146","RG-147","RG-148","RG-149","RG-150","RG-151","RG-152"):
        ri,r=_one(data[RULES]["rules"],"id",rg)
        governance.append({"id":rg,"historical_state":r["status"],"cycle_executed":r["cycle_executed"],
            "source":_record(RULES,f"/rules/{ri}",r,refs),"scope":"METHOD_GOVERNANCE_NOT_INDIVIDUAL_POLE_RULE"})
    b={"schema":SCHEMA,"version":1,"source_commit":SOURCE_COMMIT,"source_tree":SOURCE_TREE,
       "scope":"FINITE_LOCAL_SOURCE_PROJECTION_NOT_ONTOLOGICAL_OR_RUNTIME_PROOF",
       "source_files":list(refs.values()),"profiles":profiles,"slots":slots,"conflicts":conflicts,
       "governance_refs":governance,"external_source_reference_catalog":{
           "scope":"HISTORICAL_REFERENCE_IDS_NOT_EXTERNAL_VERIFICATION",
           "source":_record(PROFILE,"/source_reference_ids",history["source_reference_ids"],refs),
           "source_ids":deepcopy(history["source_reference_ids"])},
       "coverage":{"historical_profiles_source_bound":6,"individual_fplr_slots":24,
                   "individual_fplr_source_bound":0,"role_context_crosswalks":6,"missing_individual_source":24},
       "semantic_truth_verified":False,"canonical_promotion":False,"runtime_activation":False,
       "physical_transport_verified":False,"facts_mutated":False,"new_rg_created":False}
    return {**b,"projection_sha256":_digest(b)}


def project_pole_sources(repository_root):
    """Only exact source bytes from an authorized local root; no network or mutations."""
    data,refs=_load(repository_root)
    return _project(data,refs)


def verify_pole_sources(repository_root,projection):
    expected=project_pole_sources(repository_root)
    _need(expected==projection,"POLE_PROJECTION_CONFLICT")
    return expected


def read_profile_assertion(repository_root,projection,identity_ref):
    """Resolve the full existing profile for a later consumer, no copied catalogue."""
    _need(isinstance(identity_ref,str) and identity_ref in PROFILE_IDS,"POLE_UNKNOWN_IDENTITY")
    data,refs=_load(repository_root)
    _need(_project(data,refs)==projection,"POLE_PROJECTION_CONFLICT")
    _,record=_one(data[PROFILE]["deity_profiles"],"id",PROFILE_IDS[identity_ref])
    return deepcopy(record)
