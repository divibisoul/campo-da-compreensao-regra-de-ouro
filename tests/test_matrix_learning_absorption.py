from copy import deepcopy
import json
from ccro_cycle.matrix_cycles import make_fact,_digest
from ccro_cycle.matrix_initial_pilot import _canonical
from ccro_cycle.genealogy_graph import load_genealogy_graph
from ccro_cycle.matrix_learning_ancestry import record_ancestral_source_pilots
from ccro_cycle.matrix_learning_absorption import prepare_foundational_absorption,verify_foundational_absorption
import pytest

def test_root_absorption_links_two_typed_sources_and_rejects_drift():
    anchor=next(r for r in load_genealogy_graph()["nodes"] if r["id"]=="DF-F04")
    original={"facts":[make_fact("ancestral-source-anchor",_canonical(anchor),"HISTORICAL_SOURCE_RECORD")],
              "interpretations":[],"links":[],"cursor":{"position":1,"step_id":"discipline-source-local","offset":0}}
    registered=record_ancestral_source_pilots(original)
    before=deepcopy(registered["state"])
    result=prepare_foundational_absorption(original,registered["state"])
    plan=result["relation_plan"]
    assert [r["fruit_goal"] for r in plan["relations"]]==[
        "IDENTIFY_AND_PRESERVE_ORIGIN","AUTOIMMUNE_PREVENTIVE",
        "AUTOEVOLUTIONARY_INVARIANT","AUTOEVOLUTIONARY_OPERATIVE"]
    assert all(len(r["dual_sources"])==2 and len(r["phases"])==3 for r in plan["relations"])
    # Python equality alone treats zero and False as equal. Preserve JSON types.
    changed = deepcopy(result)
    changed["training_authorized"] = 0
    with pytest.raises(ValueError, match="ABSORPTION_CONTEXT"):
        verify_foundational_absorption(original, registered["state"], changed)
    assert result==verify_foundational_absorption(original,registered["state"],result)
    bad=deepcopy(result);bad["data"]["source_context"]["source_fruits"].pop()
    bad["data"]["source_context_sha256"]=_digest(bad["data"]["source_context"])
    bad["data_sha256"]=_digest(bad["data"])
    with pytest.raises(ValueError,match="ABSORPTION_CONTEXT"):
        verify_foundational_absorption(original,registered["state"],bad)
    bad=deepcopy(result);bad["relation_plan"]["herdada"]=True
    bad["data"]["relation_plan_sha256"]=_digest(bad["relation_plan"])
    with pytest.raises(ValueError,match="ABSORPTION_CONTEXT"):
        verify_foundational_absorption(original,registered["state"],bad)
    assert registered["state"]==before and not plan["attributes_added"] and not plan["herdada"]
    print(json.dumps(result,sort_keys=True,ensure_ascii=True))
