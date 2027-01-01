"""Visão interpretativa auditável. Não altera a versão de nenhuma regra."""
from pathlib import Path
from hashlib import sha256
import json
from ccro_cycle.matrix_cycles import load_cycle_foundations
from ccro_cycle.matrix_27 import load_27_position_matrix
from ccro_cycle.cc2_ro2_gate import LAYERS, ROOT, CYCLES, _digest

source=Path("data/rules.index.v1.json")
rules=json.loads(source.read_bytes())
by_id={x["id"]:x for x in rules["rules"]}
model=load_27_position_matrix()
cycles=load_cycle_foundations()["cycles"]
assert _digest(cycles)==CYCLES
assert all(f"RG-{i:02d}" in by_id for i in range(116))
phases=[
 ("abertura_BS", ("abrir","articular","conceber"), ("forma e intenção","linguagem e discernimento"),
  ((98,), (21,91,11), (), (3,))),
 ("sustentacao_VL", ("acolher","equilibrar","amadurecer"), ("ordem e proteção","nutrição e medida"),
  ((61,), (109,113), (87,), (51,75))),
 ("transmutacao_SS", ("reconhecer limite","examinar contradição","abrir próximo ciclo"), ("limite e observação","reconhecimento e transformação"),
  ((0,110,115), (24,25,114), (49,78), (1,33)))]
rows=[]
for (phase,internal,flow,refs),pair,cycle in zip(phases,model["dual_nuclei"],cycles,strict=True):
    a,b=pair["members"]
    layers={}
    for layer,group in zip(LAYERS,refs,strict=True):
        ids=[f"RG-{i:02d}" for i in group]
        layers[layer]={"matrix_refs":[v["id"] for v in cycle[layer]],
                       "rg_interpretation_refs":ids,
                       "status":"INTERPRETATION" if ids else "SYMBOLIC_EMERGENCE_NO_DIRECT_RG"}
    rows.append(dict(phase=phase,pair=pair["id"],directions=[[a,b,flow[0]],[b,a,flow[1]]],
                     internal=internal,layers=layers))
assert len(rows)==3 and all(len(r["layers"])==4 and len(r["internal"])==3 for r in rows)
assert len({v for r in rows for layer in r["layers"].values() for v in layer["matrix_refs"]})==33
result=dict(scope="MODEL_INTERPRETATION_NOT_NATIVE_EXECUTION",technical_pair=ROOT,
            source_sha256=sha256(source.read_bytes()).hexdigest(),cycles_sha256=CYCLES,
            audit_laws=[v["name"] for v in model["audit_laws"]],matrix=rows,
            rg_source=[{k:by_id[f"RG-{i:02d}"].get(k) for k in ("id","summary","specification_state","cycle_executed")}
                       for i in range(116)],
            pending_originals=rules["missing_canonical_formulations"],
            differences={"RG-110":"Exige formulação de origem. O erro como combustível consta em RG-115.",
                         "RG-113":"Exige estado e proveniência para retomar. A proporcionalidade dos polos aparece em RG-114.",
                         "RG-87":"Coerência entre propósito, obrigação, permissão e resultado. Não prova causalidade física."})
print(json.dumps(result,ensure_ascii=False,indent=2))
