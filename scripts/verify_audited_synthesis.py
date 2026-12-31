"""Execute bounded local 19–21 from the exact protected predecessor fixture."""
from copy import deepcopy
import json
from pathlib import Path
import sys
from ccro_cycle.mission_affinity import assess_affinity_view,load_affinity_view
from ccro_cycle.matrix_audited_synthesis import run_audited_synthesis,apply_audited_index_repair
from ccro_cycle.matrix_learning_return import register_return
from ccro_cycle.sandhi_birth import record_protected_cycle,_index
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
receipt=run_audited_synthesis(saved,source_ids=ids,n07_root=root,**inputs)
assert receipt["local_positions"]==list(range(1,22))
assert receipt["parent_fruit"]==birth["summary"]["fruit"] and saved==original
assert not receipt["native_manifestation_verified"] and not receipt["new_sandhi_registered"]
try:
    apply_audited_index_repair(saved,_index(source["facts"]),source_ids=ids[:-1],n07_root=root,**inputs)
except ValueError as exc:
    assert str(exc)=="AFFINITY_INCOMPLETE_SINGLE_MISSION"
else:
    raise AssertionError("missing directive accepted")
assert saved==original
print(json.dumps({"scope":"ACTUAL_LOCAL_AUDITED_SYNTHESIS","receipt":receipt},sort_keys=True))
