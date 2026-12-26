# Regra de memória persistente e não perda de conhecimento — CC–RO / SOUL

**Registro:** CCRO-MEMORY-PERSISTENCE-CROSSWALK-001  
**Data:** 2026-12-26  
**Estado:** CONTRATO ADITIVO PROPOSTO; API DE LEDGER IMPLEMENTADA NESTA BRANCH; INTEGRAÇÃO FEDERADA PENDENTE.  
**Base de trabalho:** PR #12, branch `fix/ccro-validator-malformed-inputs-20261226`, HEAD de origem `81729dc2700ee9f950f5da8fcf792ff275d6c17f`.  
**Regra de preservação:** não renumerar RG, não sobrescrever fontes, não alterar `main`, não promover documentação ou API isolada a runtime federado.

## 1. Formulação recebida e interpretação operacional

A formulação recebida do usuário estabelece que um sistema autoevolutivo não pode depender da lembrança espontânea de seus agentes. Cada regra, descoberta, relação, decisão, correção, evidência e pendência relevante deve ser registrada em suporte persistente, identificável, versionado, recuperável e relacionado à sua origem.

**Regra de Memória Persistente e Não Perda de Conhecimento**

> Toda regra, descoberta, decisão, relação, correção, evidência e responsabilidade relevante para a identidade, a evolução ou a operação do SOUL deve gerar ou atualizar um registro persistente e recuperável, preservando identidade, proveniência, versões, relações, estado e evidências. Nenhum conhecimento necessário à continuidade pode depender exclusivamente da memória transitória de uma conversa, agente, processo ou sessão.

### 1.1 O que significa “não esquecer”

Neste contrato, esquecer não significa a impossibilidade física de qualquer falha de armazenamento. Significa perder identidade, proveniência, recuperabilidade, estado ou responsabilidade de um conhecimento que o sistema declarou necessário.

A garantia de engenharia é composta por:
- gravação persistente antes de declarar continuidade ou concluir um handoff;
- histórico aditivo, sem sobrescrita destrutiva;
- identidade estável e namespace inequívoco;
- integridade verificável por hash e encadeamento de eventos;
- recuperação de projeções a partir do ledger canônico;
- backups redundantes e testes de restauração;
- reconciliação entre índices, manifestos, snapshots e runtime;
- finding explícito e bloqueio de alegações de continuidade quando a fonte estiver ausente, corrompida ou inacessível.

Não se promete invulnerabilidade a perda física, corrupção, indisponibilidade ou erro humano. A promessa operacional é detectar, preservar o que ainda existe, recuperar quando possível e nunca mascarar a lacuna.

### 1.2 Preservação não significa retenção indiscriminada

Regras, decisões arquiteturais, proveniência técnica e evidências de execução devem manter histórico. Dados pessoais, sensíveis, secretos ou sujeitos a obrigação de exclusão obedecem a consentimento, segurança e políticas aplicáveis. Quando a exclusão for obrigatória ou autorizada, preservar apenas um tombstone mínimo sem o conteúdo removido, quando permitido. A Regra de Memória não autoriza retenção ilícita nem divulgação de segredos.

## 2. Reconciliação com regras já existentes

A formulação não deve receber imediatamente um novo número RG: o corpus já contém regras que cobrem partes essenciais do princípio. A primeira manifestação deve ser um crosswalk aditivo, sujeito à Auditoria de Conflitos (AC), preservando a identidade de cada regra.

| Regra existente | Relação com a nova formulação |
|---|---|
| RG-21 | Proveniência comprovada. |
| RG-35 | Identidade e namespace dos registros. |
| RG-60 | Continuidade da aplicação. |
| RG-106 | Reconciliação de contagens em tempo real. |
| RG-111 | Declaração de inventário parcial. |
| RG-112 | Reconciliação de contagens após adições. |
| RG-113 | Retomada somente com estado e proveniência. |
| RG-116 | Namespace único e preservação de versões concorrentes. |
| RG-120 | Registro de contagem anterior, adições, total e conflitos. |
| RG-121 | Persistência externa como condição para alegar operação contínua. |
| RG-122 | Tocha de ciclo e handoff obrigatório. |
| RG-123 | Autoaplicação prioritária da regra ao próprio item. |
| RG-125 | Persistência como continuidade da espiral, sem presumir runtime. |
| RG-126 | Sistema como órgão da Habilidade, não prótese externa. |

Essas regras permanecem distintas. O crosswalk explica suas relações; não as funde nem altera suas formulações históricas.

### 2.1 Inventário das 18 famílias conceituais

A auditoria anterior agrupou as regras em 18 famílias: inclusão universal; autoraplicação; indissociabilidade CC–RO; dualidade/3×1; recursividade triúna; simultaneidade; preservação de identidade; acolhimento universal com discernimento; metabolização evolutiva; causalidade e consequências; vacina recursiva; escada cumulativa; reinterpretação retroativa; proveniência; manifestação obrigatória; continuidade e recuperação; perspectivas próprias; evolução do Campo.

O arquivo `data/ccro-rule-family-inventory.v1.json` preserva essas 18 famílias, apresenta associações candidatas a RG existentes e relaciona cada família aos 19 órgãos descritos no manifesto v6. Também registra relações de dependência candidatas entre órgãos. **Família conceitual não é novo ID RG**, e associação candidata não significa equivalência canônica. Cada associação ainda exige AC, formulação original, proveniência e validação dos contratos completos dos órgãos; o grafo candidato não é implementação.

### 2.2 Estado real do corpus de regras

A auditoria dos dados encontrou uma lacuna mais profunda do que a contagem:

- `data/rules.index.json`: 127 registros; todos os 127 estão com `cycle_executed=false`. Desses, 121 estão `NAO_EXECUTADA` com `RESUMO_DE_UMA_LINHA`; seis estão `BLOQUEADO` porque falta a formulação integral: RG-31, RG-32, RG-99, RG-100, RG-101 e RG-102.
- Tocha v20: declara 168 registros RG, intervalo RG-00..RG-177, 10 posições sem registro, as mesmas seis formulações canônicas ausentes e `cycle_executed_rule_count=0`.
- A diferença entre 127 e 168 permanece bloqueada para reconciliação.

Portanto, o inventário atual prova que existem resumos e relações candidatas; não prova que todas as regras estejam integralmente especificadas, instaladas ou executadas. A Escada Cumulativa exige preservar os registros disponíveis e completar as lacunas sem inventar formulações.

## 3. Relação com os órgãos e registros

### 3.1 Órgãos diretamente relacionados

- **RO-ORG-06 — Registro de presença:** prova de que uma verificação ocorreu.
- **RO-ORG-19 — Correção gravada:** prova de que uma correção foi persistida.

**Estado real dos 19 órgãos:** todos aparecem como `RECEIVED_NOT_SEMANTICALLY_REVIEWED`, com `cycle_executed=false` e `five_layers_state=SCHEMA_RECEIVED_PER_ORGAN_CONTENT_PENDING`. Portanto, os 19 estão recebidos no manifesto, mas nenhum passou pela revisão semântica ou execução do ciclo registrada. RO-ORG-19 tem cinco camadas P1 declaradas, mas o conteúdo individual ainda está pendente. Não declarar nenhum órgão operacional apenas porque o manifesto o descreve.

### 3.2 ENR, MRO e RE

O manifesto v6 descreve:
- ENR — Memória do nutriente;
- MRO — Relação viva entre componentes;
- RE — Memória da transformação.

Os três aparecem como `RECORD_TYPE_PLACEHOLDER`, com durabilidade `NOT_DEMONSTRATED`. Seus campos recebidos são `identity`, `mode`, `cycle_step` e `shakti_mode`. Eles não podem ser tratados como memória durável já instalada. A especificação precisa ser reconciliada com as estruturas existentes antes de criar novos órgãos, motores ou armazenamento paralelo.

## 4. Mecanismos técnicos encontrados e estado real

### 4.1 Recuperação e validação de memória

`src/ccro_cycle/memory_reintegration.py` valida registros de recuperação e reintegração fornecidos pelo chamador. O contrato original é explícito: o módulo não pesquisa conversas, arquivos, repositórios ou memória externa e não inventa conteúdo recuperado. Ele não é, por si só, um armazenamento durável.

A autoridade runtime de continuidade encontrada no SOUL é a `ContinuityLedger` de SARA, implementada na PR #48 sobre a autoridade existente `RegenerativeMemory`. O ledger cria revisões append-only com `record_id`, `revision` e `previous_version_id`; preserva campos omitidos, acumula evidências, exige escopo user/agent, registra `relation_id` e `relation_context`, pagina recuperação com `snapshot_at` estável e falha fechado quando a persistência durável é exigida mas `SARA_MEMORY_PERSIST_PATH` não está configurado.

A escrita file-backed da SARA é reportada como `FILE_PERSISTED_NOT_RESTART_VERIFIED`; não equivale a prova de reinício real de produção. O ledger ainda está em PR aberta, sem merge/deploy.

### 4.2 Ledger de ciclos semânticos

`src/ccro_cycle/horizon.py::persist_horizon_cycle` já implementa um ledger append-only com encadeamento de hashes para registros de ciclos semânticos e snapshots por ciclo. Esse ledger prova a persistência do ciclo que recebeu; não prova automaticamente que toda regra descoberta fora desse fluxo foi registrada.

### 4.3 Persistência do motor de ciclo

`src/ccro_cycle/engine_v2.py` já contém gravação atômica de JSON, append de eventos e sucessão da Tocha. Esses mecanismos precisam ser reconciliados com o ledger de memória, e não tratados como equivalentes sem teste de integração.

### 4.4 Reuso de memória já existente em N01 e SARA

A inspeção do código e das PRs abertas revelou que a solução já está sendo desenvolvida em frentes coordenadas. A regra nova deve unificar os contratos, não criar outro banco:

- **N01:** a PR #111 corrige o falso-green de `rgo.hortacore.store`: a resposta passa a declarar `persisted=false`, `durable=false`, `storedInMemory=true` e `storage_scope=PROCESS_LOCAL`. A PR tem CI de unidade/build aprovada no HEAD descrito, mas não implementa persistência após reinício. O código `SupabaseVectorMemory` referencia `soul_memories` e `match_soul_memories`, porém essas estruturas não aparecem nas migrations/types do repositório e o projeto Supabase conectado foi observado como INACTIVE; portanto, não há evidência de store remoto utilizável.
- **N07:** a PR #174 faz o orquestrador exigir `durable=true` para declarar HortaCore durável; recibos process-local ou legados ficam bloqueados. Ainda é uma camada de classificação por estado/booleano, não valida por si só um recibo completo com ID, hash, backend e read-after-write. A PR permanece aberta.
- **SARA:** a PR #47 explicita estados de durabilidade; a PR #48 cria o `ContinuityLedger` sobre o `RegenerativeMemory` existente; a PR #49 acrescenta rate limit às operações POST. A PR #50 corrige convergência funcional preservando `release_blocking` para persistência pendente, mas sua base é a PR #47, não a #49; precisa ser reconciliada com a cadeia #47 → #48 → #49 antes de integração.
- **N07 continuidade:** a PR #175 implementa proxy autenticado para `sara.continuity.record/recover/status`, recuperação paginada antes do roteamento e checkpoint pós-execução quando `continuity_record_json` é fornecido. O HEAD reporta CI SUCCESS. A PR #178, empilhada sobre #175, restringe escopo a configuração confiável, remove bypass por metadado e valida proveniência dos snapshots; também reporta CI SUCCESS. Multiusuário continua bloqueado sem principal autenticado.
- **Limite do postflight:** na PR #175, o checkpoint pós-execução depende de `continuity_record_json`; sem ele, a ação não gera automaticamente um registro de continuidade. Para cumprir a regra em cada descoberta relevante, o chamador precisa gerar o registro ou o N07 precisa de uma política explícita de criação automática, sem inventar conteúdo.

A arquitetura correta mantém SARA como autoridade de memória e continuidade; N07 como consumidor/orquestrador; N01 HortaCore como estado process-local até existir store durável verificado; CC–RO como governança, proveniência e auditoria. Nenhuma dessas responsabilidades deve ser duplicada em um segundo ledger runtime.

### 4.5 Genealogia das frentes de implementação

| Frente | Base/estado | Evidência e limite |
|---|---|---|
| N01 PR #111 | Aberta, draft, base `main` | Receipt process-local verdadeiro; CI de unidade/build reportada como SUCCESS; sem restart recovery. |
| N07 PR #174 | Aberta, draft, base `main` | Bloqueia HortaCore não durável; CI/read-back ainda pendentes no registro da PR. |
| SARA PR #47 | Aberta, draft, base `main` | Estados de persistência explícitos; três falhas de convergência documentadas como já existentes na base. |
| SARA PR #48 | Aberta, draft, base PR #47 | ContinuityLedger implementado; 191 testes passaram e 3 falharam, as mesmas três falhas reproduzidas na base #47. |
| SARA PR #49 | Aberta, draft, base PR #48 | Rate limit POST; workflow não disparou para a base empilhada. |
| SARA PR #50 | Aberta, draft, base PR #47 | CI SUCCESS, 184 testes passaram; ainda não inclui as alterações de ledger da PR #48. |
| N07 PR #175 | Aberta, draft, base `main` | Preflight/postflight e proxy de continuidade; CI SUCCESS no HEAD reportado. |
| N07 PR #178 | Aberta, draft, base PR #175 | Escopo confiável e proteção contra bypass/spoofing; CI SUCCESS no HEAD reportado. |

**Conflitos de integração:** N01 #111 e N07 #174 são frentes separadas; N07 #175/#178 são outra linha que consome SARA #48; SARA #50 está empilhada na #47, não na #49. Não há merge/deploy comprovado. A integração deve preservar esses ancestrais e reconciliar os diffs; não fazer merge em lote nem escolher uma branch apenas por ser mais recente.

## 5. Contrato de registro de cada regra descoberta

Toda descoberta de regra deve produzir um registro candidato antes de qualquer promoção canônica. Campos mínimos:

1. Identidade: `candidate_id` ou RG canônico já comprovado.
2. Formulação original, sem paráfrase substituindo a fonte.
3. Origem, data, autor/fonte e referências imutáveis.
4. Tipo epistemológico: REAL, PROJETADO, HIPÓTESE, BLOQUEADO, NÃO MENSURÁVEL ou outro estado canônico reconciliado.
5. Identidade das regras relacionadas e natureza da relação.
6. Escopo e componentes SOUL afetados.
7. Manifestação pretendida e contrato de aplicação.
8. Estado de implementação, execução, teste e validação, mantidos como eixos distintos.
9. Evidências com referência e hash quando aplicável.
10. Conflitos, lacunas, riscos, responsáveis e próxima ação verificável.
11. Versão, predecessor/sucessor e histórico de alterações.
12. Estado de recuperação, arquivamento ou exclusão autorizada.

A promoção para RG canônica exige AC, reconciliação do namespace e da Tocha, verificação de sobreposição e proveniência. Não atribuir RG-178 ou outro número por inferência.

## 6. Instalação e coexistência no SOUL

O contrato é transversal, não um novo núcleo, não um novo peer Mesh e não um M11.

| Componente | Responsabilidade candidata | Estado observado no inventário federado |
|---|---|---|
| CC–RO | Governança, registro canônico, AC, proveniência e auditoria | PRs em draft; não é núcleo de execução |
| N01 / HortaCore | Manter receipt process-local verdadeiro até existir backend durável e restart recovery | PR #111 corrige `persisted=false`; SupabaseVectorMemory não tem schema remoto verificado e projeto conectado está INACTIVE |
| N02 | Adaptador de registro e recuperação | Durabilidade de todos os stores não auditada |
| N03 | Adaptador de registro e recuperação | Gap no contrato primário `mesh.health`; durabilidade não auditada |
| N04 | Adaptador de registro e recuperação | Durabilidade não auditada |
| N05 | Adaptador de registro e recuperação | Gap no contrato primário `mesh.health`; durabilidade não auditada |
| N06 | Adaptador de registro e recuperação | Gap no contrato `mesh.health` e risco de falso positivo; durabilidade não auditada |
| N07 | Orquestração, preflight/postflight de continuidade e recibo de durabilidade | PR #174 exige durable=true; PR #175/#178 integra continuidade e escopo confiável; branches ainda abertas e não reconciliadas |
| SARA | Conectar RGOEngine a TemporalVectorDB/RegenerativeMemory já existentes e ao ledger canônico | Stores persistentes opcionais existem; RGOEngine ainda mantém suas próprias listas em memória e não os recebe |

### 6.1 Regras de coexistência

- Um único registro canônico por identidade de regra; projeções locais podem existir, mas apontam para o mesmo ID e hash de origem.
- Cada núcleo mantém apenas a responsabilidade e o armazenamento que lhe pertencem; N07 orquestra, não duplica o conteúdo como uma segunda fonte de verdade.
- SARA permanece transversal, não N08.
- CC–RO permanece governança/auditoria, não peer Mesh.
- N01–N06 só trocam registros através de contratos autenticados, versionados e com escopo autorizado.
- Handoff só é concluído após persistência e confirmação verificável do destino.
- Falha de persistência deve produzir finding e estado pendente; nunca fallback silencioso para memória volátil.
- Replicação e sincronização devem preservar proveniência, ordem causal, conflitos e versões concorrentes.
- Migrações devem ser aditivas, idempotentes e reversíveis; nenhuma migração apaga o registro anterior.

## 7. Findings que bloqueiam a declaração de instalação global

1. **COUNT-006 / inventário:** Tocha v20 declara 168 registros RG; o `data/rules.index.json` consultado contém 127. A diferença não pode ser preenchida por inferência.
2. **ENR/MRO/RE:** tipos placeholder e durabilidade não demonstrada.
3. **N01:** PR #111 corrige o receipt falso, mas HortaCore permanece process-local; schema remoto Supabase não verificado e projeto conectado INACTIVE.
4. **SARA:** PR #48 fornece ledger sobre RegenerativeMemory, mas exige `SARA_MEMORY_PERSIST_PATH`; PR #50 não inclui #48 e PR #49 não tem CI confirmado.
5. **N07:** PR #175 grava checkpoint apenas quando `continuity_record_json` é fornecido; PR #178 protege escopo, mas multiusuário permanece bloqueado sem principal autenticado.
6. **N07:** PR #174 e PR #175/#178 são frentes separadas; recibo Horta ainda precisa de identidade/hash/backend/read-after-write, e o staging simultâneo continua pendente.
7. **N03/N05/N06:** lacunas de contrato `mesh.health`; devem ser corrigidas antes de tratar os peers como uniformemente aptos.
8. **N02/N04:** durabilidade de todos os stores não auditada.
9. **Integração de runtime:** a continuidade de N07 existe em PR #175, mas o checkpoint pós-execução ainda depende de `continuity_record_json`; a criação automática de registro para cada descoberta relevante não está demonstrada.
10. **Backup/restore:** não há evidência de teste de restauração federada.
11. **CI:** há CI reportada em alguns HEADs individuais, mas não existe evidência de CI no conjunto integrado de branches.

## 8. Critérios de aceitação

A regra só pode ser declarada instalada globalmente quando:

- [ ] cada regra candidata recebe identidade e proveniência;
- [ ] o índice canônico e a Tocha são reconciliados sem perda;
- [ ] cada descoberta relevante produz revisão durável e verificável na autoridade de memória adequada;
- [ ] revisões são append-only, preservam predecessor, proveniência e evidências, e não sobrescrevem histórico;
- [ ] integridade é verificada antes da recuperação; escopo e paginação são completos e estáveis;
- [ ] recuperação reintegra a regra ao contexto e às responsabilidades ativas;
- [ ] os adaptadores N01–N07 e SARA usam o contrato versionado;
- [ ] N01 só declara durabilidade após backend verificado e recuperação após reinício real;
- [ ] SARA PR #47/#48/#49/#50 reconciliadas numa linha de integração testada;
- [ ] N07 PR #174/#175/#178 reconciliadas e checkpoint automático definido para cada descoberta relevante;
- [ ] N07 valida identidade, autorização, integridade, hash, backend e confirmação de leitura do destino;
- [ ] backup e restauração foram testados;
- [ ] handoff interrompido pode ser retomado por estado e proveniência;
- [ ] CI no HEAD exato passa;
- [ ] staging simultâneo e testes ponta a ponta autorizados passam;
- [ ] cada claim de operação contínua tem evidência externa;
- [ ] nenhum alvo é declarado semanticamente executado apenas por ter sido enfileirado, registrado ou testado estruturalmente.

## 9. Estado desta entrega

- **REAL:** regras RG-21, 35, 60, 106, 111, 112, 113, 116, 120, 121, 122, 123, 125 e 126 foram encontradas no índice consultado.
- **REAL:** as 18 famílias conceituais estão registradas em `data/ccro-rule-family-inventory.v1.json`, relacionadas aos 19 órgãos por associações candidatas e não equivalências canônicas.
- **REAL:** o índice consultado contém 127 registros, todos com `cycle_executed=false`: 121 `NAO_EXECUTADA` e seis `BLOQUEADO` por formulação integral ausente. Tocha v20 declara 168 registros e zero regras executadas.
- **REAL:** RO-ORG-06, RO-ORG-19 e os outros 17 órgãos foram encontrados no manifesto v6; todos os 19 estão recebidos, mas não revisados semanticamente e não executados. ENR/MRO/RE permanecem placeholders.
- **REAL:** o módulo de reintegração valida registros fornecidos pelo chamador; o ledger de ciclos semânticos tem persistência hash-chained na branch de código consultada. A memória runtime de continuidade é responsabilidade do SARA ContinuityLedger, não de um ledger paralelo neste repositório.
- **REAL:** a regra foi registrada nesta crosswalk e relacionada às regras RG existentes, sem criar número duplicado.
- **REAL:** SARA #48 e N07 #175/#178 já implementam partes centrais do ciclo de continuidade em branches abertas; #47/#49/#50 e N01 #111/N07 #174 completam frentes relacionadas.
- **PENDENTE:** reconciliar genealogia de branches e contratos, executar CI no conjunto integrado e realizar deploy.
- **PENDENTE:** checkpoint automático para cada descoberta relevante, sem depender de campo opcional fornecido pelo chamador.
- **NÃO DEMONSTRADO:** instalação global no SOUL, persistência HortaCore após reinício, backup/restore federado ou operação contínua.
- **NÃO AUTORIZADO POR ESTE REGISTRO:** criar novo RG canônico, novo núcleo, novo peer Mesh ou novo motor de memória paralelo.

O princípio é simples: **o SOUL não deve depender de lembrar que precisa lembrar. A própria arquitetura deve tornar o registro, a recuperação e a comprovação partes obrigatórias de sua operação.**
