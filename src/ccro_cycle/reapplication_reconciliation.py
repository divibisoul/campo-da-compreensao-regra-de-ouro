"""Forensic reconciliation of preserved PR #2 evidence with the PR #1 horizon.

This validates documentary lineage and coverage only. It never advances
an operational state, edits the horizon, or treats a proposed link as proof.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any, Mapping


def git_blob_sha(content: bytes) -> str:
    return hashlib.sha1(f"blob {len(content)}\0".encode() + content).hexdigest()


def reconcile_pr02(root: Path, record: Mapping[str, Any], graph: Mapping[str, Any]) -> dict[str, Any]:
    """Recompute the evidence projection and fail closed on mismatches."""
    issues: list[str] = []

    def check(condition: bool, code: str) -> None:
        if not condition:
            issues.append(code)

    def read(path: str, sha: str) -> bytes:
        # Only repository-relative paths are accepted.
        target = (root / path).resolve()
        if not target.is_relative_to(root.resolve()):
            raise ValueError("source path escapes repository")
        raw = target.read_bytes()
        check(git_blob_sha(raw) == sha, "SOURCE_BLOB_MISMATCH:" + path)
        return raw

    source_refs = record["source_refs"]
    check(len({x["id"] for x in source_refs}) == len(source_refs), "DUPLICATE_SOURCE_ID")
    refs = {x["id"]: x for x in source_refs}
    check(set(refs) == {"LEDGER", "LOT001", "TRIAD001", "TRIAD002", "TRIAD003", "TRIAD005"}, "SOURCE_INVENTORY")
    original = {k: read(v["archived_path"], v["blob_sha"]).decode("utf-8") for k, v in refs.items()}
    check(all(v["commit"] == record["pr02"]["head"] for v in refs.values()), "SOURCE_COMMIT_MISMATCH")
    ledger = json.loads(original["LEDGER"])
    prior = record["pr01"]
    horizon = json.loads(read(prior["horizon_path"], prior["horizon_blob"]))
    pr01 = json.loads(read(prior["crosswalk_path"], prior["crosswalk_blob"]))
    hids = {x["target_id"] for x in horizon["items"]}
    old_rg = {x["id"]: x for x in pr01["pr01_inventory"]["records"]}
    fplr = {x["source_id"]: x for x in pr01["fplr_received_crosswalk"]}
    ledger_rows = {x["target_id"]: x for x in ledger["findings"]}
    check(len(ledger_rows) == len(ledger["findings"]) == ledger["reviewed_target_count"], "LEDGER_DUPLICATE_OR_COUNT")
    check(len(hids) == len(horizon["items"]) == ledger["base_horizon_target_count"], "HORIZON_COUNT")
    check(horizon["horizon_id"] == ledger["base_horizon_id"] == record["pr02"]["base_horizon_id"], "HORIZON_ID")
    check(record["pr02"]["ledger_findings"] == len(ledger_rows), "LEDGER_RECORD_COUNT")
    check(record["pr02"]["remaining_in_ledger"] == len(hids - ledger_rows.keys()) == ledger["remaining_targets_without_individual_semantic_review_in_this_ledger"], "LEDGER_REMAINING")
    check(record["pr02"]["global_cycle_closed"] is False and ledger["global_cycle_closed"] is False, "GLOBAL_PROMOTION")
    check(record["pr02"]["operational_execution_demonstrated"] is False and ledger["operational_execution_demonstrated"] is False, "RUNTIME_PROMOTION")

    # Extract exact source headings, not all incidental references inside prose.
    observed: dict[str, set[str]] = {}
    for batch in ("TRIAD001", "TRIAD002", "TRIAD003", "TRIAD005"):
        found = set()
        for line in original[batch].splitlines():
            match = re.match(r"^### (?:3\.\d+ )?([A-Z][A-Z0-9-]+)(?: —|$)", line) if batch in {"TRIAD001", "TRIAD002"} else re.match(r"^## \d+\. (RG-\d+) —", line)
            if match:
                ident = match.group(1)
                if ident.startswith("RG-") or ident in ledger_rows:
                    found.add(ident)
        observed[batch] = found

    rows = record["rows"]
    ids = {row["target_id"] for row in rows}
    check(len(ids) == len(rows), "DUPLICATE_TARGET")
    check(ids == set().union(*observed.values()), "SOURCE_TARGET_INVENTORY")
    check(observed["TRIAD001"] == ledger_rows.keys(), "LEDGER_TRIAD_MISMATCH")
    check(sum(map(len, observed.values())) == len(ids), "OVERLAPPING_BATCH_TARGET")
    node_by_id = {n["id"]: n for n in graph["nodes"]}
    edge_set = {(e["source_id"], e["target_id"], e["relation"], e["status"]) for e in graph["edges"]}
    reverse: dict[str, list[str]] = {}
    for row in rows:
        ident, batch = row["target_id"], row["batch"]
        check(ident in observed.get(batch, set()), "TARGET_WRONG_BATCH:" + ident)
        check(row["source_ref"] == refs[batch] and row["section_heading"] in original[batch].splitlines(), "TARGET_PROVENANCE:" + ident)
        check(re.search(r"\b" + re.escape(ident) + r"\b", row["section_heading"]) is not None, "TARGET_HEADING:" + ident)
        check(row["cc_ro_semantic_ledger"] == ledger_rows.get(ident), "ALTERED_LEDGER_ENTRY:" + ident)
        check(row["horizon_membership"] == ("PRESENT_IN_PR01_HORIZON" if ident in hids else "LATER_INDEX_NOT_IN_PR01_HORIZON"), "HORIZON_MEMBERSHIP:" + ident)
        check(row["runtime_execution_verified_in_this_audit"] is False and row["relation_status"] == "CANDIDATE_RELATIONAL_CROSSWALK", "FALSE_EXECUTION_OR_LINK_PROMOTION:" + ident)
        check(row["triad_documented"] is True and bool(row["reopen_trigger"]), "REOPEN_REQUIRED:" + ident)
        historical = old_rg.get(ident)
        check(row["pr01_rg_source"] == (historical["source_ref"] if historical else None), "PR01_SOURCE:" + ident)
        check(row["prior_fplr_refs"] == (historical["candidate_current_fplr_refs"] if historical else []), "PR01_FPLR_CHANGED:" + ident)
        check(set(row["prior_fplr_refs"]) <= set(row["candidate_fplr_refs"]) <= fplr.keys(), "FPLR_REFERENCE:" + ident)
        check(set(row["related_horizon_targets"]) <= hids, "RETURN_TARGET_MISSING:" + ident)
        receipt = row["graph_receipt_id"]
        check(receipt in node_by_id and node_by_id[receipt]["status"] == "REGISTERED", "GRAPH_RECEIPT:" + ident)
        check(all(n in node_by_id for n in row["existing_graph_refs"]), "GRAPH_REF:" + ident)
        for candidate in row["candidate_fplr_refs"]:
            reverse.setdefault(candidate, []).append(ident)
        for node in row["existing_graph_refs"]:
            check((receipt, node, "AUDITS_BACK_TO", "PROPOSED") in edge_set and (node, receipt, "FEEDS_NEXT_CYCLE", "PROPOSED") in edge_set, "RECIPROCAL_GRAPH_EDGE:" + ident + ":" + node)
    counts = {
        "triad_unique_targets": len(ids),
        "rg_targets": sum(x.startswith("RG-") for x in ids),
        "non_rg_targets": sum(not x.startswith("RG-") for x in ids),
        "in_pr01_horizon": len(ids & hids),
        "outside_pr01_horizon": len(ids - hids),
        "by_batch": {k: len(v) for k, v in observed.items()},
    }
    check(record["counts"] == counts, "RECONCILED_COUNT")
    check(record["reverse_fplr_index"] == reverse, "REVERSE_FPLR_INDEX")
    check(record["recursive_findings_original"] == ledger["recursive_findings"], "ORIGINAL_RECURSIVE_FINDINGS_CHANGED")
    return {"valid": not issues, "findings": issues, "counts": counts,
            "ledger_remaining": len(hids - ledger_rows.keys()),
            "global_cycle_closed": False, "operational_execution_demonstrated": False}
