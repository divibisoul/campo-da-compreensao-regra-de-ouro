"""Bounded CI semantic pilot for RO-ORG-07 and its three ordered gates.

The pilot validates the contract and provenance only. It does not execute the
19 organ handlers, the global 403-target horizon, external side effects, or
federated owner assignments.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
from typing import Any

from ccro_cycle.engine_v2 import (
    build_global_reapplication_targets,
    validate_gate_contract,
    verify_evidence_refs,
)
from ccro_cycle.manifestation import (
    append_manifestation_event,
    create_capability_record,
    history_head_hash,
)
from ccro_cycle.relational_core import (
    validate_knowledge_state_reopening,
    validate_knowledge_state_transition,
)


PILOT_TARGET_IDS = ("RO-ORG-07", "GATE-1", "GATE-2", "GATE-3")
EXPECTED_GATE_IDS = ("GATE-1", "GATE-2", "GATE-3")
U1_SOURCE_PATH = "data/semantic-pilot/u1-gate-source.json"
P3_CI_SOURCE_PATH = "data/semantic-pilot/p3-ci-run-41.json"


def _read_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"EXPECTED_JSON_OBJECT:{path}")
    return value


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _git_blob_sha1(path: Path) -> str:
    data = path.read_bytes()
    header = f"blob {len(data)}\\0".encode("utf-8")
    return hashlib.sha1(header + data).hexdigest()


def _evidence_ref(root: Path, relative_path: str, universe: str) -> dict[str, str]:
    path = root / relative_path
    if not path.is_file():
        raise FileNotFoundError(f"EVIDENCE_FILE_MISSING:{relative_path}")
    return {
        "path": relative_path,
        "sha256": _sha256(path),
        "universe": universe,
    }


def _write_json(path: Path, value: dict[str, Any]) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\\n", encoding="utf-8")


def _append_ledger_line(path: Path, event: dict[str, Any]) -> None:
    with path.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(event, ensure_ascii=False, sort_keys=True) + "\\n")


def _transition(
    machine: dict[str, Any],
    current: str,
    next_state: str,
    evidence: dict[str, Any],
) -> dict[str, Any]:
    result = validate_knowledge_state_transition(machine, current, next_state, evidence)
    if result.get("valid") is not True:
        raise ValueError(
            "KNOWLEDGE_TRANSITION_INVALID:"
            + json.dumps(result.get("findings", []), ensure_ascii=False, sort_keys=True)
        )
    return result


def run_p4_semantic_pilot(
    repo_root: Path,
    output_dir: Path,
    environ: dict[str, str] | None = None,
) -> dict[str, Any]:
    """Run the four-target pilot and emit a hash-chained append-only ledger."""
    root = Path(repo_root).resolve()
    output = Path(output_dir).resolve()
    env = dict(os.environ if environ is None else environ)

    try:
        relative_output = output.relative_to(root).as_posix()
    except ValueError as exc:
        raise ValueError("PILOT_OUTPUT_MUST_BE_WITHIN_REPOSITORY_ROOT") from exc

    if output.exists() and any(output.iterdir()):
        raise FileExistsError("PILOT_OUTPUT_DIR_NOT_EMPTY; refusing to overwrite append-only evidence")
    output.mkdir(parents=True, exist_ok=True)

    run_id = env.get("GITHUB_RUN_ID", "LOCAL-UNSPECIFIED")
    commit_sha = env.get("GITHUB_SHA", "UNKNOWN")
    run_scope = "GITHUB_ACTIONS" if run_id.isdigit() else "UNIT_TEST_OR_LOCAL"
    test_suite_status = (
        "PASSED_BEFORE_PILOT"
        if env.get("P4_TEST_SUITE_PASSED", "").lower() == "true"
        else "NOT_ASSERTED_BY_THIS_RUN"
    )
    if run_scope == "GITHUB_ACTIONS" and test_suite_status != "PASSED_BEFORE_PILOT":
        raise ValueError("P4_TEST_SUITE_MUST_PASS_BEFORE_PILOT")

    config = _read_json(root / "data/engine-config.v1.json")
    v1_manifest = _read_json(root / "data/manifestations.v1.json")
    organ_inventory = _read_json(root / "data/ccro-rule-family-inventory.v1.json")
    v6_manifest = _read_json(root / "data/manifestations.v6.json")
    relational_model = _read_json(root / "data/relational-core.v1.json")
    u1_record = _read_json(root / U1_SOURCE_PATH)
    p3_ci = _read_json(root / P3_CI_SOURCE_PATH)

    if u1_record.get("source_precision") != "RECOVERED_SUMMARY_NOT_VERBATIM_TRANSCRIPT":
        raise ValueError("U1_SOURCE_PRECISION_MUST_REMAIN_EXPLICIT")
    if p3_ci.get("conclusion") != "success" or p3_ci.get("tests_failed") != 0:
        raise ValueError("P3_BASELINE_CI_NOT_GREEN")
    if p3_ci.get("smoke_test", {}).get("cycle_executed_count") != 0:
        raise ValueError("P3_BASELINE_MUST_NOT_CLAIM_CYCLE_EXECUTION")
    u1_contract = [
        {
            "id": item.get("id"),
            "name": item.get("name"),
            "question": item.get("question"),
            "user_defined_criteria": item.get("user_defined_criteria"),
        }
        for item in u1_record.get("gate_contract", [])
        if isinstance(item, dict)
    ]
    config_contract = [
        {
            "id": item.get("id"),
            "name": item.get("name"),
            "question": item.get("question"),
            "user_defined_criteria": item.get("user_defined_criteria"),
        }
        for item in config.get("gate_criteria", [])
        if isinstance(item, dict)
    ]
    if u1_contract != config_contract:
        raise ValueError("U1_U2_GATE_CONTRACT_MISMATCH")
    if p3_ci.get("smoke_test", {}).get("gate_sequence") != list(EXPECTED_GATE_IDS):
        raise ValueError("P3_BASELINE_GATE_SEQUENCE_MISMATCH")

    # Verify the model's declared Git blob pins for the P3 implementation inputs.
    declared_refs = {
        item.get("path"): item.get("git_blob_sha1")
        for item in relational_model.get("source_refs", [])
        if isinstance(item, dict)
    }
    pinned_paths = (
        "data/engine-config.v1.json",
        "data/manifestations.v6.json",
        "docs/CCRO-P3-GATES-AND-30-MODES-2026-12-28.md",
        "src/ccro_cycle/engine_v2.py",
        "tests/test_engine_v2.py",
    )
    for relative_path in pinned_paths:
        path_obj = root / relative_path
        expected = declared_refs.get(relative_path)
        actual = _git_blob_sha1(path_obj)
        if not expected or expected != actual:
            raise ValueError(
                f"SOURCE_PIN_MISMATCH:{relative_path}:expected={expected}:actual={actual}"
            )

    # The global inventory is inspected, but only four targets enter this pilot.
    targets = build_global_reapplication_targets(
        _read_json(root / "data/rules.index.v1.json"),
        v1_manifest,
        organ_inventory,
        root,
        config.get("gate_criteria"),
    )
    target_by_id: dict[str, dict[str, Any]] = {}
    for item in targets:
        target_id = item.get("target_id")
        if target_id in PILOT_TARGET_IDS:
            if target_id in target_by_id:
                raise ValueError(f"DUPLICATE_PILOT_TARGET:{target_id}")
            target_by_id[target_id] = item
    if set(target_by_id) != set(PILOT_TARGET_IDS):
        raise ValueError(f"PILOT_TARGET_SET_INCOMPLETE:{sorted(target_by_id)}")
    if any(item.get("cycle_executed") is True for item in targets):
        raise ValueError("GLOBAL_TARGET_INVENTORY_MUST_REMAIN_UNEXECUTED")
    if any(target_by_id[item].get("cycle_executed") is not False for item in PILOT_TARGET_IDS):
        raise ValueError("PILOT_TARGET_MUST_REMAIN_NON_PRODUCTION")
    if target_by_id["RO-ORG-07"].get("component_role") != "organ":
        raise ValueError("RO_ORG_07_TARGET_IDENTITY_INVALID")
    if [target_by_id[item].get("sequence_index") for item in EXPECTED_GATE_IDS] != [1, 2, 3]:
        raise ValueError("PILOT_GATE_SEQUENCE_METADATA_INVALID")

    current_run_record = {
        "source_universe": "U3",
        "provider": "GitHub Actions" if run_scope == "GITHUB_ACTIONS" else "local/test harness",
        "run_id": run_id,
        "commit_sha": commit_sha,
        "run_scope": run_scope,
        "test_suite_status": test_suite_status,
        "pilot_scope": "RO-ORG-07 plus GATE-1/GATE-2/GATE-3 only",
        "external_side_effects": False,
    }
    current_run_path = output / "ci-run-current.json"
    _write_json(current_run_path, current_run_record)
    current_run_relative = f"{relative_output}/ci-run-current.json"

    base_refs = [
        _evidence_ref(root, U1_SOURCE_PATH, "U1"),
        _evidence_ref(root, "data/engine-config.v1.json", "U2"),
        _evidence_ref(root, "data/manifestations.v6.json", "U2"),
        _evidence_ref(root, "docs/CCRO-P4-SEMANTIC-PILOT-2026-12-28.md", "U2"),
        _evidence_ref(root, "src/ccro_cycle/engine_v2.py", "U3"),
        _evidence_ref(root, "tests/test_engine_v2.py", "U3"),
        _evidence_ref(root, P3_CI_SOURCE_PATH, "U3"),
        _evidence_ref(root, current_run_relative, "U3"),
        _evidence_ref(root, "scripts/run_p4_semantic_pilot.py", "U3"),
        _evidence_ref(root, "tests/test_semantic_pilot.py", "U3"),
        _evidence_ref(root, ".github/workflows/ccro-p4-semantic-pilot.yml", "U3"),
    ]
    ref_by_universe: dict[str, list[dict[str, str]]] = {"U1": [], "U2": [], "U3": []}
    for ref in base_refs:
        ref_by_universe[ref["universe"]].append(ref)

    gate_evidence = {
        "GATE-1": [ref_by_universe["U1"][0], ref_by_universe["U2"][0], ref_by_universe["U3"][2], ref_by_universe["U3"][3]],
        "GATE-2": [ref_by_universe["U1"][0], ref_by_universe["U2"][1], ref_by_universe["U3"][1], ref_by_universe["U3"][2]],
        "GATE-3": [ref_by_universe["U1"][0], ref_by_universe["U2"][0], ref_by_universe["U3"][0], ref_by_universe["U3"][3]],
    }
    gate_results = [
        {"gate_id": gate_id, "status": "PASS", "evidence_refs": gate_evidence[gate_id]}
        for gate_id in EXPECTED_GATE_IDS
    ]
    gate_cycle_input = {"gate_results": gate_results}
    gate_findings = validate_gate_contract(gate_cycle_input, config)
    if gate_findings:
        raise ValueError("GATE_CONTRACT_INVALID:" + json.dumps(gate_findings, ensure_ascii=False, sort_keys=True))

    gate_universe_counts: dict[str, int] = {}
    if len(gate_results) != 3:
        raise ValueError("PILOT_REQUIRES_EXACTLY_THREE_GATE_RESULTS")
    for result in gate_results:
        if result.get("status") not in {"PASS", "COMPLETED"}:
            raise ValueError(f"GATE_RESULT_STATUS_INVALID:{result.get('gate_id')}")
        ok, reason = verify_evidence_refs(result["evidence_refs"], root)
        if not ok:
            raise ValueError(f"GATE_EVIDENCE_INVALID:{result['gate_id']}:{reason}")
        universes = {ref["universe"] for ref in result["evidence_refs"]}
        gate_universe_counts[result["gate_id"]] = len(universes)
        if result["gate_id"] == "GATE-1" and len(universes) < 2:
            raise ValueError("GATE_1_REQUIRES_EVIDENCE_FROM_AT_LEAST_2_OF_3_UNIVERSES")

    # Keep user-intent provenance distinct from implementation confirmation.
    gate_definition_claim_state = (
        "REAL" if gate_universe_counts["GATE-1"] >= 2 else "BLOQUEADO"
    )
    operational_capability_claim_state = "BLOQUEADO"
    relation_graph = [
        {"from": "RO-ORG-07", "to": "GATE-1", "relation": "governs"},
        {"from": "RO-ORG-07", "to": "GATE-2", "relation": "governs"},
        {"from": "RO-ORG-07", "to": "GATE-3", "relation": "governs"},
        {"from": "GATE-1", "to": "GATE-2", "relation": "precedes"},
        {"from": "GATE-2", "to": "GATE-3", "relation": "precedes"},
    ]

    machine = relational_model["domain_registry"]["generation_contract"]["knowledge_state_machine"]
    provenance_list = [
        "U1:data/semantic-pilot/u1-gate-source.json",
        "U2:data/engine-config.v1.json",
        "U2:data/manifestations.v6.json",
        "U3:src/ccro_cycle/engine_v2.py",
        "U3:tests/test_engine_v2.py",
        f"U3:GitHub-Actions-run:{run_id}",
    ]
    transitions = [
        (
            "IDENTIFIED",
            "INVESTIGATED",
            {
                "identity": "RO-ORG-07 — Ordem de portão",
                "origin": "U1 recovered conversation summary; explicitly not a verbatim transcript",
                "provenance": provenance_list,
                "relations": relation_graph,
                "conditions": ["three gates configured in the required order"],
                "limits": ["four targets only", "no external side effects", "no global cycle"],
                "possibilities": ["bounded CI pilot"],
                "effects": ["reject gate skips and inversions"],
                "history": [f"P3 baseline CI run {p3_ci['run_id']}", f"P4 run {run_id}"],
            },
        ),
        (
            "INVESTIGATED",
            "ASSIMILATED",
            {
                "foundation_refs": ["U1 gate contract", "U2 engine config", "U3 implementation and tests"],
                "coherence_review": "Gate names, questions, criteria and order agree across the recovered source and implementation.",
                "unresolved_gaps": ["federated owner mapping PENDING", "SARA durability NOT_INTEGRATED", "9 SDTAN phases pending", "14 audit dimensions pending"],
            },
        ),
        (
            "ASSIMILATED",
            "PROJECTED",
            {
                "design_scope": list(PILOT_TARGET_IDS),
                "failure_modes": ["missing gate evidence", "wrong gate order", "owner mapping absent", "durability absent"],
                "acceptance_criteria": ["append-only hash chain", "maturity transitions validated", "reopening validated", "no other targets executed"],
            },
        ),
        (
            "PROJECTED",
            "APPLIED",
            {
                "owner": "P4_CI_PILOT_CONTEXT_ONLY_NOT_A_FEDERATED_OWNER",
                "authorization": "User requested execution of the accepted P0-P6 plan; this pilot is bounded to four targets and ephemeral CI output.",
                "preconditions": ["P3 CI run #41 successful", "U1/U2/U3 evidence verified", "four-target selection confirmed"],
                "rollback_plan": "Remove only the ephemeral CI artifact; no production state or external service is changed.",
            },
        ),
        (
            "APPLIED",
            "TESTED",
            {
                "test_definition": "Validate three gate contracts, evidence references, four-target scope, append-only ledger and reopening.",
                "observed_outputs": ["all three gate contracts PASS", "Gate 1 evidence spans three universes", "four targets selected", "hash chain valid"],
                "test_results": {"pilot_internal_checks": "PASS", "run_id": run_id, "run_scope": run_scope},
            },
        ),
    ]
    maturity_results = []
    current_state = "IDENTIFIED"
    for source_state, next_state, evidence in transitions:
        if current_state != source_state:
            raise ValueError(f"MATURITY_SEQUENCE_DRIFT:{current_state}:{source_state}")
        result = _transition(machine, source_state, next_state, evidence)
        maturity_results.append(result)
        current_state = next_state

    reopen_reason = (
        "Reopen before expansion: federated owner mapping DG↔N01-N07/SARA/CCRO remains PENDING; "
        "SARA durable persistence is NOT_INTEGRATED; nine SDTAN phases and fourteen audit dimensions remain blocked."
    )
    reopen_provenance = provenance_list + ["P4 scope limited to RO-ORG-07 and three gates"]
    reopening = validate_knowledge_state_reopening(
        machine, current_state, "INVESTIGATED", reopen_reason, reopen_provenance
    )
    if reopening.get("valid") is not True:
        raise ValueError("KNOWLEDGE_STATE_REOPENING_INVALID:" + json.dumps(reopening.get("findings", []), ensure_ascii=False))

    capability = create_capability_record(
        purpose="P4 pilot-only validation of RO-ORG-07 and the ordered three-gate contract.",
        rule_id="P4-PILOT-RO-ORG-07-GATE-ORDER",
        rule_statement="Pilot record only; not a new canonical Regra de Ouro or federated owner assignment.",
        capability_id="CAP-P4-RO-ORG-07-GATE-ORDER-001",
        primary_module="src/ccro_cycle/engine_v2.py",
        secondary_modules=[
            "data/engine-config.v1.json",
            "data/manifestations.v6.json",
            "tests/test_engine_v2.py",
            "src/ccro_cycle/relational_core.py",
        ],
        comprehension={
            "meaning": "RO-ORG-07 enforces the precedence and identity of GATE-1, GATE-2 and GATE-3.",
            "boundaries": ["contract/evidence validation only", "not production runtime", "not execution of all 19 organs"],
            "relationships": relation_graph,
        },
        mechanism={
            "trigger": "bounded P4 CI pilot",
            "inputs": list(PILOT_TARGET_IDS),
            "operations": ["validate gate contract", "verify evidence refs", "advance maturity", "reopen with reason/provenance"],
            "outputs": ["gate results", "hash-chained ledger", "maturity snapshot"],
            "failure_modes": ["missing evidence", "sequence inversion", "unresolved ownership", "durability gap"],
        },
        artifact_id="src/ccro_cycle/engine_v2.py",
        artifact_ref={
            "path": "src/ccro_cycle/engine_v2.py",
            "sha256": _sha256(root / "src/ccro_cycle/engine_v2.py"),
        },
        observed_behavior="P4 script executes only the four selected targets in the CI pilot scope.",
        evidence_refs=base_refs,
        tests={
            "status": "PASS",
            "scope": "P4 bounded CI pilot self-check",
            "test_definition": "three gates, four targets, three universes, append-only hash chain, maturity and reopening",
        },
        runtime_observation={
            "scope": run_scope,
            "run_id": run_id,
            "external_side_effects": False,
            "federated_owner_assignment": "PENDING",
            "sara_durability": "NOT_INTEGRATED",
        },
    )

    ledger_path = output / "ledger.jsonl"
    if ledger_path.exists():
        raise FileExistsError("PILOT_LEDGER_ALREADY_EXISTS; refusing to overwrite")
    _append_ledger_line(ledger_path, capability["history"][0])

    events = [
        (
            "PILOT_ENTRY",
            f"Entry accepted for targets {list(PILOT_TARGET_IDS)}; global inventory was inspected but not executed.",
            base_refs,
        ),
        (
            "EVIDENCE_ASSIMILATED",
            f"U1/U2/U3 evidence linked; Gate 1 spans {gate_universe_counts['GATE-1']} universes.",
            gate_evidence["GATE-1"],
        ),
        (
            "RELATIONS_MAPPED",
            json.dumps(relation_graph, ensure_ascii=False, sort_keys=True),
            base_refs,
        ),
        (
            "GATES_EVALUATED",
            json.dumps([{"gate_id":x["gate_id"],"status":x["status"]} for x in gate_results], ensure_ascii=False, sort_keys=True),
            [ref for refs in gate_evidence.values() for ref in refs],
        ),
        (
            "MATURITY_ADVANCED_TO_TESTED",
            json.dumps({"transitions":maturity_results,"maturity_state":"TESTED"}, ensure_ascii=False, sort_keys=True),
            base_refs,
        ),
        (
            "REOPENED_TO_INVESTIGATED",
            reopen_reason,
            base_refs,
        ),
    ]
    for event_type, event_content, event_refs in events:
        token = history_head_hash(capability)
        capability = append_manifestation_event(
            capability,
            event_type=event_type,
            content=event_content,
            provenance=f"P4 run {run_id}; {run_scope}; {commit_sha}",
            expected_previous_hash=token,
            evidence_refs=event_refs,
        )
        _append_ledger_line(ledger_path, capability["history"][-1])
        history_head_hash(capability)

    ledger_lines = ledger_path.read_text(encoding="utf-8").splitlines()
    if len(ledger_lines) != len(capability["history"]):
        raise ValueError("APPEND_ONLY_LEDGER_LINE_COUNT_MISMATCH")
    if [json.loads(line) for line in ledger_lines] != capability["history"]:
        raise ValueError("APPEND_ONLY_LEDGER_CONTENT_MISMATCH")
    final_history_hash = history_head_hash(capability)

    source_manifest = {
        "source_universes": ["U1", "U2", "U3"],
        "gate_1_universe_count": gate_universe_counts["GATE-1"],
        "evidence_refs": base_refs,
        "u1_source_precision": u1_record["source_precision"],
        "p3_baseline_run_id": p3_ci["run_id"],
        "p4_run_id": run_id,
        "p4_commit_sha": commit_sha,
    }
    state = {
        "pilot_id": "P4-RO-ORG-07-GATE-ORDER-001",
        "selected_target_ids": list(PILOT_TARGET_IDS),
        "selected_target_count": len(PILOT_TARGET_IDS),
        "global_target_inventory_count": len(targets),
        "global_target_execution_count": 0,
        "gate_results": [{"gate_id":x["gate_id"],"status":x["status"]} for x in gate_results],
        "gate_definition_claim_state": gate_definition_claim_state,
        "gate_definition_claim_basis": "3/3 universes; U1 is a recovered prior-conversation summary, not a verbatim transcript; U2/U3 confirm implementation, not original intent independently.",
        "operational_capability_claim_state": operational_capability_claim_state,
        "maturity_state_before_reopen": "TESTED",
        "maturity_state_after_reopen": "INVESTIGATED",
        "reopen_trigger": reopen_reason,
        "reopening_valid": reopening["valid"],
        "federated_owner_assignment": "PENDING",
        "sara_durability": "NOT_INTEGRATED",
        "full_19_organ_execution": False,
        "global_target_execution_count": 0,
        "cycle_executed": False,
        "runtime_scope": run_scope,
        "run_id": run_id,
        "commit_sha": commit_sha,
        "ledger_event_count": len(capability["history"]),
        "ledger_head_sha256": final_history_hash,
    }
    _write_json(output / "pilot-manifest.json", source_manifest)
    _write_json(output / "capability-record.json", capability)
    _write_json(output / "state.json", state)

    return {
        "pilot_id": state["pilot_id"],
        "selected_target_ids": state["selected_target_ids"],
        "selected_target_count": state["selected_target_count"],
        "global_target_inventory_count": state["global_target_inventory_count"],
        "global_target_execution_count": state["global_target_execution_count"],
        "gate_statuses": state["gate_results"],
        "gate1_universe_count": gate_universe_counts["GATE-1"],
        "gate_definition_claim_state": gate_definition_claim_state,
        "operational_capability_claim_state": operational_capability_claim_state,
        "maturity_state_before_reopen": "TESTED",
        "maturity_state_after_reopen": "INVESTIGATED",
        "reopening_valid": reopening["valid"],
        "ledger_event_count": len(capability["history"]),
        "ledger_head_sha256": final_history_hash,
        "cycle_executed": False,
        "run_id": run_id,
        "run_scope": run_scope,
        "output_dir": relative_output,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", default=str(Path(__file__).resolve().parents[1]))
    parser.add_argument("--output-dir", default="runtime/p4-pilot")
    args = parser.parse_args()
    root = Path(args.repo_root).resolve()
    output = Path(args.output_dir)
    if not output.is_absolute():
        output = root / output
    summary = run_p4_semantic_pilot(root, output)
    print(json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
