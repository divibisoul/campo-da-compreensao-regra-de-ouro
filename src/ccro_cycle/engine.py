"""CC–RO Cycle Engine: orchestration and evidence gate; Python standard library only."""
from __future__ import annotations
import argparse, json, os, uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

def now() -> str:
    return datetime.now(timezone.utc).isoformat()

def load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as fh:
        data = json.load(fh)
    if not isinstance(data, dict):
        raise ValueError(f"Expected JSON object in {path}")
    return data

def write_json_atomic(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    with temp.open("w", encoding="utf-8") as fh:
        json.dump(value, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(temp, path)

def append_event(path: Path, event: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(event, ensure_ascii=False, sort_keys=True) + "\n")
        fh.flush()
        os.fsync(fh.fileno())

def audit_inventory(tocha: dict[str, Any], rules_doc: dict[str, Any]) -> dict[str, Any]:
    rules = rules_doc.get("rules", [])
    ids = [r.get("id") for r in rules]
    blocked = [r.get("id") for r in rules if r.get("status") == "BLOQUEADO"]
    actual_total = len(ids)
    actual_blocked = len(blocked)
    declared = tocha.get("asserted_by_source", {})
    issues = []
    if declared.get("rg_total") != actual_total:
        issues.append({"id":"COUNT-001","status":"REAL","declared":declared.get("rg_total"),"computed":actual_total,
                       "detail":"Quantidade declarada diverge do número de identificadores carregados."})
    if declared.get("rg_blocked_count") != actual_blocked:
        issues.append({"id":"BLOCKED-COUNT-001","status":"REAL","declared":declared.get("rg_blocked_count"),"computed":actual_blocked,
                       "detail":"Quantidade declarada de bloqueios diverge dos IDs explicitamente bloqueados."})
    if len(set(ids)) != actual_total:
        issues.append({"id":"NAMESPACE-DUPLICATE-001","status":"REAL","detail":"Há identificadores duplicados."})
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate RG IDs: refusing to build a cycle queue.")
    return {
        "rg_total": actual_total,
        "rg_blocked_count": actual_blocked,
        "rg_unblocked_candidates": actual_total - actual_blocked,
        "cycle_executions_confirmed": 0,
        "blocked_ids": blocked,
        "issues": issues
    }

def _is_list_of_length(value: Any, length: int) -> bool:
    return isinstance(value, list) and len(value) == length

def cycle(item_id: str, tocha_path: Path, rules_path: Path, config_path: Path,
          runtime_dir: Path, cycle_input_path: Path | None = None) -> dict[str, Any]:
    tocha = load_json(tocha_path)
    rules_doc = load_json(rules_path)
    config = load_json(config_path)
    cycle_input = load_json(cycle_input_path) if cycle_input_path else {}
    rule_by_id = {r["id"]: r for r in rules_doc.get("rules", [])}
    cycle_id = "CYC-" + uuid.uuid4().hex
    event_base = {"cycle_id":cycle_id,"item_id":item_id,"started_at":now(),"engine_version":"0.1.0"}
    inventory = audit_inventory(tocha, rules_doc)
    blockers = []
    if item_id not in rule_by_id:
        blockers.append({"code":"ITEM_NOT_FOUND","detail":f"{item_id} is not in the loaded rule corpus."})
    else:
        if rule_by_id[item_id].get("status") == "BLOQUEADO":
            blockers.append({"code":"ITEM_SOURCE_BLOCKED","detail":f"{item_id} has no recovered full formulation."})
    if not cycle_input.get("authorization", {}).get("consented", False):
        blockers.append({"code":"CONSENT_REQUIRED","detail":"Cycle input must explicitly record authorized scope and consent."})
    if not isinstance(config.get("gate_criteria"), list) or len(config["gate_criteria"]) != 3:
        blockers.append({"code":"GATE_CRITERIA_MISSING","detail":"Three gate acceptance criteria are not recovered."})
    if not isinstance(config.get("sdtan_phases"), list) or len(config["sdtan_phases"]) != 9:
        blockers.append({"code":"SDTAN_DEFINITIONS_MISSING","detail":"Nine canonical SDTAN phases are not recovered."})
    if not isinstance(config.get("audit_dimensions"), list) or len(config["audit_dimensions"]) != 14:
        blockers.append({"code":"AUDIT_DIMENSIONS_MISSING","detail":"The fourteen audit dimensions are not enumerated with criteria."})
    if not cycle_input.get("source_evidence_refs"):
        blockers.append({"code":"SOURCE_EVIDENCE_MISSING","detail":"No source evidence references are attached to this cycle input."})
    if blockers:
        result = {**event_base,"status":"BLOQUEADO","cycle_executed":False,"blockers":blockers,
                  "inventory_audit":inventory,"finished_at":now()}
        append_event(runtime_dir / "events.jsonl", {**result,"event_type":"CYCLE_BLOCKED"})
        write_json_atomic(runtime_dir / "cycles" / f"{cycle_id}.json", result)
        return result

    required = ["gate_results","sdtan_phase_results","p1_layers","t1_modes","tridevi_results",
                "column_results","dimension_results","findings","transmutation","self_application",
                "leveling","persistence","return_to_point","closure"]
    missing = [key for key in required if key not in cycle_input]
    if missing:
        blockers = [{"code":"CYCLE_ARTIFACTS_MISSING","detail":f"Missing required artifacts: {', '.join(missing)}"}]
    else:
        checks = [
            ("gate_results",3),("sdtan_phase_results",9),("p1_layers",5),("t1_modes",3),
            ("tridevi_results",3),("column_results",2),("dimension_results",14)
        ]
        for key, count in checks:
            if not _is_list_of_length(cycle_input[key], count):
                blockers.append({"code":f"INVALID_{key.upper()}_COUNT","detail":f"{key} must contain exactly {count} records."})
        for item in cycle_input.get("gate_results", []):
            if item.get("status") != "PASS":
                blockers.append({"code":"GATE_NOT_PASSED","detail":"Every gate requires an evidence-backed PASS."})
                break
        for phase in cycle_input.get("sdtan_phase_results", []):
            if phase.get("status") != "COMPLETED" or not phase.get("evidence_refs"):
                blockers.append({"code":"SDTAN_PHASE_UNVERIFIED","detail":"Each SDTAN phase needs COMPLETED plus evidence references."})
                break
        trans = cycle_input.get("transmutation", {})
        if not trans.get("rule_card") or not trans.get("persisted", False):
            blockers.append({"code":"TRANSMUTATION_NOT_PERSISTED","detail":"Rule card must be recorded before return to the previous point (RG-124)."})
        if cycle_input.get("return_to_point") is not True and not isinstance(cycle_input.get("return_to_point"), dict):
            blockers.append({"code":"RETURN_NOT_RECORDED","detail":"Return to the previous point is required after transmutation persistence."})
        if cycle_input.get("self_application", {}).get("status") != "PASS":
            blockers.append({"code":"SELF_APPLICATION_MISSING","detail":"Self-application must be evidence-backed."})
        if cycle_input.get("leveling", {}).get("status") != "PASS":
            blockers.append({"code":"LEVELING_NOT_VERIFIED","detail":"360-degree proportional leveling must be checked."})
        if cycle_input.get("persistence", {}).get("status") != "PASS":
            blockers.append({"code":"PERSISTENCE_NOT_VERIFIED","detail":"Tocha, RG card and cycle event persistence must pass."})
        if cycle_input.get("closure", {}).get("status") != "PASS":
            blockers.append({"code":"CLOSURE_NOT_VERIFIED","detail":"P7/P8 closure evidence is missing."})

    if blockers:
        result = {**event_base,"status":"BLOQUEADO","cycle_executed":False,"blockers":blockers,
                  "inventory_audit":inventory,"finished_at":now()}
        append_event(runtime_dir / "events.jsonl", {**result,"event_type":"CYCLE_BLOCKED"})
        write_json_atomic(runtime_dir / "cycles" / f"{cycle_id}.json", result)
        return result

    result = {**event_base,"status":"EXECUTADO","cycle_executed":True,
              "evidence_refs":cycle_input.get("source_evidence_refs",[]),
              "inventory_audit":inventory,"finished_at":now(),
              "note":"Orchestration and persistence validated against supplied artifacts; semantic truth of claims is not inferred by the engine."}
    append_event(runtime_dir / "events.jsonl", {**result,"event_type":"CYCLE_EXECUTED"})
    write_json_atomic(runtime_dir / "cycles" / f"{cycle_id}.json", result)
    return result

def main() -> int:
    parser=argparse.ArgumentParser(description="CC–RO evidence-gated cycle engine")
    parser.add_argument("item_id", help="Target item, e.g. RG-109")
    parser.add_argument("--tocha",type=Path,default=Path("data/tocha.v0.json"))
    parser.add_argument("--rules",type=Path,default=Path("data/rules.index.json"))
    parser.add_argument("--config",type=Path,default=Path("data/engine-config.v0.json"))
    parser.add_argument("--input",type=Path,default=None)
    parser.add_argument("--runtime",type=Path,default=Path("runtime"))
    args=parser.parse_args()
    result=cycle(args.item_id,args.tocha,args.rules,args.config,args.runtime,args.input)
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return 0 if result["status"]=="EXECUTADO" else 2

if __name__=="__main__":
    raise SystemExit(main())
