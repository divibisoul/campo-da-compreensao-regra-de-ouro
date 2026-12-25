# Semantic CC–RO Cycle Series 150 — Implementation Plan

> **For agentic workers:** Execute task-by-task using the repository's existing Python 3.12 and unittest workflow.

**Goal:** Add evidence-gated application and append-only persistence for sequential full-horizon CC–RO semantic cycles, capped at 150.

**Architecture:** Extend `src/ccro_cycle/horizon.py` using existing target- and horizon-completion validators and `engine_v2.verify_evidence_refs`. Each input cycle carries exactly one full O/C/A/I/T/F trace per target; the cycle is complete only if every target passes, and sequence metadata links it to the prior cycle.

**Tech Stack:** Python 3.12, standard library, existing CC–RO package and unittest suite.

**Spec:** `docs/superpowers/specs/2026-12-25-semantic-cycle-series-design.md`.

## Global Constraints

- Preserve M01–M10; do not create M11.
- Preserve historical RG identities, source records, and prior horizons.
- Do not infer missing gate, SDTAN, state, class, ENR/MRO/RE definitions.
- Reuse existing evidence verification and horizon validation functions.
- Do not set `cycle_executed=true` from queue or CI status.
- The branch is stacked on PR #8; do not merge it independently onto main.

## Review Focus

- Missing, duplicate, or extra target IDs must prevent full-horizon execution.
- Incorrect or absent SHA-256 evidence must prevent execution.
- C2 must metabolize findings while also absorbing success, neutral input, new perspectives, relations and context.
- Cycles must be sequential and capped at 150.
- Partial target success must never promote the whole horizon.

---

### Task 1: Add semantic-cycle contract tests

**Files:**
- Create: `tests/test_horizon_semantic_cycles.py`
- Modify: none initially.

**Interfaces:**
- Intended: `apply_horizon_cycle(queue, cycle_input, evidence_dir, prior_cycles=())`.
- Intended: `persist_horizon_cycle(cycle_record, output_dir)`.

- [ ] Write tests for one full valid target, incomplete target coverage, missing formula stages, invalid evidence, sequence gaps, cycle 151, and duplicate persistence.
- [ ] Run `python -m unittest tests.test_horizon_semantic_cycles -v`; expected RED because the functions are not implemented.

### Task 2: Implement the integrated cycle evaluator

**Files:**
- Modify: `src/ccro_cycle/horizon.py`.

**Interfaces:**
- `apply_horizon_cycle(queue: dict[str, Any], cycle_input: dict[str, Any], evidence_dir: Path, prior_cycles: Sequence[dict[str, Any]] = ()) -> dict[str, Any]`.

- [ ] Validate cycle-level input absorption, series metadata, trigger, cycle sequence and complete/unique target coverage.
- [ ] Validate O/C/A/I/T/F trace, universal absorption, fourfold C1/C2 application, all four recursive operations, self-application, and successor-state output for every target.
- [ ] Verify each evidence path and digest.
- [ ] Reuse `apply_target_completion` for each target and `validate_horizon_completion` for the global decision.
- [ ] Run targeted tests and confirm the prior failure changes to PASS.

### Task 3: Add append-only cycle persistence

**Files:**
- Modify: `src/ccro_cycle/horizon.py`.

**Interfaces:**
- `persist_horizon_cycle(cycle_record: dict[str, Any], output_dir: Path) -> dict[str, str]`.

- [ ] Persist incomplete attempts in a separate append-only attempt ledger without consuming a completed cycle number.
- [ ] Persist each completed numbered cycle as a unique JSON record in the completed-cycle ledger.
- [ ] Append hash-chained JSONL events for both attempt and completed-cycle records.
- [ ] Reject duplicate cycle IDs/paths and malformed sequence metadata.
- [ ] Test tamper detection, hash continuity, duplicate-write refusal, and rejection when a completed target is missing its detailed trace.

### Task 4: Full repository verification

**Files:**
- No additional files.

- [ ] Run `python -m unittest discover -s tests -v`.
- [ ] Confirm no existing queue-generation or preflight behavior changed.
- [ ] Confirm CI continues to distinguish semantic execution from manifest validation.
- [ ] Report exact counts, failures, and remaining canonical-source blockers.



---

### Task 5: Add rung-scoped semantic cycle execution

**Reason:** The original full-horizon-per-cycle contract conflicts with the later explicit inverted-ladder instruction. Preserve the original contract as historical; use rung-scoped cycles for CCRO-150.

**Files:**
- Modify: src/ccro_cycle/horizon.py
- Test: tests/test_horizon_semantic_cycles.py
- Reuse: src/ccro_cycle/rung_ladder.py

**Interfaces:**
- Add rung_pass to cycle_input with action, rung_id, rung_ordinal, traversal_direction, target_ids, layer_content, provenance, source_refs, axis_additions, relations_added, frontier_before, frontier_after.
- A cycle is complete when all targets in its rung_pass scope pass the full formula.
- The global horizon remains separately incomplete until all global targets are covered over the series.

- [ ] Add tests for a local step with a strict subset of global targets, preserving unrelated target states.
- [ ] Add tests for ascending creation of only the next rung and descending revisit that appends a layer without lowering the frontier.
- [ ] Add tests that a local completed step does not mark the 364-target global horizon complete.
- [ ] Add tests that each scoped target still requires all O/C/A/I/T/F stages, C1/C2 at A/I/T/F, universal absorption, four reciprocal operations, recursive self-application, and verified evidence.
- [ ] Add tests that invalid/unknown target IDs, skipped rung ordinals, invalid directions, duplicate target IDs, and empty scopes block the attempt.
- [ ] Add tests that persistence accepts a completed rung-step record while preserving the global horizon as incomplete.
- [ ] Run the focused test file; verify expected RED before implementation.
- [ ] Implement the smallest additive rung-scoped path; preserve the legacy full-horizon path.
- [ ] Run the full unittest suite and inspect the latest CI logs.

**Completion distinction:**
- A completed rung-step consumes one of the 150 semantic transitions.
- An incomplete attempt is preserved but does not consume the next cycle number.
- A global horizon closure is a separate event and requires global target coverage.
