"""Reexame independente do extrato publicado. A assinatura é conferida no CI integrado."""
import json
import sys
from pathlib import Path
from copy import deepcopy
from itertools import combinations

import jsonschema
from ccro_cycle.matrix_3x1 import topology, audit, PHASES
from ccro_cycle.matrix_cycles import _digest

HERE = Path(__file__).resolve().parent


def test_graph():
    full = set(topology())
    base = audit(full, scope="LOCAL_INDEX_ONLY")
    checks = []
    waiting = 0
    # Each omission set is a controlled counterexample, never an external observation.
    for size in (1,2,3):
        count = 0
        for lost in combinations(sorted(full), size):
            partial = full.difference(lost)
            r = audit(partial, scope="LOCAL_INDEX_ONLY")
            assert r["state"] == "PAUSED_CONFLICT" and r["missing"] == list(lost)
            assert r["resume_at"] == "B/Sr" and r["gamma"][0] < 18
            assert r["cost"] == sorted(set(r["cost"]),reverse=True)
            assert r["cost"][-1] == len(lost)+len(r["blocked"])
            for item in lost:
                restored = audit(partial|{item}, scope="LOCAL_INDEX_ONLY")
                assert restored["gamma"][0] >= r["gamma"][0]
                assert restored["cost"][-1] <= r["cost"][-1]
                if restored["cost"][-1] == r["cost"][-1]:
                    assert item in restored["blocked"]
                    waiting += 1
            assert audit(partial.union(lost), scope="LOCAL_INDEX_ONLY") == base
            count += 1
        checks.append(count)
    assert checks == [27,351,2925]
    return {"partial_restorations_waiting_for_dependency":waiting, "omissions_by_size":checks, "paused_and_rechecked":sum(checks), "base":base}


def check(entry):
    schema = json.loads(Path("schemas/ro-ciclo-30.v2.schema.json").read_bytes())
    jsonschema.validate(entry,schema)
    matrix = entry["matriz_3x1"]
    body = {**entry,"schema":"RO-CICLO-30.v1"}
    del body["matriz_3x1"]
    inner = matrix["matriz_1"]
    macro = matrix["matriz_2"]
    summary = matrix["matriz_3"]
    nine = matrix["registro_sandhi"]
    assert nine["8_promocao_fundamento_L1"] == body["promovido_a_fundamento"]
    assert nine["9_escada_jaco_360"] == [r["record_sha256"] for r in body["degrau_jaco_e_retorno"]["descent"]]
    assert nine["7_relacao_triuna_interna"] == [body["relacao_triuna"][p]["hash"] for p in PHASES]
    assert nine["3_fruto_dual"] == {key:_digest(body[key]) for key in ("preventivo","generativo")}
    assert nine["4_relacao_parceiro"] == {"request":body["review_id"],"return":body["hash_factual"]}
    assert nine["5_infinito_finito"]["cycle"] == body["cycle"]
    seals = {}
    for key,deps in topology().items():
        seals[key] = _digest([key,inner.get(key),[seals[k] for k in deps],body["hash_factual"],body["review_id"]])
        if key in macro:
            assert macro[key]==seals[key]
    assert summary["seal"] == _digest([seals,body])
    assert summary["coverage"] == audit(set(inner)|set(macro),scope=body["scope"])


def redacted_replay():
    proof = json.loads((HERE/"retorno.json").read_bytes())
    entry = proof["entry"]
    check(entry)
    refused = 0
    for group in ("matriz_1","matriz_2"):
        for key in entry["matriz_3x1"][group]:
            damaged = deepcopy(entry)
            mapping = damaged["matriz_3x1"][group]
            if group=="matriz_1":
                mapping[key]["observation"]="0"*64
            else:
                mapping[key]="0"*64
            try:
                check(damaged)
            except AssertionError:
                refused+=1
            else:
                raise AssertionError(key)
    assert refused==27
    return {"digest_changes_detected":refused, "effect":"LOCAL_EXTRACT_ONLY"}


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Requer verificações de assert habilitadas")
    output=test_graph()
    if "--graph-only" not in sys.argv:
        output.update(redacted_replay())
    print(json.dumps(output,indent=2))
