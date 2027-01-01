"""Executar na raiz do CCRO com PYTHONPATH=src. Só escreve em diretório temporário."""
import json
import tempfile
from pathlib import Path
from hashlib import sha256
from ccro_cycle.engine_v2 import cycle
from ccro_cycle.horizon import build_horizon_queue, apply_horizon_cycle

data=Path("data")
source=data/"horizon-cycle.v2.json"
anchor=sha256(source.read_bytes()).hexdigest()
old=json.loads(source.read_bytes())
with tempfile.TemporaryDirectory() as temp:
    base=Path(temp)
    store=base/"runtime"
    evidence=base/"evidence"
    evidence.mkdir()
    result=cycle("RG-109", data/"tocha.v1.json", data/"rules.index.v1.json",
                 data/"engine-config.v1.json",data/"manifestations.v1.json",store,
                 data/"rg109-demo.received.json",evidence)
    def one(name):
        path,=(store/name).glob("*.json")
        return json.loads(path.read_bytes())
    queue=build_horizon_queue(one("cycles"), one("reapplications"),
                              json.loads((data/"rules.index.v1.json").read_bytes())["current_horizon_id"])
    def index(rows):
        items={r["target_id"]:r["target_type"] for r in rows["items"]}
        assert len(items)==len(rows["items"])==rows["manifest"]["target_count"]
        return items
    a,b=index(old),index(queue)
    added=sorted(b.keys()-a.keys())
    missing=sorted(a.keys()-b.keys())
    conflicts=sorted(k for k in a.keys()&b.keys() if a[k]!=b[k])
    assert anchor==sha256(source.read_bytes()).hexdigest()
    assert not queue["cycle_executed"] and not result["cycle_executed"]
    config=json.loads((data/"engine-config.v1.json").read_bytes())
    other=base/"without-criteria.json"
    other.write_text(json.dumps({**config,"gate_criteria":[]}))
    control=base/"control"
    cycle("RG-109",data/"tocha.v1.json",data/"rules.index.v1.json",other,
          data/"manifestations.v1.json",control,data/"rg109-demo.received.json",evidence)
    path,=(control/"reapplications").glob("*.json")
    counter={x["target_id"] for x in json.loads(path.read_bytes())["targets"]}
    previous="RGA-RG-109-GATE-CRITERIA-MISSING"
    assert missing==[previous] and previous in counter and not conflicts
    assert set(added)==({f"RO-ORG-{i:02d}" for i in range(1,20)}
                         |{f"T{i:02d}" for i in range(1,15)}
                         |{f"CLASS-SLOT-{i:02d}" for i in range(1,7)})
    shadow={k:{"status":"SHARED" if k in a and k in b else "NEW" if k in b else "HISTORICAL_ONLY",
               "target_type":b.get(k,a.get(k))} for k in sorted(set(a)|set(b))}
    assert set(a)<=shadow.keys() and set(b)<=shadow.keys()
    assert source.read_bytes() and sha256(source.read_bytes()).hexdigest()==anchor
    print(json.dumps(dict(shadow_count=len(shadow),historical_only=missing,
        restored_without_gate_criteria=previous in counter,shadow=shadow,source_sha256=anchor,stored=len(a),generated=len(b),
        added=added,missing=missing,type_conflicts=conflicts,scope="RG109_LOCAL_READ_ONLY",
        executed=False,canonical_promotion=False),ensure_ascii=False,indent=2))
