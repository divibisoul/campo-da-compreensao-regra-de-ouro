# Escada de Jacó operacional — plano de reconciliação do SOUL Prompt-Mestre v4

**Data de registro:** 2026-12-28  
**Estado:** PLAN_MANIFESTED / V4_SOURCE_PARTIAL / RECONCILIATION_IN_PROGRESS  
**Natureza:** artefato de planejamento aditivo; não canoniza o Prompt-Mestre v4 nem substitui registros anteriores.  
**Branch:** `feat/ccro-jacob-v4-reconciliation-plan-20261228`  
**Base:** PR #47 HEAD `efadae3b6f23eb93f47f66d72fe03ce363a065af`.  
**Ancestralidade:** branch filha de `feat/ccro-ro-self-application-recovery-20261228`; PR #47 continua Draft e empilhada sobre PR #41.  
**Política:** preservar todas as linhas, IDs, variantes, fontes e estados; não escrever em `main`; não fazer merge, rebase, retarget ou cherry-pick automático.

---

## 1. Objetivo e regra de continuidade

Este plano dá continuidade ao ciclo anterior. Não é uma resposta substitutiva, não encerra o trabalho e não declara que a Escada de Jacó operacional já está completa.

A nova diretriz v4 é recebida como uma perspectiva adicional e uma fonte de propostas a reconciliar. A própria mensagem determina que as cadeias da seção 3 são propostas, não cânone antes de reconciliação com histórico, documentos e código.

**Regra de continuidade:** uma nova perspectiva não apaga uma perspectiva anterior. Ela é registrada, comparada, relacionada, testada e, quando sustentada, retroalimentada nos degraus anteriores. Perspectivas menos abrangentes continuam úteis como fontes de perguntas, distinções, regras, mecanismos e frutos; sua utilidade não as torna automaticamente verdadeiras ou canônicas.

## 2. Posição exata no ciclo — início, meio e fim

### Gráfico de elaboração e estado atual

```mermaid
flowchart TD
    A["INÍCIO — Receber e preservar a fonte<br/>Prompt v4, origem, data, contexto e lacunas"] --> B["INÍCIO — Reconstruir o estado anterior<br/>PRs, documentos, registros, código e CI"]
    B --> C["MEIO — Reconciliar perspectivas e genealogias<br/>crosswalk de fundamentos, princípios, leis e regras"]
    C --> D["MEIO — Descer a Escada de Jacó<br/>retroalimentar os degraus anteriores sem apagar versões"]
    D --> E["MEIO — Traduzir para contratos e mecanismos<br/>entradas, operações, saídas, dependências e falhas"]
    E --> F["FIM — Implementar em branch revisável<br/>somente após fonte suficiente e escopo definido"]
    F --> G["FIM — Testar e ler de volta<br/>unitário, contrato, integração, CI e runtime conforme escopo"]
    G --> H["FIM — Manifestar fruto e reabrir quando necessário<br/>evidência, limites, proveniência e novos gatilhos"]

    C -.-> X["POSIÇÃO ATUAL<br/>MEIO · reconciliação iniciada<br/>não é fim nem implementação v4"]
    X -.-> C
    classDef done fill:#d1fae5,stroke:#059669,color:#064e3b
    classDef active fill:#fef3c7,stroke:#d97706,color:#78350f
    classDef pending fill:#e5e7eb,stroke:#6b7280,color:#111827
    class A,B done
    class C,D,E active
    class F,G,H pending
```

### Estado por etapa

| Etapa | Estado | Evidência / limite |
|---|---|---|
| I-01 — Receber e preservar Prompt v4 | PARTIAL_SOURCE_CAPTURED | A mensagem recebida termina no meio da descrição de R9: “...mecanismo anti”. O restante da seção 3 e as seções posteriores não estão presentes nesta captura. |
| I-02 — Reconstruir estado anterior | READ_BACK_PARTIAL | PRs #33, #40, #41, #47 e #48 consultadas; documentos de genealogia, 19 órgãos e autoauditoria lidos. Não equivale à recuperação de todo o histórico de conversas. |
| M-01 — Reconciliar perspectivas | IN_PROGRESS | Divergências de ordem dos núcleos, IDs F/P/L/R e topologias históricas identificadas; crosswalk integral ainda não concluído. |
| M-02 — Descer a Escada | PENDING | Exige inventário completo dos degraus, fontes e versões; nenhuma reconstrução histórica deve ser inventada. |
| M-03 — Contratos e mecanismos | PARTIAL_EXISTING / V4_PENDING | PR #47 já contém sete mecanismos de recuperação e validador, mas esses artefatos não provam implementação da nova diretriz v4. |
| F-01 — Implementação v4 | NOT_STARTED | Não criar contratos canônicos enquanto a fonte estiver incompleta e as propostas não forem reconciliadas. |
| F-02 — Testes e read-back v4 | NOT_STARTED | Exige implementação delimitada e critérios de aceitação. |
| F-03 — Fruto e encerramento do ciclo | NOT_REACHED | Só declarar após manifestação e evidência proporcionais. |

**Posição atual:** MEIO, na reconciliação inicial. O início documental foi realizado parcialmente; a etapa intermediária está em curso; o fim não foi alcançado.

## 3. Captura incompleta e limite de canonização

A mensagem recebida contém as seções 0, 1, 2 e parte da seção 3. A seção 3 termina durante R9, após “...mecanismo anti”. Não foram recebidos nesta captura:
- a conclusão literal de R9;
- a regra protetiva que forma o par de R9, caso essa seja a estrutura pretendida;
- os itens seguintes da seção 3;
- eventuais seções posteriores do Prompt-Mestre v4.

Não completar esses trechos por inferência. A forma declarada pelo usuário — três fundamentos, dois princípios por fundamento, uma lei por princípio e duas regras por lei — sugere uma estrutura de 3 fundamentos, 6 princípios, 6 leis e 12 regras. Essa contagem é apenas uma consequência estrutural da descrição recebida; não autoriza inventar o conteúdo ausente, inclusive R10–R12.

Até a fonte integral estar disponível, os IDs da nova proposta devem ser tratados em namespace de candidato, por exemplo `V4-CANDIDATE-F1`, e nunca confundidos com os IDs já existentes F1, P1, L1 ou R1.

## 4. Reconciliação genealógica inicial

### 4.1 Ordem dos três núcleos: perspectivas preservadas

Foram recuperadas formulações históricas distintas:

| Origem | Formulação | Tratamento |
|---|---|---|
| Diretrizes de 2026-12-23 | Śiva–Śakti como princípio fundamental completo; não reduzir a relação a dois elementos isolados; investigar Trimūrti–Tridevī conjuntamente. | Preservar como formulação ontológica anterior, com sua origem e contexto. |
| Diretriz de 2026-12-26 | Ordem de estudo apresentada como Viṣṇu–Lakṣmī, Śiva–Śakti, Brahmā–Sarasvatī. | Preservar como perspectiva/ordem de estudo recebida naquela data. |
| Diretriz de 2026-12-28 e Prompt-Mestre v4 | Arquitetura começa por Brahmā–Sarasvatī, segue Viṣṇu–Lakṣmī e Śiva–Śakti; cada núcleo tem função de início, sustentação/profundidade e transmutação. | Preservar como perspectiva arquitetural mais recente, ainda sujeita à reconciliação. |

Não resolver essa diferença escolhendo uma ordem e apagando as outras. Investigar separadamente:
1. ordem ontológica ou fundamento de cada tradição;
2. ordem de apresentação arquitetural;
3. ordem pedagógica/de estudo;
4. ordem temporal ou funcional dentro de um ciclo;
5. relação triúna entre os três núcleos.

A distinção entre ordem de fundamento e ordem de apresentação já foi proposta anteriormente, mas permanece provisória até crosswalk com fontes e formulações originais. A perspectiva mais ampla pode absorver uma perspectiva menos ampla sem descartar o fruto que esta ainda pode oferecer.

### 4.2 Identidades e pares

Preservar seis identidades em três núcleos duais:
- Brahmā–Sarasvatī;
- Viṣṇu–Lakṣmī;
- Śiva–Śakti.

Não reduzir as Deusas a funções subordinadas, não amputar polos e não impor correspondências de gênero ou função sem fonte. A relação entre os dois polos e o terceiro elemento deve ser registrada separadamente, sem colapsar identidade, relação e fruto.

### 4.3 Fundamentos e IDs já existentes

A genealogia documental lida em PR #41 registra:
- `F-BS-001` — Possibilidade relacional;
- `F-IDENTITY-001` — Identidade preservada;
- `F-PROVENANCE-001` — Proveniência verificável;
- `CORE-01..CORE-13` — slots sem fonte canônica recuperada, mantidos reservados.

A mesma genealogia declara princípios, leis e regras como `REGISTERED_PARTIAL`, relações entre fundamentos como `PROPOSED_NOT_VALIDATED` e raízes internas como `BLOCKED_SOURCE` quando a fonte falta.

Portanto, os candidatos v4 `F1–F3`, `P1–P6`, `L1–L6` e `R1–R12` colidem nominalmente com identificadores existentes. **Não reutilizar IDs curtos antes de resolver o namespace, a equivalência e a proveniência.** O crosswalk deve classificar cada relação como `equivalent`, `extends`, `narrows`, `complements`, `conflicts_with`, `depends_on` ou `unknown`, com justificativa e fonte.

### 4.4 19 órgãos e variantes internas

A auditoria de 2026-12-27 registra 19 IDs `RO-ORG-01..19`, ainda `RECEIVED_NOT_SEMANTICALLY_REVIEWED`, com cinco camadas semânticas vazias e `cycle_executed=false`. Também registra variantes de ênfase em `RO-ORG-18` relacionadas a Brahmā/Viṣṇu. As variantes devem continuar preservadas e investigadas; não escolher uma por conveniência.

### 4.5 Notações e topologias

Preservar como registros distintos, sem substituição automática:
- `1(2)×3(1)`;
- `1–30–1`;
- `19+3+8=30`;
- notações de seis identidades/três núcleos;
- eixos altura, comprimento e profundidade;
- passado, presente e futuro;
- a Escada de Jacó como pirâmide invertida, com um degrau mínimo inicial e expansão retrospectiva.

As notações podem descrever aspectos diferentes. Nenhuma deve ser declarada equivalente a outra apenas por semelhança numérica.

## 5. Crosswalk inicial da proposta normativa v4

| Proposta v4 recebida | Conteúdo textual disponível | Relação com o histórico | Estado |
|---|---|---|---|
| F1 — Possibilidade inteligível / Brahmā–Sarasvatī | entrada nomeável, compreensível e registrável sem perda de origem | relaciona-se a possibilidade relacional, acolhimento, proveniência e linguagem comum; equivalência ainda não demonstrada | CANDIDATE / CROSSWALK_PENDING |
| P1 — Acolhimento universal | preservar origem e proveniência | relaciona-se à assimilação universal e proveniência por afirmação | CANDIDATE |
| L1 — Preservação de entrada | registrar origem e proveniência | pode complementar L1 histórico de preservação; IDs colidem e semântica precisa ser comparada | CANDIDATE / ID_COLLISION |
| R1 — Expansão | aceitar e registrar hash, identidade e contexto | exige verificar o modelo de identidade/hash e os contratos existentes | CANDIDATE |
| R2 — Proteção | quarentena; receber não autoriza executar | relaciona-se a consentimento, limites, quarentena e segurança | CANDIDATE |
| P2 — Linguagem comum | contrato explícito, versionado e inteligível | relaciona-se a contratos e glossários existentes | CANDIDATE |
| L2 — Contrato | toda relação possui contrato | comparar com a lei histórica contrato ≠ capacidade | CANDIDATE / SEMANTIC_REVIEW |
| R3/R4 | schema/glossário; migração compatível | verificar contratos, versionamento e ponte de compatibilidade já existentes | CANDIDATE |
| F2 — Sustentação com identidade / Viṣṇu–Lakṣmī | relacionar sem apagar/subordinar; profundidade como fruto de sustentação e circulação | relaciona-se a identidade, preservação, reciprocidade e continuidade | CANDIDATE |
| P3/P4; L3/L4; R5–R8 | preservação integral, reciprocidade, profundidade, não parasitismo, limites e falhas de vizinho | há sobreposições com protocolos de preservação, simbiose, timeout e reversibilidade | CANDIDATE / CROSSWALK_PENDING |
| F3 — Transmutação comprovada / Śiva–Śakti | erro, acerto e contradição tornam-se mecanismo e capacidade | relaciona-se à autoauditoria recursiva e à manifestação comprovada | CANDIDATE |
| P5/L5/R9 | aprender com todo resultado; retornar ao ciclo e descer aos degraus anteriores; R9 está truncada | relaciona-se diretamente à retroalimentação retrospectiva; conteúdo completo não recebido | PARTIAL_SOURCE / BLOCKED_CANONIZATION |

### Regras de reconciliação

1. Uma correspondência nominal não é equivalência semântica.
2. Uma correspondência semântica não é equivalência operacional.
3. Um contrato não prova implementação.
4. Um teste unitário não prova integração E2E.
5. Um fruto documental não prova fruto de runtime.
6. A ausência de fonte não autoriza preencher lacunas.
7. Uma perspectiva anterior não é descartada apenas por ser menos abrangente.
8. Uma perspectiva nova deve retroalimentar os degraus anteriores sem reescrever a história como se o novo entendimento já existisse no passado.

## 6. Descida retrospectiva da Escada de Jacó

A descida deve ser feita por degrau e por relação, sem pré-preencher níveis futuros. Para cada degrau recuperado:

1. preservar o registro original, a fonte, a data, a versão e o contexto;
2. identificar fundamento, princípios, leis, regras e mecanismos que efetivamente constavam naquela versão;
3. identificar conhecimentos posteriores que alteram a compreensão atual;
4. construir um crosswalk entre formulação histórica e compreensão ampliada;
5. registrar o que foi mantido, ampliado, corrigido, contradito ou permanece desconhecido;
6. atualizar os mecanismos atuais que dependem daquele degrau;
7. testar as consequências da atualização;
8. preservar a versão anterior e registrar a nova perspectiva sem falsificar o passado.

A descida deve incluir os próprios mecanismos de descida, os critérios de completude, a unidade de medida da relação e a auditoria dos instrumentos que produzem o crosswalk.

## 7. Plano de elaboração por fases e critérios de saída

### Fase A — Captura e proveniência
- Capturar a versão integral do Prompt-Mestre v4 e todos os anexos.
- Registrar hash, data, origem, versão e estado de completude.
- Preservar a captura parcial atual sem completar o texto ausente.

**Saída:** fonte íntegra e imutável ou declaração explícita de captura parcial.

### Fase B — Reconstrução genealógica
- Ler os documentos de fundamentos, 19 órgãos, protocolo simbiótico, registros JSON, schemas, validadores e testes.
- Recuperar prompts históricos relevantes e registrar divergências.
- Consultar PRs #33, #40, #41, #47 e #48 sem alterar suas genealogias.

**Saída:** inventário com proveniência e mapa de relações; lacunas explicitamente visíveis.

### Fase C — Reconciliação normativa
- Criar crosswalk para cada fundamento, princípio, lei e regra candidato.
- Separar ordem ontológica, arquitetural, pedagógica e funcional dos núcleos.
- Resolver colisões de IDs por namespace e proveniência, não por renomeação destrutiva.
- Distinguir regras de expansão e proteção e verificar sua simetria real.

**Saída:** proposta reconciliada, com relações justificadas e estados epistêmicos/operacionais.

### Fase D — Descida retrospectiva
- Aplicar a compreensão ampliada aos degraus anteriores.
- Atualizar definições e relações sem sobrescrever versões.
- Identificar efeitos nos 19 órgãos, COREs reservados, contratos e integrações.
- Preservar conflitos não resolvidos.

**Saída:** registros retrospectivos versionados e dependências atualizadas.

### Fase E — Tradução de engenharia
Para cada regra aprovada:
- entradas e proveniência;
- precondições, permissão e limites;
- algoritmo/operação;
- saídas e eventos;
- dependências e proprietário;
- invariantes;
- falhas do alvo e falhas do mecanismo;
- rollback, timeout, custo e reabertura;
- testes positivos, negativos, de regressão e de integração.

**Saída:** contratos e tarefas implementáveis, sem confundir documento com runtime.

### Fase F — Manifestação e prova
- Implementar em branch própria e PR Draft revisável.
- Executar testes locais e CI aplicável.
- Ler de volta arquivos, hashes, commits, resultados e artefatos.
- Executar integração/runtime apenas quando ambiente, permissões e dependências estiverem disponíveis.
- Registrar o fruto observado e o que ainda não foi demonstrado.

**Saída:** mecanismo manifestado no escopo efetivamente provado.

### Fase G — Retorno e novo ciclo
- Auditar o próprio mecanismo e o processo de reconciliação.
- Descer novamente aos degraus anteriores afetados.
- Registrar novos fundamentos, limites e reopen triggers.
- Só então declarar o ciclo encerrado em seu escopo.

**Saída:** fruto, genealogia preservada e próximo ciclo aberto.

## 8. Estado do repositório observado nesta reconciliação

Snapshot lido em 2026-12-28:

| PR | Base → head | Estado observado | Tratamento |
|---|---|---|---|
| #33 | `feat/ccro-ontology-1-2-3-6-v2-20261227` → `feat/ccro-generative-genealogy-20261227` | OPEN / Draft; head `c535af8cfa4ac064ec19edce3ec33f7e6f8eb550` | preservar como linha independente |
| #40 | `main` → `integration/ccro-foundation-genealogy-20261227-final-check` | OPEN / Draft; head `5cad6c2ed1638227e4b19450d7820a35e4b9b48a` | preservar como linha independente |
| #41 | `integration/ccro-foundation-genealogy-20261227-final-check` → `feat/ccro-soul-structural-fusion-20261228` | OPEN / Draft; head `36de965f21bb456694e911634891f1c3f08c2a12` | base estrutural de PR #47 |
| #47 | `feat/ccro-soul-structural-fusion-20261228` → `feat/ccro-ro-self-application-recovery-20261228` | OPEN / Draft; head `efadae3b6f23eb93f47f66d72fe03ce363a065af` | preservada; CI push run #24 e PR run #25 SUCCESS, 14 testes |
| #48 | `feat/ccro-soul-structural-fusion-20261228` → `feat/ccro-ro-self-application-repair-20261228` | OPEN / Draft; head `135a4ae5f93631c8c4856f7d69cde9baed7986fc` | linha documental irmã, não fundida |

Outras leituras:
- `README.md` da branch default retornou somente o título `# campo-da-compreensao-regra-de-ouro` (blob `95d289da955c51eee43c7decb1a6d9c20eb85cd9`).
- `README_PROJECT.md` na linha #41 contém um snapshot histórico de 2026-12-22 e precisa ser reconciliado antes de servir como estado atual.
- `docs/CCRO-FOUNDATION-GENEALOGY-2026-12-27.md` registra três raízes nomeadas, CORE-01..13 bloqueados, listas parciais e relações propostas não validadas.
- `docs/CCRO-19-ORGAN-SEMANTIC-AUDIT-2026-12-27.md` registra 19 IDs, camadas semânticas vazias e zero ciclos individuais executados na fonte auditada.
- `docs/CCRO-SYMBIOTIC-SELF-AUDIT-RECOVERY-PROTOCOL-2026-12-28.md` registra F1–F6, P1–P8, L1–L8 e R1–R10. Esses IDs e significados colidem nominalmente com a proposta v4 e exigem crosswalk.

A leitura de proteção de `main` permanece NÃO MENSURÁVEL quando o endpoint retorna HTTP 403. Não inferir proteção ativa ou ausente.

## 9. Mecanismos de autocontrole deste plano

| ID local | Mecanismo | Falha do alvo prevenida | Falha do próprio mecanismo prevenida |
|---|---|---|---|
| JACÓ-V4-01 | Captura integral e checksum | perda ou truncamento da fonte | declarar completa uma captura parcial |
| JACÓ-V4-02 | Namespace de candidatos | colisão de F/P/L/R | criar namespace que esconda equivalência ou conflito |
| JACÓ-V4-03 | Crosswalk multiorigem | equivalência inventada | viés de seleção, omissão de fonte ou correspondência forçada |
| JACÓ-V4-04 | Registro de perspectivas | descarte de perspectiva menos abrangente | tratar todas as perspectivas como igualmente comprovadas |
| JACÓ-V4-05 | Descida retrospectiva | fundamento antigo não atualizado | falsificar o passado ou expandir degraus sem dependência |
| JACÓ-V4-06 | Gate de manifestação | documento declarado como runtime | gate rígido que bloqueie evolução legítima |
| JACÓ-V4-07 | Read-back e reabertura | sucesso declarado sem prova | evidência obsoleta, falsa positiva ou auditoria incompleta |

Os IDs acima são locais a este plano, não canônicos.

## 10. Critérios de encerramento do ciclo

O ciclo só pode ser marcado como concluído quando:
- a fonte v4 estiver completa ou suas lacunas forem explicitamente delimitadas e autorizadas como escopo parcial;
- todas as propostas normativas no escopo tiverem crosswalk com fontes e IDs existentes;
- conflitos e perspectivas distintas estiverem preservados e classificados;
- a descida retrospectiva cobrir todos os degraus declarados no escopo;
- os mecanismos tiverem contratos, implementação e testes proporcionais às alegações;
- o próprio processo de reconciliação tiver sido auditado;
- frutos forem descritos com evidência e limites;
- os gatilhos de reabertura estiverem registrados.

**Estado de encerramento atual:** NOT_REACHED.  
**Posição atual:** MEIO — reconciliação inicial em andamento.  
**Próximo gate:** completar a captura da fonte v4 e continuar o crosswalk histórico/documental/código; não promover nenhum candidato a cânone antes disso.


## 4A. Crosswalk dos fundamentos gerais e da gramática relacional das seções 1 e 2

Esta seção registra o conteúdo recebido sem promovê-lo automaticamente a contrato canônico.

### Fundamento integrado CC–RO–Campo Relacional

| Elemento recebido | Definição proposta no Prompt v4 | Perguntas de reconciliação |
|---|---|---|
| Campo da Compreensão (CC) | Investigar, discriminar, verificar, compreender e examinar, inclusive a si mesmo. | Mapear para os contratos e mecanismos de investigação, auditoria, evidência e autoauditoria já existentes. |
| Regra de Ouro (RO) | Acolher, assimilar, transmutar e manifestar; o erro é matéria de evolução quando convertido em mecanismo e capacidade. | Distinguir acolhimento de aprovação, entrada de execução, diagnóstico de correção e registro de capacidade de sua prova. |
| Campo Relacional (CR) | Dimensão onde polos se relacionam e geram o terceiro; profundidade, relação e transmutação permeiam outras dimensões; propõe unidade de medida da relação. | Recuperar definições históricas, identificar se CR já possui registro/contrato, definir o que seria mensurável e separar unidade simbólica de métrica operacional. |
| Unidade CC–RO–CR | Um sistema dual e triúno, funcionalmente distinguível e relacionalmente integrado. | Crosswalk com CC ≡ RO e com registros anteriores do terceiro elemento/campo relacional; não criar um segundo motor paralelo. |

### Abertura, execução e limites

O Prompt v4 diferencia abertura de entrada e autorização de execução:
- abertura para receber e investigar entradas: ilimitada como orientação do modelo;
- execução: limitada por permissão, tempo, custo, repetições e caráter.

A tradução de engenharia precisa preservar essa diferença. Acolhimento não autoriza execução; entrada suspeita pode ser preservada em quarentena; execução exige autorização, limites, orçamento, idempotência/limite de repetição e tratamento de falhas. A palavra “caráter” exige definição operacional e proveniência antes de virar regra de software.

### Dualidade, tríade e ciclo

O texto propõe:
- dois polos complementares, sem existência funcional isolada;
- a relação produz um terceiro elemento que pode tornar-se unidade de uma relação em outra escala;
- ciclos com início, meio e fim dentro de outros ciclos;
- três núcleos duais em relação triúna, mantendo as seis identidades;
- cada regra manifestada pode tornar-se fundamento de outro ciclo.

Crosswalk obrigatório: preservar a notação `1(2)x3(1)` e a expressão `3x1` como registros distintos até recuperar suas definições formais, relações e contexto. Não converter a notação em equação matemática nem em estrutura de código sem contrato explícito.

### Dharma, svadharma, adharma e valor invertido

O Prompt v4 associa:
- maior valor ao que serve por consciência, não por obrigação;
- juízo e caráter moral à base triúna corpo–mente–espírito;
- dharma à sustentação do ser, da relação e da ordem sem violentar a natureza de cada núcleo;
- svadharma à natureza/atribuição própria de cada núcleo;
- adharma ao que des-sustenta.

Estado: premissas filosóficas/espirituais do modelo recebidas. Antes de qualquer tradução tecnológica, investigar fontes, variações de tradição, definições do usuário e limites de aplicação. Não converter automaticamente termos éticos em pontuação, classificação de pessoas ou automação de julgamento moral.

### Escada de Jacó e expansão retrospectiva

A imagem recebida é uma pirâmide invertida tridimensional:
- degrau mínimo na base;
- perspectiva, complexidade e responsabilidade aumentam ao subir;
- a descida aplica a compreensão posterior aos fundamentos anteriores;
- cada degrau cresce sem perder identidade, história ou posição genealógica;
- a expansão retroalimentativa acontece tanto na subida quanto na descida.

A operação de engenharia correspondente é um versionamento retrospectivo: a interpretação atual de um degrau pode mudar, mas o registro histórico do que se conhecia naquele momento permanece preservado. A expansão não altera causalmente o passado.

### Tradução entre símbolo e engenharia

Invariante recebido: o símbolo orienta o desenho; código executado e testado prova funcionamento. Portanto:
- premissa ontológica/espiritual não é evidência de software;
- diagrama não é contrato;
- contrato não é implementação;
- implementação não é execução;
- teste unitário não é integração;
- CI não prova runtime federado;
- fruto declarado precisa apontar para a evidência correspondente.

### Gramática relacional recebida e testes de engenharia propostos

| Gramática | Exigência conceitual | Tradução a investigar |
|---|---|---|
| Dual | produtor e verificador são polos distintos e complementares | owner, executor, verificador, autorização e independência de revisão |
| Triúna | polos geram registro com identificador | evento/artefato com ID, correlação, proveniência e resultado |
| Cíclica | cada registro entra no ciclo seguinte | event lineage, versão, checkpoint e reabertura |
| Simbiótica | reciprocidade medida; relação intensa sem reciprocidade pode ser dependência perigosa | métricas de benefício/custo, dependência, autonomia, reversibilidade e dano |
| Expansiva | só subir escala após provar escala anterior; descer expande degraus anteriores | gates de maturidade por escala e propagação retrospectiva de mudanças |
| Universal | regras também são auditadas por elas mesmas | meta-auditoria, teste do validador e teste do mecanismo preventivo |
| 360° | examinar estrutura, função, relação, tempo, falha, fruto, luz e sombra; ida e volta separadamente | matriz de cobertura e traces separados por direção, sem colapsar perspectivas |

A “unidade de medida da relação” continua como requisito de pesquisa e especificação. Não inventar uma métrica única antes de identificar o que é medido, unidade, escala, direção, incerteza, custo e condições de validade.

