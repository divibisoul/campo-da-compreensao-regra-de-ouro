from copy import deepcopy
import pytest
from ccro_cycle.capability_genealogy import load_capability_genealogy, validate_capability_genealogy
from ccro_cycle.sandhi_network import load_constitution, validate_constitution

def test_additive_genealogy_exact_snapshot_and_unchanged_constitution():
    m=load_capability_genealogy(); result=validate_capability_genealogy(m)
    assert result["valid"] and result["scope"]=="STRUCTURAL_ONLY"
    assert result["capability_count"]==16 and result["historical_source_count"]==14
    assert len(m["refs"])==15 and m["audit_anchor"]["heads"]==964
    assert all(not r["merged"] and r["draft"] for r in m["refs"].values())
    old=validate_constitution(load_constitution())
    assert old["valid"] and (old["new_count"],old["prior_count"])==(24,33)

@pytest.mark.parametrize("path,value", [
    (["audit_anchor","heads"],965), (["prior_inventory","superseded"],True),
    (["refs","SARA68","base"],"0"*40), (["refs","N07-208","tree"],"0"*40),
    (["capabilities",0,"deployment_state"],"DEPLOYED"), (["capabilities",0,"canonical_promotion"],True),
    (["capabilities",0,"source","pin"],"wrong"), (["capabilities",0,"fplr","F","id"],"RG-00"),
    (["capabilities",0,"inherits"],["UNKNOWN"]), (["capabilities",0,"ref"],[]),
    (["capabilities",10,"evidence_group"],"invented"), (["unresolved_concurrent","ten_owner_case","independent_reopen"],"VERIFIED"),
    (["all_27_positions_executed"],True), (["all_964_branches_executed"],True),
    (["historical_sources",11,"pin"],"0"*40), (["historical_sources",11,"current_state"],"RESTORED_BOUNDED_LOCAL"),
])
def test_tamper_or_promotion_fails(path,value):
    m=deepcopy(load_capability_genealogy()); node=m
    for k in path[:-1]:node=node[k]
    node[path[-1]]=value
    result=validate_capability_genealogy(m)
    assert not result["valid"] and result["snapshot_sha256"] is None

def test_missing_unknown_and_malformed_rows_fail_closed():
    m=load_capability_genealogy();m["capabilities"].pop()
    assert not validate_capability_genealogy(m)["valid"]
    m=load_capability_genealogy();m["refs"]["other"]={}
    assert not validate_capability_genealogy(m)["valid"]
    m=load_capability_genealogy();m["capabilities"]=[{}]
    assert not validate_capability_genealogy(m)["valid"]
    assert not validate_capability_genealogy([])["valid"]
