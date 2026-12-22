# Evidência durável — CI v0.6.0 / horizonte 002

- PR: #1 — Integrar Shiva–Shakti, Tridevi clássica e horizonte CC–RO v0.6.0.
- Workflow: CCRO Cycle Engine Tests.
- Run: 51145027117.
- Job: 157950373614 (test-engine).
- Resultado: success.
- Commit testado no PR: bd2b72ff9e07f1e6646bb7b75e551848e5183463.
- Merge commit: e2a4042dea261ef6ae151c89391a882fa00ee1cb.
- Engine/package: v0.6.0.
- Testes executados: 18.
- Testes aprovados: 18.
- Findings do preflight RG-109: 19.
- Rotas alternativas e cartões RGA: 19.
- Horizonte: HORIZON-CCRO-2026-12-22-002.
- Alvos: 364 únicos, sendo 345 base + 19 regras alternativas.
- Categorias: 38.
- Verificação do workflow: os IDs e tipos do manifesto durável coincidem com os gerados pelo motor.
- Todos os 364 itens continuam `cycle_executed=false`.
- `semantic_execution=false`.
- Artifact ID: 17581574622.
- SHA-256: b801c32ef29c755593666b1cded462f95d40cdb46ccc7e2fdac6a0dc0281a854.
- Criado: 2026-12-22T19:09:09Z.
- Expira: 2027-03-22T19:08:57Z.

## Lista dos 18 testes

1. test_blocked_rule_never_executes
2. test_cycle_blocks_when_canonical_definitions_missing
3. test_reconciles_127_ids_six_blocked_121_candidates
4. test_blockage_transmutes_and_queues_full_scope
5. test_counts_in_current_corpus_with_legacy_v1_auditor
6. test_missing_historical_rule_activates_alternative_route
7. test_target_scope_contains_all_known_elements_and_undefined_slots
8. test_evidence_requires_real_file_and_matching_sha256
9. test_global_scope_contains_full_known_manifest_and_placeholder_slots
10. test_missing_original_rule_uses_contextual_alternative_without_claiming_source_recovery
11. test_rg109_finding_creates_nonterminal_global_reapplication
12. test_rg_inventory_and_alternative_routes
13. test_completion_cannot_pass_without_cc_ro_and_horizon_evidence
14. test_completion_requires_both_skills_reciprocal_scope_and_releveling
15. test_queue_creates_one_record_per_target_in_one_shared_horizon
16. test_queue_refuses_cycle_and_reapplication_mismatch
17. test_whole_horizon_completes_only_when_every_item_passes_full_ccro_gate
18. test_whole_horizon_stays_pending_until_every_target_completes

Esta evidência comprova validação de software, contratos e manifesto. Não comprova execução semântica individual CC–RO dos 364 alvos.
