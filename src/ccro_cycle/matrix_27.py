"""Loader and fail-closed structural validator for the unified 27-position CC–RO matrix."""
from __future__ import annotations

from importlib.resources import files
import json
from typing import Any

EXPECTED_POSITION_IDS = set(range(1, 28))
EXPECTED_MATRICES = {
    "MATRIX_I": {"range": [1, 9], "function": "GERAR"},
    "MATRIX_II": {"range": [10, 18], "function": "RELACIONAR_E_VERIFICAR"},
    "MATRIX_III": {"range": [19, 27], "function": "RENOVAR_E_UNIFICAR"},
}
EXPECTED_DUAL_NUCLEI = {
    "BRAHMA_SARASWATI": {"BRAHMA", "SARASWATI"},
    "VISHNU_LAKSHMI": {"VISHNU", "LAKSHMI"},
    "SHIVA_SHAKTI": {"SHIVA", "SHAKTI"},
}
EXPECTED_PRIMARY_FRUITS = {
    "BRAHMA_SARASWATI": "FRUIT-PRIMARY-BS",
    "VISHNU_LAKSHMI": "FRUIT-PRIMARY-VL",
    "SHIVA_SHAKTI": "FRUIT-PRIMARY-SS",
}
EXPECTED_CYCLE_MODE = {1: "Conceber", 2: "Sustentar", 3: "Manifestar"}
EXPECTED_CROSS_FRUITS = {
    "FRUIT-CROSS-BSVL": ("BRAHMA_SARASWATI", "VISHNU_LAKSHMI"),
    "FRUIT-CROSS-VLSS": ("VISHNU_LAKSHMI", "SHIVA_SHAKTI"),
    "FRUIT-CROSS-SSBS": ("SHIVA_SHAKTI", "BRAHMA_SARASWATI"),
}
EXPECTED_AUDIT_LAWS = {
    "LAW-MANIFESTATION", "LAW-MIRROR", "LAW-ABSORPTION", "LAW-DEPTH",
    "LAW-FRUIT", "LAW-RETURN", "LAW-INVERTED-VALUE", "LAW-FORBIDDEN-PLATE",
}
EXPECTED_RECURSIVE_RELATIONS = {"CCxCC", "ROxRO", "CCxRO", "ROxCC"}
ALLOWED_POSITION_STATES = {
    "PROPOSED_NOT_EXECUTED", "STRUCTURALLY_VALIDATED", "TEST_VALIDATED",
    "RUNTIME_OBSERVED", "BLOCKED", "GAP", "NOT_ASSESSED",
}


def load_27_position_matrix() -> dict[str, Any]:
    """Load the versioned matrix from the installed package resource."""
    resource = files("ccro_cycle.data").joinpath("ccro-27-position-matrix.v1.json")
    return json.loads(resource.read_text(encoding="utf-8"))


MATRIX_FPLR_MECHANISM = "MECH-MATRIX-FPLR-PREFLIGHT-20261229"
MATRIX_FPLR_CHAINS = (
    ("R_ro-3", "L_ro-5", "P_ro-4", "F_ro-4"),
    ("CCRO-UE-R6", "CCRO-UE-L1", "CCRO-UE-P1", "CCRO-UE-F1"),
)


def validate_matrix_fplr_binding(genealogy: Any) -> dict[str, Any]:
    """Reuse the existing typed binding for this matrix's two dependencies."""
    from .genealogy_graph import validate_fplr_binding
    return validate_fplr_binding(genealogy, mechanism_id=MATRIX_FPLR_MECHANISM,
                                 chains=MATRIX_FPLR_CHAINS, code_prefix="MATRIX_FPLR")


def _validate_legacy_matrix(model: Any, *, genealogy: Any = None) -> dict[str, Any]:
    """Validate matrix identity, topology, dual fruits, audit laws and return edges.

    This is structural validation only. It never claims semantic execution,
    runtime integration, observed fruits or production commissioning.
    """
    findings: list[dict[str, str]] = []

    def fail(code: str, path: str, message: str) -> None:
        findings.append({"code": code, "path": path, "message": message})

    def is_text(value: Any) -> bool:
        return isinstance(value, str) and bool(value.strip())

    def is_int(value: Any) -> bool:
        return isinstance(value, int) and not isinstance(value, bool)

    def distinct_poles(value: Any) -> bool:
        return (isinstance(value, list) and len(value) == 2
                and all(is_text(pole) for pole in value)
                and len({pole.strip().casefold() for pole in value}) == 2)

    if not isinstance(model, dict):
        return {
            "valid": False, "status": "BLOCKED", "position_count": 0,
            "findings": [{"code": "MATRIX_OBJECT_REQUIRED", "path": "$",
                          "message": "Matrix must be a JSON object."}],
            "execution_claim": "STRUCTURAL_VALIDATION_ONLY; NO_RUNTIME_FRUIT_OR_PRODUCTION_EXECUTION_INFERRED",
        }

    architecture = model.get("architecture")
    expected_architecture = {
        "matrix_count": 3, "rows_per_matrix": 3, "columns_per_matrix": 3,
        "positions_per_matrix": 9, "total_positions": 27,
        "cycle_order": ["BEGINNING", "MIDDLE", "END"],
        "matrix_order": ["MATRIX_I", "MATRIX_II", "MATRIX_III"],
        "return_edge": "27_TO_1_PRIME",
    }
    if not isinstance(architecture, dict):
        fail("MATRIX_ARCHITECTURE_INVALID", "architecture", "Architecture must be an object.")
    else:
        for key, expected in expected_architecture.items():
            if architecture.get(key) != expected:
                fail("MATRIX_ARCHITECTURE_INVALID", f"architecture.{key}",
                     f"Expected {expected!r}.")

    matrices = model.get("matrices")
    matrix_ids: list[str] = []
    if not isinstance(matrices, list) or len(matrices) != 3:
        fail("MATRIX_DEFINITION_COVERAGE_INVALID", "matrices",
             "Exactly three matrix definitions are required.")
        matrices = []
    for index, item in enumerate(matrices):
        path = f"matrices[{index}]"
        if not isinstance(item, dict):
            fail("MATRIX_DEFINITION_INVALID", path, "Matrix definition must be an object.")
            continue
        matrix_id = item.get("id")
        if not is_text(matrix_id):
            fail("MATRIX_ID_REQUIRED", path + ".id", "Matrix identity is required.")
            continue
        matrix_ids.append(matrix_id)
        expected = EXPECTED_MATRICES.get(matrix_id)
        if expected is None:
            fail("MATRIX_ID_UNKNOWN", path + ".id", "Matrix identity is not one of the three canonical IDs.")
            continue
        if item.get("range") != expected["range"] or item.get("function") != expected["function"]:
            fail("MATRIX_DEFINITION_MISMATCH", path,
                 "Matrix range and function must match its canonical nine-position segment.")
    if set(matrix_ids) != set(EXPECTED_MATRICES) or len(matrix_ids) != len(set(matrix_ids)):
        fail("MATRIX_DEFINITION_COVERAGE_INVALID", "matrices",
             "Each canonical matrix must appear exactly once.")

    positions = model.get("positions")
    if not isinstance(positions, list):
        fail("POSITIONS_REQUIRED", "positions", "Positions must be an array.")
        positions = []
    ids = [
        item.get("position") for item in positions
        if isinstance(item, dict) and is_int(item.get("position"))
    ]
    if len(positions) != 27 or set(ids) != EXPECTED_POSITION_IDS or len(ids) != len(set(ids)):
        fail("POSITION_COVERAGE_INVALID", "positions",
             "Exactly one position for every integer ID 1..27 is required.")

    expected_matrix_for_position = {
        position: matrix_id
        for matrix_id, definition in EXPECTED_MATRICES.items()
        for position in range(definition["range"][0], definition["range"][1] + 1)
    }
    for index, item in enumerate(positions):
        path = f"positions[{index}]"
        if not isinstance(item, dict):
            fail("POSITION_RECORD_INVALID", path, "Position must be an object.")
            continue
        position = item.get("position")
        if is_int(position) and position in EXPECTED_POSITION_IDS:
            expected_matrix = expected_matrix_for_position[position]
            if item.get("matrix_id") != expected_matrix:
                fail("POSITION_MATRIX_ASSIGNMENT_INVALID", path + ".matrix_id",
                     "Position is assigned to the wrong 3×3 matrix.")
            expected_row = ((position - 1) % 9) // 3 + 1
            expected_column = (position - 1) % 3 + 1
            if not is_int(item.get("row")) or not is_int(item.get("column")) or item.get("row") != expected_row or item.get("column") != expected_column:
                fail("POSITION_COORDINATE_INVALID", path,
                     "Position row/column must match its stable 1..27 coordinate.")
            if item.get("cycle_mode") != EXPECTED_CYCLE_MODE[expected_column]:
                fail("POSITION_CYCLE_MODE_INVALID", path + ".cycle_mode",
                     "Cycle mode must match the canonical beginning/middle/end column.")
        connections = item.get("connections")
        if not (isinstance(connections, list) and connections
                and all(is_int(target) and target in EXPECTED_POSITION_IDS
                        and target != position for target in connections)
                and len(set(connections)) == len(connections)):
            fail("POSITION_CONNECTIONS_INVALID", path + ".connections",
                 "Directed connections must be unique, valid non-self position IDs.")
        for key in ("title", "cycle_mode", "fruit", "operation", "proof"):
            if not is_text(item.get(key)):
                fail("POSITION_FIELD_MISSING", path + "." + key,
                     f"Required operational field {key!r} is missing.")
        poles = item.get("poles")
        if not distinct_poles(poles):
            fail("POSITION_DUAL_POLES_INVALID", path + ".poles",
                 "Every position must preserve exactly two non-empty poles.")
        status = item.get("status")
        if not is_text(status) or status not in ALLOWED_POSITION_STATES:
            fail("POSITION_EVIDENCE_STATE_INVALID", path + ".status",
                 "Position status must use an explicit evidence-bounded state.")
        elif status == "RUNTIME_OBSERVED" and not (
            isinstance(item.get("evidence_refs"), list)
            and item["evidence_refs"]
            and all(is_text(ref) for ref in item["evidence_refs"])
            and len(set(item["evidence_refs"])) == len(item["evidence_refs"])
        ):
            fail("POSITION_RUNTIME_EVIDENCE_REQUIRED", path + ".evidence_refs",
                 "Runtime-observed positions require evidence references.")

    nuclei = model.get("dual_nuclei")
    if not isinstance(nuclei, list) or len(nuclei) != 3:
        fail("DUAL_NUCLEI_INVALID", "dual_nuclei", "Exactly three dual nuclei are required.")
        nuclei = []
    seen_nuclei: set[str] = set()
    for index, nucleus in enumerate(nuclei):
        path = f"dual_nuclei[{index}]"
        if not isinstance(nucleus, dict):
            fail("DUAL_NUCLEUS_RECORD_INVALID", path, "Dual nucleus must be an object.")
            continue
        nucleus_id = nucleus.get("id")
        if not is_text(nucleus_id) or nucleus_id not in EXPECTED_DUAL_NUCLEI:
            fail("DUAL_NUCLEUS_ID_UNKNOWN", path + ".id", "Unknown dual nucleus identity.")
            continue
        if nucleus_id in seen_nuclei:
            fail("DUAL_NUCLEUS_ID_DUPLICATE", path + ".id", "Dual nucleus identity must be unique.")
        seen_nuclei.add(nucleus_id)
        members = nucleus.get("members")
        if not isinstance(members, list) or len(members) != 2 or not all(is_text(member) for member in members) or set(members) != EXPECTED_DUAL_NUCLEI[nucleus_id]:
            fail("DUAL_IDENTITY_PAIR_INVALID", path + ".members",
                 "Each nucleus must preserve its exact two distinct identities.")
        for key in ("principle", "law", "situated_rule"):
            if not is_text(nucleus.get(key)):
                fail("DUAL_NUCLEUS_GOVERNANCE_INCOMPLETE", path + "." + key,
                     f"Each dual nucleus requires its {key}.")
        fruit = nucleus.get("fruit")
        if not isinstance(fruit, dict) or not is_text(fruit.get("id")) or not is_text(fruit.get("name")):
            fail("DUAL_NUCLEUS_FRUIT_INVALID", path + ".fruit",
                 "Each dual nucleus requires an identified primary fruit.")
        elif fruit["id"] != EXPECTED_PRIMARY_FRUITS[nucleus_id]:
            fail("DUAL_NUCLEUS_FRUIT_ID_INVALID", path + ".fruit.id",
                 "Primary fruit identity must correspond to its originating dual nucleus.")
        elif not distinct_poles(fruit.get("poles")):
            fail("DUAL_NUCLEUS_FRUIT_POLES_INVALID", path + ".fruit.poles",
                 "Each primary fruit must preserve its two non-empty poles.")
    if seen_nuclei != set(EXPECTED_DUAL_NUCLEI):
        fail("DUAL_NUCLEI_COVERAGE_INVALID", "dual_nuclei",
             "Brahmā–Sarasvatī, Viṣṇu–Lakṣmī and Śiva–Śakti must each appear exactly once.")

    fruits = model.get("cross_fruits")
    if not isinstance(fruits, list) or len(fruits) != 3:
        fail("CROSS_FRUIT_COVERAGE_INVALID", "cross_fruits",
             "Exactly three cyclic cross-nucleus fruits are required.")
        fruits = []
    seen_fruits: set[str] = set()
    for index, fruit in enumerate(fruits):
        path = f"cross_fruits[{index}]"
        if not isinstance(fruit, dict):
            fail("CROSS_FRUIT_RECORD_INVALID", path, "Cross-fruit must be an object.")
            continue
        fruit_id = fruit.get("id")
        if not is_text(fruit_id) or fruit_id not in EXPECTED_CROSS_FRUITS:
            fail("CROSS_FRUIT_ID_UNKNOWN", path + ".id", "Unknown cyclic cross-fruit identity.")
            continue
        if fruit_id in seen_fruits:
            fail("CROSS_FRUIT_ID_DUPLICATE", path + ".id", "Cross-fruit identity must be unique.")
        seen_fruits.add(fruit_id)
        pair = fruit.get("pair")
        if not isinstance(pair, list) or not all(is_text(value) for value in pair) or tuple(pair) != EXPECTED_CROSS_FRUITS[fruit_id]:
            fail("CROSS_FRUIT_PAIR_INVALID", path + ".pair",
                 "Cross-fruit must preserve its cyclic source-nucleus pair.")
        expected_sources = [EXPECTED_PRIMARY_FRUITS[nucleus_id]
                            for nucleus_id in EXPECTED_CROSS_FRUITS[fruit_id]]
        if fruit.get("source_fruits") != expected_sources:
            fail("CROSS_FRUIT_PROVENANCE_INVALID", path + ".source_fruits",
                 "Ordered primary-fruit origins must match the cyclic source-nucleus pair.")
        for key in ("name", "test"):
            if not is_text(fruit.get(key)):
                fail("CROSS_FRUIT_FIELD_MISSING", path + "." + key,
                     f"Cross-fruit requires {key}.")
        poles = fruit.get("poles")
        if not distinct_poles(poles):
            fail("CROSS_FRUIT_POLES_INVALID", path + ".poles",
                 "Each cross-fruit must preserve its two non-empty poles.")
    if seen_fruits != set(EXPECTED_CROSS_FRUITS):
        fail("CROSS_FRUIT_COVERAGE_INVALID", "cross_fruits",
             "All three cyclic cross-nucleus fruits must appear exactly once.")

    laws = model.get("audit_laws")
    law_ids: list[str] = []
    if not isinstance(laws, list) or len(laws) != 8:
        fail("AUDIT_LAW_COVERAGE_INVALID", "audit_laws",
             "All eight mirror/audit laws must be represented.")
        laws = []
    for index, law in enumerate(laws):
        path = f"audit_laws[{index}]"
        if not isinstance(law, dict):
            fail("AUDIT_LAW_RECORD_INVALID", path, "Audit law must be an object.")
            continue
        law_id = law.get("id")
        if not is_text(law_id):
            fail("AUDIT_LAW_ID_REQUIRED", path + ".id", "Audit law identity is required.")
        else:
            law_ids.append(law_id)
        if not is_text(law.get("name")) or not is_text(law.get("rule")):
            fail("AUDIT_LAW_DEFINITION_INCOMPLETE", path,
                 "Every audit law requires a name and operational rule.")
    if set(law_ids) != EXPECTED_AUDIT_LAWS or len(law_ids) != len(set(law_ids)):
        fail("AUDIT_LAW_COVERAGE_INVALID", "audit_laws",
             "The eight canonical audit laws must each appear exactly once.")

    edges = model.get("edges")
    if not isinstance(edges, list):
        fail("MATRIX_EDGES_INVALID", "edges", "Edges must be an array.")
        edges = []
    edge_pairs: set[tuple[Any, Any]] = set()
    for index, edge in enumerate(edges):
        if not isinstance(edge, dict):
            fail("MATRIX_EDGE_INVALID", f"edges[{index}]", "Edge must be an object.")
            continue
        source = edge.get("from")
        target = edge.get("to")
        if not ((is_int(source) or is_text(source)) and (is_int(target) or is_text(target))):
            fail("MATRIX_EDGE_ENDPOINT_INVALID", f"edges[{index}]",
                 "Edge endpoints must be integer position IDs or the literal 1_PRIME.")
            continue
        pair = (source, target)
        if pair in edge_pairs:
            fail("MATRIX_EDGE_DUPLICATE", f"edges[{index}]", "Matrix edges must be unique.")
        edge_pairs.add(pair)
        if pair == (27, "1_PRIME"):
            if edge.get("kind") != "CYCLE_REOPENING":
                fail("CYCLE_REOPENING_EDGE_INVALID", f"edges[{index}].kind",
                     "27→1′ must be the cycle-reopening edge.")
        elif edge.get("kind") != "SEQUENTIAL_FEED":
            fail("SEQUENTIAL_EDGE_KIND_INVALID", f"edges[{index}].kind",
                 "Sequential position feeds must use SEQUENTIAL_FEED.")
    expected_edges = {(index, index + 1) for index in range(1, 27)} | {(27, "1_PRIME")}
    if edge_pairs != expected_edges:
        fail("MATRIX_EDGE_COVERAGE_INVALID", "edges",
             "The graph must contain exactly 1→2 through 26→27 and 27→1′.")

    governance = model.get("governance")
    if not isinstance(governance, dict):
        fail("MATRIX_GOVERNANCE_INVALID", "governance", "Governance contract must be an object.")
    else:
        for role in ("cc_role", "ro_role"):
            value = governance.get(role)
            if not isinstance(value, list) or not value or not all(is_text(item) for item in value):
                fail("MATRIX_GOVERNANCE_ROLE_INVALID", f"governance.{role}",
                     "CC and RO require explicit non-empty operational roles.")
        recursive = governance.get("recursive_relations")
        if not isinstance(recursive, list) or len(recursive) != len(EXPECTED_RECURSIVE_RELATIONS) or not all(is_text(item) for item in recursive) or set(recursive) != EXPECTED_RECURSIVE_RELATIONS:
            fail("MATRIX_RECURSIVE_RELATIONS_INCOMPLETE", "governance.recursive_relations",
                 "CCxCC, ROxRO, CCxRO and ROxCC must all be represented.")
        for key in ("fusion", "promotion_rule", "persistence_rule", "pause_rule"):
            if not is_text(governance.get(key)):
                fail("MATRIX_GOVERNANCE_FIELD_MISSING", f"governance.{key}",
                     f"Governance field {key!r} is required.")

    source = model.get("source")
    if not isinstance(source, dict) or not is_text(source.get("origin")) or not is_text(source.get("canonicality")):
        fail("MATRIX_SOURCE_PROVENANCE_INVALID", "source",
             "Source origin and canonicality state must be explicit.")

    if genealogy is None:
        try:
            from .genealogy_graph import load_genealogy_graph
            genealogy = load_genealogy_graph()
        except (OSError, ValueError, TypeError):
            genealogy = {}
    binding = validate_matrix_fplr_binding(genealogy)
    findings.extend(binding["findings"])

    return {
        "valid": not findings,
        "fplr_binding": binding,
        "status": "STRUCTURALLY_VALIDATED" if not findings else "BLOCKED",
        "position_count": len(positions),
        "matrix_count": len(matrices),
        "audit_law_count": len(laws),
        "findings": findings,
        "execution_claim": "STRUCTURAL_VALIDATION_ONLY; NO_RUNTIME_FRUIT_OR_PRODUCTION_EXECUTION_INFERRED",
    }


def validate_27_position_matrix(model: Any, *, genealogy: Any = None) -> dict[str, Any]:
    """Preserve the public matrix entrypoint and apply the additive two-lens preflight.

    The legacy validation remains intact. The companion is validated only after
    the existing preconditions pass; the existing engine source pin stays intact.
    """
    result = _validate_legacy_matrix(model, genealogy=genealogy)
    if not result["valid"]:
        return result
    from hashlib import sha256
    from pathlib import Path
    from .matrix_fusion import RESOURCE, load_matrix_fusion, validate_matrix_fusion
    try:
        raw = files("ccro_cycle.data").joinpath(RESOURCE).read_bytes()
        checked = validate_matrix_fusion(load_matrix_fusion(), legacy_model=model, genealogy=genealogy)
        source = Path(__file__).resolve().parents[2] / "data" / RESOURCE
        if source.is_file() and source.read_bytes() != raw:
            checked["findings"].append({"code":"FUSION_RESOURCE_PARITY_MISMATCH","path":RESOURCE})
            checked["valid"] = False
            checked["state"] = "BLOQUEADO"
        result["fusion"] = {"sha256":sha256(raw).hexdigest(), "validation":checked}
        if not checked["valid"]:
            result["findings"].extend(checked["findings"])
            result.update(valid=False,status="BLOCKED")
        else:
            from .matrix_cycles import RESOURCE as CYCLE_RESOURCE, load_cycle_foundations, validate_cycle_foundations
            cycle_raw = files("ccro_cycle.data").joinpath(CYCLE_RESOURCE).read_bytes()
            cycle_checked = validate_cycle_foundations(load_cycle_foundations())
            cycle_source = Path(__file__).resolve().parents[2] / "data" / CYCLE_RESOURCE
            if cycle_source.is_file() and cycle_source.read_bytes()!=cycle_raw:
                cycle_checked["findings"].append({"code":"CYCLE_RESOURCE_PARITY_MISMATCH","path":CYCLE_RESOURCE})
                cycle_checked.update(valid=False,state="BLOQUEADO")
            result["cycle_foundations"]={"sha256":sha256(cycle_raw).hexdigest(),"validation":cycle_checked}
            if not cycle_checked["valid"]:
                result["findings"].extend(cycle_checked["findings"])
                result.update(valid=False,status="BLOCKED")
            else:
                from .nested_foundations import RESOURCE as NESTED_RESOURCE, load_nested_template, validate_nested_template
                nested_raw=files("ccro_cycle.data").joinpath(NESTED_RESOURCE).read_bytes()
                nested_checked=validate_nested_template(load_nested_template())
                nested_source=Path(__file__).resolve().parents[2]/"data"/NESTED_RESOURCE
                if nested_source.is_file() and nested_source.read_bytes()!=nested_raw:
                    nested_checked["findings"].append({"code":"NESTED_RESOURCE_PARITY_MISMATCH","path":NESTED_RESOURCE})
                    nested_checked.update(valid=False,state="BLOQUEADO")
                result["nested_foundations"]={"sha256":sha256(nested_raw).hexdigest(),"validation":nested_checked}
                if not nested_checked["valid"]:
                    result["findings"].extend(nested_checked["findings"])
                    result.update(valid=False,status="BLOCKED")
    except (OSError, ValueError, TypeError, KeyError, RecursionError):
        result["findings"].append({"code":"FUSION_RESOURCE_UNREADABLE","path":RESOURCE})
        result.update(valid=False,status="BLOCKED")
    return result
