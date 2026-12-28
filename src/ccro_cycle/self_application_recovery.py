"""Executable fail-closed validation for the CC–RO self-application recovery register."""

from __future__ import annotations

from typing import Any

REQUIRED_MECHANISM_IDS = {
    "REC-01-GENEALOGY-CONFLICT",
    "REC-02-ASYMMETRIC-FEEDBACK",
    "REC-03-NINETEEN-ORGANS",
    "REC-04-CORE-01-13",
    "REC-05-FEDERATED-E2E",
    "REC-06-MAIN-PROTECTION",
    "REC-07-README-DOCUMENTATION",
}

REQUIRED_GENEALOGY_LEVELS = ("foundations", "principles", "laws", "rules")


def _object(value: Any) -> dict[str, Any]:
    """Return a mapping only when the input is an object; never trust nested data."""
    return value if isinstance(value, dict) else {}


def validate_recovery_register(register: dict[str, Any]) -> list[str]:
    """Return invariant violations; malformed nested data fails closed, never crashes."""
    findings: list[str] = []
    register = _object(register)

    if register.get("registry_id") != "CCRO-RO-SELF-APPLICATION-RECOVERY-2026-12-28":
        findings.append("REGISTRY_ID_INVALID")

    mechanisms = register.get("mechanisms")
    if not isinstance(mechanisms, list):
        return findings + ["MECHANISMS_NOT_A_LIST"]

    by_id: dict[str, dict[str, Any]] = {}
    for item in mechanisms:
        if not isinstance(item, dict):
            findings.append("MECHANISM_NOT_AN_OBJECT")
            continue
        item_id = item.get("id")
        if not isinstance(item_id, str) or not item_id:
            findings.append("MECHANISM_ID_MISSING")
            continue
        if item_id in by_id:
            findings.append(f"DUPLICATE_MECHANISM:{item_id}")
        by_id[item_id] = item

        genealogy = item.get("genealogy")
        if not isinstance(genealogy, dict):
            findings.append(f"GENEALOGY_NOT_AN_OBJECT:{item_id}")
            genealogy = {}
        for level in REQUIRED_GENEALOGY_LEVELS:
            entries = genealogy.get(level)
            if not isinstance(entries, list) or not entries:
                findings.append(f"GENEALOGY_LEVEL_EMPTY:{item_id}:{level}")
            elif any(
                not isinstance(entry, dict)
                or not entry.get("id")
                or not entry.get("statement")
                for entry in entries
            ):
                findings.append(f"GENEALOGY_ENTRY_INCOMPLETE:{item_id}:{level}")

        dual = item.get("dual_mechanism")
        if not isinstance(dual, dict):
            findings.append(f"DUAL_MECHANISM_NOT_AN_OBJECT:{item_id}")
            dual = {}
        if not dual.get("prevents_target_failure") or not dual.get("prevents_mechanism_failure"):
            findings.append(f"DUAL_PREVENTION_INCOMPLETE:{item_id}")

        manifestation = item.get("manifestation")
        if not isinstance(manifestation, dict):
            findings.append(f"MANIFESTATION_NOT_AN_OBJECT:{item_id}")
            manifestation = {}
        if manifestation.get("observed_in_branch") is not True:
            findings.append(f"MANIFESTATION_NOT_RECORDED:{item_id}")
        artifact_refs = manifestation.get("artifact_refs")
        if not isinstance(artifact_refs, list) or not artifact_refs:
            findings.append(f"MANIFESTATION_ARTIFACTS_MISSING:{item_id}")
        if manifestation.get("ci_status") != "SUCCESS":
            findings.append(f"CI_NOT_VERIFIED:{item_id}")

        ci_evidence = manifestation.get("ci_evidence")
        if not isinstance(ci_evidence, dict):
            findings.append(f"CI_EVIDENCE_NOT_AN_OBJECT:{item_id}")
            ci_evidence = {}
        head_sha = ci_evidence.get("head_sha")
        passed_tests = ci_evidence.get("recovery_tests_passed")
        if (
            ci_evidence.get("result") != "SUCCESS"
            or not isinstance(head_sha, str)
            or len(head_sha) != 40
            or not isinstance(passed_tests, int)
            or passed_tests < 10
            or ci_evidence.get("schema_validation") is not True
            or ci_evidence.get("register_validation") is not True
        ):
            findings.append(f"CI_EVIDENCE_INCOMPLETE:{item_id}")

        fruit = item.get("fruit")
        if not isinstance(fruit, dict):
            findings.append(f"FRUIT_NOT_AN_OBJECT:{item_id}")
            fruit = {}
        observed = fruit.get("observed")
        not_claimed = fruit.get("not_claimed")
        if (
            not isinstance(observed, list) or not observed
            or not isinstance(not_claimed, list) or not not_claimed
        ):
            findings.append(f"FRUIT_OR_LIMIT_MISSING:{item_id}")

        reopen_trigger = item.get("reopen_trigger")
        if not isinstance(reopen_trigger, list) or not reopen_trigger:
            findings.append(f"REOPEN_TRIGGER_MISSING:{item_id}")

        if item.get("operational_status") == "RESOLVED":
            controls = _object(manifestation.get("specific_controls"))
            evidence = controls.get("resolution_evidence_refs", [])
            if not isinstance(evidence, list) or not evidence:
                findings.append(f"RESOLUTION_WITHOUT_EVIDENCE:{item_id}")

    missing = REQUIRED_MECHANISM_IDS - set(by_id)
    unexpected = set(by_id) - REQUIRED_MECHANISM_IDS
    if missing:
        findings.append("REQUIRED_MECHANISMS_MISSING:" + ",".join(sorted(missing)))
    if unexpected:
        findings.append("UNEXPECTED_MECHANISMS:" + ",".join(sorted(unexpected)))

    def controls_for(item_id: str) -> dict[str, Any]:
        item = by_id.get(item_id, {})
        manifestation = _object(item.get("manifestation"))
        return _object(manifestation.get("specific_controls"))

    # REC-01: preserve conflict; never silently merge competing genealogies.
    item = by_id.get("REC-01-GENEALOGY-CONFLICT", {})
    controls = controls_for("REC-01-GENEALOGY-CONFLICT")
    if item.get("epistemic_status") != "CONFLICT" or controls.get("merge_allowed") is not False:
        findings.append("GENEALOGY_CONFLICT_NOT_FAIL_CLOSED")

    # REC-02: directional affinity is not E2E feedback.
    controls = controls_for("REC-02-ASYMMETRIC-FEEDBACK")
    if controls.get("feedback_runtime_evidence") is not False:
        findings.append("FEEDBACK_E2E_CLAIM_UNSUPPORTED")
    if controls.get("requires_bidirectional_traces") is not True:
        findings.append("BIDIRECTIONAL_TRACE_GATE_MISSING")

    # REC-03: 19 names/IDs are not 19 completed semantic implementations.
    controls = controls_for("REC-03-NINETEEN-ORGANS")
    if controls.get("expected_count") != 19 or controls.get("semantic_complete") is not False:
        findings.append("NINETEEN_ORGANS_FALSE_COMPLETION")
    if controls.get("individual_cycles_executed") != 0:
        findings.append("ORGAN_CYCLE_EXECUTION_UNSUPPORTED")

    # REC-04: keep all thirteen canonical roots reserved until sources are recovered.
    controls = controls_for("REC-04-CORE-01-13")
    expected_core = {f"CORE-{number:02d}" for number in range(1, 14)}
    reserved_ids = controls.get("expected_reserved_ids")
    if (
        not isinstance(reserved_ids, list)
        or not all(isinstance(value, str) for value in reserved_ids)
        or set(reserved_ids) != expected_core
    ):
        findings.append("CORE_RESERVED_SET_INCOMPLETE")
    if controls.get("canonical_definitions") != [] or controls.get("reserved") is not True:
        findings.append("CORE_CANONICAL_SOURCE_GATE_BYPASSED")

    # REC-05: no federation-wide E2E claim without actual traces.
    controls = controls_for("REC-05-FEDERATED-E2E")
    if controls.get("global_e2e_verified") is not False:
        findings.append("FEDERATED_E2E_CLAIM_UNSUPPORTED")
    if controls.get("owner_transfer_allowed") is not False:
        findings.append("FEDERATED_OWNER_TRANSFER_NOT_BLOCKED")

    # REC-06: HTTP 403 means unreadable, not protected or unprotected.
    item = by_id.get("REC-06-MAIN-PROTECTION", {})
    controls = controls_for("REC-06-MAIN-PROTECTION")
    if item.get("epistemic_status") != "NOT_MEASURABLE":
        findings.append("MAIN_PROTECTION_STATE_MISCLASSIFIED")
    if controls.get("read_attempt_http_status") != 403 or controls.get("write_attempted") is not False:
        findings.append("MAIN_PROTECTION_FAIL_CLOSED_BROKEN")

    # REC-07: branch documentation is not the default-branch documentation.
    controls = controls_for("REC-07-README-DOCUMENTATION")
    if controls.get("branch_readme_updated") is not True:
        findings.append("BRANCH_README_UPDATE_NOT_RECORDED")
    if controls.get("main_readme_updated") is not False:
        findings.append("MAIN_README_STATE_MISREPRESENTED")

    if register.get("mechanism_count") != len(REQUIRED_MECHANISM_IDS):
        findings.append("MECHANISM_COUNT_MISMATCH")

    return findings
