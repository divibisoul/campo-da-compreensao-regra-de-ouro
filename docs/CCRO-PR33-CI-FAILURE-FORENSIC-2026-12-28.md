# Auditoria das falhas de CI — linhagem PR #33

**Data:** 2026-12-28  
**Escopo:** PR #43, branch `fix/ccro-pr33-organ-source-provenance-20261228`  
**Estado:** `FIXES_APPLIED_CI_RERUN_REQUIRED`

## 1. Execuções observadas

| Run | Commit | Resultado | Evidência |
|---|---|---|---|
| #6 | `47a7c62ac456c78feb95928b2fdcf21aeb7893b0` | `failure` | 258 testes; 41 failures e 26 errors. |
| #11 | `a4046a616b010b7fa70bdc091f81ee9f2f315181` | `failure` | 8 failures; os errors anteriores deixaram de ocorrer. |
| HEAD atual | `8de3fa27ede80e196a420771dd73db7f5f1352f0` | sem run observado | As correções subsequentes ainda precisam de CI. |

Não inferir que o HEAD atual passou. O run #11 foi executado antes das últimas correções de fixtures e source pins.

## 2. Causas e tratamentos

### 2.1. Source pin do inventário — regressão introduzida nesta correção

Ao corrigir `organ_inventory.source_sha` para o blob atual de `manifestations.v6.json`, o arquivo `data/relational-core.v1.json` continuou apontando para o blob anterior de `data/ccro-rule-family-inventory.v1.json`. Isso fez o preflight relacional falhar por `RELATIONAL_CORE_SOURCE_HASH_MISMATCH`.

**Tratamento:** atualizado o source pin do inventário dentro do `relational-core.v1.json`, preservando os eventos anteriores. Os source pins de código/testes também foram atualizados após as alterações locais. Esta falha foi causada pela falta de atualização atômica do grafo de proveniência nesta intervenção; não atribuir ao estado original de PR #33.

### 2.2. Profundidade versus escopo de relação

Duas regras usavam `relation_depth=PAIR_INTERNAL`. `PAIR_INTERNAL` descreve escopo da relação, não um valor permitido de profundidade. O escopo já está registrado na relação referenciada (`REL-VL-001)); a profundidade não tinha avaliação independente.

**Tratamento:** alterado para `relation_depth=UNASSESSED`. Isso preserva o escopo pair-internal e não inventa uma profundidade. Não promove a regra a profundidade local, cruzada ou recursiva.

### 2.3. Retorno incompleto do validador de frutos

Quando o contrato de frutos 360° não era objeto, `_validate_relational_fruit_model` retornava apenas `valid`, `relation_count` e `findings`; `validate_core_model` lia incondicionalmente contadores ausentes, gerando `KeyError: identity_self_relation_count`.

**Tratamento:** o retorno inválido agora mantém o mesmo contrato de campos e usa `None` para contagens não calculáveis. A falha original permanece em `findings`; não é convertida em sucesso nem em zero observado.

### 2.4. Fixture de ciclo reutilizava attempt_id

O teste de persistência criava C002 e C004 copiando o registro de C001, mantendo o mesmo `attempt_id`. O ledger corretamente rejeitava duplicação antes de testar a continuidade de ciclo.

**Tratamento:** C002 e C004 agora recebem attempt IDs próprios, preservando o teste de rejeição de tentativa duplicada e o teste de lacuna de ciclo.

### 2.5. Fixture de relational-core estava desatualizada

A fixture manual `valid_model()` não continha os `fruit_refs`, as seis autorrelações de identidade nem o contrato de frutos 360° exigidos pela evolução do modelo canônico.

**Tratamento:** a fixture passa a carregar `data/relational-core.v1.json` e os testes usam IDs canônicos. Isso reduz duplicação e impede que o teste valide um modelo antigo distinto do artefato governado.

### 2.6. Contagem de fontes e estados dos órgãos

A branch PR #33 tem 27 source refs, não 16. O teste de horizonte também esperava os estados fixos da linhagem PR #40, embora o inventário PR #33 registre recuperação conceitual e cinco camadas preenchidas.

**Tratamento:** atualizadas as contagens e os estados esperados. O motor propaga agora os estados do inventário para os alvos, mantendo `canonicality=BLOCKED_SOURCE` e `cycle_executed=false`.

### 2.7. Persistência de etapa local

Uma expectativa de teste foi alterada inicialmente para `ATTEMPT_ONLY_NOT_COUNTED`, mas o segundo run mostrou que, quando o passo local é válido, a implementação grava `LEDGER_AND_SNAPSHOT` sem marcar o horizonte global como executado.

**Autocorreção:** a expectativa foi restaurada para `LEDGER_AND_SNAPSHOT`. A distinção correta é: snapshot local pode ser persistido; `cycle_executed=false` continua impedindo promoção a fechamento global.

## 3. Estado preservado

Mesmo após as correções:
- 19 órgãos continuam com `cycle_executed=false`;
- `canonicality=BLOCKED_SOURCE`;
- frutos continuam `HYPOTHESIS/NOT_OBSERVED`;
- profundidade de relação permanece `UNASSESSED` onde não foi avaliada;
- nenhum teste é contado como executado até CI fornecer resultado;
- nenhuma alteração foi feita em `main`.

## 4. Próxima verificação obrigatória

Executar novamente a suíte completa no HEAD `8de3fa27...`. Se surgir nova falha, pausar a promoção e auditar o conjunto afetado, incluindo o grafo de source pins e as expectativas dos testes. Só considerar P2 aprovado após:
1. suíte completa verde;
2. smoke test do inventário confirmar 19 órgãos, source provenance `VERIFIED`, canonicality `BLOCKED_SOURCE` e ciclos executados zero;
3. read-back dos source pins;
4. nenhum resultado global ser confundido com execução individual dos 19 órgãos.


## 5. Verificações estáticas após as correções

No HEAD `8de3fa27...`, foram lidos de volta:
- 27/27 `source_refs` do `data/relational-core.v1.json` coincidem com os Git blob SHA-1 atuais;
- `organ_inventory.source_sha` coincide com o blob atual de `data/manifestations.v6.json`;
- os dois campos de profundidade anteriormente inválidos estão em `UNASSESSED`;
- os 19 órgãos continuam com `cycle_executed=false` e `canonicality=BLOCKED_SOURCE`.

Essas verificações são leitura estática de proveniência/estrutura. **Não substituem a suíte de testes nem o smoke test do workflow.** O commit documental `7c64077...` não altera os arquivos fonte referenciados; ainda assim, o HEAD atual precisa de uma execução de CI.


## 6. Resultado final observado nesta rodada

O run #30 (`52373196421`), executado no HEAD `3e23e9699673efd3513f42f5617367cc59460b2c`, concluiu `success`:
- 258 testes executados, sem failures/errors;
- smoke test de proveniência aprovado;
- 19 órgãos identificados;
- `source_provenance_state=VERIFIED`;
- `semantic_review_state=ALL_19_FUNCTIONALLY_RECOVERED_AND_EXPLAINED; CYCLE_NOT_EXECUTED`;
- `five_layers_state=P1_CONCEPTUALLY_POPULATED_FOR_ALL_19_RUNTIME_VERIFICATION_PENDING`;
- `cycle_executed_count=0`;
- `canonicality=BLOCKED_SOURCE`.

**Conclusão:** a correção de proveniência, propagação de estado e contratos testados está validada neste commit. A validação não promove os órgãos a runtime, não remove bloqueios de fonte e não prova execução semântica individual.
