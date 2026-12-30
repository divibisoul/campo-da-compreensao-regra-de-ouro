import copy
import pytest
from ccro_cycle.matrix_cycles import make_fact, snapshot_digest
from ccro_cycle.nested_foundations import create_nested_graph
from ccro_cycle.sandhi_fruit import record_sandhi_fruit
from ccro_cycle.sandhi_identity import register_identity, verify_identity, project_identity

def fixture():
    owner="N02"
    g=create_nested_graph(owner.lower(),"component",owner)
    state={"facts":[make_fact(f"ev-{i}",f"event {i}".encode(),"test") for i in range(3)],
           "interpretations":[],"links":[],"cursor":{"position":27,"step_id":"return","offset":0}}
    phases=[{"phase":p,"evidence_fact_id":f"ev-{i}","evidence_sha256":state["facts"][i]["sha256"],"outcome":"OBSERVED","previous_evidence_fact_id":None if not i else f"ev-{i-1}"} for i,p in enumerate(("BEGINNING","MIDDLE","END"))]
    out=record_sandhi_fruit(g,state,instance_id=owner.lower(),cycle_id="a",next_cycle_id="b",prior_fruit_id=None,fruit_poles={"structuring":"contract","manifesting":"effect"},phases=phases)
    return out["state"],out["receipt"]

def test_registration_exact_identity_and_no_claim():
    state,receipt=fixture(); before=copy.deepcopy(state)
    identity=register_identity(state,receipt,owner="N02")
    assert state==before and identity["identity_id"]==receipt["fruit_id"]
    assert identity["version"]==1 and identity["previous_registration_sha256"] is None
    assert identity["identity_fplr"]["scope"]=="REGISTRATION_POLICY"
    assert len(identity["fruit_fplr"]["rules"])==9
    assert identity["partner"]["state"]=="LACUNA"
    assert identity["review"]["state"]=="LACUNA"
    assert identity["evidence_scale"]["E5"]["state"]=="LACUNA"
    assert identity["herdada"] is False and identity["canonical_promotion"] is False
    assert verify_identity(state,receipt,identity,owner="N02")==identity

def test_tamper_receipt_or_metadata_never_verifies():
    state,receipt=fixture(); identity=register_identity(state,receipt,owner="N02")
    for key,val in [("identity_id","invented"),("herdada",True),("partner",{"state":"REAL","id":"N03"})]:
        changed=copy.deepcopy(identity);changed[key]=val
        with pytest.raises(ValueError):verify_identity(state,receipt,changed,owner="N02")
    bad=copy.deepcopy(receipt);bad["fruit_poles"]["manifesting"]="invented"
    with pytest.raises(ValueError):register_identity(state,bad,owner="N02")
    with pytest.raises(ValueError):register_identity(state,receipt,owner="N03")

def test_legacy_projection_not_registration():
    state,receipt=fixture(); before=snapshot_digest(state)
    projected=project_identity(state,receipt,owner="N02")
    assert projected["identity_id"]==receipt["fruit_id"]
    assert projected["registration_state"]=="LEGACY_REGISTRATION_LACUNA"
    assert projected["registered"] is False and snapshot_digest(state)==before
    with pytest.raises(ValueError):verify_identity(state,receipt,projected,owner="N02")

def test_schema_shape_and_prefix_stability():
    import json
    from pathlib import Path
    state,receipt=fixture(); identity=register_identity(state,receipt,owner="N02")
    schema=json.loads((Path(__file__).resolve().parents[1]/"schemas/ccro-sandhi-identity-registration.v1.schema.json").read_text())
    assert set(identity)==set(schema["required"])==set(schema["properties"])
    state["facts"].append(make_fact("later","later unrelated fact".encode(),"test"))
    assert verify_identity(state,receipt,identity,owner="N02")==identity
    state["facts"][0]["sha256"]="0"*64
    with pytest.raises(ValueError):verify_identity(state,receipt,identity,owner="N02")

def test_native_recovery_record_binding_and_schema():
    # Synthetic immutable recovery-shaped record, not proof of actual mutation.
    import base64,json,hashlib
    from pathlib import Path
    from ccro_cycle.sandhi_network import make_domain_event
    from jsonschema import Draft202012Validator
    owner="CCRO";g=create_nested_graph(owner.lower(),"MESO",owner)
    check={"fidelity":True,"coherence":True,"responsibility":True,"finite_cases_passed":3,"finite_cases_total":3}
    raw=json.dumps({"origin":"N02","target":owner}).encode()
    record={"body_b64":base64.b64encode(raw).decode(),"sha256":hashlib.sha256(raw).hexdigest()}
    labels=["SPANDA_PULSE","DHARMA_CHECK","SANDHI_COMMIT"]
    proofs=[{},{"request":record,"checks":check,"authenticated_correction":True},{}]
    state={"facts":[make_fact(f"ev-{i}",json.dumps({"kind":label,"proof":proof}).encode(),"fixture") for i,(label,proof) in enumerate(zip(labels,proofs))],"interpretations":[],"links":[],"cursor":{"position":27,"step_id":"return","offset":0}}
    phases=[{"phase":p,"evidence_fact_id":f"ev-{i}","evidence_sha256":state["facts"][i]["sha256"],"outcome":"OBSERVED","previous_evidence_fact_id":None if not i else f"ev-{i-1}"} for i,p in enumerate(("BEGINNING","MIDDLE","END"))]
    out=record_sandhi_fruit(g,state,instance_id=owner.lower(),cycle_id="a",next_cycle_id="b",prior_fruit_id=None,fruit_poles={"structuring":"contract","manifesting":"effect"},phases=phases)
    events=[make_domain_event(event_type=label,cycle_id="a",instance_id=owner.lower(),sequence=i,origin=owner,target="SARA",direction="INTERNAL",scale="MESO",evidence_fact_id=f"ev-{i}",evidence_sha256=phases[i]["evidence_sha256"],checks=check if i==1 else None,fruit_id=out["receipt"]["fruit_id"] if i==2 else None) for i,label in enumerate(labels)]
    identity=register_identity(out["state"],out["receipt"],owner=owner,domain_events=events)
    assert identity["partner"]["id"]=="N02"
    assert identity["triune_validation"]["checks"]==check
    assert identity["epistemic_state"]=="REAL_LOCAL_RECORD_ONLY"
    assert verify_identity(out["state"],out["receipt"],identity,owner=owner,domain_events=events)==identity
    schema=json.loads((Path(__file__).resolve().parents[1]/"schemas/ccro-sandhi-identity-registration.v1.schema.json").read_text())
    Draft202012Validator.check_schema(schema);Draft202012Validator(schema).validate(identity)
    events[1]["checks"]["fidelity"]=False
    with pytest.raises(ValueError):register_identity(out["state"],out["receipt"],owner=owner,domain_events=events)
    simple,receipt=fixture();Draft202012Validator(schema).validate(register_identity(simple,receipt,owner="N02"))
    Draft202012Validator(schema).validate(project_identity(simple,receipt,owner="N02"))
