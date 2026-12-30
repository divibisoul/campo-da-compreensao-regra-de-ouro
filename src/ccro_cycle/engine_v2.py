"""CC–RO Cycle Engine v0.6.0 — CC–RO integrated horizon and nonterminal reapplication queue.

A detected blocker is a finding. It must create an alternative recovery route,
be self-applied, and enqueue a full-scope reapplication job. It is never stored
as a terminal cycle status. Missing canonical sources are not reconstructed as
if the original wording had been recovered.
"""
from __future__ import annotations
import argparse, hashlib, json, os, re, uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ENGINE_VERSION = "0.6.0"
NONTERMINAL_RECOVERY = "TRANSMUTADO_REAPLICACAO_INTEGRAL_PENDENTE"
EXPECTED_GATE_SEQUENCE = ("GATE-1", "GATE-2", "GATE-3")
EXPECTED_GATE_CONTRACT = {
    "GATE-1": {
        "name": "Minério de verdade",
        "question": "É minério de verdade?",
        "user_defined_criteria": ("origem", "evidência"),
    },
    "GATE-2": {
        "name": "Evolução sem abuso",
        "question": "Pode evoluir sem virar abuso?",
        "user_defined_criteria": ("limites", "cobertura", "riscos", "duplicações", "conflitos"),
    },
    "GATE-3": {
        "name": "Completude",
        "question": "A mudança está completa?",
        "user_defined_criteria": ("identidade", "finalidade", "testes", "aposentadoria"),
    },
}

def now() -> str:
    return datetime.now(timezone.utc).isoformat()

def load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as fh:
        value = json.load(fh)
    if not isinstance(value, dict):
        raise ValueError(f"Expected JSON object: {path}")
    return value

def write_json_atomic(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    with temp.open("w", encoding="utf-8") as fh:
        json.dump(value, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(temp, path)

def append_jsonl(path: Path, event: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(event, ensure_ascii=False, sort_keys=True) + "\n")
        fh.flush()
        os.fsync(fh.fileno())

def read_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    items = []
    with path.open("r", encoding="utf-8") as fh:
        for line_no, line in enumerate(fh, 1):
            if line.strip():
                try:
                    items.append(json.loads(line))
                except json.JSONDecodeError as exc:
                    raise ValueError(f"Invalid JSONL at {path}:{line_no}") from exc
    return items

def verify_evidence_refs(refs: Any, evidence_dir: Path) -> tuple[bool, str]:
    """Verify evidence files by safe relative path and SHA-256; labels alone are not evidence."""
    if not isinstance(refs, list) or not refs:
        return False, "evidence_refs must be a non-empty list"
    for ref in refs:
        if not isinstance(ref, dict) or not isinstance(ref.get("path"), str) or not isinstance(ref.get("sha256"), str):
            return False, "each evidence ref must contain path and sha256"
        rel = Path(ref["path"])
        if rel.is_absolute() or ".." in rel.parts:
            return False, "evidence path must stay inside evidence_dir"
        candidate = (evidence_dir / rel).resolve()
        base = evidence_dir.resolve()
        if candidate != base and base not in candidate.parents:
            return False, "evidence path escapes evidence_dir"
        if not candidate.is_file():
            return False, f"evidence file not found: {ref['path']}"
        digest = hashlib.sha256(candidate.read_bytes()).hexdigest()
        if digest.lower() != ref["sha256"].lower():
            return False, f"SHA-256 mismatch: {ref['path']}"
    return True, "verified"

def audit_inventory(tocha: dict[str, Any], rules_doc: dict[str, Any]) -> dict[str, Any]:
    rules = rules_doc.get("rules")
    if not isinstance(rules, list):
        raise ValueError("rules.index must contain a rules array")
    ids = [item.get("id") for item in rules]
    if any(not isinstance(x, str) for x in ids):
        raise ValueError("Every rule must have a string ID")
    duplicates = sorted({x for x in ids if ids.count(x) > 1})
    if duplicates:
        raise ValueError(f"Duplicate rule IDs: {duplicates}")
    missing_canonical = [r["id"] for r in rules if r.get("specification_state") == "ORIGINAL_FORMULATION_MISSING"]
    declared = tocha.get("declared_in_latest_material", {})
    issues = []
    if declared.get("rg_active_count") != len(rules):
        issues.append({"id":"COUNT-003","status":"REAL","declared":declared.get("rg_active_count"),
                       "computed":len(rules),"detail":"Contagem declarada difere da lista de IDs realmente carregada."})
    declared_range = declared.get("range")
    if declared_range and declared_range.endswith("RG-128") and "RG-129" in ids:
        issues.append({"id":"COUNT-004","status":"REAL","declared_range":declared_range,
                       "computed_range":"RG-00..RG-129 inclusive","detail":"O material cita RG-129, mas a faixa declarada termina em RG-128."})
    legacy = tocha.get("asserted_by_source", {})
    if legacy.get("rg_total") is not None and legacy.get("rg_total") != len(ids):
        issues.append({"id":"COUNT-005","status":"REAL","declared":legacy.get("rg_total"),"computed":len(ids)})
    return {"rg_total":len(ids),"unregistered_rule_references":rules_doc.get("unregistered_references",[]),
            "missing_canonical_formulations":missing_canonical,
            "alternative_paths_active":[r["id"] for r in rules if r.get("status")=="ALTERNATIVE_PATH_ACTIVE"],
            "all_rule_ids_unique":True,"cycle_executions_confirmed":sum(1 for r in rules if r.get("cycle_executed") is True),
            "issues":issues}

def audit_organ_inventory(
    organ_inventory: dict[str, Any],
    repository_root: Path | None = None,
) -> dict[str, Any]:
    if not isinstance(organ_inventory, dict):
        raise ValueError("organ inventory must be a JSON object")
    section = organ_inventory.get("organ_inventory")
    if not isinstance(section, dict):
        raise ValueError("organ inventory section is required")
    organs = section.get("organs")
    if not isinstance(organs, list) or len(organs) != 19:
        raise ValueError("CC-1-30-1 requires exactly 19 organ entries")
    seen: set[str] = set()
    for index, organ in enumerate(organs):
        if not isinstance(organ, list) or len(organ) < 3:
            raise ValueError(f"organ entry {index} must preserve [id, name, definition]")
        organ_id, organ_name, organ_definition = organ[:3]
        if not all(isinstance(value, str) and value.strip() for value in (organ_id, organ_name, organ_definition)):
            raise ValueError(f"organ entry {index} has malformed identity, name or definition")
        if organ_id in seen:
            raise ValueError(f"duplicate CC-1-30-1 organ ID: {organ_id}")
        seen.add(organ_id)

    source_ref = section.get("source_ref")
    source_sha = section.get("source_sha")
    source_state = "NOT_DECLARED"
    if isinstance(source_ref, str) and source_ref.strip() and isinstance(source_sha, str) and re.fullmatch(r"[a-fA-F0-9]{40}", source_sha):
        root = repository_root or Path(__file__).resolve().parents[2]
        relative = Path(source_ref)
        if relative.is_absolute() or ".." in relative.parts or not relative.parts or relative.parts[0] != "data":
            source_state = "UNSAFE"
        else:
            candidate = (root / relative).resolve()
            base = root.resolve()
            if candidate != base and base not in candidate.parents:
                source_state = "UNSAFE"
            elif not candidate.is_file():
                source_state = "MISSING"
            else:
                raw = candidate.read_bytes()
                blob = f"blob {len(raw)}\0".encode("ascii") + raw
                actual = hashlib.sha1(blob).hexdigest()
                source_state = "VERIFIED" if actual.lower() == source_sha.lower() else "HASH_MISMATCH"
    return {
        "record_id": organ_inventory.get("record_id"),
        "inventory_status": organ_inventory.get("status"),
        "organ_count": len(organs),
        "source_ref": source_ref,
        "source_sha": source_sha,
        "source_provenance_state": source_state,
        "semantic_review_state": section.get("audit_state", "NOT_DECLARED"),
        "five_layers_state": section.get("five_layers_state", "NOT_DECLARED"),
        "cycle_executed_count": 0,
        "canonicality": "BLOCKED_SOURCE",
    }


def build_global_reapplication_targets(
    rules_doc: dict[str, Any],
    manifestations: dict[str, Any],
    organ_inventory: dict[str, Any] | None = None,
    repository_root: Path | None = None,
    gate_criteria: list[dict[str, Any]] | None = None,
) -> list[dict[str, Any]]:
    if organ_inventory is None:
        inventory_path = Path(__file__).resolve().parents[2] / "data" / "ccro-rule-family-inventory.v1.json"
        organ_inventory = load_json(inventory_path)
    organ_audit = audit_organ_inventory(organ_inventory, repository_root)
    organ_section = organ_inventory["organ_inventory"]
    semantic_manifest = manifestations
    if not all(key in manifestations for key in ("gate_nonterminal_semantics","claim_state_definitions","claim_state_axis_contract")):
        semantic_roots = []
        if repository_root is not None:
            semantic_roots.append(repository_root)
        semantic_roots.append(Path(__file__).resolve().parents[2])
        for semantic_root in semantic_roots:
            semantic_path = semantic_root / "data" / "manifestations.v6.json"
            if semantic_path.exists():
                semantic_manifest = load_json(semantic_path)
                break
    targets: list[dict[str, Any]] = []
    def add(target_id: str, target_type: str, label: str, **metadata: Any) -> None:
        targets.append({"target_id":target_id,"target_type":target_type,"label":label,**metadata})
    add("CC","core","Campo da Compreensão")
    add("RO","core","Regra de Ouro")
    add("HABILIDADE","metaphysical_model","Habilidade Divina — premissa interna do modelo")
    add("INSTANCE-EXECUTOR","instance","Instância executora")
    add("INSTANCE-OBSERVER","instance","Instância observadora")
    add("ENGINE-NOU-RGO","engine","Motor executável CC–RO/NOU-RGO")
    add("ENR","record_type","Estrutura ENR — definição canônica pendente")
    add("MRO","record_type","Estrutura MRO — definição canônica pendente")
    add("RE","record_type","Estrutura RE — definição canônica pendente")
    for deity in ["Brahma","Vishnu","Shiva"]:
        add("TRIMURTI-"+deity.upper(),"deity",deity)
    for rule in rules_doc.get("rules", []):
        add(rule["id"],"rule",rule.get("summary") or "Formulação original ausente; rota alternativa ativa")
    for reference_id in rules_doc.get("unregistered_references", []):
        add(reference_id,"rule_reference_gap",
            f"{reference_id}: citado em material posterior, mas sem registro/formulação recuperados")
    add("CCRO-HORIZON-360","integrated_horizon",
        "Horizon integral: CC e RO em operação inseparável; todo o sistema é reavaliado no novo degrau")
    for i in range(1,17): add(f"P{i}","principle",f"Princípio P{i}")
    for i,label in enumerate(["Contexto","Forma","Ação","Significado","Aplicação"],1): add(f"P1-LAYER-{i}","p1_layer",label)
    for mode in ["Brahma","Vishnu","Shiva"]: add(f"T1-{mode.upper()}","t1_mode",mode)
    for deity in manifestations.get("tridevi", []):
        add("TRIDEVI-"+re.sub(r"[^A-Z0-9]+","-",deity["name"].upper()).strip("-"),"tridevi",deity["name"])
    lakshmi=manifestations.get("lakshmi_parallel")
    if lakshmi: add("SHAKTI-LAKSHMI","parallel_shakti_alias",lakshmi.get("name","Lakshmi"))
    for shakti in manifestations.get("shakti_extension_modes", []):
        add("SHAKTI-EXTENSION-"+re.sub(r"[^A-Z0-9]+","-",shakti["name"].upper()).strip("-"),
            "shakti_extension",shakti["name"])
    for avatar in manifestations.get("vishnu_avatars", []): add(f"AVATAR-VISHNU-{avatar['sequence']:02d}","avatar",avatar["name"])
    for i,item in enumerate(manifestations.get("shiva_manifestations", []),1): add(f"SHIVA-MANIFESTATION-{i:02d}","manifestation",item["name"])
    for i,item in enumerate(manifestations.get("rudra_linked_manifestations", []),1):
        add(f"RUDRA-LINKED-MANIFESTATION-{i:02d}","rudra_linked_manifestation",item["name"])
    for i,item in enumerate(manifestations.get("columns", []),1): add(f"COLUMN-{i:02d}","column",item["name"])
    for i,item in enumerate(manifestations.get("traditions", []),1): add(f"TRADITION-{i:02d}","tradition",item)
    for i,item in enumerate(manifestations.get("systems", []),1): add(f"SYSTEM-{i:02d}","system",item.get("name",str(item)))
    for i,item in enumerate(manifestations.get("families", []),1): add(f"FAMILY-{i:02d}","family",item)
    for i,label in enumerate(manifestations.get("audit_dimensions", []),1):
        add(f"AUDIT-DIMENSION-{i:02d}","audit_dimension",label,namespace="CTC-14")
    for i in range(len(manifestations.get("audit_dimensions", []))+1,15):
        add(f"AUDIT-DIMENSION-SLOT-{i:02d}","audit_dimension_slot","Definição canônica pendente",namespace="CTC-14",canonicality="BLOCKED_SOURCE")
    for mode in manifestations.get("consciousness_modes", []):
        add("CONSCIOUSNESS-MODE-"+re.sub(r"[^A-Z0-9]+","-",mode["id"].upper()).strip("-"),"consciousness_mode",mode["label"])
    add("MANUAL-VOLUME-I-BRAHMA","foundational_manual","Manual de Estruturação — Volume I: O Início (Brahma)")
    for error_id in ["E55","E56","E57","E58","E59"]:
        add("ERROR-"+error_id,"error_event",error_id)
    for event in rules_doc.get("feedback_error_events", []):
        add("ERROR-"+event["id"],"error_event",event.get("title",event["id"]))
    for conflict in rules_doc.get("open_conflict_targets", []):
        add("CONFLICT-"+conflict["id"],"open_conflict",conflict.get("title",conflict["id"]))
    for finding in rules_doc.get("preflight_findings", []):
        slug=re.sub(r"[^A-Z0-9]+","-",finding["code"].upper()).strip("-")
        add("FINDING-RG109-"+slug,"preflight_finding",finding["code"])
    for source in rules_doc.get("source_registry", []):
        add(source["id"],"source_reference",source.get("title",source["id"]))
    for extra in rules_doc.get("additional_horizon_targets", []):
        add(extra["id"],extra.get("target_type","additional_horizon_target"),extra.get("label",extra["id"]))
    add("CLAIM-STATUS-MODEL","epistemic_model","Classificação epistemológica aplicada a afirmações (claims), não a entidades")
    claim_state_defs = {
        item.get("id"): item for item in semantic_manifest.get("claim_state_definitions", [])
        if isinstance(item, dict) and isinstance(item.get("id"), str)
    }
    axis_contract = semantic_manifest.get("claim_state_axis_contract", {})
    for i in range(1,9):
        state_id = f"STATE-SLOT-{i:02d}"
        state = claim_state_defs.get(state_id)
        if state:
            add(state_id,"claim_state_slot",state.get("name",state_id),
                structure_id="CC-1-30-1",component_role="claim_state_slot",
                state_meaning=state.get("meaning"),
                model_axis_variant=state.get("axis"),
                axis_assignment_status="NOT_USER_CANONICAL",
                axis_contract=axis_contract,
                canonicality="USER_DEFINED_NAME_AND_MEANING_RECOVERED",
                cycle_executed=False)
        else:
            add(state_id,"claim_state_slot","Definição de claim-state pendente",
                structure_id="CC-1-30-1",component_role="claim_state_slot",
                canonicality="BLOCKED_SOURCE",cycle_executed=False)
    gate_criteria_by_id = {
        item.get("id"): item for item in (gate_criteria or [])
        if isinstance(item, dict) and isinstance(item.get("id"), str)
    }
    gate_definitions = {
        item.get("id"): item for item in semantic_manifest.get("gate_nonterminal_semantics", [])
        if isinstance(item, dict) and isinstance(item.get("id"), str)
    }
    for gate_id in EXPECTED_GATE_SEQUENCE:
        gate = gate_definitions.get(gate_id, {})
        criteria = gate_criteria_by_id.get(gate_id, {})
        add(gate_id,"gate",gate.get("name",gate_id),
            structure_id="CC-1-30-1",component_role="gate",
            sequence_index=gate.get("cc_mode_index"),
            question=criteria.get("question"),
            user_defined_criteria=criteria.get("user_defined_criteria", []),
            proposed_operational_checks=criteria.get("proposed_operational_checks", []),
            failure_route=gate.get("failure_route",[]),
            never=gate.get("never",[]),
            canonicality="USER_DEFINED_GATE_SOURCE_RECOVERED",
            operational_check_status=criteria.get("operational_check_status","PROPOSED_NOT_CANONICAL"),
            cycle_executed=False)
    for organ in organ_section["organs"]:
        organ_id, organ_name, organ_definition = organ[:3]
        add(organ_id,"ccro_organ",organ_name,
            structure_id="CC-1-30-1",component_role="organ",
            source_definition=organ_definition,
            source_ref=organ_audit["source_ref"],source_sha=organ_audit["source_sha"],
            source_provenance_state=organ_audit["source_provenance_state"],
            inventory_record_id=organ_audit["record_id"],inventory_status=organ_audit["inventory_status"],
            canonicality="BLOCKED_SOURCE",
            semantic_review_state=organ_audit["semantic_review_state"],
            five_layers_state=organ_audit["five_layers_state"],cycle_executed=False)
    for i in range(1,15):
        add(f"T{i:02d}","original_dimension_slot",f"T{i:02d} — definição canônica original não recuperada",
            namespace="T01-T14",canonicality="BLOCKED_SOURCE",cycle_executed=False)
    for i in range(1,7):
        add(f"CLASS-SLOT-{i:02d}","classification_class_slot",
            f"Classe {i:02d} — nome e definição canônicos não recuperados",
            namespace="SIX-CLASSES",canonicality="BLOCKED_SOURCE",cycle_executed=False)
    for i in range(1,10): add(f"SDTAN-PHASE-{i:02d}","sdtan_phase","Definição canônica pendente")
    return targets

def route_for_finding(item_id: str, finding: dict[str, Any]) -> dict[str, Any]:
    code=finding["code"]
    clean=lambda s: re.sub(r"[^A-Z0-9]+","-",s.upper()).strip("-")
    route_id=f"ALT-{clean(item_id)}-{clean(code)}"
    if code=="ITEM_SOURCE_FORMULATION_MISSING":
        action=["Preservar a ausência da formulação canônica original.",
                "Recuperar contexto e fontes relacionadas.",
                "Reconstruir apenas aspectos sustentados por evidências; marcar como derivado, nunca como transcrição original.",
                "Declarar perda histórica caso a origem não seja localizada.",
                "Manter caminho funcional alternativo sem afirmar equivalência com a regra ausente."]
    elif code=="GATE_CRITERIA_MISSING":
        action=["Localizar os critérios-fonte dos três portões.","Manter slots não avaliados até a recuperação.","Não converter desconhecido em PASS."]
    elif code=="ORGAN_SOURCE_PROVENANCE_BLOCKED":
        action=[
            "Recuperar exatamente a fonte declarada do inventário dos 19 órgãos.",
            "Verificar o Git blob SHA-1 esperado antes de substituir qualquer referência.",
            "Preservar os 19 registros como recebidos e semanticamente não revisados.",
            "Não preencher as cinco camadas nem promover os órgãos a canônicos sem fonte e revisão.",
        ]
    elif code=="SDTAN_DEFINITIONS_MISSING":
        action=["Recuperar as nove fases canônicas SDTAN.","Não inventar fases intermediárias.","Reaplicar após recuperação."]
    elif code=="AUDIT_DIMENSIONS_MISSING":
        action=["Recuperar nomes, critérios, métodos e evidências das 14 dimensões.","Manter 14 slots sem conteúdo arbitrário.","Reexecutar após recuperação."]
    elif code=="SOURCE_EVIDENCE_MISSING":
        action=["Localizar fontes primárias/registros autorizados.","Anexar referências verificáveis e proveniência.","Não declarar origem comprovada sem evidência."]
    elif code=="CONSENT_REQUIRED":
        action=["Solicitar consentimento e delimitação do escopo.","Não executar ações não autorizadas.","Retomar quando consentimento válido estiver registrado."]
    else:
        action=["Diagnosticar a causa do finding.","Reutilizar, melhorar ou fundir capacidade antes de criar.","Persistir rota alternativa e reaplicar o escopo global."]
    alt_rule_id=f"RGA-{clean(item_id)}-{clean(code)}"
    rule_card={"id":alt_rule_id,"type":"ALTERNATIVE_RECOVERY_RULE",
               "name":f"Regra alternativa para {item_id}: {code}",
               "formulation":"Quando este finding ocorrer, executar a seguinte rota alternativa: "+" ".join(action),
               "origin_finding":finding,"target_item":item_id,
               "governed_by":["RG-127","RG-128","RG-129"],
               "not_equivalent_to_missing_historical_source":True,
               "status":"PROPOSTA_DERIVADA_PERSISTIDA","cycle_executed":False}
    return {"route_id":route_id,"alternative_rule_id":alt_rule_id,"rule_card":rule_card,
            "governed_by":["RG-127","RG-128","RG-129"],
            "source_finding":finding,"target_item":item_id,
            "principle":"Bloqueio como sinal de transmutação, nunca como resultado terminal.",
            "alternative_action":action,
            "self_application":{"target":item_id,"status":"APLICADA_AO_REGISTRO_DO_FINDING","evidence":"registro estruturado desta rota"},
            "canonical_source_recovered":False,"cycle_executed":False,
            "status":"ROTA_ALTERNATIVA_ATIVA","created_at":now()}

def validate_gate_contract(cycle_input: dict[str, Any], config: dict[str, Any]) -> list[dict[str, Any]]:
    """Validate only the three user-defined gate identities, criteria and order."""
    findings: list[dict[str, Any]] = []
    gate_criteria = config.get("gate_criteria")
    if not isinstance(gate_criteria,list) or len(gate_criteria)!=3:
        findings.append({"code":"GATE_CRITERIA_MISSING","detail":"Os três critérios U1 dos portões precisam estar carregados."})
    else:
        configured_gate_ids = [
            item.get("id") if isinstance(item,dict) else None for item in gate_criteria
        ]
        if tuple(configured_gate_ids) != EXPECTED_GATE_SEQUENCE:
            findings.append({
                "code":"GATE_CRITERIA_ORDER_INVALID",
                "detail":f"Critérios devem seguir {list(EXPECTED_GATE_SEQUENCE)}; recebido {configured_gate_ids}.",
                "expected_gate_ids":list(EXPECTED_GATE_SEQUENCE),
                "actual_gate_ids":configured_gate_ids,
            })
        for index,item in enumerate(gate_criteria):
            if not isinstance(item,dict):
                findings.append({
                    "code":"GATE_CRITERIA_INCOMPLETE",
                    "detail":f"gate_criteria[{index}] precisa ser um objeto.",
                })
                continue
            gate_id = item.get("id")
            expected_contract = EXPECTED_GATE_CONTRACT.get(gate_id)
            if (not isinstance(item.get("question"),str) or not item.get("question").strip()
                or not isinstance(item.get("user_defined_criteria"),list)
                or not item.get("user_defined_criteria")):
                findings.append({
                    "code":"GATE_CRITERIA_INCOMPLETE",
                    "detail":f"gate_criteria[{index}] precisa de pergunta e critérios U1 explícitos.",
                })
            elif expected_contract and (
                item.get("name") != expected_contract["name"]
                or item.get("question") != expected_contract["question"]
                or tuple(item.get("user_defined_criteria",[])) != expected_contract["user_defined_criteria"]
                or item.get("sequence_index") != index + 1
            ):
                findings.append({
                    "code":"GATE_CRITERIA_CONTENT_INVALID",
                    "detail":f"{gate_id} não corresponde ao contrato U1 recuperado.",
                    "expected":expected_contract,
                    "actual":{
                        "name":item.get("name"),
                        "question":item.get("question"),
                        "user_defined_criteria":item.get("user_defined_criteria"),
                    },
                })
    gate_results = cycle_input.get("gate_results")
    if isinstance(gate_results,list) and len(gate_results)==3:
        result_gate_ids = [
            item.get("gate_id") if isinstance(item,dict) else None for item in gate_results
        ]
        if tuple(result_gate_ids) != EXPECTED_GATE_SEQUENCE:
            findings.append({
                "code":"GATE_RESULT_ORDER_INVALID",
                "detail":f"Resultados devem seguir {list(EXPECTED_GATE_SEQUENCE)}; recebido {result_gate_ids}.",
                "expected_gate_ids":list(EXPECTED_GATE_SEQUENCE),
                "actual_gate_ids":result_gate_ids,
            })
    
    return findings


def validate_cycle_artifacts(cycle_input: dict[str, Any], config: dict[str, Any], targets: list[dict[str, Any]], evidence_dir: Path) -> list[dict[str, Any]]:
    findings=[]
    auth=cycle_input.get("authorization",{})
    if not auth.get("consented") or not auth.get("scope_authorized"):
        findings.append({"code":"CONSENT_REQUIRED","detail":"Consentimento e escopo autorizado não registrados."})
    else:
        ok,reason=verify_evidence_refs(auth.get("evidence_refs"),evidence_dir)
        if not ok:
            findings.append({"code":"CONSENT_EVIDENCE_UNVERIFIED","detail":reason})
    source_refs=cycle_input.get("source_evidence_refs")
    if not source_refs:
        findings.append({"code":"SOURCE_EVIDENCE_MISSING","detail":"Nenhuma referência de evidência de origem."})
    else:
        ok,reason=verify_evidence_refs(source_refs,evidence_dir)
        if not ok:
            findings.append({"code":"SOURCE_EVIDENCE_UNVERIFIED","detail":reason})
    findings.extend(validate_gate_contract(cycle_input, config))
    if not isinstance(config.get("sdtan_phases"),list) or len(config["sdtan_phases"])!=9:
        findings.append({"code":"SDTAN_DEFINITIONS_MISSING","detail":"Definições canônicas das nove fases SDTAN não recuperadas."})
    if not isinstance(config.get("audit_dimensions"),list) or len(config["audit_dimensions"])!=14:
        findings.append({"code":"AUDIT_DIMENSIONS_MISSING","detail":"As 14 dimensões de auditoria não têm definições canônicas carregadas."})
    expected={"gate_results":3,"sdtan_phase_results":9,"p1_layers":5,"t1_modes":3,"tridevi_results":3,"column_results":2,"dimension_results":14}
    for key,count in expected.items():
        val=cycle_input.get(key)
        if not isinstance(val,list) or len(val)!=count:
            findings.append({"code":"ARTIFACT-"+key.upper(),"detail":f"{key} requer {count} registros; recebido {len(val) if isinstance(val,list) else 'ausente'}."})
    if cycle_input.get("transmutation",{}).get("rule_card") is None:
        findings.append({"code":"TRANSMUTATION_RULE_MISSING","detail":"RG card gerada pelo ciclo não foi fornecida."})
    self_refs=cycle_input.get("self_application",{}).get("evidence_refs")
    if not self_refs:
        findings.append({"code":"SELF_APPLICATION_EVIDENCE_MISSING","detail":"Autoaplicação sem evidências."})
    else:
        ok,reason=verify_evidence_refs(self_refs,evidence_dir)
        if not ok:
            findings.append({"code":"SELF_APPLICATION_EVIDENCE_UNVERIFIED","detail":reason})
    if cycle_input.get("leveling",{}).get("status")!="PASS":
        findings.append({"code":"LEVELING_NOT_VERIFIED","detail":"Nivelamento 360° não verificado."})
    if cycle_input.get("persistence",{}).get("status")!="PASS":
        findings.append({"code":"PERSISTENCE_NOT_VERIFIED","detail":"Persistência de Tocha/RG/eventos não verificada."})
    if cycle_input.get("return_to_point") is not True:
        findings.append({"code":"RETURN_NOT_RECORDED","detail":"Retorno permitido apenas após persistir a regra (RG-124)."})
    if cycle_input.get("closure",{}).get("status")!="PASS":
        findings.append({"code":"CLOSURE_NOT_VERIFIED","detail":"Fechamento P7/P8 sem evidência."})
    for key in expected:
        values=cycle_input.get(key,[])
        if isinstance(values,list):
            for idx,value in enumerate(values):
                if not isinstance(value,dict) or value.get("status") not in {"PASS","COMPLETED"}:
                    findings.append({"code":"UNVERIFIED-"+key.upper(),"detail":f"{key}[{idx}] precisa de resultado aceito."})
                    break
                ok,reason=verify_evidence_refs(value.get("evidence_refs"),evidence_dir)
                if not ok:
                    findings.append({"code":"UNVERIFIED-"+key.upper(),"detail":f"{key}[{idx}] evidência inválida: {reason}"})
                    break
    supplied=cycle_input.get("reapplication_results")
    expected_ids={x["target_id"] for x in targets}
    if not isinstance(supplied,list):
        findings.append({"code":"GLOBAL_REAPPLICATION_MISSING","detail":"RG-128 exige resultados para todo o escopo global."})
    else:
        actual={x.get("target_id") for x in supplied if isinstance(x,dict)}
        missing=sorted(expected_ids-actual)
        extra=sorted(actual-expected_ids)
        if missing or extra:
            findings.append({"code":"GLOBAL_REAPPLICATION_COVERAGE","detail":f"Alvos ausentes={len(missing)}; extras={len(extra)}.","missing_target_ids":missing,"extra_target_ids":extra})
        for idx,item in enumerate(supplied):
            if not isinstance(item,dict) or item.get("status")!="PASS":
                findings.append({"code":"GLOBAL_REAPPLICATION_UNVERIFIED","detail":f"Resultado global [{idx}] sem PASS."})
                break
            ok,reason=verify_evidence_refs(item.get("evidence_refs"),evidence_dir)
            if not ok:
                findings.append({"code":"GLOBAL_REAPPLICATION_UNVERIFIED","detail":f"Resultado global [{idx}] com evidência inválida: {reason}"})
                break
    return findings

def inspect_cumulative_governance(*, relational_preflight: dict[str, Any] | None = None) -> dict[str, Any]:
    """Read-only, opt-in structural preflight of existing candidate registries.

    This does NOT execute matrix positions, apply a genealogy rule to a rung,
    validate a semantic claim, or create a new persistence authority.
    """
    from importlib.resources import files
    from .genealogy_graph import validate_genealogy_graph, expansion_frontier, validate_relational_lineage, validate_sandhi_extension, SANDHI_SOURCE, SANDHI_SOURCE_SHA256
    from .matrix_27 import validate_27_position_matrix

    resources = {
        "genealogy": ("ccro-prompt-v4-candidate-genealogy.v1.json", validate_genealogy_graph),
        "matrix": ("ccro-27-position-matrix.v1.json", validate_27_position_matrix),
    }
    result = {"status": "PASS", "scope": "STRUCTURAL_CANDIDATE_PREFLIGHT_ONLY",
              "semantic_execution": False, "findings": [], "artifacts": {}}
    root = Path(__file__).resolve().parents[2]
    for name, (filename, validate) in resources.items():
        try:
            raw = files("ccro_cycle.data").joinpath(filename).read_bytes()
            artifact = json.loads(raw)
            checked = validate(artifact)
            source = root / "data" / filename
            if source.is_file() and source.read_bytes() != raw:
                result["findings"].append({"code": "CUMULATIVE_RESOURCE_PARITY_MISMATCH",
                                           "artifact": name})
            result["artifacts"][name] = {
                "sha256": hashlib.sha256(raw).hexdigest(),
                "state": artifact.get("state", artifact.get("status")),
                "validation": checked,
            }
            if name == "genealogy" and checked.get("valid") is True:
                result["artifacts"][name]["unresolved_frontier"] = expansion_frontier(artifact)
                result["findings"].extend({**f, "artifact": "genealogy"}
                                          for f in validate_sandhi_extension(artifact, required=True))
                sandhi_source = root / SANDHI_SOURCE
                if sandhi_source.is_file() and hashlib.sha256(sandhi_source.read_bytes()).hexdigest() != SANDHI_SOURCE_SHA256:
                    result["findings"].append({"code": "SANDHI_SOURCE_PARITY_MISMATCH", "artifact": "genealogy"})
                packaged_core = files("ccro_cycle.data").joinpath("relational-core.v1.json").read_bytes()
                root_core = root / "data" / "relational-core.v1.json"
                active_raw = root_core.read_bytes() if root_core.is_file() else packaged_core
                if active_raw != packaged_core:
                    result["findings"].append({"code": "CUMULATIVE_RESOURCE_PARITY_MISMATCH",
                                               "artifact": "relational-core"})
                if relational_preflight is not None:
                    # Re-read the actual model selected and provenance-checked by
                    # the existing cycle preflight, not an unrelated package copy.
                    if relational_preflight.get("status") != "PASS":
                        raise ValueError("Active relational preflight has not passed.")
                    ref = relational_preflight["source_ref"]
                    active_path = (root / ref["path"]).resolve()
                    if (root / "data").resolve() not in active_path.parents:
                        raise ValueError("Active relational model is outside data/.")
                    active_raw = active_path.read_bytes()
                    if hashlib.sha256(active_raw).hexdigest() != ref["sha256"]:
                        result["findings"].append({"code": "LINEAGE_ACTIVE_SOURCE_CHANGED",
                                                   "artifact": "relational-core"})
                active = json.loads(active_raw)
                line_findings = validate_relational_lineage(artifact, active_model=active)
                if line_findings:
                    result["findings"].extend({**finding, "artifact": "relational-core"} for finding in line_findings)
            if checked.get("valid") is not True:
                result["findings"].append({"code": "CUMULATIVE_REGISTRY_INVALID", "artifact": name})
        except (OSError, ValueError, TypeError, KeyError, RecursionError) as exc:
            result["findings"].append({"code": "CUMULATIVE_REGISTRY_UNREADABLE",
                                       "artifact": name, "detail": str(exc)})
    if result["findings"]:
        result["status"] = "BLOCKED"
    return result


def cycle(item_id: str, tocha_path: Path, rules_path: Path, config_path: Path,
          manifestations_path: Path, runtime_dir: Path, cycle_input_path: Path|None=None,
          evidence_dir: Path|None=None, relational_core_model_path: Path|None=None,
          organ_inventory_path: Path|None=None, *, require_cumulative_governance: bool=False) -> dict[str, Any]:
    # Lazy import avoids a module cycle: horizon reuses verify_evidence_refs from this engine.
    from .horizon import load_relational_core_preflight
    relational_preflight = load_relational_core_preflight(relational_core_model_path)
    if relational_preflight.get("status") != "PASS":
        cycle_id = "CYC-" + uuid.uuid4().hex
        findings = relational_preflight.get("findings", [])
        return {
            "cycle_id": cycle_id,
            "engine_version": ENGINE_VERSION,
            "item_id": item_id,
            "status": "BLOCKED_RELATIONAL_CORE_PREFLIGHT",
            "detection_state": "PREFLIGHT_BLOCKED",
            "finding_count": len(findings),
            "findings": findings,
            "relational_core_preflight": relational_preflight,
            "alternative_routes_created": [],
            "alternative_rules_created": [],
            "global_reapplication_state": "NOT_ENQUEUED",
            "cycle_executed": False,
            "terminal_blocked": True,
            "started_at": now(),
            "finished_at": now(),
        }
    cumulative_preflight = inspect_cumulative_governance(relational_preflight=relational_preflight) if require_cumulative_governance else None
    if cumulative_preflight is not None and cumulative_preflight["status"] != "PASS":
        return {"cycle_id": "CYC-" + uuid.uuid4().hex, "engine_version": ENGINE_VERSION,
                "item_id": item_id, "status": "BLOCKED_CUMULATIVE_GOVERNANCE_PREFLIGHT",
                "relational_core_preflight": relational_preflight,
                "cumulative_governance_preflight": cumulative_preflight,
                "cycle_executed": False, "global_reapplication_state": "NOT_ENQUEUED",
                "terminal_blocked": True}
    tocha=load_json(tocha_path); rules_doc=load_json(rules_path); config=load_json(config_path)
    manifestations=load_json(manifestations_path)
    inventory_path = organ_inventory_path or (Path(__file__).resolve().parents[2] / "data" / "ccro-rule-family-inventory.v1.json")
    organ_inventory=load_json(inventory_path)
    organ_inventory_audit=audit_organ_inventory(organ_inventory)
    cycle_input=load_json(cycle_input_path) if cycle_input_path else {}
    rules_by_id={r["id"]:r for r in rules_doc.get("rules",[])}
    inventory=audit_inventory(tocha,rules_doc)
    targets=build_global_reapplication_targets(rules_doc,manifestations,organ_inventory,Path(__file__).resolve().parents[2],config.get("gate_criteria"))
    cycle_id="CYC-"+uuid.uuid4().hex
    findings=[]
    if organ_inventory_audit["source_provenance_state"] != "VERIFIED":
        findings.append({
            "code":"ORGAN_SOURCE_PROVENANCE_BLOCKED",
            "detail":(
                "Os 19 órgãos foram preservados como recebidos, mas a fonte declarada "
                f"{organ_inventory_audit.get('source_ref')} está em estado "
                f"{organ_inventory_audit['source_provenance_state']}; não promover a conteúdo canônico."
            ),
            "source_ref":organ_inventory_audit.get("source_ref"),
            "expected_source_sha":organ_inventory_audit.get("source_sha"),
            "source_state":organ_inventory_audit["source_provenance_state"],
        })
    if item_id not in rules_by_id:
        findings.append({"code":"ITEM_NOT_IN_CORPUS","detail":f"{item_id} não existe no corpus carregado."})
    elif rules_by_id[item_id].get("specification_state")=="ORIGINAL_FORMULATION_MISSING":
        findings.append({"code":"ITEM_SOURCE_FORMULATION_MISSING","detail":f"{item_id}: formulação canônica original não recuperada."})
    findings.extend(validate_cycle_artifacts(cycle_input,config,targets,evidence_dir or Path("evidence")))

    event_path=runtime_dir/"events.jsonl"
    previous_events=read_jsonl(event_path)
    existing={e.get("route_id") for e in previous_events if e.get("event_type")=="ALTERNATIVE_ROUTE_PERSISTED"}
    routes=[]
    for finding in findings:
        route=route_for_finding(item_id,finding)
        if route["route_id"] not in existing:
            write_json_atomic(runtime_dir/"recovery_routes"/(route["route_id"]+".json"),route)
            write_json_atomic(runtime_dir/"recovery_rules"/(route["alternative_rule_id"]+".json"),route["rule_card"])
            append_jsonl(event_path,{"event_type":"ALTERNATIVE_ROUTE_PERSISTED","cycle_id":cycle_id,
                                     "route_id":route["route_id"],"alternative_rule_id":route["alternative_rule_id"],
                                     "finding":finding,"timestamp":now()})
        routes.append(route)

    # RG-128 also applies to the alternative rules generated in this very cycle.
    existing_target_ids={target["target_id"] for target in targets}
    for route in routes:
        alt_id=route["alternative_rule_id"]
        if alt_id not in existing_target_ids:
            targets.append({"target_id":alt_id,"target_type":"alternative_rule",
                            "label":route["rule_card"]["name"]})
            existing_target_ids.add(alt_id)

    reapply_id="REAPPLY-"+cycle_id
    reapplication={"reapplication_id":reapply_id,"created_by_cycle":cycle_id,
        "governed_by":["RG-128","RG-129"],"status":"FILA_GLOBAL_ATIVA",
        "organ_inventory_audit":organ_inventory_audit,
        "scope_type":"FULL_GLOBAL_SCOPE","target_count":len(targets),
        "targets":[{**x,"status":"PENDENTE_DE_ENTRADA","cycle_executed":False,"evidence_refs":[]} for x in targets],
        "completed_target_count":0,"cycle_executed":False,"created_at":now(),
        "note":"Fila integral criada; enfileirar não comprova que cada alvo já foi reaplicado."}
    write_json_atomic(runtime_dir/"reapplications"/(reapply_id+".json"),reapplication)
    append_jsonl(event_path,{"event_type":"GLOBAL_REAPPLICATION_ENQUEUED","cycle_id":cycle_id,
                             "reapplication_id":reapply_id,"target_count":len(targets),"timestamp":now()})

    successor=dict(tocha); successor["version"]=str(tocha.get("version","v0"))+".1"
    successor["last_touch"]=f"{cycle_id}: findings transmutados, rotas persistidas e reaplicação integral enfileirada"
    successor["next_touch"]="executar alvos da reaplicação global com evidências e recuperar fontes canônicas"
    successor["cycle_executed"]=False; successor["last_cycle_id"]=cycle_id
    successor["last_reapplication_id"]=reapply_id
    successor["recovery_routes_active"]=sorted(set(successor.get("recovery_routes_active",[])+[r["route_id"] for r in routes]))
    successor["pending_reapplication_target_count"]=len(targets)
    write_json_atomic(runtime_dir/f"tocha.{successor['version']}.json",successor)

    result={"cycle_id":cycle_id,"engine_version":ENGINE_VERSION,"item_id":item_id,
        "status":NONTERMINAL_RECOVERY,"detection_state":"FINDINGS_DETECTED",
        "finding_count":len(findings),"findings":findings,
        "alternative_routes_created":[r["route_id"] for r in routes],
        "alternative_rules_created":[r["alternative_rule_id"] for r in routes],
        "alternative_routes_state":"ACTIVE",
        "self_application":"rotas aplicadas aos registros de findings; aplicação semântica aos alvos aguarda entradas/evidências",
        "global_reapplication_id":reapply_id,"global_reapplication_target_count":len(targets),
        "global_reapplication_state":"ENQUEUED_NOT_EXECUTED",
        "inventory_audit":inventory,"organ_inventory_audit":organ_inventory_audit,
        "relational_core_preflight":relational_preflight,
        "cycle_executed":False,"terminal_blocked":False,
        "started_at":now(),"finished_at":now(),"tocha_successor":str(runtime_dir/f"tocha.{successor['version']}.json")}
    if cumulative_preflight is not None:
        result["cumulative_governance_preflight"] = cumulative_preflight
    write_json_atomic(runtime_dir/"cycles"/(cycle_id+".json"),result)
    append_jsonl(event_path,{"event_type":"CYCLE_TRANSMUTED_AND_REAPPLICATION_ENQUEUED",**result})
    return result

def main() -> int:
    p=argparse.ArgumentParser(description="CC–RO Cycle 360 engine with nonterminal blockage transmutation")
    p.add_argument("item_id")
    p.add_argument("--tocha",type=Path,default=Path("data/tocha.v1.json"))
    p.add_argument("--rules",type=Path,default=Path("data/rules.index.v1.json"))
    p.add_argument("--config",type=Path,default=Path("data/engine-config.v1.json"))
    p.add_argument("--manifestations",type=Path,default=Path("data/manifestations.v1.json"))
    p.add_argument("--input",type=Path,default=Path("data/rg109-demo.received.json"))
    p.add_argument("--runtime",type=Path,default=Path("runtime"))
    p.add_argument("--evidence-dir",type=Path,default=Path("evidence"))
    p.add_argument("--relational-core-model",type=Path,default=Path("data/relational-core.v1.json"))
    p.add_argument("--organ-inventory",type=Path,default=Path("data/ccro-rule-family-inventory.v1.json"))
    p.add_argument("--require-cumulative-governance",action="store_true",help="Validate candidate graph and matrix resources before the affected cycle; no semantic execution.")
    a=p.parse_args()
    result=cycle(a.item_id,a.tocha,a.rules,a.config,a.manifestations,a.runtime,a.input,a.evidence_dir,a.relational_core_model,a.organ_inventory,require_cumulative_governance=a.require_cumulative_governance)
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return 0 if result["status"]==NONTERMINAL_RECOVERY else 2

if __name__=="__main__": raise SystemExit(main())
