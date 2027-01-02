"""Proof of local first-position recognition from actual previously tested third cycle."""
import json
import sys
from pathlib import Path
from ccro_cycle.matrix_next_cycle_review import recognize_next_cycle
from ccro_cycle.matrix_third_local_cycle import record_third_local_cycle
from ccro_cycle.mission_affinity import load_affinity_view,assess_affinity_view
from ccro_cycle.matrix_learning_return import register_return
from ccro_cycle.sandhi_birth import record_protected_cycle
from test_matrix_learning_pair_review import MatrixLearningPairTests as Pair
from test_matrix_learning_return import REPLY,KEY,NONCE

root=Path(sys.argv[1]);Pair.setUpClass();case=Pair()
inputs=dict(fact_refs=case.refs,continuation_receipt=case.prior,prior_fruit_id=case.fruit_id,
            expected_recorded_snapshot_sha256=case.snapshot,request=case.proposal(),key=KEY,nonce=NONCE)
source=register_return(case.state,outer=REPLY,**inputs)
birth=record_protected_cycle(source,n07_root=root,**inputs)
ids=assess_affinity_view(load_affinity_view())["source_ids"]
third=record_third_local_cycle(birth["state"],source_ids=ids,n07_root=root,**inputs)
# The public prior evidence is a pinned expectation, never replacement of the proof.
assert third["summary"]["fruit_id"]=="SANDHI-FRUIT:ef93085258bc9f9ca0ed98518a06e8e3873a8bf748639e422acd753fefef01d1"
assert third["summary"]["record_sha256"]=="102dcc4eefb2aad9cf14accb9867287f6df3ce99d9f754d873b050d2dc70c922"
r=recognize_next_cycle(third["state"],source_ids=ids,n07_root=root,**inputs)
assert r["position"]["position"]==1 and r["position"]["cycle_id"]==third["summary"]["next_cycle_id"]
assert r["learning_context"]["prior_local_fruit_id"]==third["summary"]["fruit_id"]
assert r["position"]["source_export_lacuna"]==[25,31,33]
assert r["native_effect"]=="NOT_EXECUTED" and not r["herdada"]
try:
    recognize_next_cycle(third["state"],source_ids=ids[:-1],n07_root=root,**inputs)
except ValueError as exc:assert str(exc)=="AFFINITY_INCOMPLETE_SINGLE_MISSION"
else:raise AssertionError("omitted directive accepted")
print(json.dumps({"scope":"ACTUAL_LOCAL_NEXT_CYCLE_POSITION_1_RECOGNITION","review":r},sort_keys=True))
