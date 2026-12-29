"""Append-only, one-rung-at-a-time model for the CC–RO inverted Jacob's ladder."""
from __future__ import annotations

from copy import deepcopy
from datetime import datetime, timezone
from typing import Any

SCHEMA_VERSION = "1.1.0"
AXES = ("height", "length", "depth")
ORIENTATION = "INVERTED_PYRAMID_NARROW_ORIGIN_WIDENS_UPWARD"
REVISIT_DIRECTIONS = {"ASCENDING", "DESCENDING", "REVISIT_WITHOUT_REVERSING_PROGRESSION"}
TRIAD_RULE_ID = "CCRO-TRIAD-APPLICATION-01"
NOU_RGO_CORE_RULE_ID = "NOU-RGO-CORE"
RG77_RULE_ID = "RG-77"
RG109_RULE_ID = "RG-109"
RG110_RULE_ID = "RG-110"
MEMORY_REINTEGRATION_RULE_ID = "CCRO-MEMORY-REINTEGRATION-01"
RG127_RULE_ID = "RG-127"
RG128_RULE_ID = "RG-128"
RG129_RULE_ID = "RG-129"
TRIAD_FIELDS = ("principle", "foundation", "purpose")
APPLICATION_FIELDS = (
    "rule_id", "principle", "foundation", "purpose", "mechanism",
    "effect", "source_ref", "epistemic_status", "application_status",
)


def _stamp() -> str:
    return datetime.now(timezone.utc).isoformat()


def _require_text(value: Any, name: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name} must be non-empty text")
    return value


def _validate_rule_definition(definition: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(definition, dict):
        raise ValueError("rule_definition must be a mapping")
    normalized = deepcopy(definition)
    for field in ("rule_id", *TRIAD_FIELDS, "source_ref", "epistemic_status", "status"):
        _require_text(normalized.get(field), f"rule_definition.{field}")
    return normalized


def _normalize_rule_applications(
    ladder: dict[str, Any],
    applications: list[dict[str, Any]],
    rung_id: str,
    start_index: int = 1,
) -> list[dict[str, Any]]:
    if not isinstance(applications, list) or not applications:
        raise ValueError("each rung requires at least one triadic rule application")
    known_rule_ids = {item["rule_id"] for item in ladder.get("rule_definitions", [])}
    normalized = []
    for offset, application in enumerate(applications):
        if not isinstance(application, dict):
            raise ValueError("each rule application must be a mapping")
        item = deepcopy(application)
        for field in APPLICATION_FIELDS:
            _require_text(item.get(field), f"rule_application.{field}")
        if item["rule_id"] not in known_rule_ids:
            raise ValueError(f"rule definition missing: {item['rule_id']}")
        item["layer_id"] = f"{rung_id}-RULE-APP-{start_index + offset:03d}"
        item["recorded_at"] = _stamp()
        normalized.append(item)
    return normalized


def register_rule_definition(
    ladder: dict[str, Any], definition: dict[str, Any]
) -> dict[str, Any]:
    """Append a rule definition without replacing existing rule identity or history."""
    result = deepcopy(ladder)
    normalized = _validate_rule_definition(definition)
    existing_ids = {item["rule_id"] for item in result.get("rule_definitions", [])}
    if normalized["rule_id"] in existing_ids:
        raise ValueError("rule_id already exists; enrich the existing definition append-only")
    result.setdefault("rule_definitions", []).append(normalized)
    mandatory = result.setdefault("mandatory_rule_ids", [])
    if normalized["rule_id"] not in mandatory:
        mandatory.append(normalized["rule_id"])
    return result


def create_ladder(
    *,
    source_id: str,
    source_text: str,
    provenance: str,
    first_rung_rule_applications: list[dict[str, Any]],
    first_rung_id: str = "JACOB-0001",
    first_rung_label: str = "Óvulo fecundado",
) -> dict[str, Any]:
    """Create only the known first symbolic rung; never invent later rungs."""
    for key, value in (
        ("source_id", source_id),
        ("source_text", source_text),
        ("provenance", provenance),
        ("first_rung_id", first_rung_id),
        ("first_rung_label", first_rung_label),
    ):
        _require_text(value, key)

    rule_definition = _validate_rule_definition({
        "rule_id": TRIAD_RULE_ID,
        "principle": "Toda regra deve ser compreendida e aplicada por Princípio, Fundamento e Propósito interdependentes.",
        "foundation": "O princípio orienta o propósito; o fundamento sustenta e limita ambos; o propósito permite verificar a manifestação do princípio.",
        "purpose": "Tornar cada regra contextual, explicável, auditável e cumulativa em cada degrau.",
        "source_ref": "USER_INSTRUCTION_2026-12-26",
        "epistemic_status": "NORMATIVE_PROJECT_RULE",
        "status": "DOCUMENTED",
    })
    core_rule_definition = _validate_rule_definition({
        "rule_id": NOU_RGO_CORE_RULE_ID,
        "principle": "Acolher toda entrada relevante; converter erros e falhas em diagnóstico, capacidade corretiva e prevenção, sem apagar a proveniência.",
        "foundation": "O ciclo NOU-RGO preserva descoberta, inventário, diagnóstico causal, ação, implementação, teste, validação, reaudit e registro append-only, distinguindo entradas, evidências e estados.",
        "purpose": "Transformar entradas em aprendizagem reutilizável e evolução segura, mantendo identidade, contexto, responsabilidade e continuidade.",
        "source_ref": "BACKUP_PROMPT_NOU_RGO_SECTIONS_1_52; USER_INSTRUCTION_2026-12-26",
        "epistemic_status": "NORMATIVE_PROJECT_RULE",
        "status": "DOCUMENTED",
    })
    rg77_rule_definition = _validate_rule_definition({
        "rule_id": RG77_RULE_ID,
        "principle": "Toda investigação evolutiva deve examinar simultaneamente comprimento, altura e profundidade, com interdependência e autoaplicação.",
        "foundation": "Comprimento acompanha expansão de manifestações e relações; altura acompanha capacidade de compreender causas e consequências; profundidade examina camadas, fundamentos e dependências. A escala é ordinal e baseada em evidências, não uma medida física.",
        "purpose": "Impedir que expansão, elevação ou profundidade sejam confundidas e evitar declarar o nível atual como limite definitivo.",
        "source_ref": "planilha_evolucao_tridimensional_CC_RO_atualizada_C001.xlsx#RG-77; Evolucao_Tridimensional_RG77_extracao.txt",
        "epistemic_status": "NORMATIVE_CONCEPTUAL_RULE_WITH_ORDINAL_EVIDENCE_SCALE",
        "status": "DOCUMENTED",
    })
    rg109_rule_definition = _validate_rule_definition({
        "rule_id": RG109_RULE_ID,
        "principle": "Toda elevação ou transformação deve ser examinada em 360° antes de declarar completude.",
        "foundation": "CC investiga a proporcionalidade; RO metaboliza o desequilíbrio; ambos retornam ao horizonte comum, preservando os polos e dimensões pertinentes.",
        "purpose": "Impedir elevação unilateral e fechamento global sem nivelamento proporcional.",
        "source_ref": "SOURCE-USER-RG109-RG110-360-2026-12-22",
        "epistemic_status": "RECEIVED_USER_MODEL_FORMULATION",
        "status": "DOCUMENTED",
    })
    rg110_rule_definition = _validate_rule_definition({
        "rule_id": RG110_RULE_ID,
        "principle": "Transmutar erros sem apego identitário, preservando responsabilidade factual, reparação e proveniência.",
        "foundation": "Erro é material de aprendizagem, não identidade pessoal nem licença para causar dano; a variante legada anti-fabricação/proveniência permanece preservada.",
        "purpose": "Permitir correção sem culpa ou defesa identitária e sem apagar responsabilidade operacional.",
        "source_ref": "SOURCE-USER-RG109-RG110-360-2026-12-22",
        "epistemic_status": "RECEIVED_USER_MODEL_FORMULATION",
        "status": "DOCUMENTED",
    })
    memory_rule_definition = _validate_rule_definition({
        "rule_id": MEMORY_REINTEGRATION_RULE_ID,
        "principle": "Esquecimento, omissão, perda ou não reconhecimento é uma manifestação a investigar, nunca prova automática de inexistência, irrelevância, cancelamento ou abandono de responsabilidade.",
        "foundation": "Ausência de lembrança ou registro pode decorrer de falha de codificação, recuperação, contexto, fonte, sistema ou cobertura; ausência de evidência não prova inexistência nem ocorrência.",
        "purpose": "Recuperar contexto, reintegrar o que foi omitido e preservar continuidade e responsabilidade sem apagar nem fabricar.",
        "source_ref": "USER_RULE_2026-12-25_MEMORY_RESPONSIBLE_REINTEGRATION",
        "epistemic_status": "NORMATIVE_PROJECT_RULE",
        "status": "DOCUMENTED",
    })
    rg127_rule_definition = _validate_rule_definition({
        "rule_id": RG127_RULE_ID,
        "principle": "Bloqueio é sinal de transmutação: todo bloqueio gera finding, regra/rota alternativa e novo ciclo; não é destino terminal.",
        "foundation": "BLOQUEADO descreve detecção momentânea; a transmutação exige diagnóstico, rota sustentada e novo ciclo, sem bypass de consentimento, segurança ou evidência.",
        "purpose": "Converter bloqueios em capacidades corretivas e preventivas reutilizáveis, mantendo o alvo no horizonte.",
        "source_ref": "correcao_usuario_2026-12-22; RG109_RECOVERY_ARTIFACT_CYC-9e18a382ef874b35ade72963255f7d91",
        "epistemic_status": "RECEIVED_USER_RULE_WITH_RUNTIME_DERIVED_ARTIFACTS",
        "status": "DOCUMENTED",
    })
    rg128_rule_definition = _validate_rule_definition({
        "rule_id": RG128_RULE_ID,
        "principle": "Toda regra nova derivada de erro ou bloqueio deve ser reaplicada a todos os elementos pertinentes do escopo global definido.",
        "foundation": "Uma correção local pode alterar dependências; reaplicação exige manifesto, IDs únicos, resultados e evidências por alvo.",
        "purpose": "Propagar a correção de forma integral e proporcional, sem confundir fila com execução.",
        "source_ref": "correcao_usuario_2026-12-22; RG109_GLOBAL_REAPPLICATION_364",
        "epistemic_status": "RECEIVED_USER_RULE_WITH_ENQUEUED_RUNTIME_ARTIFACT",
        "status": "DOCUMENTED",
    })
    rg129_rule_definition = _validate_rule_definition({
        "rule_id": RG129_RULE_ID,
        "principle": "BLOQUEADO é estado transitório e deve avançar para rota alternativa, reaplicação ou espera por evidência.",
        "foundation": "Ausência de fonte, critério, consentimento ou recibo exige espera explícita; não autoriza bypass nem PASS.",
        "purpose": "Manter evolução possível sem congelar itens nem violar limites de segurança e evidência.",
        "source_ref": "correcao_usuario_2026-12-22; RG109_RECOVERY_ARTIFACT_CYC-9e18a382ef874b35ade72963255f7d91",
        "epistemic_status": "RECEIVED_USER_RULE_WITH_RUNTIME_DERIVED_ARTIFACTS",
        "status": "DOCUMENTED",
    })
    ladder = {
        "schema_version": SCHEMA_VERSION,
        "ladder_id": "ESCADA-JACO-CCRO",
        "orientation": ORIENTATION,
        "progression_policy": "ASCEND_ONE_RUNG_AT_A_TIME",
        "revisit_policy": "APPEND_LAYER_WITHOUT_ERASURE_OR_DOWNWARD_PROGRESSION",
        "mandatory_rule_ids": [TRIAD_RULE_ID, NOU_RGO_CORE_RULE_ID, RG77_RULE_ID, RG109_RULE_ID, RG110_RULE_ID, MEMORY_REINTEGRATION_RULE_ID, RG127_RULE_ID, RG128_RULE_ID, RG129_RULE_ID],
        "rule_definitions": [rule_definition, core_rule_definition, rg77_rule_definition, rg109_rule_definition, rg110_rule_definition, memory_rule_definition, rg127_rule_definition, rg128_rule_definition, rg129_rule_definition],
        "known_rung_count": 1,
        "current_rung_id": first_rung_id,
        "rungs": [],
        "space_time_model_layers": [{
            "layer_id": "SPACE-TIME-001",
            "definition": "Altura, comprimento e profundidade são dimensões constitutivas; suas definições também evoluem. O tempo é contexto de passagem e proveniência, não inversão da ordem da escada.",
            "provenance": provenance,
            "recorded_at": _stamp(),
        }],
        "catalyst_hypotheses": [{
            "hypothesis_id": "CATALYST-H001",
            "statement": "A relação entre observador, objeto e operação CC–RO pode funcionar como condição catalítica que torna legível conteúdo latente, sem criar retroativamente o conteúdo nem alterar sua origem.",
            "epistemic_status": "HYPOTHESIS_OPEN",
            "provenance": "INFERENCE_FROM_USER_GRAPHITE_CATALYST_METAPHOR",
            "validation_status": "NOT_TESTED",
        }],
        "invariants": [
            "NO_EXISTING_LAYER_IS_DELETED_OR_REPLACED",
            "NO_FUTURE_RUNG_IS_PREPOPULATED_WITHOUT_SOURCE_OR_DISCOVERY",
            "ASCENDING_ORDER_IS_PRESERVED",
            "REVISITING_A_LOWER_RUNG_ADDS_A_LAYER_BUT_DOES_NOT_DECREASE_CURRENT_RUNG",
            "HEIGHT_LENGTH_DEPTH_DEFINITIONS_MAY_THEMSELVES_EXPAND",
            "SYMBOLIC_ORIGIN_IS_NOT_ASSERTED_AS_A_UNIVERSAL_SCIENTIFIC_CONSCIOUSNESS_SCALE",
            "EVERY_RUNG_HAS_A_TRIADIC_APPLICATION_FOR_EACH_APPLIED_RULE",
        ],
    }
    applications = _normalize_rule_applications(
        ladder, first_rung_rule_applications, first_rung_id
    )
    applied_ids = {item["rule_id"] for item in applications}
    missing_rule_ids = set(ladder["mandatory_rule_ids"]) - applied_ids
    if missing_rule_ids:
        raise ValueError(f"every registered rule must be assessed on the first rung: {sorted(missing_rule_ids)}")
    ladder["rungs"].append({
        "rung_id": first_rung_id,
        "ordinal": 1,
        "parent_rung_id": None,
        "label": first_rung_label,
        "origin_record": {
            "source_id": source_id,
            "source_text": source_text,
            "provenance": provenance,
            "epistemic_status": "SYMBOLIC_EPISTEMIC_START_NOT_UNIVERSAL_SCIENTIFIC_SCALE",
            "recorded_at": _stamp(),
        },
        "layers": [{
            "layer_id": "JACOB-0001-LAYER-001",
            "pass_type": "FOUNDATION",
            "direction": "ASCENDING_FOUNDATION",
            "content": "Primeiro degrau simbólico: óvulo fecundado. Não antecipar os degraus seguintes.",
            "provenance": provenance,
            "recorded_at": _stamp(),
        }],
        "rule_applications": applications,
        "axes": {axis: [{
            "entry_id": f"JACOB-0001-{axis.upper()}-001",
            "definition": "A definir e ampliar a partir das passagens efetivas por este degrau.",
            "provenance": "OPEN_DEFINITION",
            "recorded_at": _stamp(),
        }] for axis in AXES},
        "relations": [],
    })
    return ladder


def append_rung(
    ladder: dict[str, Any],
    *,
    rung_id: str,
    label: str,
    source_id: str,
    content: str,
    provenance: str,
    rule_applications: list[dict[str, Any]],
) -> dict[str, Any]:
    """Append exactly the next rung, supported by a supplied discovery/source and triads."""
    result = deepcopy(ladder)
    for key, value in (
        ("rung_id", rung_id),
        ("label", label),
        ("source_id", source_id),
        ("content", content),
        ("provenance", provenance),
    ):
        _require_text(value, key)
    if any(r["rung_id"] == rung_id for r in result["rungs"]):
        raise ValueError("rung_id already exists; use enrich_rung to revisit it")
    previous = result["rungs"][-1]
    ordinal = previous["ordinal"] + 1
    expected_id = f"JACOB-{ordinal:04d}"
    if rung_id != expected_id:
        raise ValueError(f"Only the next rung may be appended: expected {expected_id}")
    applications = _normalize_rule_applications(result, rule_applications, rung_id)
    applied_ids = {item["rule_id"] for item in applications}
    missing_rule_ids = set(result["mandatory_rule_ids"]) - applied_ids
    if missing_rule_ids:
        raise ValueError(f"every registered rule must be assessed on the new rung: {sorted(missing_rule_ids)}")
    rung = {
        "rung_id": rung_id,
        "ordinal": ordinal,
        "parent_rung_id": previous["rung_id"],
        "label": label,
        "origin_record": {
            "source_id": source_id,
            "source_text": content,
            "provenance": provenance,
            "epistemic_status": "DISCOVERED_NEXT_RUNG",
            "recorded_at": _stamp(),
        },
        "layers": [{
            "layer_id": f"{rung_id}-LAYER-001",
            "pass_type": "FOUNDATION",
            "direction": "ASCENDING",
            "content": content,
            "provenance": provenance,
            "recorded_at": _stamp(),
        }],
        "rule_applications": applications,
        "axes": {axis: [{
            "entry_id": f"{rung_id}-{axis.upper()}-001",
            "definition": "A ampliar com evidências e passagens posteriores.",
            "provenance": "OPEN_DEFINITION",
            "recorded_at": _stamp(),
        }] for axis in AXES},
        "relations": [{"relation": "ASCENDS_FROM", "target_rung_id": previous["rung_id"]}],
    }
    result["rungs"].append(rung)
    result["known_rung_count"] = len(result["rungs"])
    result["current_rung_id"] = rung_id
    return result


def enrich_rung(
    ladder: dict[str, Any],
    *,
    rung_id: str,
    content: str,
    provenance: str,
    pass_type: str = "REVISIT",
    direction: str = "REVISIT_WITHOUT_REVERSING_PROGRESSION",
    axis_additions: dict[str, str] | None = None,
    relations: list[dict[str, str]] | None = None,
    rule_applications: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Append understanding to a rung; never mutate its existing layers."""
    result = deepcopy(ladder)
    _require_text(rung_id, "rung_id")
    _require_text(content, "content")
    _require_text(provenance, "provenance")
    _require_text(direction, "direction")
    if direction not in REVISIT_DIRECTIONS:
        raise ValueError(f"Unknown traversal direction: {direction}")
    rung = next((r for r in result["rungs"] if r["rung_id"] == rung_id), None)
    if rung is None:
        raise KeyError(f"Unknown rung: {rung_id}")
    layer_no = len(rung["layers"]) + 1
    rung["layers"].append({
        "layer_id": f"{rung_id}-LAYER-{layer_no:03d}",
        "pass_type": pass_type,
        "direction": direction,
        "content": content,
        "provenance": provenance,
        "recorded_at": _stamp(),
    })
    if rule_applications:
        next_index = len(rung.get("rule_applications", [])) + 1
        rung.setdefault("rule_applications", []).extend(
            _normalize_rule_applications(result, rule_applications, rung_id, next_index)
        )
    for axis, addition in (axis_additions or {}).items():
        if axis not in AXES:
            raise ValueError(f"Unknown 3D axis: {axis}")
        _require_text(addition, f"axis_additions.{axis}")
        rung["axes"][axis].append({
            "entry_id": f"{rung_id}-{axis.upper()}-{len(rung['axes'][axis]) + 1:03d}",
            "definition": addition,
            "provenance": provenance,
            "recorded_at": _stamp(),
        })
    if relations:
        for relation in relations:
            if not isinstance(relation, dict) or not relation.get("relation") or not relation.get("target"):
                raise ValueError("Each relation requires non-empty relation and target")
            rung["relations"].append(deepcopy(relation))
    # Revisit adds knowledge but never moves the developmental frontier backward.
    return result


def expand_space_time_model(
    ladder: dict[str, Any], *, definition: str, provenance: str
) -> dict[str, Any]:
    """Append a new definition of the 3D/time model itself."""
    result = deepcopy(ladder)
    _require_text(definition, "definition")
    _require_text(provenance, "provenance")
    n = len(result["space_time_model_layers"]) + 1
    result["space_time_model_layers"].append({
        "layer_id": f"SPACE-TIME-{n:03d}",
        "definition": definition,
        "provenance": provenance,
        "recorded_at": _stamp(),
    })
    return result



def retroactively_apply_rule(
    ladder: dict[str, Any],
    *,
    rule_id: str,
    cycle_id: str,
    applications_by_rung: dict[str, dict[str, Any]],
) -> dict[str, Any]:
    """Apply a newly registered mandatory rule to every existing rung, append-only.

    Each rung must receive an explicit APPLIED or NOT_APPLICABLE_WITH_REASON
    assessment. This prevents a new rule from silently bypassing earlier
    foundations while preserving the developmental frontier and all history.
    """
    if not isinstance(ladder, dict):
        raise ValueError("ladder must be a mapping")
    result = deepcopy(ladder)
    _require_text(rule_id, "rule_id")
    _require_text(cycle_id, "cycle_id")

    definitions = result.get("rule_definitions")
    known_rule_ids = {
        item.get("rule_id")
        for item in definitions
        if isinstance(item, dict) and isinstance(item.get("rule_id"), str)
    } if isinstance(definitions, list) else set()
    if rule_id not in known_rule_ids:
        raise ValueError(f"rule definition missing: {rule_id}")
    mandatory = result.get("mandatory_rule_ids")
    if not isinstance(mandatory, list) or rule_id not in mandatory:
        raise ValueError("retroactive rule must be registered as mandatory first")

    rungs = result.get("rungs")
    if not isinstance(rungs, list) or not rungs:
        raise ValueError("retroactive descent requires existing rungs")
    if any(not isinstance(rung, dict) for rung in rungs):
        raise ValueError("every existing rung must be a mapping")
    expected_ids = [rung.get("rung_id") for rung in rungs]
    if any(not isinstance(rung_id, str) or not rung_id for rung_id in expected_ids):
        raise ValueError("every existing rung must have a stable rung_id")
    if len(expected_ids) != len(set(expected_ids)):
        raise ValueError("existing rung IDs must be unique")
    if not isinstance(applications_by_rung, dict):
        raise ValueError("applications_by_rung must be a mapping")
    if any(not isinstance(key, str) or not key for key in applications_by_rung):
        raise ValueError("application assessment keys must be non-empty rung IDs")
    if set(applications_by_rung) != set(expected_ids):
        missing = sorted(set(expected_ids) - set(applications_by_rung))
        extra = sorted(set(applications_by_rung) - set(expected_ids))
        raise ValueError(f"every existing rung requires an explicit assessment; missing={missing}; extra={extra}")

    cycles = result.setdefault("retroactive_cycles", [])
    if not isinstance(cycles, list):
        raise ValueError("retroactive_cycles must be a list")
    if any(isinstance(item, dict) and item.get("cycle_id") == cycle_id for item in cycles):
        raise ValueError(f"retroactive cycle already exists: {cycle_id}")

    applied_rung_ids: list[str] = []
    not_applicable_rung_ids: list[str] = []
    for rung in rungs:
        rung_id = rung["rung_id"]
        application = applications_by_rung[rung_id]
        if not isinstance(application, dict):
            raise ValueError(f"assessment for {rung_id} must be a mapping")
        item = deepcopy(application)
        if item.get("rule_id") != rule_id:
            raise ValueError(f"assessment for {rung_id} must reference {rule_id}")
        status = item.get("application_status")
        if not isinstance(status, str) or status not in {"APPLIED", "NOT_APPLICABLE_WITH_REASON"}:
            raise ValueError(
                f"assessment for {rung_id} must be APPLIED or NOT_APPLICABLE_WITH_REASON"
            )
        if status == "NOT_APPLICABLE_WITH_REASON" and not str(item.get("effect", "")).strip():
            raise ValueError(f"NOT_APPLICABLE_WITH_REASON requires a reason for {rung_id}")
        if status == "APPLIED":
            applied_rung_ids.append(rung_id)
        else:
            not_applicable_rung_ids.append(rung_id)

        existing_applications = rung.get("rule_applications")
        existing_layers = rung.get("layers")
        if not isinstance(existing_applications, list) or not isinstance(existing_layers, list):
            raise ValueError(f"rung {rung_id} must preserve rule_applications and layers as lists")
        start_index = len(existing_applications) + 1
        normalized = _normalize_rule_applications(
            result, [item], rung_id, start_index
        )[0]
        rung["rule_applications"].append(normalized)
        layer_no = len(rung["layers"]) + 1
        rung["layers"].append({
            "layer_id": f"{rung_id}-LAYER-{layer_no:03d}",
            "pass_type": "RETROACTIVE_RULE_APPLICATION",
            "direction": "DESCENDING",
            "content": item["effect"],
            "provenance": item["source_ref"],
            "recorded_at": _stamp(),
            "rule_application_layer_id": normalized["layer_id"],
        })

    cycles.append({
        "cycle_id": cycle_id,
        "rule_id": rule_id,
        "direction": "DESCENDING",
        "target_rung_ids": expected_ids,
        "beginning": "A newly registered mandatory rule enters the retrospective cycle.",
        "middle": "Every existing rung receives an explicit application or reasoned non-applicability assessment.",
        "end": "The rule is appended to every existing rung without erasing prior layers or lowering the developmental frontier.",
        "status": "ASSESSED_ALL_EXISTING_RUNGS",
        "applied_rung_ids": applied_rung_ids,
        "not_applicable_rung_ids": not_applicable_rung_ids,
        "applied_count": len(applied_rung_ids),
        "not_applicable_count": len(not_applicable_rung_ids),
        "recorded_at": _stamp(),
    })
    return result

def validate_ladder(ladder: dict[str, Any]) -> list[str]:
    findings: list[str] = []
    rungs = ladder.get("rungs")
    if not isinstance(rungs, list) or not rungs:
        return ["RUNG_LIST_MISSING"]
    definitions = ladder.get("rule_definitions")
    if not isinstance(definitions, list) or not definitions:
        findings.append("RULE_DEFINITIONS_MISSING")
        known_rule_ids = set()
    else:
        known_rule_ids = set()
        for definition in definitions:
            try:
                normalized = _validate_rule_definition(definition)
                if normalized["rule_id"] in known_rule_ids:
                    findings.append(f"DUPLICATE_RULE_DEFINITION:{normalized['rule_id']}")
                known_rule_ids.add(normalized["rule_id"])
            except ValueError:
                findings.append("RULE_DEFINITION_TRIAD_INCOMPLETE")
    ids = [r.get("rung_id") for r in rungs]
    if len(ids) != len(set(ids)):
        findings.append("DUPLICATE_RUNG_ID")
    if ladder.get("known_rung_count") != len(rungs):
        findings.append("RUNG_COUNT_MISMATCH")
    if ladder.get("current_rung_id") != rungs[-1].get("rung_id"):
        findings.append("CURRENT_RUNG_NOT_HIGHEST_REACHED")
    mandatory = set(ladder.get("mandatory_rule_ids", []))
    for i, rung in enumerate(rungs):
        if rung.get("ordinal") != i + 1:
            findings.append(f"NON_SEQUENTIAL_ORDINAL:{rung.get('rung_id')}")
        expected_parent = None if i == 0 else rungs[i - 1].get("rung_id")
        if rung.get("parent_rung_id") != expected_parent:
            findings.append(f"PARENT_ORDER_INVALID:{rung.get('rung_id')}")
        if not rung.get("layers"):
            findings.append(f"RUNG_WITHOUT_LAYERS:{rung.get('rung_id')}")
        applications = rung.get("rule_applications")
        if not isinstance(applications, list) or not applications:
            findings.append(f"RUNG_WITHOUT_TRIAD_APPLICATION:{rung.get('rung_id')}")
            application_ids = set()
        else:
            application_ids = set()
            for application in applications:
                try:
                    for field in APPLICATION_FIELDS:
                        _require_text(application.get(field), f"rule_application.{field}")
                    rule_id = application["rule_id"]
                    if rule_id not in known_rule_ids:
                        findings.append(f"RULE_DEFINITION_MISSING:{rung.get('rung_id')}:{rule_id}")
                    if application.get("layer_id") in application_ids:
                        findings.append(f"DUPLICATE_RULE_APPLICATION_LAYER:{rung.get('rung_id')}")
                    application_ids.add(application.get("layer_id"))
                except (AttributeError, ValueError):
                    findings.append(f"TRIAD_APPLICATION_INCOMPLETE:{rung.get('rung_id')}")
        for rule_id in mandatory:
            if rule_id not in {app.get("rule_id") for app in applications or []}:
                findings.append(f"MANDATORY_RULE_NOT_APPLIED:{rung.get('rung_id')}:{rule_id}")
        for axis in AXES:
            if not rung.get("axes", {}).get(axis):
                findings.append(f"AXIS_HISTORY_MISSING:{rung.get('rung_id')}:{axis}")
    if ladder.get("orientation") != ORIENTATION:
        findings.append("ORIENTATION_CHANGED")
    return findings
