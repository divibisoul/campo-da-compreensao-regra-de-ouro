from copy import deepcopy
import pytest
from ccro_cycle.soul_mission_audit import load_unified_mission,validate_mission_registry,review_cumulative_revision

def test_fifty_sources_and_dual_references_preserved():
    base=load_unified_mission()
    proof=validate_mission_registry(base)
    assert proof["entry_count"]==50
    assert proof["runtime_verified"] is False and proof["canonical_promotion"] is False
    edges={(e["from"],e["to"]) for e in proof["relations"]}
    assert all((b,a) in edges for a,b in edges)
    assert len(proof["chronology"])==98
    assert not any(e["causal_verified"] for e in proof["relations"]+proof["chronology"])

def test_reject_omission_reordering_and_reinterpretation_of_prior_source():
    rows=load_unified_mission()["entries"]
    for change in ("omit","swap","rewrite","fake"):
        bad=deepcopy(rows)
        if change=="omit":bad.pop(24)
        elif change=="swap":bad[0],bad[1]=bad[1],bad[0]
        elif change=="rewrite":bad[48]["requirements"]="SARA root"
        elif change=="fake":bad[-1]["canonical_promotion"]=True
        with pytest.raises(ValueError,match="MISSION_ANCESTRAL_PREFIX_CHANGED"):
            review_cumulative_revision(bad)
    assert review_cumulative_revision(rows)["append_count"]==0

def test_append_real_audit_integrator_as_later_directive_without_writing():
    base=load_unified_mission()
    rows=deepcopy(base["entries"])
    audit=base["audit_request"]
    rows.append({"number":51,"message_id":audit["message_id"],"timestamp_utc":audit["timestamp_utc"],
                 "source_verification":"ROOM_MESSAGE_READ","kind":"USER_DIRECTIVE",
                 "title":"Auditoria cumulativa","requirements":"Reunir os 50 pedidos prévios; verificar e aplicar correções.",
                 "related":[34,35,49,50],"evidence_and_gap":"Auditoria e execução permanecem distintas.",
                 "predecessor":rows[-1]["message_id"],"scope":"ONE_CUMULATIVE_SOUL_MISSION",
                 "canonical_promotion":False})
    before=deepcopy(rows)
    p=review_cumulative_revision(rows)
    assert p["entry_count"]==51 and p["append_count"]==1 and p["original_prefix_preserved"]
    assert rows==before and load_unified_mission()==base
    bad=deepcopy(rows);bad[-1]["related"]=[99]
    with pytest.raises(ValueError,match="MISSION_RELATION_BOUND"):
        review_cumulative_revision(bad)
    print({"scope":"CUMULATIVE_MISSION_REGISTRY","entry_count":50,"candidate_append_count":1,
           "registry_sha256":p["predecessor_registry_sha256"],"prior_prefix_preserved":True,
           "runtime_verified":False})
