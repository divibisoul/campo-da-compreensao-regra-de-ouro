"""Two readings of the existing 27-position matrix, with bounded review and descent.

No separate matrix authority, no unbounded recursive execution, no observed fruit
inferred from a structural or assessment record.
"""
from __future__ import annotations

from hashlib import sha256
from importlib.resources import files
import json
from pathlib import Path
from typing import Any

from .matrix_27 import (
    load_27_position_matrix, _validate_legacy_matrix,
    EXPECTED_AUDIT_LAWS, EXPECTED_RECURSIVE_RELATIONS,
)
from .genealogy_graph import load_genealogy_graph

RESOURCE = "ccro-matrix-fusion.v1.json"
MATRIX_ID = "CCRO-27-POSITION-UNIFIED-001"
EXTENSION_ID = "CCRO-MATRIX-27-DUAL-LENS-20261230"
SOURCE_ID = "Sentinel_6625812ea46081918e1e1c78a95988e5"
SOURCE_PATH = "records/sources/USER-MATRIX-FUSION-20261230.md"
SOURCE_HASH = "b771e99c59d503e73c5581ef07c861131a39ffd7b59b84267c4d5bdbf90ec035"
RECEIVED_MODEL_DIGEST = "4207963108099bd98cb88a61f577726158ec1f27de6efe46d18e05d52ee782fa"
PREDECESSOR_HASH = "68796532d6fa01c744fe7a8f90c0b6fc7c85b1050d78a1f879b74ad55cea27a8"
REVIEW_RULE_ID = "CCRO-MATRIX-DUAL-LENS-REVIEW-20261230"
MASC = ("BRAHMA", "VISHNU", "SHIVA")
FEM = ("SARASWATI", "LAKSHMI", "SHAKTI")
MEMBER_NUCLEUS = {m: n for n, members in (("BRAHMA_SARASWATI", ("BRAHMA","SARASWATI")),
    ("VISHNU_LAKSHMI", ("VISHNU","LAKSHMI")), ("SHIVA_SHAKTI", ("SHIVA","SHAKTI"))) for m in members}
ASSESSMENT_STATES = frozenset(("PROJETADO", "HIPÓTESE", "BLOQUEADO", "NÃO MENSURÁVEL",
                              "INDETERMINADO", "NÃO DEMONSTRADO", "NEGADO"))
# NEGADO here is a caller's recorded assessment, not a validated refutation.
TASKS_PER_LENS = 324
MAX_TASKS = 648


def load_matrix_fusion() -> dict[str, Any]:
    return json.loads(files("ccro_cycle.data").joinpath(RESOURCE).read_text(encoding="utf-8"))


def _digest(value: Any) -> str:
    return sha256(json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
                             allow_nan=False).encode("utf-8")).hexdigest()


def _text(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip()) and len(value) <= 8192


def _expected_cells():
    for group, identities in (("A", MASC), ("B", FEM), ("C", MASC)):
        for row, left in enumerate(identities):
            rights = FEM if group == "C" else identities[row:] + identities[:row]
            for col, right in enumerate(rights):
                yield {"id": f"{group}-{row+1}-{col+1}", "lens": group, "row": row+1,
                       "column": col+1, "left": left, "right": right,
                       "state": "PROJETADO", "fruit_state": "NÃO DEMONSTRADO",
                       "reciprocal": "INVERSE_VIEW_NOT_AN_EXTRA_CELL" if group == "C" else "EXPLICIT_ORDERED_PAIR",
                       "source_section": "1.2",
                       "inverse_pair":[right,left],
                       "governance_refs":[MEMBER_NUCLEUS[left],MEMBER_NUCLEUS[right]],
                       "fruit_gap":{"pole_count_required":2,"reason":"Fruto dual específico desta coordenada não mensurado; não deduzir pela numeração operacional.","reopen":"Investigação CC–RO do vínculo e prova do proprietário."}}


def validate_matrix_fusion(model: Any, *, legacy_model: Any = None, genealogy: Any = None) -> dict[str, Any]:
    """Validate the extension against the exact legacy matrix and existing F/P/L/R graph."""
    issues: list[dict[str, str]] = []

    def require(cond: bool, code: str, path: str) -> None:
        if not cond:
            issues.append({"code": code, "path": path, "message": "Invalid or unsubstantiated matrix-fusion contract."})

    def rows(key: str, count: int) -> list[dict]:
        value = model.get(key)
        if not (isinstance(value, list) and len(value) == count and all(isinstance(x, dict) for x in value)):
            require(False, "FUSION_COVERAGE_INVALID", key)
            return []
        return value

    def obj(key: str) -> dict:
        value = model.get(key)
        if not isinstance(value, dict):
            require(False, "FUSION_OBJECT_REQUIRED", key)
            return {}
        return value

    if not isinstance(model, dict):
        return {"valid": False, "findings": [{"code":"FUSION_OBJECT_REQUIRED","path":"$"}],
                "semantic_position_equivalence": False, "semantic_execution": False}
    require(model.get("schema_version") == "1.0.0" and model.get("matrix_id") == MATRIX_ID
            and model.get("extension_id") == EXTENSION_ID and model.get("state") == "PROJETADO"
            and model.get("semantic_execution") is False, "FUSION_IDENTITY_STATE", "$")
    try:
        require(_digest(model) == RECEIVED_MODEL_DIGEST,
                "FUSION_RECORD_DIGEST_MISMATCH", "$")
    except (ValueError, TypeError, RecursionError):
        require(False,"FUSION_RECORD_DIGEST_MISMATCH","$")
    source = obj("source")
    require(source.get("message_id") == SOURCE_ID and source.get("path") == SOURCE_PATH
            and source.get("sha256") == SOURCE_HASH and _text(source.get("received_at"))
            and source.get("transcription") == "FORMULAÇÃO_RECEBIDA_COM_NOTAÇÃO_UNICODE",
            "FUSION_SOURCE_IDENTITY", "source")
    source_file = Path(__file__).resolve().parents[2] / SOURCE_PATH
    if source_file.is_file():
        require(sha256(source_file.read_bytes()).hexdigest() == SOURCE_HASH,
                "FUSION_SOURCE_CHANGED", "source")
    predecessor = obj("predecessor")
    raw = files("ccro_cycle.data").joinpath("ccro-27-position-matrix.v1.json").read_bytes()
    require(predecessor.get("path") == "data/ccro-27-position-matrix.v1.json"
            and predecessor.get("sha256") == PREDECESSOR_HASH
            and sha256(raw).hexdigest() == PREDECESSOR_HASH,
            "FUSION_PREDECESSOR_CHANGED", "predecessor")
    legacy = load_27_position_matrix() if legacy_model is None else legacy_model
    graph = load_genealogy_graph() if genealogy is None else genealogy
    require(legacy == load_27_position_matrix(), "FUSION_ACTIVE_PREDECESSOR_DRIFT", "predecessor")
    require(_validate_legacy_matrix(legacy, genealogy=graph)["valid"],"FUSION_PREDECESSOR_INVALID","predecessor")
    lenses = obj("lenses")
    require(lenses.get("structural") == ["A","B","C"]
            and lenses.get("operational") == ["MATRIX_I","MATRIX_II","MATRIX_III"]
            and lenses.get("identity") == "ONE_MATRIX_TWO_LENSES"
            and lenses.get("position_crosswalk") == "INDETERMINADO_NO_POINTWISE_EQUIVALENCE",
            "FUSION_FALSE_EQUIVALENCE", "lenses")
    symbolic = obj("symbolic_structure")
    require(symbolic.get("boundary") == "USER_MODEL_PREMISE_NOT_MATHEMATICAL_IDENTITY"
            and symbolic.get("triangle") == [n["id"] for n in legacy["dual_nuclei"]]
            and symbolic.get("recursion") == "OPEN_CONCEPTUAL_EXPANSION_FINITE_EXECUTABLE_BATCH",
            "FUSION_SYMBOLIC_BOUNDARY", "symbolic_structure")
    structural = rows("structural_cells", 27)
    require(structural == list(_expected_cells()), "FUSION_STRUCTURAL_COORDINATES", "structural_cells")
    # JSON bool and integer compare equal in Python; avoid accepting a boolean coordinate.
    require(all(type(x.get("row")) is int and type(x.get("column")) is int for x in structural),
            "FUSION_STRUCTURAL_COORDINATES", "structural_cells")
    operational = rows("operational_positions", 27)
    for new, old in zip(operational, legacy["positions"]):
        require(type(new.get("position")) is int and new.get("position") == old["position"]
                and new.get("matrix_id") == old["matrix_id"] and new.get("cycle_mode") == old["cycle_mode"]
                and new.get("legacy") == old and _text(new.get("received_operation"))
                and new.get("state") == "PROJETADO" and new.get("fruit_state") == "NÃO DEMONSTRADO"
                and "structural_cell" not in new, "FUSION_OPERATION_IDENTITY", f"position:{old['position']}")
    nuclei = rows("nuclei", 3)
    for new, old in zip(nuclei, legacy["dual_nuclei"]):
        fruit = new.get("fruit")
        require(new.get("id") == old["id"] and new.get("members") == old["members"]
                and new.get("legacy") == old and all(_text(new.get(k)) for k in ("foundation","principle","law","rule","gap"))
                and new.get("gap_state") in ("PROJETADO","HIPÓTESE","BLOQUEADO")
                and new.get("state") == "PROJETADO"
                and isinstance(fruit,dict) and fruit.get("id") == old["fruit"]["id"]
                and _text(fruit.get("name")) and _dual(fruit.get("poles")) and fruit.get("state") == "NÃO DEMONSTRADO",
                "FUSION_NUCLEUS_FPLR", old["id"])
    crosses = rows("cross_fruits", 3)
    for new, old in zip(crosses,legacy["cross_fruits"]):
        require(new.get("id") == old["id"] and new.get("legacy") == old
                and _dual(new.get("received_poles")) and _text(new.get("received_proof"))
                and new.get("reconciliation") == "VARIANTS_PRESERVED_NOT_CANONICAL_EQUIVALENCE"
                and new.get("state") == "PROJETADO","FUSION_FRUIT_LINEAGE",old["id"])
    laws = rows("audit_laws",8)
    node_kinds = {n["id"]: n["kind"] for n in graph["nodes"]}
    for new, old in zip(laws,legacy["audit_laws"]):
        b = new.get("discipline_binding")
        typed = isinstance(b,dict) and all(isinstance(b.get(key),str) and node_kinds.get(b[key]) == kind
                 for key,kind in (("foundation","FOUNDATION"),("principle","PRINCIPLE"),("law","LAW"),("rule","RULE"),("source","DISCIPLINE_SOURCE")))
        require(new.get("id") == old["id"] and new.get("legacy") == old and _text(new.get("received_name"))
                and _text(new.get("received_rule")) and new.get("state") == "PROJETADO"
                and typed and b.get("state") == "PROJETADO"
                and b.get("scope") == "ANALOGIA_FUNCIONAL_CANDIDATA_NÃO_EQUIVALÊNCIA_CIENTÍFICA"
                and _text(b.get("mechanism")) and b.get("relations")==[
                    {"source":b["rule"],"target":b["law"],"relation":"DEPENDS_ON","state":"PROJETADO"},
                    {"source":b["law"],"target":b["principle"],"relation":"DEPENDS_ON","state":"PROJETADO"},
                    {"source":b["principle"],"target":b["foundation"],"relation":"DEPENDS_ON","state":"PROJETADO"},
                    {"source":b["source"],"target":b["principle"],"relation":"POTENTIAL_PARTIAL_SUPPORT","state":"HIPÓTESE"}],
                "FUSION_LAW_FPLR", old["id"])
    ops = rows("recursive_operators",4)
    require(all(_text(x.get("id")) and _text(x.get("operation")) for x in ops)
            and {x["id"] for x in ops if isinstance(x.get("id"),str)} == EXPECTED_RECURSIVE_RELATIONS,
            "FUSION_OPERATORS", "recursive_operators")
    ladder = obj("ladder")
    require(ladder.get("owner") == "ESCADA-JACO-CCRO" and ladder.get("return_edge") == [27,"1_PRIME"]
            and ladder.get("local_return_edges") == [[9,1],[18,10]]
            and ladder.get("orientation") == "INVERTED_PYRAMID_NARROW_ORIGIN_WIDENS_UPWARD"
            and ladder.get("descent") == "RETROACTIVE_APPEND_ONLY"
            and ladder.get("frontier") == "NO_FUTURE_RUNGS_PREPOPULATED"
            and ladder.get("evidence_scope") == "ASSESSMENT_RECORD_ONLY","FUSION_LADDER", "ladder")
    learning = obj("learning")
    require(learning.get("matrix_pole") == "PURUSHA_CONSTITUTION"
            and learning.get("learning_pole") == "PRAKRITI_MANIFESTATION"
            and learning.get("agent_identity") == "OWNER_AUTHORIZED_EXISTING_FEDERATION"
            and learning.get("state") == "NÃO DEMONSTRADO","FUSION_LEARNING_SCOPE", "learning")
    gaps=rows("gaps",5)
    require({x.get("id") for x in gaps if isinstance(x.get("id"),str)} == {
            "FUSION-GAP-INITIALIZATION","FUSION-GAP-PROPORTIONALITY","FUSION-GAP-AUTOIMMUNE",
            "FUSION-GAP-EQUIVALENCE","FUSION-GAP-AGENTS"} and all(
            isinstance(x.get("state"),str) and x["state"] in ASSESSMENT_STATES
            and _text(x.get("owner")) and _text(x.get("reopen")) for x in gaps),
            "FUSION_GAP_REQUIRED", "gaps")
    review=obj("review")
    require(review.get("laws_per_position") == 8 and review.get("operators_per_position") == 4
            and review.get("tasks_per_lens") == TASKS_PER_LENS
            and review.get("max_tasks") == MAX_TASKS and review.get("state") == "NÃO DEMONSTRADO"
            and review.get("persistence_owner") == "EXISTING_LADDER_AND_GENEALOGY_NO_PARALLEL_LEDGER",
            "FUSION_REVIEW_BOUND", "review")
    return {"valid":not issues,"findings":issues,
            "structural_count":len(structural),"operational_count":len(operational),
            "state":"PROJETADO" if not issues else "BLOQUEADO",
            "semantic_position_equivalence":False,"semantic_execution":False,
            "source_scope":"LOCAL_TRANSCRIPTION_HASH_VERIFIED" if source_file.is_file() else "PINNED_TRANSCRIPTION_REFERENCE_ONLY"}


def _dual(value: Any) -> bool:
    return (isinstance(value,list) and len(value)==2 and all(_text(x) for x in value)
            and value[0].strip().casefold()!=value[1].strip().casefold())


def review_plan(model: Any) -> dict[str, Any]:
    """Review both lenses separately, without claiming 54 ontological positions."""
    checked=validate_matrix_fusion(model)
    if not checked["valid"]:
        raise ValueError("Invalid matrix fusion extension")
    tasks=[]
    for lens, coordinates in (("OPERATIONAL",[p["position"] for p in model["operational_positions"]]),
                              ("STRUCTURAL",[p["id"] for p in model["structural_cells"]])):
        for position in coordinates:
            for kind, refs in (("LAW",model["audit_laws"]),("OPERATOR",model["recursive_operators"])):
                for ref in refs:
                    tasks.append({"lens":lens,"position":position,"kind":kind,"id":ref["id"],
                                  "state":"NÃO DEMONSTRADO"})
    if len(tasks)!=MAX_TASKS:
        raise ValueError("Review limit exceeded or coverage incomplete")
    return {"matrix_id":MATRIX_ID,"model_sha256":_digest(model),"tasks":tasks,
            "semantic_execution":False,"structural_cell_semantic_mapping":"INDETERMINADO",
            "tasks_per_lens":TASKS_PER_LENS,"not_ontological_position_count":True}


def record_review(plan: Any, assessments: Any) -> dict[str, Any]:
    """Return a hash-bound assessment, without validating external evidence or promoting REAL."""
    if plan != review_plan(load_matrix_fusion()):
        raise ValueError("Review plan does not match the active model")
    if not isinstance(assessments,list) or len(assessments)!=MAX_TASKS:
        raise ValueError("Every bounded review task requires one explicit assessment")
    key=lambda r:(r["lens"],r["position"],r["kind"],r["id"])
    expected={key(t) for t in plan["tasks"]}
    observed={}
    for a in assessments:
        if (not isinstance(a,dict) or set(a)!={"lens","position","kind","id","state","reason"}
                or a["lens"] not in ("OPERATIONAL","STRUCTURAL")
                or (a["lens"]=="OPERATIONAL" and type(a["position"]) is not int)
                or (a["lens"]=="STRUCTURAL" and not isinstance(a["position"],str))
                or not isinstance(a["kind"],str)
                or not isinstance(a["id"],str) or not isinstance(a["state"],str)
                or a["state"] not in ASSESSMENT_STATES or not _text(a["reason"])):
            raise ValueError("Explicit assessment required; REAL promotion requires external verified evidence")
        k=key(a)
        if k not in expected or k in observed:
            raise ValueError("Unknown or repeated review task")
        observed[k]=dict(a)
    if set(observed)!=expected:
        raise ValueError("Review coverage incomplete")
    result={"matrix_id":MATRIX_ID,"model_sha256":plan["model_sha256"],"plan_sha256":_digest(plan),
            "assessed_count":len(observed),"real_count":0,"semantic_execution":False,
            "evidence_scope":"ASSESSMENT_RECORD_ONLY","return_state":"REVIEW_RECORDED_NOT_MANIFESTATION",
            "assessments":[observed[key(t)] for t in plan["tasks"]]}
    return {**result,"report_sha256":_digest(result)}


def revisit_ladder(ladder: Any, report: Any, *, cycle_id: str, reasons: Any) -> dict[str, Any]:
    """Reuse existing rule/layer owner on a caller-owned ladder, preserving its original history."""
    from .rung_ladder import register_rule_definition, retroactively_apply_rule, validate_ladder
    if not isinstance(report,dict) or report!=record_review(review_plan(load_matrix_fusion()),report.get("assessments")):
        raise ValueError("Review report is not bound to active model")
    if not isinstance(ladder,dict) or validate_ladder(ladder):
        raise ValueError("Valid existing ladder required")
    ids=[r["rung_id"] for r in ladder["rungs"]]
    if not isinstance(reasons,dict) or set(reasons)!=set(ids) or not all(_text(v) for v in reasons.values()):
        raise ValueError("Every existing rung requires explicit assessment reason")
    definition={"rule_id":REVIEW_RULE_ID,"foundation":"Dupla leitura e preservação de proveniência",
                "principle":"Revisar todos os degraus conhecidos sem antecipar os seguintes",
                "purpose":"Registrar retorno da revisão CCRO sem promover execução",
                "source_ref":SOURCE_ID,"epistemic_status":"PROJETADO","status":"ASSESSMENT_ONLY"}
    current=next((d for d in ladder["rule_definitions"] if d["rule_id"]==REVIEW_RULE_ID),None)
    if current is not None and current!=definition:
        raise ValueError("Existing matrix review definition conflict; preserve lineage")
    base=register_rule_definition(ladder,definition) if current is None else ladder
    apps={rid:{"rule_id":REVIEW_RULE_ID,"foundation":definition["foundation"],"principle":definition["principle"],
               "purpose":definition["purpose"],"mechanism":"retroactively_apply_rule",
               "effect":reasons[rid],"source_ref":SOURCE_ID+"#report-sha256:"+report["report_sha256"],
               "epistemic_status":"PROJETADO","application_status":"APPLIED"} for rid in ids}
    result=retroactively_apply_rule(base,rule_id=REVIEW_RULE_ID,cycle_id=cycle_id,applications_by_rung=apps,
                                    changed_genealogy_ids=["MECH-MATRIX-FPLR-PREFLIGHT-20261229"])
    if validate_ladder(result):
        raise ValueError("Result failed existing ladder validation")
    return result
