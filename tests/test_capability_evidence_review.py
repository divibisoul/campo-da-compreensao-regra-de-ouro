import pytest
from ccro_cycle.capability_evidence_review import load_evidence_review,assess_recovery_evidence_review

def test_review_extends_without_rewriting_ancestor_or_promoting_boundary():
    a=load_evidence_review();p=assess_recovery_evidence_review(a)
    assert p["historical_sources_total"]==14 and p["historical_gaps_reviewed"]==6
    assert p["current_local_native_mechanisms_referenced"]==4
    assert p["current_boundary_only_referenced"]==2 and not p["runtime_activation"]
    assert p["openmind"]=="LACUNA" and not p["herdada"]
    x=next(r for r in a["rows"] if r["id"]=="Octos")
    x["current"]["scope"]="CURRENT_NATIVE_EXECUTION"
    with pytest.raises(ValueError,match="RECOVERY_REVIEW_SCOPE_PROMOTION"):assess_recovery_evidence_review(a)
    a=load_evidence_review();a["unreopened_remaining"].pop()
    with pytest.raises(ValueError,match="RECOVERY_REVIEW_OMITTED_SOURCE"):assess_recovery_evidence_review(a)
    print({"scope":"ACTUAL_RECOVERY_REFERENCE_REVIEW_NOT_NEW_RUNTIME",**p})
