"""Append-only, one-rung-at-a-time model for the CC–RO inverted Jacob's ladder."""
from __future__ import annotations
from copy import deepcopy
from datetime import datetime, timezone
from typing import Any

SCHEMA_VERSION = "1.0.0"
AXES = ("height", "length", "depth")
ORIENTATION = "INVERTED_PYRAMID_NARROW_ORIGIN_WIDENS_UPWARD"
REVISIT_DIRECTIONS = {"ASCENDING", "DESCENDING", "REVISIT_WITHOUT_REVERSING_PROGRESSION"}

def _stamp() -> str:
    return datetime.now(timezone.utc).isoformat()

def _require_text(value: Any, name: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name} must be non-empty text")
    return value

def create_ladder(*, source_id: str, source_text: str, provenance: str,
                  first_rung_id: str = "JACOB-0001",
                  first_rung_label: str = "Óvulo fecundado") -> dict[str, Any]:
    """Create only the known first symbolic rung; never invent later rungs."""
    for key, value in (("source_id", source_id), ("source_text", source_text),
                       ("provenance", provenance), ("first_rung_id", first_rung_id),
                       ("first_rung_label", first_rung_label)):
        _require_text(value, key)
    return {
        "schema_version": SCHEMA_VERSION,
        "ladder_id": "ESCADA-JACO-CCRO",
        "orientation": ORIENTATION,
        "progression_policy": "ASCEND_ONE_RUNG_AT_A_TIME",
        "revisit_policy": "APPEND_LAYER_WITHOUT_ERASURE_OR_DOWNWARD_PROGRESSION",
        "known_rung_count": 1,
        "current_rung_id": first_rung_id,
        "rungs": [{
            "rung_id": first_rung_id, "ordinal": 1, "parent_rung_id": None,
            "label": first_rung_label,
            "origin_record": {
                "source_id": source_id, "source_text": source_text,
                "provenance": provenance,
                "epistemic_status": "SYMBOLIC_EPISTEMIC_START_NOT_UNIVERSAL_SCIENTIFIC_SCALE",
                "recorded_at": _stamp(),
            },
            "layers": [{
                "layer_id": "JACOB-0001-LAYER-001", "pass_type": "FOUNDATION",
                "direction": "ASCENDING_FOUNDATION",
                "content": "Primeiro degrau simbólico: óvulo fecundado. Não antecipar os degraus seguintes.",
                "provenance": provenance, "recorded_at": _stamp(),
            }],
            "axes": {axis: [{
                "entry_id": f"JACOB-0001-{axis.upper()}-001",
                "definition": "A definir e ampliar a partir das passagens efetivas por este degrau.",
                "provenance": "OPEN_DEFINITION", "recorded_at": _stamp(),
            }] for axis in AXES},
            "relations": [],
        }],
        "space_time_model_layers": [{
            "layer_id": "SPACE-TIME-001",
            "definition": "Altura, comprimento e profundidade são dimensões constitutivas; suas definições também evoluem. O tempo é contexto de passagem e proveniência, não inversão da ordem da escada.",
            "provenance": provenance, "recorded_at": _stamp(),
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
        ],
    }

def append_rung(ladder: dict[str, Any], *, rung_id: str, label: str,
                source_id: str, content: str, provenance: str) -> dict[str, Any]:
    """Append exactly the next rung, supported by a supplied discovery/source."""
    result = deepcopy(ladder)
    for key, value in (("rung_id", rung_id), ("label", label), ("source_id", source_id),
                       ("content", content), ("provenance", provenance)):
        _require_text(value, key)
    if any(r["rung_id"] == rung_id for r in result["rungs"]):
        raise ValueError("rung_id already exists; use enrich_rung to revisit it")
    previous = result["rungs"][-1]
    ordinal = previous["ordinal"] + 1
    expected_id = f"JACOB-{ordinal:04d}"
    if rung_id != expected_id:
        raise ValueError(f"Only the next rung may be appended: expected {expected_id}")
    rung = {
        "rung_id": rung_id, "ordinal": ordinal, "parent_rung_id": previous["rung_id"],
        "label": label,
        "origin_record": {
            "source_id": source_id, "source_text": content, "provenance": provenance,
            "epistemic_status": "DISCOVERED_NEXT_RUNG", "recorded_at": _stamp(),
        },
        "layers": [{
            "layer_id": f"{rung_id}-LAYER-001", "pass_type": "FOUNDATION",
            "direction": "ASCENDING", "content": content, "provenance": provenance,
            "recorded_at": _stamp(),
        }],
        "axes": {axis: [{
            "entry_id": f"{rung_id}-{axis.upper()}-001",
            "definition": "A ampliar com evidências e passagens posteriores.",
            "provenance": "OPEN_DEFINITION", "recorded_at": _stamp(),
        }] for axis in AXES},
        "relations": [{"relation": "ASCENDS_FROM", "target_rung_id": previous["rung_id"]}],
    }
    result["rungs"].append(rung)
    result["known_rung_count"] = len(result["rungs"])
    result["current_rung_id"] = rung_id
    return result

def enrich_rung(ladder: dict[str, Any], *, rung_id: str, content: str,
                provenance: str, pass_type: str = "REVISIT",
                direction: str = "REVISIT_WITHOUT_REVERSING_PROGRESSION",
                axis_additions: dict[str, str] | None = None,
                relations: list[dict[str, str]] | None = None) -> dict[str, Any]:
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
        "layer_id": f"{rung_id}-LAYER-{layer_no:03d}", "pass_type": pass_type,
        "direction": direction, "content": content, "provenance": provenance,
        "recorded_at": _stamp(),
    })
    for axis, addition in (axis_additions or {}).items():
        if axis not in AXES:
            raise ValueError(f"Unknown 3D axis: {axis}")
        _require_text(addition, f"axis_additions.{axis}")
        rung["axes"][axis].append({
            "entry_id": f"{rung_id}-{axis.upper()}-{len(rung['axes'][axis]) + 1:03d}",
            "definition": addition, "provenance": provenance, "recorded_at": _stamp(),
        })
    if relations:
        for relation in relations:
            if not isinstance(relation, dict) or not relation.get("relation") or not relation.get("target"):
                raise ValueError("Each relation requires non-empty relation and target")
            rung["relations"].append(deepcopy(relation))
    # Revisit adds knowledge but never moves the developmental frontier backward.
    return result

def expand_space_time_model(ladder: dict[str, Any], *, definition: str,
                            provenance: str) -> dict[str, Any]:
    """Append a new definition of the 3D/time model itself."""
    result = deepcopy(ladder)
    _require_text(definition, "definition")
    _require_text(provenance, "provenance")
    n = len(result["space_time_model_layers"]) + 1
    result["space_time_model_layers"].append({
        "layer_id": f"SPACE-TIME-{n:03d}", "definition": definition,
        "provenance": provenance, "recorded_at": _stamp(),
    })
    return result

def validate_ladder(ladder: dict[str, Any]) -> list[str]:
    findings: list[str] = []
    rungs = ladder.get("rungs")
    if not isinstance(rungs, list) or not rungs:
        return ["RUNG_LIST_MISSING"]
    ids = [r.get("rung_id") for r in rungs]
    if len(ids) != len(set(ids)):
        findings.append("DUPLICATE_RUNG_ID")
    if ladder.get("known_rung_count") != len(rungs):
        findings.append("RUNG_COUNT_MISMATCH")
    if ladder.get("current_rung_id") != rungs[-1].get("rung_id"):
        findings.append("CURRENT_RUNG_NOT_HIGHEST_REACHED")
    for i, rung in enumerate(rungs):
        if rung.get("ordinal") != i + 1:
            findings.append(f"NON_SEQUENTIAL_ORDINAL:{rung.get('rung_id')}")
        expected_parent = None if i == 0 else rungs[i - 1].get("rung_id")
        if rung.get("parent_rung_id") != expected_parent:
            findings.append(f"PARENT_ORDER_INVALID:{rung.get('rung_id')}")
        if not rung.get("layers"):
            findings.append(f"RUNG_WITHOUT_LAYERS:{rung.get('rung_id')}")
        for axis in AXES:
            if not rung.get("axes", {}).get(axis):
                findings.append(f"AXIS_HISTORY_MISSING:{rung.get('rung_id')}:{axis}")
    if ladder.get("orientation") != ORIENTATION:
        findings.append("ORIENTATION_CHANGED")
    return findings
