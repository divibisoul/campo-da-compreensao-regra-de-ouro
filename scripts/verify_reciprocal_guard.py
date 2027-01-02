"""Run the real finite 22–24 guard on the pinned protected local predecessor."""
from copy import deepcopy
import json
from pathlib import Path
import sys
from time import monotonic_ns
from ccro_cycle.mission_affinity import assess_affinity_view,load_affinity_view
from ccro_cycle.matrix_reciprocal_guard import run_reciprocal_guard,review_index_candidate
from ccro_cycle.matrix_learning_return import register_return
from ccro_cycle.sandhi_birth import record_protected_cycle,_index,_policy
from test_matrix_learning_pair_review import MatrixLearningPairTests as Pair
from test_matrix_learning_return import REPLY,KEY,NONCE

root=Path(sys.argv[1])
Pair.setUpClass()
case=Pair()
inputs=dict(fact_refs=case.refs,continuation_receipt=case.prior,prior_fruit_id=case.fruit_id,
            expected_recorded_snapshot_sha256=case.snapshot,request=case.proposal(),key=KEY,nonce=NONCE)
source=register_return(case.state,outer=REPLY,**inputs)
birth=record_protected_cycle(source,n07_root=root,**inputs)
saved=birth["state"];original=deepcopy(saved)
ids=assess_affinity_view(load_affinity_view())["source_ids"]
start=monotonic_ns()
r=run_reciprocal_guard(saved,source_ids=ids,n07_root=root,**inputs)
assert r["local_positions"]==list(range(1,25)) and r["open_positions"]==[25,26,27]
assert r["parent_fruit"]==birth["summary"]["fruit"] and saved==original
assert not r["native_manifestation_verified"] and not r["new_sandhi_registered"]
p=r["positions"][-2]["proof"]
assert p["held"]["s4"]["pause_affected_operation"] and p["held"]["candidate_index"] is None
assert not p["recovered"]["s4"]["action_authorized"] and p["recovered"]["candidate_state"]=="RECOVERED"
try:
    review_index_candidate(saved,_index(source["facts"]),_policy(source["facts"]),source_ids=ids[:-1])
except ValueError as exc:assert str(exc)=="AFFINITY_INCOMPLETE_SINGLE_MISSION"
else:raise AssertionError("missing source accepted")
assert saved==original
print(json.dumps({"scope":"ACTUAL_LOCAL_RECIPROCAL_S4_GUARD","receipt":r,
                  "local_wall_ns":monotonic_ns()-start},sort_keys=True))
