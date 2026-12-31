"""Verify third local fruit with actual bounded evidence, not a native learner."""
from copy import deepcopy
import json
from pathlib import Path
import sys
from time import monotonic_ns
from ccro_cycle.matrix_third_local_cycle import record_third_local_cycle
from ccro_cycle.mission_affinity import load_affinity_view,assess_affinity_view
from ccro_cycle.matrix_learning_return import register_return
from ccro_cycle.sandhi_birth import record_protected_cycle
from ccro_cycle.sandhi_fruit import _read_prior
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
result=record_third_local_cycle(saved,source_ids=ids,n07_root=root,**inputs)
summary=result["summary"];restored=json.loads(json.dumps(result["state"]))
assert summary["local_positions"]==list(range(1,28))
assert summary["parent"]==birth["summary"]["fruit"] and saved==original
assert summary["new_sandhi_registered"] and summary["reopened"]
assert restored["facts"][:-4]==saved["facts"]
assert _read_prior(restored)[summary["fruit_id"]]["prior_fruit_id"]==summary["parent"]
assert not summary["next_cycle_executed"] and not summary["native_manifestation_verified"]
assert not summary["herdada"] and not summary["durable_commit"]
assert len(summary["mctr_observations"])==9
print(json.dumps({"scope":"ACTUAL_LOCAL_MATRIX_THIRD_FRUIT","summary":summary,
                  "position_receipts":[p["position_receipt_sha256"] for p in result["positions"]],
                  "local_wall_ns":monotonic_ns()-start},sort_keys=True))
