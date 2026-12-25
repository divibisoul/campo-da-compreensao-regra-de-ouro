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

