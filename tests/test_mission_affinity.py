from copy import deepcopy
import pytest
from ccro_cycle.mission_affinity import (load_affinity_view,assess_affinity_view,verify_combined_coverage,
    load_genealogy_audit,assess_genealogy_audit)

def test_one_mission_relational_view_all_sources():
    a=assess_affinity_view(load_affinity_view())
    assert a["source_count"]==53 and a["source_export_lacuna"]==[25,31,33]
    assert a["chronological_prefix_preserved"] and not a["source_texts_edited"]
    assert verify_combined_coverage(a["source_ids"])["all_source_references_accounted"]
    with pytest.raises(ValueError,match="AFFINITY_INCOMPLETE_SINGLE_MISSION"):
        verify_combined_coverage(a["source_ids"][:-1])
    x=load_affinity_view(); x["groups"][0]["primary"].pop()
    with pytest.raises(ValueError,match="AFFINITY_SOURCE_LOSS_OR_DUPLICATION"):assess_affinity_view(x)
    print({"scope":"ALL_MISSION_SOURCE_REFERENCES_RELATIONAL",**a})

def test_audit_genealogy_without_false_ancestry_or_cohort():
    s=load_genealogy_audit()
    r=assess_genealogy_audit(s)
    assert r["record_count"]==17 and r["historical_catalog_count"]==10
    assert r["observed_local_predecessor_pairs"]==1 and r["observed_source_review_pairs"]==2
    assert r["birth_cohorts_verified"]==0 and r["native_inheritance_verified"]==0
    s["records"][0]["relations"]["ancestral"]["refs"]=[s["records"][0]["fruit_id"]]
    with pytest.raises(ValueError,match="DANGLING_OR_SELF_CAUSE"):assess_genealogy_audit(s)
    s=load_genealogy_audit();s["records"][0]["herdada"]=True
    with pytest.raises(ValueError,match="NO_FALSE_HERITAGE"):assess_genealogy_audit(s)
    print({"scope":"SANDHI_IDENTITY_GENEALOGY_REVIEW",**r})
