"""Loader and fail-closed structural validator for the unified 27-position CC–RO matrix."""
from __future__ import annotations

from importlib.resources import files
import json
from typing import Any

EXPECTED_POSITION_IDS = set(range(1, 28))
EXPECTED_MATRICES = ("MATRIX_I", "MATRIX_II", "MATRIX_III")


def load_27_position_matrix() -> dict[str, Any]:
    resource = files("ccro_cycle.data").joinpath("ccro-27-position-matrix.v1.json")
    return json.loads(resource.read_text(encoding="utf-8"))


def validate_27_position_matrix(model: Any) -> dict[str, Any]:
    findings: list[dict[str, str]] = []

    def fail(code: str, path: str, message: str) -> None:
        findings.append({"code": code, "path": path, "message": message})

    if not isinstance(model, dict):
        return {"valid": False, "status": "BLOCKED", "position_count": 0,
                "findings": [{"code": "MATRIX_OBJECT_REQUIRED", "path": "$",
                              "message": "Matrix must be a JSON object."}]}

    architecture = model.get("architecture")
    if not isinstance(architecture, dict) or any(architecture.get(key) != value for key, value in {
        "matrix_count": 3, "rows_per_matrix": 3, "columns_per_matrix": 3,
        "positions_per_matrix": 9, "total_positions": 27,
        "return_edge": "27_TO_1_PRIME",
    }.items()):
        fail("MATRIX_ARCHITECTURE_INVALID", "architecture",
             "Expected three 3×3 matrices, 27 positions and return 27→1′.")

    positions = model.get("positions")
    if not isinstance(positions, list):
        positions = []
        fail("POSITIONS_REQUIRED", "positions", "Positions must be an array.")

    ids = [item.get("position") for item in positions if isinstance(item, dict)]
    if len(positions) != 27 or set(ids) != EXPECTED_POSITION_IDS or len(ids) != len(set(ids)):
        fail("POSITION_COVERAGE_INVALID", "positions",
             "Exactly one position for every integer ID 1..27 is required.")

    for matrix_index, matrix_id in enumerate(EXPECTED_MATRICES):
        members = [item for item in positions if isinstance(item, dict) and item.get("matrix_id") == matrix_id]
        if len(members) != 9:
            fail("MATRIX_POSITION_COUNT_INVALID", f"positions.{matrix_id}",
                 "Each matrix must contain exactly nine positions.")
        coordinates = {(item.get("row"), item.get("column")) for item in members}
        expected = {(row, column) for row in range(1, 4) for column in range(1, 4)}
        if coordinates != expected:
            fail("MATRIX_COORDINATES_INVALID", f"positions.{matrix_id}",
                 "Each matrix must contain all nine unique row/column coordinates.")
        expected_ids = set(range(matrix_index * 9 + 1, matrix_index * 9 + 10))
        if {item.get("position") for item in members} != expected_ids:
            fail("MATRIX_ID_RANGE_INVALID", f"positions.{matrix_id}",
                 "Position IDs must remain in their declared matrix range.")

    nuclei = model.get("dual_nuclei")
    if not isinstance(nuclei, list) or len(nuclei) != 3:
        fail("DUAL_NUCLEI_INVALID", "dual_nuclei", "Exactly three dual nuclei are required.")
    else:
        expected = {
            "BRAHMA_SARASWATI": {"BRAHMA", "SARASWATI"},
            "VISHNU_LAKSHMI": {"VISHNU", "LAKSHMI"},
            "SHIVA_SHAKTI": {"SHIVA", "SHAKTI"},
        }
        for nucleus in nuclei:
            if not isinstance(nucleus, dict) or set(nucleus.get("members", [])) != expected.get(nucleus.get("id")):
                fail("DUAL_IDENTITY_PAIR_INVALID", "dual_nuclei",
                     "Each nucleus must preserve its exact two distinct identities.")

    fruits = model.get("cross_fruits")
    if not isinstance(fruits, list) or len(fruits) != 3:
        fail("CROSS_FRUIT_COVERAGE_INVALID", "cross_fruits",
             "Exactly three cyclic cross-nucleus fruits are required.")

    laws = model.get("audit_laws")
    if not isinstance(laws, list) or len(laws) != 8:
        fail("AUDIT_LAW_COVERAGE_INVALID", "audit_laws",
             "All eight mirror/audit laws must be represented.")

    edge_pairs = {(item.get("from"), item.get("to")) for item in model.get("edges", [])
                  if isinstance(item, dict)}
    if any((index, index + 1) not in edge_pairs for index in range(1, 27)):
        fail("SEQUENTIAL_RETURN_CHAIN_INCOMPLETE", "edges",
             "Every sequential feed edge 1→2 through 26→27 must exist.")
    if (27, "1_PRIME") not in edge_pairs:
        fail("CYCLE_REOPENING_EDGE_MISSING", "edges",
             "The final position must reopen the first position as 1′.")

    for index, item in enumerate(positions):
        if not isinstance(item, dict):
            fail("POSITION_RECORD_INVALID", f"positions[{index}]", "Position must be an object.")
            continue
        for key in ("title", "cycle_mode", "poles", "fruit", "operation", "proof", "status"):
            if key not in item or item[key] in (None, "", []):
                fail("POSITION_FIELD_MISSING", f"positions[{index}].{key}",
                     f"Required operational field {key!r} is missing.")

    errors = [item for item in findings]
    return {
        "valid": not errors,
        "status": "STRUCTURALLY_VALIDATED" if not errors else "BLOCKED",
        "position_count": len(positions),
        "matrix_count": len(model.get("matrices", [])) if isinstance(model.get("matrices"), list) else 0,
        "audit_law_count": len(laws) if isinstance(laws, list) else 0,
        "findings": findings,
        "execution_claim": "STRUCTURAL_VALIDATION_ONLY; NO_RUNTIME_FRUIT_OR_PRODUCTION_EXECUTION_INFERRED",
    }
