# Design — Execução semântica rastreável da série de 150 ciclos CC–RO

**Data:** 2026-12-25  
**Estado:** proposta técnica autorizada para implementação aditiva nesta branch.  
**Base preservada:** `integration/ro-ciclo-05-prequestion-audit-2026-12-24@5b24194fd1ba9cebdd6fefb91457551055c84643` (PR #8; branch dependente).

## Intenção

Permitir que o horizonte CC–RO receba e valide resultados semânticos reais, registrados por alvo, segundo a fórmula integral da Regra de Ouro:

`R(n+1) = F(T(I(A(O,C),C),C),C)`.

A série contém até 150 ciclos sequenciais. Cada ciclo é uma reavaliação integral dos alvos do horizonte compartilhado; a execução local, a fila e a CI nunca equivalem à conclusão semântica do ciclo.

## Contrato funcional da fórmula

Cada alvo de cada ciclo deve fornecer:
- **O — Objeto:** identidade, tipo, fonte, escopo, contexto, dependências e restrições.
- **C — Constantes:** C1 preservação de histórico/proveniência/evidência; C2 assimilação universal de toda entrada. Como C aparece quatro vezes na fórmula aninhada, C1 e C2 precisam ser explicitamente reaplicadas em A, I, T e F, com resultado e evidência em cada nível.
- **A — Auditoria Forense:** findings, evidência, causas e incertezas.
- **I — Inventário:** fontes, itens, dependências e cobertura.
- **T — Transmutação:** dual funcional fundamentado; escolha entre REUTILIZAR, MELHORAR, FUNDIR ou CRIAR, ou justificativa de nenhuma ação; aplicação, testes e validação.
- **F — Fusão por Semelhança:** capacidades integradas, relações, propagação contextual, efeitos, custos/riscos e lacunas residuais.
- **Assimilação universal:** classificar e integrar também êxitos, entradas neutras, descobertas, novas perspectivas, relações e contexto; não apenas falhas. Assimilar não significa adotar automaticamente como fato.
- **Quatro operações recursivas:** registrar resultados próprios para CC×RO, RO×CC, CC×CC e RO×RO em cada alvo, com evidência.
- **Autoaplicação:** reaplicar o contrato à fórmula, executor, validador e série.

Cada ciclo também deve assimilar explicitamente as entradas que iniciaram a revisão, com classe, conteúdo, efeito evolutivo, disposição, fonte e evidência; essa absorção global não substitui a absorção por alvo. O resultado de cada alvo também deve conter investigação CC, metabolização RO, retorno recíproco, revisão passado/presente/futuro, releveling nas três dimensões do horizonte e estado sucessor explícito que alimenta R(n+1). O ciclo seguinte herda o hash do estado sucessor anterior e declara como o assimilou.

## Abordagem escolhida

**REUTILIZAR e MELHORAR `horizon.py`:** ele já contém `apply_target_completion`, `validate_target_completion` e `validate_horizon_completion`. A extensão deve compor essas capacidades numa aplicação de ciclo integral e persistir o registro de modo append-only.

Abordagens não escolhidas:
1. Substituir `engine_v2.cycle()`: incorreto, pois sua função atual é preflight, geração de rotas de recuperação e enfileiramento.
2. Criar um módulo M11: desnecessário; a execução integra M01–M10 existentes.

## Regras de aceitação

1. Exigir exatamente um resultado por alvo do manifesto; IDs ausentes, repetidos ou extras impedem o ciclo integral.
2. Exigir assimilação documentada das entradas recebidas no nível do ciclo e os seis estágios O/C/A/I/T/F, com aplicação explícita de C1/C2 em cada alvo.
3. Validar evidências por caminho relativo e SHA-256, reutilizando `verify_evidence_refs`.
4. Exigir CC, RO, retorno, revisão temporal e releveling 3D por alvo.
5. Exigir uma série identificada, ciclo 1–150 em sequência, `previous_cycle_id` coerente e um gatilho real (novo finding, validação falha, nova evidência ou expansão de escopo), conforme o anti-loop do backup mestre.
6. Marcar `cycle_executed=true` apenas quando todos os alvos passarem. Caso contrário, manter `HORIZON_INCOMPLETE`, preservar resultados pendentes e persistir o trace O/C/A/I/T/F integral de todo alvo que recebeu resultado, inclusive quando sua validação ainda estiver pendente.
7. Persistir tentativas incompletas em trilha separada de tentativas, sem consumir o número do ciclo completo; persistir ciclos completos em ledger próprio, append-only e encadeado por SHA-256. Cada resumo de alvo concluído deve ter um registro detalhado correspondente, com o mesmo estado e trace integral. Um ciclo lógico só avança quando concluído integralmente.
8. Exigir absorção universal de entradas, as quatro operações CC×RO/RO×CC/CC×CC/RO×RO e autoaplicação em cada alvo. Não preencher critérios desconhecidos dos três portões, nove fases SDTAN, oito estados, seis classes ou ENR/MRO/RE. Esses requisitos continuam bloqueantes até recuperação de fonte canônica.
9. Autoaplicar o mesmo contrato à própria série, validador e registros produzidos.

## Não objetivos

- Não gerar raciocínio semântico automaticamente nem simular evidência.
- Não alterar a fórmula histórica, regras RG, identidades, versões ou histórico.
- Não tratar os quatro modos de consciência já identificados como os oito estados epistemológicos ausentes.
- Não declarar a série de 150 concluída pela existência de 150 arquivos, filas ou testes.

## Arquivos previstos

- Modificar: `src/ccro_cycle/horizon.py` — função integrada de aplicação e persistência.
- Criar: `tests/test_horizon_semantic_cycles.py` — cobertura RED/GREEN para fórmula, constantes nos quatro níveis, absorção universal, operações recursivas, fontes canônicas confiáveis, cobertura, tentativas incompletas, preservação de traces completos por alvo, cadeia sucessora e integridade.
- Criar: `docs/superpowers/plans/2026-12-25-semantic-cycle-series-150.md` — plano rastreável.


## 12. Emenda de escopo — ciclo por degrau, horizonte cumulativo

**Proveniência:** correção posterior e explícita do usuário sobre a Escada de Jacó. Esta emenda preserva a decisão histórica de ciclo integral descrita acima, mas a substitui como contrato operacional vigente. O texto original permanece para proveniência; não deve continuar comandando a implementação nova.

### 12.1 Distinção entre horizonte e passagem

O manifesto global continua preservando todos os alvos (atualmente 364). Esse inventário é o campo total de relações possíveis, não a lista obrigatória de alvos a reexecutar em cada ciclo.

Cada ciclo da série CCRO-150 trabalha **um único degrau ou uma revisitação identificada** e somente os alvos diretamente relacionados a essa passagem. Os demais alvos mantêm exatamente seus estados anteriores; não são reclassificados como findings por não terem sido revisitados.

### 12.2 Contrato de escopo do ciclo

Cada ciclo contém um bloco rung_pass com:
- rung_id e rung_ordinal;
- action: APPEND_NEXT_RUNG ou REVISIT_EXISTING_RUNG;
- traversal_direction: ASCENDING ou DESCENDING;
- target_ids: conjunto não vazio, único e contido no manifesto global;
- layer_content, provenance e source_refs;
- axis_additions: apenas os eixos altura, comprimento e/ou profundidade efetivamente ampliados;
- relations_added: somente relações descobertas ou revistas nessa passagem;
- frontier_before e frontier_after.

APPEND_NEXT_RUNG só aceita o ordinal imediatamente seguinte à fronteira e cria exatamente um degrau. REVISIT_EXISTING_RUNG só aceita um degrau existente e acrescenta uma camada sequencial; não altera a fronteira mais alta, mesmo quando a direção do percurso é DESCENDING.

### 12.3 Validação local e estado global separados

O ciclo pode receber cycle_executed=true quando todos os alvos do seu escopo local passam pela fórmula integral, pelas evidências e pelo contrato do degrau. O estado global do horizonte é calculado separadamente e só se torna completo quando todos os alvos globais tiverem sido efetivamente cobertos ao longo da série.

Usar estados distintos:
- LADDER_STEP_CC_RO_COMPLETED: a passagem local terminou;
- HORIZON_INCOMPLETE: ainda há alvos globais sem aplicação;
- WHOLE_HORIZON_CC_RO_COMPLETED: todo o inventário global foi coberto e validado.

A conclusão local nunca promove automaticamente o horizonte inteiro.

### 12.4 Fórmula integral por alvo local

Cada alvo realmente incluído em rung_pass.target_ids continua sujeito à fórmula integral:
R(n+1)=F(T(I(A(O,C),C),C),C).
C1 e C2 devem operar em A, I, T e F; as quatro operações recíprocas e sua autoaplicação devem ser registradas; evidências devem ser verificadas por SHA-256. A redução do escopo não reduz a profundidade da fórmula aplicada ao alvo.

### 12.5 Dimensões sem varredura indiscriminada

A passagem registra os 14 domínios de auditoria, os 27 posicionamentos e os 30 modos como mapa global. Para o degrau em foco, cada domínio/posição/modo recebe estado ASSESSED, NOT_APPLICABLE com justificativa ou UNASSESSED. Somente os itens pertinentes recebem investigação aprofundada naquela passagem; os demais permanecem visíveis e pendentes, sem serem tratados como falhas.

Altura, comprimento e profundidade são os eixos constitutivos da escada. Uma passagem pode ampliar um eixo específico e deixar os outros intactos. As próprias definições dos três eixos também são versionadas e podem crescer. Não exigir varredura 3×3×3, temporal/processual/espacial completa ou 360° em cada degrau.

### 12.6 Série de 150 ciclos

Os 150 ciclos são até 150 transições semânticas válidas e sequenciais. Não equivalem a 150 degraus, 150 varreduras globais nem 150 repetições do mesmo trabalho. Uma transição pode:
- avançar para o próximo degrau sustentado;
- aprofundar o degrau atual;
- revisitar um degrau anterior a partir de uma perspectiva mais ampla;
- propagar uma descoberta para relações diretamente afetadas.

Toda passagem acolhe qualquer classe de entrada; o roteamento determina onde ela é relevante. Acolhimento universal não exige varredura universal em toda passagem.

### 12.7 Preservação e migração

O contrato anterior de cobertura global por ciclo permanece preservado como versão histórica e pode ser usado em auditorias globais explicitamente solicitadas. O contrato vigente da série CCRO-150 é o ciclo por degrau. Não reescrever eventos anteriores, não promover tentativas antigas a ciclos completos e não converter retrospectivamente os 364 alvos em resultados concluídos.
