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
