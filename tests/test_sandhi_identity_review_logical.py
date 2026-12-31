"""Exact two new published-head logical effects; old archive retained."""
import copy,hashlib,json,os,zipfile
from pathlib import Path
from shutil import copytree
import pytest
from ccro_cycle.matrix_cycles import make_fact,snapshot_digest
from ccro_cycle.sandhi_identity_review import load_review_catalog,review_identity,verify_review
pytestmark=pytest.mark.skipif(not os.getenv("LOGICAL_IDENTITY_REVIEW_BUNDLE"),reason="Exact frozen logical evidence required; no effects recreated")
def load(root,archive,memory):
    with zipfile.ZipFile(root/archive) as z:versions=json.loads(z.read(memory))
    raw={"facts":[make_fact("SANDHI-ROOT-ANCHOR",json.dumps({"ccro_commit":"58ed7210cd38af28a7a309a84342eaf651636bd3","scope":"constitution reference"},sort_keys=True,separators=(",",":")).encode(),"constitution-anchor")],"interpretations":[],"links":[],"cursor":{"position":27,"step_id":"return","offset":0}}
    for v in versions:raw["facts"].extend(v["state"]["facts"])
    return raw,[v["state"] for v in versions]
def fixture():
    root=Path(os.environ["LOGICAL_IDENTITY_REVIEW_BUNDLE"])
    raw,rows=load(root,"logical-two-run.zip","run-569157a5133d/memory.json")
    assert len(raw["facts"])==9 and len(rows)==2
    return root,raw,rows
def test_new_logical_owner_reviews_and_old_exact_outputs():
    root,raw,rows=fixture();before=copy.deepcopy(raw)
    assert snapshot_digest(raw)=="96b2dd2a55b08e4f9a60365db849790367153fd74876e2fe67ed2d6f58a565c5"
    for s in rows:
        owner=s["owner"];r=review_identity(raw,s["receipt"],s["identity_registration"],owner=owner,evidence_dir=root)
        assert r["identity_id"]==s["fruit_id"] and r["version"]==2
        assert r["previous_registration_sha256"]==s["identity_registration"]["registration_sha256"]
        e=r["evidence_scale"]["E2"]
        assert e["state"]=="REAL_LOCAL_RECORD" and e["exact_tested_commit"]=="b3d012ed3959d10f5154ec629edf8546b34b994c"
        assert e["scope"]==("SARA_HOSTED_CCRO_LOGICAL_VAGUS_ADMISSION_NOT_STANDALONE" if owner=="CCRO" else "SARA_LOGICAL_VAGUS_ADMISSION")
        assert e["runtime_host"]=="divibisoul/SARA" and e["standalone_ccro_runtime"] is False
        assert all(r["evidence_scale"][k]["state"]=="LACUNA" for k in ("E3","E4","E5"))
        assert r["partner"]["state"]=="LACUNA" and not r["herdada"] and not r["canonical_promotion"]
        assert verify_review(raw,s["receipt"],s["identity_registration"],r,owner=owner,evidence_dir=root)==r
        assert review_identity(raw,s["receipt"],s["identity_registration"],owner=owner)["evidence_scale"]["E2"]["state"]=="LACUNA"
        from jsonschema import Draft202012Validator
        schema=json.loads((Path(__file__).resolve().parents[1]/"schemas/ccro-sandhi-identity-review.v2.schema.json").read_text());Draft202012Validator(schema).validate(r)
    assert raw==before
    oldroot=Path(os.environ["IDENTITY_REVIEW_BUNDLE"]);c=load_review_catalog()
    old,rows=load(oldroot,"ten-run.zip",c["archive"]["memory_path"])
    baseline=json.loads((root/"old-v2-baseline.json").read_text())
    for s in rows:
        r=review_identity(old,s["receipt"],s["identity_registration"],owner=s["owner"],evidence_dir=oldroot)
        assert hashlib.sha256(json.dumps(r,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()).hexdigest()==baseline[s["owner"]]["serialized_sha256"]
        assert r["review_sha256"]==baseline[s["owner"]]["review_sha256"] and r["evidence_scale"]["E2"]["state"]==baseline[s["owner"]]["E2"]
    assert baseline["SARA"]["E2"]==baseline["CCRO"]["E2"]=="LACUNA"

def test_new_logical_review_rejects_wrong_evidence_and_identity(tmp_path,monkeypatch):
    root,raw,rows=fixture();s=rows[0];owner=s["owner"]
    with pytest.raises(ValueError):review_identity(raw,s["receipt"],s["identity_registration"],owner="N02",evidence_dir=root)
    changed=copy.deepcopy(raw);changed["facts"].append(make_fact("unknown",b"new","fixture"))
    with pytest.raises(ValueError):review_identity(changed,s["receipt"],s["identity_registration"],owner=owner,evidence_dir=root)
    bad=copy.deepcopy(s["receipt"]);bad["record_sha256"]="0"*64
    with pytest.raises(ValueError):review_identity(raw,bad,s["identity_registration"],owner=owner,evidence_dir=root)
    copytree(root,tmp_path/"copy");p=tmp_path/"copy"
    for relative in ("logical-two-run.zip","sources/SARA.logical-owner.source",f"evidence/{owner}-manifestation-record.json","run-569157a5133d/native-results.json"):
        f=p/relative;original=f.read_bytes();f.write_bytes(original+b"\n")
        with pytest.raises(ValueError):review_identity(raw,s["receipt"],s["identity_registration"],owner=owner,evidence_dir=p)
        f.write_bytes(original)
    from ccro_cycle import sandhi_identity_review as module
    monkeypatch.setattr(module,"LOGICAL_CATALOG_SHA256","0"*64)
    with pytest.raises(ValueError):review_identity(raw,s["receipt"],s["identity_registration"],owner=owner,evidence_dir=root)

def test_review_catalog_declared_in_wheel_package_data():
    import tomllib
    config=tomllib.loads((Path(__file__).resolve().parents[1]/"pyproject.toml").read_text())
    data=config["tool"]["setuptools"]["package-data"]["ccro_cycle.data"]
    assert "ccro-sandhi-identity-review-catalog.v1.json" in data
    assert "ccro-sandhi-identity-review-catalog.logical.v1.json" in data
