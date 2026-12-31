"""Version-2 retrospective identity review over an explicitly pinned historical run.

The V1 fact and registration are immutable. This pure function does not write
a ledger or authorize/execute operations. E2 is a bound local test only.
"""
from __future__ import annotations
from copy import deepcopy
from hashlib import sha256,sha1
from importlib.resources import files
from pathlib import Path
import base64,json,zipfile
from .sandhi_identity import verify_identity
from .sandhi_fruit import _digest
from .matrix_cycles import snapshot_digest
from .sandhi_relations import project_fruit_network,trace_fruit_network
from .capability_genealogy import load_capability_genealogy,validate_capability_genealogy
from .manifestation import assess_manifestation

SCHEMA="ccro.sandhi.identity-review@2.0.0"
CATALOG="ccro-sandhi-identity-review-catalog.v1.json"
CATALOG_SHA256="fc725457635bcb525dacb268346e4e6a9b9989f79cbae2269c2adc4f460986f0"
LOGICAL_CATALOG="ccro-sandhi-identity-review-catalog.logical.v1.json"
LOGICAL_CATALOG_SHA256="a406004aedc496170b20d1db1df108ad7652b726f566dc9f33f46238494ff479"
LOGICAL_SNAPSHOT="96b2dd2a55b08e4f9a60365db849790367153fd74876e2fe67ed2d6f58a565c5"
LOGICAL_SOURCE_HEAD="b3d012ed3959d10f5154ec629edf8546b34b994c"
LOGICAL_SOURCE_TREE="45890ada71fd01dc45781dfd422b5157bdf481ce"
OWNERS={"N01","N02","N03","N04","N05","N06","N07","JEV","SARA","CCRO"}
KINDS={"F":"FOUNDATION","P":"PRINCIPLE","L":"LAW","R":"RULE"}
EXISTING={"N01":"n01-native","N04":"n04-native","N05":"n05-native","N06":"n06-native","JEV":"jev-native"}
def _gap(reason):return {"state":"LACUNA","reason":reason}
def _sha(raw):return sha256(raw).hexdigest()
def load_review_catalog():
    raw=files("ccro_cycle.data").joinpath(CATALOG).read_bytes()
    if _sha(raw)!=CATALOG_SHA256:raise ValueError("IDENTITY_REVIEW_CATALOG_CHANGED")
    model=json.loads(raw)
    rows=model["records"]
    if model["scope"]!="EXACT_ARCHIVED_TEN_OWNER_RUN_ONLY" or len(rows)!=10 or {r["owner"] for r in rows}!=OWNERS:
        raise ValueError("IDENTITY_REVIEW_CATALOG_SCOPE")
    old=load_capability_genealogy()
    if not validate_capability_genealogy(old)["valid"]:raise ValueError("IDENTITY_REVIEW_BASE_GENEALOGY")
    for row in rows:
        owner=row["owner"]
        if owner in EXISTING:
            match=next(r for r in old["capabilities"] if r["id"]==EXISTING[owner])
            expected=[{"kind":KINDS[k],**match["fplr"][k]} for k in KINDS]
            if row["fplr"]!=expected or row["fplr_provenance"]["registry_id"]!=match["id"]:
                raise ValueError("IDENTITY_REVIEW_SOURCE_FPLR_CHANGED")
        elif any(not x["id"].startswith("SANDHI-NATIVE-CANDIDATE:"+owner+":") for x in row["fplr"]):
            raise ValueError("IDENTITY_REVIEW_CANDIDATE_NAMESPACE")
        if (owner in ("SARA","CCRO"))==row["e2_eligible"]:raise ValueError("IDENTITY_REVIEW_E2_SCOPE")
    return model

def load_logical_review_catalog():
    """Second exact archive; no caller-defined scopes or sources accepted."""
    raw=files("ccro_cycle.data").joinpath(LOGICAL_CATALOG).read_bytes()
    if _sha(raw)!=LOGICAL_CATALOG_SHA256:raise ValueError("IDENTITY_REVIEW_LOGICAL_CATALOG_CHANGED")
    model=json.loads(raw);rows=model["records"];archive=model["archive"]
    if (model["scope"]!="EXACT_ARCHIVED_TWO_PUBLISHED_HEAD_LOGICAL_OWNER_RUN_ONLY"
        or len(rows)!=2 or {r["owner"] for r in rows}!={"SARA","CCRO"} or archive["raw_fact_count"]!=9
        or archive["identity_count"]!=2 or archive["raw_snapshot_sha256"]!=LOGICAL_SNAPSHOT):
        raise ValueError("IDENTITY_REVIEW_LOGICAL_CATALOG_SCOPE")
    historical={r["owner"]:r for r in load_review_catalog()["records"]}
    for row in rows:
        owner=row["owner"];old=historical[owner];source=row["source"]
        expected_scope="SARA_HOSTED_CCRO_LOGICAL_VAGUS_ADMISSION_NOT_STANDALONE" if owner=="CCRO" else "SARA_LOGICAL_VAGUS_ADMISSION"
        if (row["logical_owner_scope"]!=expected_scope or row["e2_eligible"] is not True
            or row["fruit_id"]==old["fruit_id"] or row["fplr"]!=old["fplr"] or row["fplr_provenance"]!=old["fplr_provenance"]
            or row["operation"]!="soul.vagus.regulate@1.0.0" or row["phase_scopes"]!=["PROCESS_LOCAL_NATIVE_VAGUS_ADMISSION_ONLY"]*3
            or source["repo"]!="divibisoul/SARA" or source["head"]!=LOGICAL_SOURCE_HEAD or source["tree"]!=LOGICAL_SOURCE_TREE
            or source["blob"]!=old["source"]["blob"] or source["sha256"]!=old["source"]["sha256"]
            or source["runtime_host"]!="divibisoul/SARA" or source["standalone_ccro_runtime"] is not False):
            raise ValueError("IDENTITY_REVIEW_LOGICAL_SOURCE_SCOPE")
    return model

def _read_bound(root,path,digest,size=2_000_000):
    """Caller is a trusted offline operator; refuse path escape or wrong bytes."""
    p=(root/path).resolve()
    if not p.is_relative_to(root) or not p.is_file() or p.stat().st_size>size:
        raise ValueError("IDENTITY_REVIEW_EVIDENCE_PATH_OR_BOUND")
    raw=p.read_bytes()
    if _sha(raw)!=digest:raise ValueError("IDENTITY_REVIEW_EVIDENCE_HASH")
    return raw

def _assessment(row,archive,evidence_dir,*,logical=False):
    if evidence_dir is None:return _gap("EXACT_ARCHIVE_AND_SOURCE_ARTIFACT_NOT_AVAILABLE")
    root=Path(evidence_dir).resolve()
    archive_file="logical-two-run.zip" if logical else "ten-run.zip"
    _read_bound(root,archive_file,archive["sha256"])
    with zipfile.ZipFile(root/archive_file) as z:
        for path,digest in ((archive["memory_path"],archive["memory_sha256"]),(archive["summary_path"],archive["summary_sha256"]),(archive["audit_path"],archive["audit_sha256"])):
            if z.getinfo(path).file_size>2_000_000 or _sha(z.read(path))!=digest:
                raise ValueError("IDENTITY_REVIEW_ARCHIVE_CONTENT")
        if logical:
            for item in archive["extra"]:
                if z.getinfo(item["path"]).file_size>2_000_000 or _sha(z.read(item["path"]))!=item["sha256"]:
                    raise ValueError("IDENTITY_REVIEW_LOGICAL_ARCHIVE_CONTENT")
    source=row["source"]
    source_bytes=_read_bound(root,row["source_artifact_path"],source["sha256"])
    if sha1(("blob "+str(len(source_bytes))+"\0").encode()+source_bytes).hexdigest()!=source["blob"]:
        raise ValueError("IDENTITY_REVIEW_SOURCE_BLOB")
    if not row["e2_eligible"]:
        return _gap("SARA_STAGED_TREE_LOGICAL_OWNER_TEST_NOT_PUBLISHED_HEAD")
    ref=row["manifestation_record"]
    record=json.loads(_read_bound(root,ref["path"],ref["sha256"]))
    # Exact native source and test identity are fixed by catalog. The existing
    # manifestation assessor verifies actual bytes/artifact/test-log bindings.
    if (record["artifact_ref"]["repository"]!=source["repo"] or record["artifact_ref"]["source_commit"]!=source["head"]
        or record["artifact_ref"]["git_blob_sha1"]!=source["blob"] or record["artifact_ref"]["sha256"]!=source["sha256"]
        or record["governed_elements"]!=row["fplr"] or record["tests"]["test_run_id"]!=ref["test_run_id"]
        or record["tests"]["log_sha256"]!=archive["summary_sha256"]):
        raise ValueError("IDENTITY_REVIEW_MANIFESTATION_BINDING")
    verdict=assess_manifestation(record,root)
    if (verdict["state"]!="VERIFICADA" or verdict["engineering_state"]!="PASS" or verdict["history_integrity"]!="PASS"
        or not verdict["capability_claim_allowed"] or verdict["runtime_operating_claim_allowed"]):
        raise ValueError("IDENTITY_REVIEW_MANIFESTATION_UNVERIFIED")
    assessment={"state":"REAL_LOCAL_RECORD","scope":"ONE_ARCHIVED_NATIVE_OWNER_TEST_NOT_CI_OR_DEPLOYMENT",
            "manifestation_state":verdict["state"],"engineering_state":verdict["engineering_state"],
            "manifestation_record_sha256":ref["sha256"],"exact_tested_commit":source["head"],"exact_tested_tree":source["tree"],
            "source_blob_sha1":source["blob"],"source_sha256":source["sha256"],"test_run_id":ref["test_run_id"],
            "test_log_sha256":ref["test_log_sha256"],"test_count":ref["test_count"],
            "archive_sha256":archive["sha256"],"independent_audit_sha256":archive["audit_sha256"]}
    if logical:
        assessment.update(scope=row["logical_owner_scope"],runtime_host=source["runtime_host"],standalone_ccro_runtime=False,
            ccro_package_commit=source["ccro_package_commit"],ccro_wheel_sha256=source["ccro_wheel_sha256"],
            horta_link_sha256=row["horta_link_sha256"],claim_scope="ONE_LOCAL_PUBLISHED_HEAD_NATIVE_TEST_NOT_CI_OR_DEPLOYMENT")
    return assessment

def review_identity(raw,receipt,registration,*,owner,evidence_dir=None):
    """Derive deterministic V2 for one of the exact archived identities.
    A missing evidence directory creates an E2 gap; present but wrong proof
    fails closed. No arbitrary new operation, case or relationship is inferred.
    """
    verified=verify_identity(raw,receipt,registration,owner=owner)
    # Select only a published catalog by the verified immutable snapshot. The old
    # ten-owner archive path, catalog bytes and review serialization stay exact.
    logical=snapshot_digest(raw)==LOGICAL_SNAPSHOT and len(raw["facts"])==9
    catalog=load_logical_review_catalog() if logical else load_review_catalog();archive=catalog["archive"]
    if snapshot_digest(raw)!=archive["raw_snapshot_sha256"] or len(raw["facts"])!=archive["raw_fact_count"]:
        raise ValueError("IDENTITY_REVIEW_ARCHIVED_SNAPSHOT_MISMATCH")
    row=next((r for r in catalog["records"] if r["fruit_id"]==receipt["fruit_id"]),None)
    if row is None or row["owner"]!=owner or row["registration_sha256"]!=verified["registration_sha256"] or row["receipt_sha256"]!=receipt["record_sha256"]:
        raise ValueError("IDENTITY_REVIEW_OWNER_FRUIT_BINDING")
    facts={f["id"]:f for f in raw["facts"]};selected=[facts[p["evidence_fact_id"]] for p in receipt["phases"]]+[facts[receipt["fruit_id"]]]
    if [f["sha256"] for f in selected]!=row["phase_fact_hashes"]:raise ValueError("IDENTITY_REVIEW_PHASE_FACT_HASH")
    phases=[json.loads(base64.b64decode(f["raw_b64"],validate=True)) for f in selected[:3]]
    if any(p.get("origin")!=owner or p.get("operation")!=row["operation"] or p.get("operation_correlation_id")!=row["operation_correlation_id"] for p in phases) or [p["phase"]["evidence"]["scope"] for p in phases]!=row["phase_scopes"]:
        raise ValueError("IDENTITY_REVIEW_OPERATION_SCOPE")
    if logical and [p["phase"]["evidence"]["artifact_sha256"] for p in phases]!=row["phase_artifact_hashes"]:
        raise ValueError("IDENTITY_REVIEW_LOGICAL_PHASE_ARTIFACT_HASH")
    assessment=_assessment(row,archive,evidence_dir,logical=logical)
    e=deepcopy(verified["evidence_scale"]);e["E2"]=assessment
    network=project_fruit_network(raw)
    trace=trace_fruit_network(raw,seed_fruit_id=receipt["fruit_id"],foundation_refs=list(dict.fromkeys(receipt["foundation_refs"])),max_visits=128,max_edges=1024)
    body={"schema":SCHEMA,"identity_id":receipt["fruit_id"],"owner":owner,"version":2,
       "previous_registration_sha256":verified["registration_sha256"],"original_receipt_sha256":receipt["record_sha256"],
       "original_fact_prefix_sha256":verified["fact_prefix_sha256"],"original_four_fact_hashes":row["phase_fact_hashes"],
       "archive_sha256":archive["sha256"],"catalog_sha256":LOGICAL_CATALOG_SHA256 if logical else CATALOG_SHA256,"review_snapshot_sha256":snapshot_digest(raw),
       "operation":row["operation"],"operation_correlation_id":row["operation_correlation_id"],
       "operation_fplr":{"state":row["fplr_provenance"]["state"],"source":deepcopy(row["source"]),
          "typed_elements":deepcopy(row["fplr"]),"provenance":deepcopy(row["fplr_provenance"]),"canonical_promotion":False},
       "identity_fplr":deepcopy(verified["identity_fplr"]),"fruit_fplr":deepcopy(verified["fruit_fplr"]),
       "evidence_scale":e,"manifestation":deepcopy(assessment),"partner":deepcopy(verified["partner"]),
       "triune_validation":deepcopy(verified["triune_validation"]),"fruit_dual_cases":deepcopy(verified["fruit_dual_cases"]),
       "review":deepcopy(verified["review"]),"s4":deepcopy(verified["s4"]),"stage_dominant":deepcopy(verified["stage_dominant"]),
       "genealogy":{"prior_fruit_id":receipt["prior_fruit_id"],"next_cycle_id":receipt["next_cycle_id"],
           "edges":[deepcopy(x) for x in network["edges"] if receipt["fruit_id"] in (x["send"],x["receive"])],
           "scope":"LOGICAL_RECORDED_NOT_PHYSICAL_TRANSPORT"},
       "review360":{"scope":"FINITE_PINNED_ARCHIVE","visited":trace["visits"],"frontier":trace["pending_frontier"],"trace_sha256":trace["trace_sha256"],"global_complete":False},
       "epistemic_state":"REAL_LOCAL_RECORD_REVIEW_WITH_GAPS","herdada":False,"canonical_promotion":False,"runtime_activation":False,
       "deployment":"NOT_EXECUTED","effects_reexecuted":False,"canonical_fact_mutated":False}
    return {**body,"review_sha256":_digest(body)}

def verify_review(raw,receipt,registration,review,*,owner,evidence_dir=None):
    expected=review_identity(raw,receipt,registration,owner=owner,evidence_dir=evidence_dir)
    if review!=expected:raise ValueError("IDENTITY_REVIEW_RECORD_MISMATCH")
    return expected
