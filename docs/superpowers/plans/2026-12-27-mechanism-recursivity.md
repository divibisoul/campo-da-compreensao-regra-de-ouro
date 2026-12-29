# CC–RO Recursive Mechanism Audit — Implementation Plan

> **For agentic workers:** Execute the single task in this plan with test-first changes. Preserve the branch and all prior records.

**Goal:** Add a non-canonized, evidence-gated contract that recursively audits every preventive and generative mechanism and its epistemic transitions.

**Architecture:** Extend the existing generation contract and relational-core validator. Add pure transition/reopening validators, test them, and keep runtime persistence explicitly out of scope.

**Tech Stack:** Existing Python standard-library module, unittest, JSON contract and Markdown documentation.

**Spec:** `docs/CCRO-RECURSIVE-MECHANISM-AUDIT-2026-12-27.md`.

## Global Constraints

- Additive and reversible; no deletion, renaming, merge, or protected-branch write.
- Preserve the existing three dual nuclei and six identities.
- Do not invent or modify canonical organ/gate/state inventories.
- Keep the new rule PROPOSED / NOT CANONIZED.
- No claim of runtime persistence or execution.

## Review Focus

- State skipping must fail; a test or artifact must not imply validation outside its declared scope.
- Reopening must preserve history and require reason plus provenance.
- A preventive mechanism may suppress a legitimate possibility; a generative mechanism may produce unsupported instability.
- A mechanism that audits other mechanisms must itself remain in the audit scope.
- Missing/duplicate mechanism references must fail closed.

---

### Task 1: Add recursive mechanism audit and evidence-gated state transitions

**Files:**
- Modify: `tests/test_generative_genealogy.py` (tests first)
- Modify: `src/ccro_cycle/relational_core.py`
- Modify: `data/relational-core.v1.json`
- Modify: `docs/GENEALOGIA-GERADORA-CCRO-2026-12-27.md`
- Create: `docs/CCRO-RECURSIVE-MECHANISM-AUDIT-2026-12-27.md`

**Interfaces:**
- `validate_knowledge_state_transition(state_machine, current_state, next_state, evidence) -> dict`
- `validate_knowledge_state_reopening(state_machine, current_state, target_state, reason, provenance) -> dict`
- Integrate validation of `continuous_welcome`, `knowledge_state_machine`, and `mechanism_recursivity` into `_validate_generation_contract`.

**Steps:**
- [ ] Add tests for contract coverage, reciprocal mechanism audit, continuous welcome, adjacent transitions, missing evidence, skipped transitions, and evidence-backed reopening.
- [ ] Run the focused unittest file and record the actual RED result.
- [ ] Implement the smallest validator and pure transition functions.
- [ ] Add versioned JSON contracts and update source provenance.
- [ ] Document scope, states, failure modes, and runtime limits.
- [ ] Run focused and full unittest suites; record exact outputs. If no execution environment is available, leave verification BLOCKED and do not claim tests passed.
