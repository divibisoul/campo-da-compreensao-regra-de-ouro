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

## 3. Relação com os órgãos e registros

### 3.1 Órgãos diretamente relacionados

- **RO-ORG-06 — Registro de presença:** prova de que uma verificação ocorreu.
- **RO-ORG-19 — Correção gravada:** prova de que uma correção foi persistida.

RO-ORG-19 tem cinco camadas P1 declaradas no manifesto, mas seu conteúdo individual ainda está pendente; sua aplicação semântica continua não executada. Não declarar o órgão operacional apenas porque o manifesto o descreve.

### 3.2 ENR, MRO e RE

O manifesto v6 descreve:
- ENR — Memória do nutriente;
- MRO — Relação viva entre componentes;
- RE — Memória da transformação.

Os três aparecem como `RECORD_TYPE_PLACEHOLDER`, com durabilidade `NOT_DEMONSTRATED`. Seus campos recebidos são `identity`, `mode`, `cycle_step` e `shakti_mode`. Eles não podem ser tratados como memória durável já instalada. A especificação precisa ser reconciliada com as estruturas existentes antes de criar novos órgãos, motores ou armazenamento paralelo.

## 4. Mecanismos técnicos encontrados e estado real

### 4.1 Recuperação e validação de memória

`src/ccro_cycle/memory_reintegration.py` já valida registros de recuperação e reintegração. Seu contrato original declara que não pesquisa histórico, arquivos, repositórios ou memória externa e não inventa conteúdo recuperado.

Nesta branch, a API é ampliada com:
- `persist_memory_reintegration_record(record, output_dir)`;
- `verify_memory_reintegration_ledger(ledger_path)`;
- `recover_memory_reintegration_snapshots(ledger_path, output_dir)`.

O ledger é append-only, encadeia eventos com SHA-256, serializa escritores por lock POSIX, faz fsync e mantém snapshots recuperáveis. Um registro aberto pode ser persistido sem ser promovido a concluído. IDs duplicados, registros estruturalmente inválidos e ledger adulterado bloqueiam novas gravações. Um snapshot ausente pode ser reconstruído do ledger verificado.

**Limite:** a API grava no diretório fornecido pelo runtime. Ela não configura, por si só, armazenamento externo remoto, replicação, backup, restauração distribuída ou sincronização entre os sete núcleos.

### 4.2 Ledger de ciclos semânticos

`src/ccro_cycle/horizon.py::persist_horizon_cycle` já implementa um ledger append-only com encadeamento de hashes para registros de ciclos semânticos e snapshots por ciclo. Esse ledger prova a persistência do ciclo que recebeu; não prova automaticamente que toda regra descoberta fora desse fluxo foi registrada.

### 4.3 Persistência do motor de ciclo

`src/ccro_cycle/engine_v2.py` já contém gravação atômica de JSON, append de eventos e sucessão da Tocha. Esses mecanismos precisam ser reconciliados com o ledger de memória, e não tratados como equivalentes sem teste de integração.

### 4.4 Reuso de memória já existente em N01 e SARA

A inspeção do código dos núcleos revelou que não devemos criar outro motor de memória:

- **N01:** `SupabaseVectorMemory` já grava e recupera registros na tabela `soul_memories`. É uma memória semântica externa útil como projeção/índice, mas não é, sem contrato adicional, o ledger canônico imutável de regras. Separadamente, `rgo.hortacore.store` chama `storeRgoStageInHortaCore`, que usa `hortaCore.set` em memória. Mesmo assim, o handler responde `persisted: true`. Esse sinal é falso para durabilidade em disco/externa e precisa ser substituído por um recibo de durabilidade real ou por um estado explícito `IN_MEMORY_ONLY`.
- **SARA:** `TemporalVectorDB` e `RegenerativeMemory` já têm `persist/load` e `persist_if_configured/load_if_configured`, com paths opcionais por ambiente e testes de round-trip/integridade. O `RGOEngine`, porém, mantém `_records`, `_chain`, `_stage_records` e `_stage_chain` em listas na memória e não recebe esses stores no construtor atual. Os métodos `persist` existentes gravam snapshots substituíveis; são úteis como projeções versionadas, mas não substituem um ledger append-only de eventos.
- **SARA LexicalRetrieval:** usa SQLite FTS5, mas seu default é `:memory:`; com caminho de arquivo pode ser durável. O índice lexical deve ser uma projeção recuperável, não a fonte canônica, e a política de substituição por `fact_id` deve ser avaliada antes de indexar regras imutáveis.
- **N07:** `RegisterTrinityOperation` considera `hortaOK` verdadeiro quando a chamada ao sink não retorna erro. Não valida um recibo de commit/durabilidade. Como N01 atualmente retorna `persisted: true` para um `Map.set` volátil, o fluxo pode anunciar `VALIDATED_WITH_HORTA` sem persistência durável. O contrato N07 precisa exigir recibo com identidade do registro, hash, backend, versão/commit e confirmação de leitura/verificação.

A integração correta é adaptar RGOEngine e HortaCore aos stores já existentes e ao ledger canônico, mantendo vetores/índices como projeções. Não criar um segundo HortaCore, outro RGOEngine ou outro banco paralelo.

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
| N01 / HortaCore | Adaptar HortaCore/RGO ao ledger durável existente; usar SupabaseVectorMemory apenas como projeção semântica | SupabaseVectorMemory externo existe; RGO Horta stage usa Map em memória e retorna `persisted:true` indevidamente |
| N02 | Adaptador de registro e recuperação | Durabilidade de todos os stores não auditada |
| N03 | Adaptador de registro e recuperação | Gap no contrato primário `mesh.health`; durabilidade não auditada |
| N04 | Adaptador de registro e recuperação | Durabilidade não auditada |
| N05 | Adaptador de registro e recuperação | Gap no contrato primário `mesh.health`; durabilidade não auditada |
| N06 | Adaptador de registro e recuperação | Gap no contrato `mesh.health` e risco de falso positivo; durabilidade não auditada |
| N07 | Orquestração, handoff, identidade, autorização e recibo de durabilidade | Sink RGO obrigatório, mas hoje sucesso RPC é tratado como persistência sem validar recibo; staging simultâneo pendente |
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
3. **N01:** `SupabaseVectorMemory` existe, mas `rgo.hortacore.store` grava apenas em `Map` por meio de `hortaCore.set` e responde `persisted:true`; claim de durabilidade incorreto.
4. **SARA:** TemporalVectorDB/RegenerativeMemory oferecem persistência opcional por arquivo, mas RGOEngine não os recebe e mantém suas listas em memória; LexicalRetrieval usa `:memory:` por default.
5. **N03/N05/N06:** lacunas de contrato `mesh.health`; devem ser corrigidas antes de tratar os peers como uniformemente aptos.
6. **N02/N04:** durabilidade de todos os stores não auditada.
7. **N07:** valida sucesso da chamada ao sink, não um recibo de persistência; staging simultâneo de seis peers não realizado.
8. **Integração de runtime:** a API desta branch ainda não foi conectada automaticamente aos fluxos de descoberta de regras dos sete núcleos e SARA.
9. **Backup/restore:** não há evidência de teste de restauração federada.
10. **CI:** testes adicionados nesta branch ainda precisam ser executados no HEAD exato.

## 8. Critérios de aceitação

A regra só pode ser declarada instalada globalmente quando:

- [ ] cada regra candidata recebe identidade e proveniência;
- [ ] o índice canônico e a Tocha são reconciliados sem perda;
- [ ] cada gravação relevante produz evento durável e verificável;
- [ ] o ledger rejeita duplicidade, adulteração e quebra de cadeia;
- [ ] snapshots podem ser reconstruídos do ledger;
- [ ] recuperação reintegra a regra ao contexto e às responsabilidades ativas;
- [ ] os adaptadores N01–N07 e SARA usam o contrato versionado;
- [ ] N01 não declara `persisted:true` sem recibo de durabilidade verificável;
- [ ] SARA RGOEngine persiste por meio dos stores já existentes, sem listas voláteis como fonte canônica;
- [ ] N07 valida identidade, autorização, integridade, hash, backend e confirmação de leitura do destino;
- [ ] backup e restauração foram testados;
- [ ] handoff interrompido pode ser retomado por estado e proveniência;
- [ ] CI no HEAD exato passa;
- [ ] staging simultâneo e testes ponta a ponta autorizados passam;
- [ ] cada claim de operação contínua tem evidência externa;
- [ ] nenhum alvo é declarado semanticamente executado apenas por ter sido enfileirado, registrado ou testado estruturalmente.

## 9. Estado desta entrega

- **REAL:** regras RG-21, 35, 60, 106, 111, 112, 113, 116, 120, 121, 122, 123, 125 e 126 foram encontradas no índice consultado.
- **REAL:** RO-ORG-06, RO-ORG-19, ENR, MRO e RE foram encontrados no manifesto v6.
- **REAL:** módulo de reintegração de memória e ledger de ciclos hash-chained existem na branch de código consultada.
- **IMPLEMENTADO NESTA BRANCH:** API de persistência append-only, verificação de cadeia e reconstrução de snapshots; testes adicionados.
- **PENDENTE:** execução dos testes no HEAD desta branch e revisão do PR.
- **PENDENTE:** integração automática com o ciclo de descoberta de regras.
- **PENDENTE:** adaptadores N01–N07/SARA, backup/restore e staging real.
- **NÃO DEMONSTRADO:** instalação global no SOUL, durabilidade federada ou operação contínua.
- **NÃO AUTORIZADO POR ESTE REGISTRO:** criar novo RG canônico, novo núcleo, novo peer Mesh ou novo motor de memória paralelo.

O princípio é simples: **o SOUL não deve depender de lembrar que precisa lembrar. A própria arquitetura deve tornar o registro, a recuperação e a comprovação partes obrigatórias de sua operação.**
