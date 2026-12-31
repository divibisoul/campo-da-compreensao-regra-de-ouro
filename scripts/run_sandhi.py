"""Run with SARA/src and CCRO/src on PYTHONPATH. Use a fresh private directory."""
from pathlib import Path
import json,sys
from sara.bootstrap import build_default_system
from sara.memory.regenerative_memory import RegenerativeMemory
from ccro_cycle.matrix_27 import matrix_sandhi
from ccro_cycle.genealogy_graph import _impact_digest

def run(directory):
    from ccro_cycle.mission_application import apply_unified_mission, receipt
    mission = apply_unified_mission()
    directory.mkdir(mode=0o700, exist_ok=False)
    system=build_default_system(fail_closed=True)
    bus=system.components["vagus_bus"]
    steps,returns=[],[]
    def receive(event):
        evidence=event["payload"]["record"]
        if (event["correlation_id"]!=evidence["cycle"] or
                event["payload"]["digest"]!=_impact_digest(evidence) or
                event["causation_id"]!=evidence["events"][-1]["id"]):
            raise ValueError("unbound return")
        returns.append(event)
        history.append(evidence)
    bus.subscribe("cycle.step",steps.append)
    bus.subscribe("ccro.sandhi.observed",receive,target="CCRO.Matrix")
    history=[]
    for n,question in enumerate(["Examinar a origem das relações da matriz",
                                  "Verificar a continuidade do fruto anterior",
                                  "Auditar o retorno e a preservação da decisão ética"],1):
        cycle=f"matrix-review-{n}"
        steps.clear()
        system.sistema_vivo.process(question,cycle_id=cycle)
        fruit=matrix_sandhi(steps,history)
        path=str(directory/f"{n}.json")
        mem=RegenerativeMemory(persist_path=path)
        mem.store(fruit,label=cycle)
        if not mem.persist_if_configured():
            raise RuntimeError("Sandhi persistence unavailable")
        copy=RegenerativeMemory(persist_path=path)
        if not copy.load_if_configured() or not copy.verify_integrity():
            raise RuntimeError("Sandhi recovery failed")
        latest = copy.latest()
        if latest is None or latest.label != cycle or latest.state != fruit:
            raise ValueError("Sandhi recovered record mismatch")
        restored = latest.state
        head=_impact_digest(restored)
        bus.publish_sync("CCRO.Matrix","CCRO.Matrix","ccro.sandhi.observed",
                         {"digest":head,"cycle":cycle,"record":restored},correlation_id=cycle,
                         causation_id=steps[-1]["id"],provenance=fruit["hash_factual_imutavel"])
        if (len(returns) != n or returns[-1]["payload"]["digest"] != head
                or len(history) != n or history[-1] != restored):
            raise ValueError("Sandhi return missing or inconsistent")
        f=fruit["fruto_dual"]
        print(cycle,len(steps),f["preventivo"]["decision"],
              [(e["payload"]["module"],i+1,f["generativo"]["review_order"].index(e["id"])+1)
               for i,e in enumerate(steps) if not e["payload"]["ok"]],len(returns))
    proof = receipt(mission, history)
    with (directory / "mission.json").open("x", encoding="utf-8") as out:
        json.dump({"mission":mission, "proof":proof}, out, ensure_ascii=False, indent=2)
    return history

if __name__=="__main__":
    run(Path(sys.argv[1]))
