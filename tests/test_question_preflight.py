import unittest

from ccro_cycle.question_preflight import evaluate_question_preflight


def base_audit(**updates):
    audit = {
        "audit_id": "QP-TEST-001",
        "audit_complete": True,
        "checked_sources": [
            {
                "scope": "current_conversation",
                "state": "CHECKED",
                "result": "relevant messages inspected",
            },
            {
                "scope": "saved_context",
                "state": "CHECKED",
                "result": "available memory inspected",
            },
        ],
        "answer_found": False,
        "evidence_refs": [],
        "unresolved_requirements": [],
    }
    audit.update(updates)
    return audit


class QuestionPreflightTests(unittest.TestCase):
    def test_refuses_to_ask_before_context_audit_is_complete(self):
        result = evaluate_question_preflight(base_audit(audit_complete=False))
        self.assertEqual(result["decision"], "BLOCK_QUESTION_AUDIT_INCOMPLETE")
        self.assertFalse(result["ask_user"])

    def test_refuses_empty_search_scope(self):
        result = evaluate_question_preflight(base_audit(checked_sources=[]))
        self.assertEqual(result["decision"], "BLOCK_QUESTION_AUDIT_INCOMPLETE")
        self.assertFalse(result["ask_user"])

    def test_blocks_when_all_context_scopes_are_unavailable(self):
        result = evaluate_question_preflight(base_audit(
            checked_sources=[
                {"scope": "saved_memory", "state": "NOT_AVAILABLE"},
                {"scope": "library", "state": "NOT_AVAILABLE"},
            ],
            unresolved_requirements=[{
                "name": "missing_detail",
                "essential": True,
                "reason": "required for safe execution",
            }],
            single_question="Qual detalhe devo considerar?",
        ))
        self.assertEqual(result["decision"], "BLOCK_QUESTION_AUDIT_INCOMPLETE")
        self.assertFalse(result["ask_user"])

    def test_reuses_supported_answer_and_suppresses_question(self):
        result = evaluate_question_preflight(base_audit(
            answer_found=True,
            evidence_refs=["conversation:message-42"],
        ))
        self.assertEqual(result["decision"], "REUSE_EXISTING_CONTEXT")
        self.assertFalse(result["ask_user"])

    def test_partial_context_answer_does_not_hide_another_essential_gap(self):
        result = evaluate_question_preflight(base_audit(
            answer_found=True,
            evidence_refs=["conversation:message-42"],
            unresolved_requirements=[{
                "name": "target_environment",
                "essential": True,
                "reason": "the installation method depends on the target",
            }],
            single_question="Qual ambiente de execução devo considerar?",
        ))
        self.assertEqual(result["decision"], "ASK_ONE_ESSENTIAL_QUESTION")
        self.assertTrue(result["ask_user"])

    def test_answer_without_evidence_is_rejected(self):
        result = evaluate_question_preflight(base_audit(answer_found=True))
        self.assertEqual(result["decision"], "INVALID_AUDIT_RECORD")
        self.assertFalse(result["ask_user"])

    def test_asks_only_one_question_for_an_essential_gap(self):
        result = evaluate_question_preflight(base_audit(
            unresolved_requirements=[{
                "name": "target_environment",
                "essential": True,
                "reason": "the installation method depends on the target",
            }],
            single_question="Qual ambiente de execução devo considerar?",
        ))
        self.assertEqual(result["decision"], "ASK_ONE_ESSENTIAL_QUESTION")
        self.assertTrue(result["ask_user"])
        self.assertEqual(result["question"].count("?"), 1)

    def test_does_not_ask_when_one_question_has_not_been_constructed(self):
        result = evaluate_question_preflight(base_audit(
            unresolved_requirements=[{
                "name": "target_environment",
                "essential": True,
                "reason": "the installation method depends on the target",
            }],
        ))
        self.assertEqual(result["decision"], "BLOCK_QUESTION_CONSTRUCTION_REQUIRED")
        self.assertFalse(result["ask_user"])

    def test_rejects_multiple_questions(self):
        result = evaluate_question_preflight(base_audit(
            unresolved_requirements=[{
                "name": "target_environment",
                "essential": True,
                "reason": "the installation method depends on the target",
            }],
            single_question="Qual sistema? Qual versão?",
        ))
        self.assertEqual(result["decision"], "INVALID_AUDIT_RECORD")
        self.assertFalse(result["ask_user"])

    def test_nonessential_gap_uses_explicit_assumption(self):
        result = evaluate_question_preflight(base_audit(
            unresolved_requirements=[{
                "name": "display_preference",
                "essential": False,
                "reason": "not needed to complete the requested analysis",
            }],
            declared_assumption="Use a readable Markdown report.",
        ))
        self.assertEqual(result["decision"], "PROCEED_WITH_DECLARED_ASSUMPTION")
        self.assertFalse(result["ask_user"])

    def test_nonessential_gap_does_not_block_progress(self):
        result = evaluate_question_preflight(base_audit(
            unresolved_requirements=[{
                "name": "display_preference",
                "essential": False,
                "reason": "presentation detail only",
            }],
        ))
        self.assertEqual(result["decision"], "PROCEED_WITH_DECLARED_LIMITATION")
        self.assertFalse(result["ask_user"])

    def test_proceeds_when_no_clarification_is_needed(self):
        result = evaluate_question_preflight(base_audit())
        self.assertEqual(result["decision"], "PROCEED_NO_CLARIFICATION")
        self.assertFalse(result["ask_user"])

    def test_unavailable_memory_is_recorded_not_misrepresented_as_checked(self):
        result = evaluate_question_preflight(base_audit(
            checked_sources=[
                {
                    "scope": "current_conversation",
                    "state": "CHECKED",
                    "result": "searched relevant exchanges",
                },
                {
                    "scope": "external_long_term_memory",
                    "state": "NOT_AVAILABLE",
                },
            ],
            unresolved_requirements=[{
                "name": "missing_source",
                "essential": False,
                "reason": "the connector is unavailable",
            }],
        ))
        self.assertEqual(result["decision"], "PROCEED_WITH_DECLARED_LIMITATION")
        self.assertFalse(result["ask_user"])


if __name__ == "__main__":
    unittest.main()
