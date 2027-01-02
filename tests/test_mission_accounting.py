from copy import deepcopy
import pytest
from ccro_cycle.mission_accounting import load_accounting,review_accounting

def test_count_actual_source_records_and_pending_criteria():
    r=review_accounting(load_accounting())
    assert r["original_sources"]==50 and r["appended_directives"]==2
    assert r["text_messages"]==49 and r["image_messages"]==1
    assert r["open_criteria_occurrences"]==87 and r["sources_with_open_criteria"]==47
    assert r["reciprocal_pairs"]==182 and r["reciprocal_directions"]==364
    assert r["chronological_successors"]==49
    assert {k:v["count"] for k,v in r["fplr"]["counts"].items()}=={"FOUNDATION":58,"PRINCIPLE":72,"LAW":83,"RULE":87}
    assert r["fplr"]["total_identifiers"]==300 and r["historical_abandonment_count"] is None
    assert r["original_prefix_preserved"] and not r["runtime_verified"] and not r["canonical_promotion"]
    print({"scope":"ACTUAL_SOURCE_ACCOUNTING_NOT_RUNTIME",**r})

def test_cannot_close_or_move_pending_criteria_without_revision():
    a=load_accounting()
    a["open_checks_by_source"][0]["open_checks"].pop()
    with pytest.raises(ValueError,match="ACCOUNTING_OPEN_CRITERIA_CHANGED"):review_accounting(a)
    a=load_accounting();a["open_checks_by_source"][0],a["open_checks_by_source"][1]=a["open_checks_by_source"][1],a["open_checks_by_source"][0]
    with pytest.raises(ValueError,match="ACCOUNTING_SOURCE_BINDING"):review_accounting(a)
    a=load_accounting();a["historical_abandonment_count"]=87
    with pytest.raises(ValueError,match="ACCOUNTING_EPISTEMIC_SCOPE"):review_accounting(a)
    a=load_accounting();a["append_entries"].pop()
    with pytest.raises(ValueError,match="ACCOUNTING_APPEND_SOURCE_CHANGED"):review_accounting(a)
