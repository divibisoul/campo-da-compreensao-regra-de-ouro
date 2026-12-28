# Crosswalk U2→U3 dos 19 órgãos CC–RO

**Data:** 2026-12-28  
**Estado:** `PARTIAL_IMPLEMENTATION_CROSSWALK; RUNTIME_PROMOTION_BLOCKED`  
**Base do crosswalk:** PR #40, HEAD `5cad6c2ed1638227e4b19450d7820a35e4b9b48a`. **Atualização P3:** PR #45, HEAD `ce1d0ff5c94182783ff97d81a417ec4b3c9e7d38`.  
**Correção isolada em andamento:** PR #43, branch `fix/ccro-pr33-organ-source-provenance-20261228`.

## 1. Escopo e critério

Este documento não atribui equivalência entre nome de órgão e módulo apenas por semelhança lexical. A associação abaixo é uma **hipótese de superfície de suporte**, sustentada por função, entradas, saídas, verificações e testes inspecionados.

Estados:
- `PARTIAL`: existe mecanismo genérico que sustenta parte da função, sem implementação 1:1 do órgão.
- `GAP`: não foi encontrado mecanismo específico no escopo de código/testes examinado.
- `PARTIAL_RISK_ONLY`: existe campo de risco relacionado, mas não o mecanismo de correção pretendido.
- Nenhum órgão foi classificado como `IMPLEMENTED_AND_VALIDATED`.

O inventário contém 19 identidades e definições curtas. O motor as inclui no horizonte como alvos `ccro_organ`, mas não possui 19 handlers independentes nem prova de execução individual.

## 2. Evidência tecnológica comum

### 2.1. Motor e horizonte

Em `src/ccro_cycle/engine_v2.py`:
- `audit_organ_inventory` (linhas 107–162) exige 19 identidades únicas, valida o Git blob SHA-1 da fonte e retorna `cycle_executed_count=0` e `canonicality=BLOCKED_SOURCE`.
- `build_global_reapplication_targets` (164–260) insere os 19 órgãos, três portões e oito slots de estado no horizonte; isso comprova inventário/alvos, não execução de cada órgão.
- `route_for_finding` (262–307) deriva rotas alternativas a partir de findings.
- `validate_cycle_artifacts` (375–449 na branch P3) verifica consentimento, evidências, quantidades de artefatos, critérios U1 e precedência dos três portões; a validação material de cada critério ainda depende do piloto.
- `cycle` (383–518) audita a fonte, gera rotas/regras alternativas e enfileira reaplicação global; o estado pendente não equivale a executar todos os alvos.

Em `src/ccro_cycle/horizon.py`:
- `validate_target_completion` e `validate_horizon_completion` (253–451) validam resultados e cobertura.
- `apply_horizon_cycle` (883–1182) aplica um ciclo ao horizonte fornecido.
- `apply_ladder_step_cycle` (1183–1516) permite um passo local, sem declarar fechamento global.
- `persist_horizon_cycle` (1563–1785) registra tentativas de forma append-only; persistir tentativa não significa completar o ciclo semântico.

### 2.2. Evidência, estados e proveniência

- `src/ccro_cycle/question_preflight.py:25+`: só permite perguntar após auditoria de contexto, distingue fontes verificadas/não disponíveis e exige evidência para resposta recuperada.
- `src/ccro_cycle/relational_core.py:114–175`: valida transições adjacentes e reabertura com razão/proveniência.
- `src/ccro_cycle/relational_core.py:451–903`: valida genealogia recursiva dos fundamentos, quatro camadas F→P→L→R, relações e bloqueios explícitos.
- `src/ccro_cycle/manifestation.py:122–149, 274–482, 624–801`: valida cadeia hash, artefato, evidência, testes, runtime e estado mais forte permitido; o contrato de histórico exige SARA como owner, mas declara `durability_state=NOT_INTEGRATED/NOT_CONFIGURED`.
- `src/ccro_cycle/field_expansion.py`: valida revisão de objeto, observador, relação, regra e campo, três lentes triúnas, controles preventivos, frutos, limites e risco de falso positivo; valida registro fornecido, não executa descoberta externa.
- `src/ccro_cycle/memory_reintegration.py`: valida reintegração e responsabilidades, mas declara expressamente que não busca histórico, arquivos, repositórios ou memória externa.
- `src/ccro_cycle/rung_ladder.py:87–420`: cria a primeira etapa conhecida, acrescenta degraus e camadas sem apagar o histórico; não implementa persistência própria.

### 2.3. Testes existentes no HEAD examinado

| Arquivo | Testes encontrados | O que sustentam |
|---|---:|---|
| `tests/test_engine_v2.py` | 7 | SHA de evidência, rota alternativa, inventário global, 19 órgãos como alvos e 30 modos. |
| `tests/test_question_preflight.py` | 13 | Auditoria de contexto antes de perguntar, evidência e uma pergunta essencial. |
| `tests/test_relational_core.py` | 49 | Três núcleos duais, quatro modos recursivos, estados, frutos, regras e proveniência. |
| `tests/test_generative_genealogy.py` | 36 | Genealogia, autoaplicação, mecanismos recursivos, estados e bloqueios de fundamento. |
| `tests/test_manifestation_capability.py` | 41 | Evidência, cadeia hash, CAS, testes, runtime e limite de persistência SARA. |
| `tests/test_horizon_semantic_cycles.py` | 41 | Ciclos globais/locais, cobertura, reabertura, persistência de tentativas e preflight. |
| `tests/test_field_expansion.py` | 4 | Revisão de campo, três lentes, diversidade e risco de falso positivo. |
| `tests/test_memory_reintegration.py` | 8 | Recuperação, desconhecidos preservados, fontes verificadas e responsabilidades. |
| `tests/test_rung_ladder.py` | 7 | Primeiro degrau, acréscimo, revisita e progressão cumulativa. |

Esses testes são de componentes genéricos. O teste do inventário confirma que os 19 IDs estão presentes entre os alvos; não executa 19 implementações específicas.

## 3. Matriz dos 19 órgãos

| ID | Órgão e função recebida | Superfície de suporte observada | Estado U3 e lacuna |
|---|---|---|---|
| RO-ORG-01 | **Discriminador** — distingue tipo de pedido. | `question_preflight.evaluate_question_preflight`; inventário/roteamento do `engine_v2`. | `PARTIAL`: preflight decide se reutiliza contexto ou pergunta; não há classificador geral de tipos de pedido identificado nem handler próprio do órgão. |
| RO-ORG-02 | **Consentimento** — delimita escopo autorizado. | `engine_v2.validate_cycle_artifacts` verifica `authorization.consented`, `scope_authorized` e evidências. | `PARTIAL`: verificação existe no ciclo; não foi encontrado teste dedicado de consentimento positivo/negativo no conjunto examinado nem owner específico do órgão. |
| RO-ORG-03 | **Limite visível** — explicita fronteira legítima. | `validate_cycle_artifacts`, `question_preflight`, preflight relacional do horizonte. | `PARTIAL`: bloqueios e limites de fonte são representados; não existe contrato 1:1 que descreva a fronteira de cada órgão e sua reabertura. |
| RO-ORG-04 | **Veredito provisório** — mantém abertura à revisão. | `relational_core.validate_knowledge_state_transition/reopening`; `manifestation.assess_manifestation`. | `PARTIAL`: transição e reabertura têm evidência; o estado do órgão não é governado por um handler individual. |
| RO-ORG-05 | **Aposentadoria** — ciclo de vida. | Nenhum mecanismo de aposentadoria de órgão foi localizado nos módulos examinados. | `GAP`: faltam estados de ciclo de vida, condições de aposentadoria, retenção, sucessão, reversão e testes. |
| RO-ORG-06 | **Registro de presença** — prova de que a verificação ocorreu. | `manifestation.append_manifestation_event`; cadeia hash e evidências; ledger do horizonte. | `PARTIAL`: há registro append-only e CAS; presença só é sustentada por evidência vinculada. Persistência durável via SARA ainda não integrada. |
| RO-ORG-07 | **Ordem de portão** — garante precedência lógica dos três portões. | `engine_v2.validate_cycle_artifacts` (linhas 375–449) valida sequência, identidade, pergunta, critérios U1, índice e IDs dos resultados; `engine-config.v1.json`; testes `test_engine_v2.py` (linhas 87–116); CI PR #45 run #41. | `PARTIAL_STRONG`: a ordem e o contrato são executáveis e testados; ainda falta piloto semântico com logs append-only, atualização de maturação e reabertura demonstrada. O validador comprova contrato/evidência, não o cumprimento material de cada critério em operação. |
| RO-ORG-08 | **Forma da recusa** — recusa com critério. | `engine_v2.route_for_finding` cria rota alternativa e regra contextual; `cycle` persiste artefatos da rota. | `PARTIAL`: existe rota técnica para finding; não há camada de apresentação/justificativa de recusa por órgão nem comprovação de uso externo. |
| RO-ORG-09 | **Silêncio honesto** — zero achados como resultado válido. | `question_preflight` distingue fonte não disponível de fonte verificada; inventário registra findings e lacunas. | `PARTIAL`: ausência de evidência não é tratada como busca concluída; falta teste explícito que valide “zero achados após cobertura completa” como resultado distinto de “nenhuma busca executada”. |
| RO-ORG-10 | **Meta-portão** — revisa os próprios critérios. | `field_expansion.validate_field_expansion_review`; `relational_core` valida genealogia recursiva e autoaplicação de mecanismos. | `PARTIAL`: revisão do objeto/observador/relação/regra/campo e três lentes existe; não há amarração específica ao ciclo de revisão dos 19 órgãos. |
| RO-ORG-11 | **Quarentena** — preserva sem descartar. | Estados `BLOCKED`, findings e rotas alternativas oferecem isolamento parcial. | `GAP`: não foi encontrado subsistema explícito de quarentena com armazenamento isolado, política de acesso, prazo, critérios de saída e retorno controlado. |
| RO-ORG-12 | **Falso positivo com reparo** — corrige classificação. | `field_expansion` exige registrar `false_positive_risk`; `route_for_finding` trata findings. | `PARTIAL_RISK_ONLY`: registrar risco não implementa detecção, apelação, reversão de classificação, reparo e teste de falso positivo. |
| RO-ORG-13 | **Auto-check do caçador** — audita o auditor. | `audit_organ_inventory`, `question_preflight` e `field_expansion` incluem verificações sobre fonte/observador/campo. | `PARTIAL`: há autocontrole de fonte e observador; faltam auditoria explícita de viés de seleção, cobertura do próprio auditor, conflito de interesse e prova de independência. |
| RO-ORG-14 | **Assinatura com aposentadoria** — origem e ciclo de vida. | `manifestation` usa SHA-256, Git blob SHA-1, source commit e cadeia hash. | `PARTIAL`: integridade de conteúdo e proveniência não equivalem a assinatura criptográfica de identidade nem cobrem aposentadoria/ciclo de vida. |
| RO-ORG-15 | **Resposta proporcional** — pondera custo/risco. | `field_expansion` exige ameaça, risco de falso positivo, diversidade e recuperação; `horizon` exige revisão 3D/temporal. | `PARTIAL`: há dimensões qualitativas; não foi encontrada regra de decisão custo/risco, limiar, escala ou teste de proporcionalidade da resposta. |
| RO-ORG-16 | **Detecção reensaiável** — reabre com nova evidência. | `horizon.apply_ladder_step_cycle`; `rung_ladder.enrich_rung`; reabertura de estado no `relational_core`. | `PARTIAL`: revisita cumulativa e reabertura com proveniência existem; falta detector específico que gere novo ensaio a partir de mudança de evidência para cada órgão. |
| RO-ORG-17 | **Tom provisório** — explicita incerteza. | Máquina de sete estados de conhecimento em `relational_core`; oito claim states e contrato de quatro eixos em `manifestations.v6`. | `PARTIAL`: a máquina de sete estados é distinta dos oito claim states. O manifesto contém uma variante 6/1/1, não canônica do usuário; 4/2/2 foi proposta anterior do assistente, não correção do usuário. Nenhuma distribuição é canonizada. `BLOQUEADO` é não terminal; `NEGADO` é decisão explícita. |
| RO-ORG-18 | **Anti-fabricação** — exige evidência. | `engine_v2.verify_evidence_refs`, verificadores de artefato/teste/runtime em `manifestation`, proveniência Git blob no `relational_core`. | `PARTIAL_STRONG_GENERIC`: controles genéricos robustos existem; falta ligar critérios e resultados específicos ao órgão e a cada uma das cinco camadas por órgão. |
| RO-ORG-19 | **Correção gravada** — prova de persistência. | `manifestation.append_manifestation_event`; `horizon.persist_horizon_cycle`; ledgers append-only. | `PARTIAL`: tentativas/eventos são registráveis; SARA permanece owner declarado sem integração/durabilidade comprovada. Persistir uma tentativa não prova ciclo completo nem fruto. |

## 4. Divergências de dados encontradas durante o crosswalk

### 4.1. SHA de origem em PR #33

Na branch PR #33:
- `data/manifestations.v6.json` tem blob SHA `eb5464a0b065e638b3bd07cfa95078e0fd9ef701`;
- `data/ccro-rule-family-inventory.v1.json` declarava `9a1d1f28bfb2f82133d682c117eee9dc1919c768`;
- o arquivo apontado existe; o ponteiro não correspondia ao blob atual.

O código compara Git blob SHA-1. A expectativa antiga de `MISSING` em `tests/test_engine_v2.py` não correspondia ao estado do repositório. A correção está isolada no PR #43; a branch original PR #33 permanece preservada.

### 4.2. Estado conceitual dos órgãos não propagado

Na implementação PR #40, `build_global_reapplication_targets` gravava valores fixos:
- `RECEIVED_NOT_SEMANTICALLY_REVIEWED`;
- `CONTENT_PENDING_FOR_ALL_19`.

Isso coincide com PR #40, mas não com a reconstrução conceitual PR #33, que declara:
- `ALL_19_FUNCTIONALLY_RECOVERED_AND_EXPLAINED; CYCLE_NOT_EXECUTED`;
- `P1_CONCEPTUALLY_POPULATED_FOR_ALL_19_RUNTIME_VERIFICATION_PENDING`.

A correção isolada do PR #43 faz o horizonte propagar os valores de `audit_organ_inventory`, mantendo `canonicality=BLOCKED_SOURCE` e `cycle_executed=false`. Assim, reconhece a evolução conceitual sem promover os órgãos a runtime ou canonicidade.

### 4.3. Cinco camadas e 19 órgãos

`validate_cycle_artifacts` exige cinco registros `p1_layers` por ciclo. Isso não prova uma matriz de cinco camadas para cada um dos 19 órgãos. A representação 19×5 precisa de identidade, proveniência, estado e validação por órgão; a lista global de cinco itens não substitui esse crosswalk.

## 5. Estruturas que não devem ser confundidas

1. **30 alvos não são 30 mecanismos executados.** O teste confirma 19 órgãos + 3 portões + 8 slots como alvos do horizonte.
2. **Oito claim-state slots não são a máquina de sete estados de conhecimento.** A máquina de sete estados possui transições adjacentes e requisitos de evidência; os oito slots são outra estrutura.
3. **A ordem dos portões agora é validada; o resultado semântico ainda não é completo.** PR #45 impõe GATE-1→GATE-2→GATE-3, identidade, pergunta e critérios U1, além da ordem dos IDs em `gate_results`; ainda é necessário provar em piloto que cada critério foi materialmente avaliado com evidência.
4. **Hash não é assinatura.** SHA-256/Git blob SHA-1 protegem integridade de conteúdo; não provam identidade/autoria criptográfica.
5. **Registro append-only não é persistência durável SARA.** O contrato declara explicitamente `NOT_INTEGRATED/NOT_CONFIGURED`.
6. **Contrato conceitual não é operação.** `memory_reintegration` e `field_expansion` validam registros fornecidos; não fazem busca externa ou descoberta autônoma.
7. **Fila global não é execução global.** O motor pode criar 403/404 alvos e rotas; os alvos permanecem pendentes sem resultados individuais válidos.

## 6. Resultado P2

- Identidades: 19/19 localizadas no inventário.
- Inclusão no horizonte: 19/19 como alvos genéricos.
- Handlers específicos por órgão: 0 demonstrados no código examinado.
- Órgãos com mecanismo genérico parcial: 16.
- Órgãos com lacuna direta no escopo examinado: 2 (Aposentadoria, Quarentena).
- Órgão com somente campo de risco, sem reparo operacional: 1 (Falso positivo com reparo).
- Execuções/ciclos semânticos individuais comprovados: 0.
- Owners específicos por órgão: não declarados nos artefatos examinados.
- Crosswalk de cinco camadas por órgão para código/teste/owner: ainda incompleto.

**Estado do gate P2:** `PARTIAL`. O inventário e as superfícies genéricas foram mapeados; não há base para afirmar que os 19 órgãos estejam implementados. O próximo passo de implementação deve priorizar os três gaps diretos (RO-ORG-05, 11, 12), formalizar o contrato de precedência dos portões e ligar cada órgão às suas cinco camadas, owners, entradas, saídas, dependências, modos de falha e testes.

## 7. Condições de reabertura

Reabrir o crosswalk se:
- surgir handler específico ou novo contrato de órgão;
- houver mudança em qualquer SHA de fonte/código/teste;
- CI revelar falha ou regressão;
- forem recuperadas fontes U1 que alterem uma função;
- SARA demonstrar persistência real;
- um órgão for executado individualmente com evidência e frutos observados.

A atualização deve ser append-only, preservar a classificação anterior e registrar a razão da mudança.


## 8. Validação de correções em PR #43

A primeira validação da branch de correção PR #43 encontrou falhas adicionais e foi usada para reabrir o diagnóstico, não para declarar sucesso:

| Run | HEAD | Resultado |
|---|---|---|
| #6 | `47a7c62...` | 258 testes; 41 failures e 26 errors. |
| #11 | `a4046a6...` | 8 failures; zero errors. |
| HEAD atual | `7c64077...` | sem execução de CI observada. |

A auditoria identificou:
- o primeiro source pin inconsistente de `relational-core` foi introduzido nesta intervenção ao atualizar o inventário sem atualizar simultaneamente o source ref dependente; o pin foi corrigido;
- `PAIR_INTERNAL` é escopo, não profundidade; os dois valores foram alterados para `UNASSESSED`, sem inferir profundidade;
- o validador de frutos retornava estrutura incompleta para contrato ausente e gerava `KeyError`; agora mantém o contrato de retorno com contagens `None` e findings;
- fixtures de teste estavam defasadas em relação ao modelo canônico, contagem de fontes e estados da branch;
- tentativa local de escada persiste como `LEDGER_AND_SNAPSHOT` quando o passo local é válido, sem promover `cycle_executed` global.

As correções estão no PR #43, ainda Draft. O último HEAD não tem CI observado. Portanto, **P2 continua parcial e bloqueado para promoção** até suíte completa verde e smoke test de proveniência aprovado.


### 8.1. Read-back estático da branch de correção

No PR #43, HEAD `8de3fa27...`:
- 27/27 source refs do modelo relacional coincidem com os Git blob SHA-1 atuais;
- o SHA do inventário coincide com o blob do manifesto v6;
- os dois valores de `relation_depth` sem avaliação foram preservados como `UNASSESSED`;
- o inventário mantém 19 órgãos, `cycle_executed_count=0` e `canonicality=BLOCKED_SOURCE`.

A suíte executada no HEAD anterior `a4046a6...` ainda apresentou 8 failures. As correções correspondentes foram aplicadas depois dessa execução. Não há CI observado para o HEAD atual `539bca31...`; por isso, o resultado estático não autoriza promover P2 a PASS.


### 8.2. Nova rodada de CI e autocorreção

O run #24 no commit `539bca31...` executou 258 testes e terminou com **2 errors, zero failures**:
- um valor de `faith_ref` malformado era inserido em um set antes da validação de tipo, causando `TypeError: unhashable type: 'dict'`;
- um teste ainda procurava o ID legado `R-CCxCC`, enquanto o modelo canônico usa `REL-CCxCC-001`.

Tratamento aplicado no HEAD `3e23e969...`:
- o conjunto de faith refs agora inclui apenas valores string; a entrada malformada continua produzindo finding, sem exceção;
- o teste usa o ID canônico;
- os source pins do código e do teste foram atualizados no modelo relacional.

O run #30 foi solicitado para o HEAD `3e23e969...` e está pendente. Até seu resultado, P2 permanece `PARTIAL`.


### 8.3. Resultado do run #30

O run #30 (`52373196421`) concluiu `success` no commit de código/testes `3e23e969...`:
- 258 testes sem failures/errors;
- smoke test confirmou 19 órgãos;
- proveniência `VERIFIED`;
- estado conceitual e cinco camadas PR #33 preservados;
- `cycle_executed_count=0`;
- `canonicality=BLOCKED_SOURCE`.

O HEAD atual do PR #43 (`63fccfad...`) acrescenta somente o relatório documental do resultado; o código/testes validados permanecem os do commit `3e23e969...`.

**P2 de auditoria/crosswalk:** concluído como diagnóstico de cobertura e lacunas. **P2 de implementação operacional:** não concluído; permanecem 0 handlers específicos demonstrados e 0 ciclos semânticos individuais. Não promover os 19 órgãos a implementados.


## 9. Atualização P3 e seleção do piloto P4

### 9.1. Resultado P3 que altera o crosswalk

No PR #45, commit de código/testes `fc244cce...`, o run #41 aprovou:
- 246 testes;
- wheel build;
- smoke test de 30 alvos (19 órgãos + 3 portões + 8 claim states);
- sequência GATE-1→GATE-2→GATE-3;
- proveniência VERIFIED;
- ciclos executados 0 e canonicidade dos órgãos BLOCKED_SOURCE.

A ordem dos portões deixou de ser apenas uma superfície parcial: agora existe validação de identidade, pergunta, critérios, índice e ordem dos resultados. Isso melhora RO-ORG-07, mas não comprova a execução semântica dos 19 órgãos.

### 9.2. Crosswalk funcional detalhado de RO-ORG-07

**Identidade:** `RO-ORG-07 — Ordem de portão`.

**Função:** impedir salto ou inversão entre GATE-1, GATE-2 e GATE-3.

**Entradas:**
- `data/engine-config.v1.json:gate_criteria` — três contratos, perguntas, critérios e índices;
- `cycle_input.gate_results` — três resultados com `gate_id`, `status` e `evidence_refs`;
- evidências locais verificáveis por caminho e SHA-256;
- `data/manifestations.v6.json:gate_nonterminal_semantics` — rotas de falha e cláusulas `never`.

**Operações:** compara IDs com `EXPECTED_GATE_SEQUENCE`; verifica nome, pergunta, critérios e `sequence_index`; rejeita resultado sem ID, invertido ou com salto; mantém as verificações de status e evidência.

**Saídas:** findings `GATE_CRITERIA_MISSING`, `GATE_CRITERIA_ORDER_INVALID`, `GATE_CRITERIA_INCOMPLETE`, `GATE_CRITERIA_CONTENT_INVALID` e `GATE_RESULT_ORDER_INVALID`, ou ausência desses findings no contrato avaliado.

**Relações:** RO-ORG-07 governa a precedência entre GATE-1 (origem/evidência), GATE-2 (limites/cobertura/riscos/duplicações/conflitos) e GATE-3 (identidade/finalidade/testes/aposentadoria). A relação é ordenada; não é equivalência entre portões.

**Autorização:** o ciclo geral continua verificando `authorization.consented` e `scope_authorized`; o piloto não executará efeitos externos.

**Dependências:** `engine-config.v1.json`, `manifestations.v6.json`, `engine_v2.py`, `tests/test_engine_v2.py`, modelo relacional e referências de evidência.

**Efeitos:** bloqueia configuração ou resultados fora da sequência; permite que a avaliação do contrato prossiga quando a ordem e as evidências passam.

**Falhas e recuperação:** registrar E*, criar/reutilizar RG alternativa, corrigir a entrada/configuração, reaplicar o escopo e reavaliar o portão. A falha não autoriza pular o portão.

**Proveniência U1/U2/U3:**
- U1: mensagens do usuário em 2026-12-28T18:10:16Z e 2026-12-28T18:29:53Z definem portões, ordem e critérios.
- U2: `data/engine-config.v1.json`, `data/manifestations.v6.json` e este crosswalk.
- U3: `src/ccro_cycle/engine_v2.py`, `tests/test_engine_v2.py`, commit `fc244cce...`, run #41 `52375776694`.

**Owner:** atribuições federadas DG↔N01–N07/SARA/CCRO permanecem `PENDING`; nenhum owner permanente é atribuído por este crosswalk.

**Limites:** o contrato validado ainda não prova operação externa, persistência SARA ou execução semântica individual dos 19 órgãos.

### 9.3. Alvo P4 selecionado a partir do crosswalk

**Seleção:** `RO-ORG-07` + `GATE-1` + `GATE-2` + `GATE-3` — quatro alvos.

**Justificativa:** é o menor conjunto que possui ligação explícita entre função do órgão, três portões ordenados, critérios U1 recuperados, configuração U2, implementação/testes U3 e CI aprovado. Os três portões constituem a relação funcional do órgão; testar somente um portão não provaria a precedência completa.

**Escopo permitido:** observar entrada, assimilação, relações, resultado, proveniência e reabertura; gravar logs append-only e estados de maturação; manter o horizonte global e os demais 26 modos sem execução.

**Critérios de aceitação P4:** logs append-only verificáveis; transições de maturação justificadas por evidência; `reopen_trigger` com razão e proveniência; pelo menos dois universos U1/U2/U3 sustentando qualquer promoção a REAL; nenhuma alegação de execução dos 19 órgãos.

**Estado:** `PILOT_EXECUTED_IN_CI; REOPENED_TO_INVESTIGATED`. Run #10 (`52378454384`) passou com 248 testes, 4 alvos, 3 portões PASS, Gate 1 com 3/3 universos, ledger de 7 eventos e reabertura validada. Artefato `18083459859`. A seleção é derivada do crosswalk, não uma escolha prévia atribuída ao usuário. Atribuições de owner federado permanecem pendentes.


### 9.4. Resultado do piloto P4

O run #10 do PR #46 demonstrou o ciclo limitado de RO-ORG-07:
- entrada e assimilação das evidências U1/U2/U3;
- relações RO-ORG-07→GATE-1/2/3 e precedência entre portões;
- resultados PASS dos três contratos;
- ledger append-only com sete eventos e hash final registrado no relatório P4;
- maturação TESTED e reabertura validada para INVESTIGATED;
- 384 alvos inventariados, quatro selecionados, zero execução global e zero execução dos 19 órgãos.

A capacidade operacional permanece BLOQUEADO. O piloto comprova a execução do contrato no CI, não runtime federado nem persistência SARA. P5 não começa antes da revisão da reabertura e da resolução dos owners/durabilidade.
