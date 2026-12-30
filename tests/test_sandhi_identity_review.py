import os,json,copy
from pathlib import Path
import pytest
from ccro_cycle.sandhi_identity_review import load_review_catalog,review_identity,verify_review

def test_exact_owner_operation_catalog():
    c=load_review_catalog();r={x["owner"]:x for x in c["records"]}
    assert len(r)==10
    assert r["N02"]["operation"]=="soul.vagus.regulate@1.0.0" and r["N03"]["operation"]=="audio.transform"
    assert r["N07"]["operation"]=="neural.learn@1.0.0"
    assert "peer-reference" not in str(r["N02"]["fplr"]) and "matrix-six-role" not in str(r["N07"]["fplr"])
    assert not r["SARA"]["e2_eligible"] and not r["CCRO"]["e2_eligible"]

@pytest.mark.skipif(not os.getenv("IDENTITY_REVIEW_BUNDLE"),reason="Exact archive and source artifacts required; no effect replay")
def test_archive_review_and_tampering():
    from zipfile import ZipFile
    from ccro_cycle.matrix_cycles import make_fact
    root=Path(os.environ["IDENTITY_REVIEW_BUNDLE"]);c=load_review_catalog()
    with ZipFile(root/"ten-run.zip") as z: versions=json.loads(z.read(c["archive"]["memory_path"]))
    raw={"facts":[make_fact("SANDHI-ROOT-ANCHOR",json.dumps({"ccro_commit":"58ed7210cd38af28a7a309a84342eaf651636bd3","scope":"constitution reference"},sort_keys=True,separators=(",",":")).encode(),"constitution-anchor")],"interpretations":[],"links":[],"cursor":{"position":27,"step_id":"return","offset":0}}
    for v in versions:raw["facts"].extend(v["state"]["facts"])
    original=copy.deepcopy(raw);count=0
    for v in versions:
        s=v["state"];r=review_identity(raw,s["receipt"],s["identity_registration"],owner=s["owner"],evidence_dir=root)
        from jsonschema import Draft202012Validator
        schema=json.loads((Path(__file__).resolve().parents[1]/"schemas/ccro-sandhi-identity-review.v2.schema.json").read_text())
        Draft202012Validator(schema).validate(r)
        assert r["identity_id"]==s["fruit_id"] and r["version"]==2
        assert r["previous_registration_sha256"]==s["identity_registration"]["registration_sha256"]
        assert r["operation_fplr"]["state"] in ("EXISTING_TYPED_SOURCE","CANDIDATE_SOURCE_DERIVED")
        assert not r["herdada"] and not r["canonical_promotion"] and not r["runtime_activation"]
        assert r["evidence_scale"]["E3"]["state"]=="LACUNA" and r["evidence_scale"]["E5"]["state"]=="LACUNA"
        assert verify_review(raw,s["receipt"],s["identity_registration"],r,owner=s["owner"],evidence_dir=root)==r
        if r["evidence_scale"]["E2"]["state"]=="REAL_LOCAL_RECORD":count+=1
        bad=copy.deepcopy(r);bad["herdada"]=True
        with pytest.raises(ValueError):verify_review(raw,s["receipt"],s["identity_registration"],bad,owner=s["owner"],evidence_dir=root)
        missing=review_identity(raw,s["receipt"],s["identity_registration"],owner=s["owner"])
        assert missing["evidence_scale"]["E2"]["state"]=="LACUNA"
    assert count==8 and raw==original

@pytest.mark.skipif(not os.getenv("IDENTITY_REVIEW_BUNDLE"),reason="Exact archive and source artifacts required; no effect replay")
def test_review_rejects_wrong_source_head_owner_or_stale_snapshot(tmp_path):
    from zipfile import ZipFile
    from shutil import copytree
    from ccro_cycle.matrix_cycles import make_fact
    root=Path(os.environ["IDENTITY_REVIEW_BUNDLE"]);c=load_review_catalog()
    with ZipFile(root/"ten-run.zip") as z: versions=json.loads(z.read(c["archive"]["memory_path"]))
    raw={"facts":[make_fact("SANDHI-ROOT-ANCHOR",json.dumps({"ccro_commit":"58ed7210cd38af28a7a309a84342eaf651636bd3","scope":"constitution reference"},sort_keys=True,separators=(",",":")).encode(),"constitution-anchor")],"interpretations":[],"links":[],"cursor":{"position":27,"step_id":"return","offset":0}}
    for v in versions:raw["facts"].extend(v["state"]["facts"])
    s=next(v["state"] for v in versions if v["state"]["owner"]=="N02")
    with pytest.raises(ValueError):review_identity(raw,s["receipt"],s["identity_registration"],owner="N03",evidence_dir=root)
    altered=copy.deepcopy(raw);altered["facts"].append(make_fact("later","new".encode(),"fixture"))
    with pytest.raises(ValueError):review_identity(altered,s["receipt"],s["identity_registration"],owner="N02",evidence_dir=root)
    copytree(root,tmp_path/"evidence")
    p=tmp_path/"evidence"
    bad=p/"sources/N02.source";bad.write_bytes(bad.read_bytes()+b"\n")
    with pytest.raises(ValueError):review_identity(raw,s["receipt"],s["identity_registration"],owner="N02",evidence_dir=p)
    bad.write_bytes((root/"sources/N02.source").read_bytes())
    # A later manifest claiming some other head is not review evidence.
    bad=p/"evidence/N02-manifestation-record.json";rec=json.loads(bad.read_text());rec["artifact_ref"]["source_commit"]="0"*40;bad.write_text(json.dumps(rec))
    with pytest.raises(ValueError):review_identity(raw,s["receipt"],s["identity_registration"],owner="N02",evidence_dir=p)
