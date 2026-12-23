"""CC–RO Cycle Engine v0.7.0 — CC–RO integrated horizon and nonterminal reapplication queue.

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

ENGINE_VERSION = "0.7.0"
DEFAULT_TOCHA_PATH = Path("data/tocha.v18.json")
DEFAULT_MANIFESTATIONS_PATH = Path("data/manifestations.v6.json")
NONTERMINAL_RECOVERY = "TRANSMUTADO_REAPLICACAO_INTEGRAL_PENDENTE"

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

def build_global_reapplication_targets(rules_doc: dict[str, Any], manifestations: dict[str, Any]) -> list[dict[str, Any]]:
    targets: list[dict[str, Any]] = []
    def add(target_id: str, target_type: str, label: str) -> None:
        item = {"target_id":target_id,"target_type":target_type,"label":label}
        organ = re.fullmatch(r"RO-ORG-(\d{2})", target_id)
        gate = re.fullmatch(r"GATE-(\d+)", target_id)
        state = re.fullmatch(r"STATE-SLOT-(\d{2})", target_id)
        if organ or gate or state:
            item["cc_self_control_mode"] = True
            item["cc_self_control_architecture"] = "1-30-1"
            if organ:
                item["cc_mode_component"] = "organ"
                item["cc_mode_index"] = int(organ.group(1))
            elif gate:
                item["cc_mode_component"] = "gate"
                item["cc_mode_index"] = int(gate.group(1))
            else:
                index = int(state.group(1))
                item["cc_mode_component"] = "claim_state"
                item["cc_mode_index"] = index
                item["cc_mode_axis"] = "epistemic" if index <= 6 else "operational" if index == 7 else "decisional"
        targets.append(item)
    add("CC","core","Campo da Compreensão")
    add("CC-SELF-CONTROL-ARCHITECTURE-1-30-1","cc_self_control_architecture",
        "Arquitetura do próprio CC: 1 Campo → 30 modos simultâneos → 1 Campo transformado")
    targets[-1]["mode_manifest_path"] = "data/cc-self-control-1-30-1.v1.7.json"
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
        add(f"AUDIT-DIMENSION-{i:02d}","audit_dimension",label)
    for i in range(len(manifestations.get("audit_dimensions", []))+1,15):
        add(f"AUDIT-DIMENSION-SLOT-{i:02d}","audit_dimension_slot","Definição canônica pendente")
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
    add("CCRO-TRIADIC-1-3-3-CONTRACT","triadic_contract","Contrato integrado Trimurti v5: T1/T2/T3, passado-presente-futuro e altura-comprimento-profundidade")
    for i, gate in enumerate(manifestations.get("gate_nonterminal_semantics", []), 1):
        add(gate.get("id", f"GATE-{i}"), "gate", gate.get("name", f"GATE-{i}"))
    for i, state in enumerate(manifestations.get("claim_state_definitions", []), 1):
        add(f"STATE-SLOT-{i:02d}", "claim_state_slot", state.get("name", f"STATE-SLOT-{i:02d}"))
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
    elif code=="SDTAN_DEFINITIONS_MISSING":
        action=["Recuperar as nove fases canônicas SDTAN.","Não inventar fases intermediárias.","Reaplicar após recuperação."]
    elif code=="AUDIT_DIMENSIONS_MISSING":
        action=["Recuperar nomes, critérios, métodos e evidências das 14 dimensões.","Manter 14 slots sem conteúdo arbitrário.","Reexecutar após recuperação."]
    elif code=="SOURCE_EVIDENCE_MISSING":
        action=["Localizar fontes primárias/registros autorizados.","Anexar referências verificáveis e proveniência.","Não declarar origem comprovada sem evidência."]
    elif code=="CONSENT_REQUIRED":
        action=["Solicitar consentimento e delimitação do escopo.","Não executar ações não autorizadas.","Retomar quando consentimento válido estiver registrado."]
    elif code=="LEVELING_360_NOT_VERIFIED":
        action=["Inventariar os quinze polos de RG-159.","Completar os 19 órgãos, seis classes, portões, claims, 14 autoauditorias, tradições, sistemas e ENR/MRO/RE com fontes e evidências.","Aplicar P9 a todos os alvos e registrar a metacompreensão.","Não declarar nivelamento 360° até que todos os polos estejam evidenciados."]
    else:
        action=["Diagnosticar a causa do finding.","Reutilizar, melhorar ou fundir capacidade antes de criar.","Persistir rota alternativa e reaplicar o escopo global."]
    alt_rule_id=f"RGA-{clean(item_id)}-{clean(code)}"
    rule_card={"id":alt_rule_id,"type":"ALTERNATIVE_RECOVERY_RULE",
               "name":f"Regra alternativa para {item_id}: {code}",
               "formulation":"Quando este finding ocorrer, executar a seguinte rota alternativa: "+" ".join(action),
               "origin_finding":finding,"target_item":item_id,
               "governed_by":["RG-127","RG-128","RG-129"],
               "not_equivalent_to_missing_historical_source":True,
               "status":"PROPOSTA_DERIVADA_PERSISTIDA","activation_state":"PENDING_AC","coverage_status":"PENDING","requires_coverage_analysis":True,"official_rule_created":False,"cycle_executed":False}
    return {"route_id":route_id,"alternative_rule_id":alt_rule_id,"rule_card":rule_card,
            "governed_by":["RG-127","RG-128","RG-129"],
            "source_finding":finding,"target_item":item_id,
            "principle":"Bloqueio como sinal de transmutação, nunca como resultado terminal.",
            "alternative_action":action,
            "self_application":{"target":item_id,"status":"PENDING_SEMANTIC_APPLICATION","record_level_trace":"route persisted; semantic application not yet evidenced","evidence_refs":[]},
            "canonical_source_recovered":False,"cycle_executed":False,
            "status":"ROTA_ALTERNATIVA_ATIVA","created_at":now()}

def validate_leveling_360(cycle_input: dict[str, Any], targets: list[dict[str, Any]], evidence_dir: Path) -> dict[str, Any] | None:
    """Require explicit evidence for all newly elevated poles and meta-audit."""
    missing: list[str] = []
    expected = {
        "organ_results": 19,
        "nutrition_class_results": 6,
        "gate_nonterminal_results": 3,
        "claim_state_results": 8,
        "dimension_self_application_results": 14,
        "elevated_tradition_results": 10,
        "elevated_system_results": 3,
        "record_organ_results": 3,
        "cc_self_control_mode_results": 30,
    }
    required_fields = {
        "organ_results": ["source_aspect", "t1_mode", "cycle_step", "shakti_mode", "five_layers"],
        "nutrition_class_results": ["mode", "source"],
        "gate_nonterminal_results": ["gate_id", "failure_route", "consent_and_safety_preserved"],
        "claim_state_results": ["state", "axis"],
        "dimension_self_application_results": ["dimension_id", "self_question"],
        "elevated_tradition_results": ["source", "t1_mode", "cycle_step", "shakti_mode"],
        "elevated_system_results": ["source", "t1_mode", "cycle_step", "shakti_mode"],
        "record_organ_results": ["record_id", "identity", "mode", "cycle_step", "shakti_mode", "durability_state"],
        "cc_self_control_mode_results": ["mode_id", "mode_component", "identity", "function", "trigger", "avoids", "cc_application", "ro_application", "cycle_step", "t1_mode", "t1_components", "t1_emphasis", "t1_mapping_state", "shakti_mode", "five_layers", "axes_3d", "temporal_scope"],
    }
    for key, count in expected.items():
        values = cycle_input.get(key)
        if not isinstance(values, list) or len(values) != count:
            missing.append(f"{key}:expected_{count}")
            continue
        for index, value in enumerate(values):
            if not isinstance(value, dict) or value.get("status") not in {"PASS", "COMPLETED"}:
                missing.append(f"{key}[{index}]:not_completed")
                break
            absent = [field for field in required_fields[key] if value.get(field) in (None, "", [], {})]
            if absent:
                missing.append(f"{key}[{index}]:missing_{','.join(absent)}")
                break
            ok, reason = verify_evidence_refs(value.get("evidence_refs"), evidence_dir)
            if not ok:
                missing.append(f"{key}[{index}]:evidence_{reason}")
                break

    mode_results = cycle_input.get("cc_self_control_mode_results")
    expected_mode_ids = {item["target_id"] for item in targets if item.get("cc_self_control_mode") is True}
    if isinstance(mode_results, list):
        actual_mode_ids = [item.get("mode_id") for item in mode_results if isinstance(item, dict)]
        if len(actual_mode_ids) != 30 or set(actual_mode_ids) != expected_mode_ids:
            missing.append(
                "cc_self_control_mode_results:identity_coverage_mismatch_"
                f"missing_{len(expected_mode_ids - set(actual_mode_ids))}_"
                f"extra_{len(set(actual_mode_ids) - expected_mode_ids)}"
            )
        expected_components = {item["target_id"]: item.get("cc_mode_component") for item in targets if item.get("cc_self_control_mode") is True}
        for index, item in enumerate(mode_results):
            if not isinstance(item, dict):
                continue
            mode_id = item.get("mode_id")
            if mode_id in expected_components and item.get("mode_component") != expected_components[mode_id]:
                missing.append(f"cc_self_control_mode_results[{index}]:component_mismatch")
            axes = item.get("axes_3d")
            temporal = item.get("temporal_scope")
            if not isinstance(axes, dict) or not {
                "height_and_maturity", "length_and_reach", "depth_and_analysis"
            }.issubset(axes):
                missing.append(f"cc_self_control_mode_results[{index}]:axes_3d_incomplete")
            if not isinstance(temporal, dict) or not {"past", "present", "future"}.issubset(temporal):
                missing.append(f"cc_self_control_mode_results[{index}]:temporal_scope_incomplete")
            if item.get("status") in {"PASS", "COMPLETED"}:
                def unresolved(value: Any) -> bool:
                    if isinstance(value, str):
                        return value.startswith("PENDING") or value == "UNDEFINED_IN_SOURCE"
                    if isinstance(value, dict):
                        return value.get("application_state", "PENDING") not in {"PASS", "COMPLETED"}
                    return value is None
                if item.get("t1_mode") != "OPERACAO_TRIADICA_SIMULTANEA" or set(item.get("t1_components", [])) != {"Brahma", "Vishnu", "Shiva"}:
                    missing.append(f"cc_self_control_mode_results[{index}]:t1_not_simultaneous_trimurti")
                if unresolved(item.get("shakti_mode")) or unresolved(item.get("cycle_step")):
                    missing.append(f"cc_self_control_mode_results[{index}]:unresolved_shakti_or_cycle_mapping")
                if item.get("t1_mapping_state") not in {"SOURCE_EMPHASIS_RECOVERED", "VARIANTS_PRESERVED_NO_EXCLUSIVE_SELECTION", "TRIADIC_SIMULTANEOUS_NO_EXCLUSIVE_EMPHASIS"}:
                    missing.append(f"cc_self_control_mode_results[{index}]:t1_emphasis_state_unresolved")
                if isinstance(axes, dict) and any(unresolved(value) for value in axes.values()):
                    missing.append(f"cc_self_control_mode_results[{index}]:axes_3d_unresolved")
                if isinstance(temporal, dict) and any(unresolved(value) for value in temporal.values()):
                    missing.append(f"cc_self_control_mode_results[{index}]:temporal_scope_unresolved")
                layers = item.get("five_layers")
                if not isinstance(layers, dict) or not {"context", "form", "action", "meaning", "application"}.issubset(layers):
                    missing.append(f"cc_self_control_mode_results[{index}]:five_layers_incomplete")
                elif any(unresolved(value) for value in layers.values()):
                    missing.append(f"cc_self_control_mode_results[{index}]:five_layers_unresolved")
    from .coverage import validate_coverage_assessment
    coverage_record = cycle_input.get("coverage_analysis_result")
    capability_types = {
        "core", "metaphysical_model", "instance", "engine", "record_type", "deity",
        "rule", "rule_reference_gap", "integrated_horizon", "principle", "p1_layer",
        "t1_mode", "tridevi", "parallel_shakti_alias", "shakti_extension", "avatar",
        "manifestation", "rudra_linked_manifestation", "column", "tradition", "system",
        "family", "audit_dimension", "consciousness_mode", "foundational_manual",
        "claim_state_slot", "gate", "sdtan_phase", "rule_of_gold_organ",
        "nutrition_class", "coverage_analysis_contract", "foundation_revision", "cc_self_control_architecture",
    }
    known_ids = {item["target_id"] for item in targets if item.get("target_type") in capability_types}
    coverage = validate_coverage_assessment(coverage_record, known_ids, evidence_dir)
    if not coverage["valid"]:
        missing.append("coverage_analysis_result:AC_INVALID:" + ",".join(coverage["findings"]))

    foundation = cycle_input.get("foundation_revision_result")
    if not isinstance(foundation, dict) or foundation.get("status") not in {"PASS", "COMPLETED"}:
        missing.append("foundation_revision_result:not_completed")
    else:
        ok, reason = verify_evidence_refs(foundation.get("original_O1_O13_source_refs"), evidence_dir)
        if not ok:
            missing.append("foundation_revision_result:original_O1_O13:" + reason)

    p9 = cycle_input.get("p9_application_result")
    expected_ids = {item["target_id"] for item in targets}
    if not isinstance(p9, dict) or not isinstance(p9.get("target_results"), list):
        missing.append("p9_application_result:missing_target_results")
    else:
        p9_ids = {item.get("target_id") for item in p9["target_results"] if isinstance(item, dict)}
        if p9_ids != expected_ids:
            missing.append(f"p9_application_result:target_coverage_missing_{len(expected_ids - p9_ids)}_extra_{len(p9_ids - expected_ids)}")
        for index, item in enumerate(p9["target_results"]):
            if not isinstance(item, dict) or item.get("status") not in {"PASS", "COMPLETED"}:
                missing.append(f"p9_application_result[{index}]:not_completed")
                break
            ok, reason = verify_evidence_refs(item.get("evidence_refs"), evidence_dir)
            if not ok:
                missing.append(f"p9_application_result[{index}]:evidence_{reason}")
                break

    leveling = cycle_input.get("leveling_360")
    expected_poles = {
        "rules", "divine_manifestations", "cycle_protocol", "manuals", "organs",
        "gates", "claim_states", "audit_dimensions", "nutrition_classes",
        "traditions", "systems", "foundation", "ENR_MRO_RE", "coverage_analysis", "P9",
    }
    if not isinstance(leveling, dict) or leveling.get("status") != "PASS":
        missing.append("leveling_360:status_not_PASS")
    else:
        poles = leveling.get("poles")
        pole_map = {x.get("id"): x for x in poles if isinstance(x, dict)} if isinstance(poles, list) else {}
        if set(pole_map) != expected_poles:
            missing.append(f"leveling_360:pole_coverage_missing_{len(expected_poles - set(pole_map))}_extra_{len(set(pole_map) - expected_poles)}")
        for pole_id, pole in pole_map.items():
            if pole.get("status") not in {"PASS", "ADDRESSED"}:
                missing.append(f"leveling_360:{pole_id}:not_addressed")
                break
            ok, reason = verify_evidence_refs(pole.get("evidence_refs"), evidence_dir)
            if not ok:
                missing.append(f"leveling_360:{pole_id}:evidence_{reason}")
                break
        if leveling.get("underrepresented_poles") not in ([], None):
            missing.append("leveling_360:underrepresented_poles_not_resolved")

    if not missing:
        return None
    return {
        "code": "LEVELING_360_NOT_VERIFIED",
        "detail": "RG-159 exige evidência dos polos, autoaplicação e retorno; o nivelamento global não pode ser declarado.",
        "missing_components": missing,
    }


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
    if not isinstance(config.get("gate_criteria"),list) or len(config["gate_criteria"])!=3:
        findings.append({"code":"GATE_CRITERIA_MISSING","detail":"Critérios canônicos dos três portões não recuperados."})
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
    leveling_finding = validate_leveling_360(cycle_input, targets, evidence_dir)
    if leveling_finding:
        findings.append(leveling_finding)
    return findings

def cycle(item_id: str, tocha_path: Path, rules_path: Path, config_path: Path,
          manifestations_path: Path, runtime_dir: Path, cycle_input_path: Path|None=None, evidence_dir: Path|None=None) -> dict[str, Any]:
    tocha=load_json(tocha_path); rules_doc=load_json(rules_path); config=load_json(config_path)
    manifestations=load_json(manifestations_path)
    cycle_input=load_json(cycle_input_path) if cycle_input_path else {}
    rules_by_id={r["id"]:r for r in rules_doc.get("rules",[])}
    inventory=audit_inventory(tocha,rules_doc)
    targets=build_global_reapplication_targets(rules_doc,manifestations)
    cycle_id="CYC-"+uuid.uuid4().hex
    findings=[]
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
        "alternative_routes_state":"ACTIVE","alternative_rules_state":"CANDIDATE_PENDING_AC",
        "self_application":"rotas persistidas; aplicação semântica recursiva permanece pendente de evidência",
        "global_reapplication_id":reapply_id,"global_reapplication_target_count":len(targets),
        "global_reapplication_state":"ENQUEUED_NOT_EXECUTED",
        "inventory_audit":inventory,"cycle_executed":False,"terminal_blocked":False,
        "started_at":now(),"finished_at":now(),"tocha_successor":str(runtime_dir/f"tocha.{successor['version']}.json")}
    write_json_atomic(runtime_dir/"cycles"/(cycle_id+".json"),result)
    append_jsonl(event_path,{"event_type":"CYCLE_TRANSMUTED_AND_REAPPLICATION_ENQUEUED",**result})
    return result

def main() -> int:
    p=argparse.ArgumentParser(description="CC–RO Cycle 360 engine with nonterminal blockage transmutation")
    p.add_argument("item_id")
    p.add_argument("--tocha",type=Path,default=DEFAULT_TOCHA_PATH)
    p.add_argument("--rules",type=Path,default=Path("data/rules.index.v1.json"))
    p.add_argument("--config",type=Path,default=Path("data/engine-config.v1.json"))
    p.add_argument("--manifestations",type=Path,default=DEFAULT_MANIFESTATIONS_PATH)
    p.add_argument("--input",type=Path,default=Path("data/rg109-demo.received.json"))
    p.add_argument("--runtime",type=Path,default=Path("runtime"))
    p.add_argument("--evidence-dir",type=Path,default=Path("evidence"))
    a=p.parse_args()
    result=cycle(a.item_id,a.tocha,a.rules,a.config,a.manifestations,a.runtime,a.input,a.evidence_dir)
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return 0 if result["status"]==NONTERMINAL_RECOVERY else 2

if __name__=="__main__": raise SystemExit(main())
