"""Question preflight gate for the CC–RO operating contract.

This module does not retrieve conversation memory or files by itself.
The calling agent/runtime must supply an auditable context-search record.
The gate prevents a clarification question from being emitted before that
record is complete and prevents asking when a supported answer already exists.
"""
from __future__ import annotations

from typing import Any


_ALLOWED_SOURCE_STATES = {"CHECKED", "NOT_AVAILABLE", "NOT_IN_SCOPE"}


def _invalid(reason: str) -> dict[str, Any]:
    return {
        "decision": "INVALID_AUDIT_RECORD",
        "ask_user": False,
        "reason": reason,
        "cycle_executed": False,
    }


def evaluate_question_preflight(audit: dict[str, Any]) -> dict[str, Any]:
    """Evaluate whether the agent may ask one clarification question.

    Required audit fields:
      audit_id: stable identifier for the pre-question audit
      audit_complete: true only after the available relevant context was checked
      checked_sources: records describing searched or unavailable scopes
      answer_found: whether an answer was recovered from the inspected context
      evidence_refs: references supporting a recovered answer
      unresolved_requirements: remaining task requirements, each with
        name, essential (bool), and reason

    Optional fields:
      single_question: one essential clarification question, when required
      declared_assumption: explicit, bounded assumption for a non-essential gap

    The runtime must not claim to have searched a source merely because it is
    named in a plan. Each checked_sources entry records its actual state.
    """
    if not isinstance(audit, dict):
        return _invalid("audit_must_be_an_object")

    audit_id = audit.get("audit_id")
    if not isinstance(audit_id, str) or not audit_id.strip():
        return _invalid("audit_id_required")

    complete = audit.get("audit_complete")
    if not isinstance(complete, bool):
        return _invalid("audit_complete_must_be_boolean")

    checked_sources = audit.get("checked_sources")
    if not isinstance(checked_sources, list):
        return _invalid("checked_sources_must_be_a_list")

    for index, source in enumerate(checked_sources):
        if not isinstance(source, dict):
            return _invalid(f"checked_source_{index}_must_be_an_object")
        if not isinstance(source.get("scope"), str) or not source["scope"].strip():
            return _invalid(f"checked_source_{index}_scope_required")
        if source.get("state") not in _ALLOWED_SOURCE_STATES:
            return _invalid(f"checked_source_{index}_state_invalid")
        if source["state"] == "CHECKED":
            if not isinstance(source.get("result"), str) or not source["result"].strip():
                return _invalid(f"checked_source_{index}_result_required")

    answer_found = audit.get("answer_found")
    if not isinstance(answer_found, bool):
        return _invalid("answer_found_must_be_boolean")

    evidence_refs = audit.get("evidence_refs")
    if not isinstance(evidence_refs, list) or any(
        not isinstance(ref, str) or not ref.strip() for ref in evidence_refs
    ):
        return _invalid("evidence_refs_must_be_a_list_of_nonempty_strings")

    unresolved = audit.get("unresolved_requirements")
    if not isinstance(unresolved, list):
        return _invalid("unresolved_requirements_must_be_a_list")

    for index, requirement in enumerate(unresolved):
        if not isinstance(requirement, dict):
            return _invalid(f"unresolved_requirement_{index}_must_be_an_object")
        if not isinstance(requirement.get("name"), str) or not requirement["name"].strip():
            return _invalid(f"unresolved_requirement_{index}_name_required")
        if not isinstance(requirement.get("essential"), bool):
            return _invalid(f"unresolved_requirement_{index}_essential_must_be_boolean")
        if not isinstance(requirement.get("reason"), str) or not requirement["reason"].strip():
            return _invalid(f"unresolved_requirement_{index}_reason_required")

    if not complete:
        return {
            "decision": "BLOCK_QUESTION_AUDIT_INCOMPLETE",
            "ask_user": False,
            "reason": "inspect_available_context_before_asking",
            "audit_id": audit_id,
            "checked_sources": checked_sources,
            "cycle_executed": False,
        }

    if not checked_sources or not any(
        source.get("state") == "CHECKED" for source in checked_sources
    ):
        return {
            "decision": "BLOCK_QUESTION_AUDIT_INCOMPLETE",
            "ask_user": False,
            "reason": "no_accessible_context_scope_was_actually_inspected",
            "audit_id": audit_id,
            "cycle_executed": False,
        }

    if answer_found and not evidence_refs:
        return _invalid("answer_found_requires_evidence_refs")

    essential = [item for item in unresolved if item["essential"]]
    nonessential = [item for item in unresolved if not item["essential"]]

    if answer_found and not essential:
        return {
            "decision": "REUSE_EXISTING_CONTEXT",
            "ask_user": False,
            "reason": "supported_answer_already_exists_in_inspected_context",
            "audit_id": audit_id,
            "evidence_refs": evidence_refs,
            "unresolved_requirements": nonessential,
            "cycle_executed": False,
        }

    if essential:
        question = audit.get("single_question")
        if not isinstance(question, str) or not question.strip():
            return {
                "decision": "BLOCK_QUESTION_CONSTRUCTION_REQUIRED",
                "ask_user": False,
                "reason": "one_question_must_target_the_remaining_essential_gap",
                "audit_id": audit_id,
                "missing_essential_requirements": essential,
                "cycle_executed": False,
            }
        if "\n" in question or question.count("?") != 1:
            return _invalid("single_question_must_contain_exactly_one_question")

        return {
            "decision": "ASK_ONE_ESSENTIAL_QUESTION",
            "ask_user": True,
            "question": question.strip(),
            "audit_id": audit_id,
            "missing_essential_requirements": essential,
            "nonessential_gaps": nonessential,
            "evidence_refs": evidence_refs,
            "cycle_executed": False,
        }

    if nonessential:
        assumption = audit.get("declared_assumption")
        if isinstance(assumption, str) and assumption.strip():
            return {
                "decision": "PROCEED_WITH_DECLARED_ASSUMPTION",
                "ask_user": False,
                "assumption": assumption.strip(),
                "audit_id": audit_id,
                "unresolved_requirements": nonessential,
                "cycle_executed": False,
            }
        return {
            "decision": "PROCEED_WITH_DECLARED_LIMITATION",
            "ask_user": False,
            "reason": "remaining_gaps_are_not_essential",
            "audit_id": audit_id,
            "unresolved_requirements": nonessential,
            "cycle_executed": False,
        }

    return {
        "decision": "PROCEED_NO_CLARIFICATION",
        "ask_user": False,
        "reason": "no_unresolved_requirement_requires_user_input",
        "audit_id": audit_id,
        "cycle_executed": False,
    }
