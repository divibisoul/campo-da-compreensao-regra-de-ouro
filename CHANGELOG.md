# Changelog — CC–RO Cycle Engine

## v0.5.0 — 2026-12-22 — CI aprovada
- Reabertura do ciclo sob o contrato de operação integrada CC–RO.
- RG-139–RG-146 recebidas e auditadas; formulações recebidas preservadas e revisões explicitadas.
- RG-140 reformulada para atribuição multidimensional; TRIDEVI-002 não foi resolvido por inferência.
- RG-147 registra elevação integral do horizonte como contrato deste ciclo.
- Referências RG-135–RG-138 registradas como não localizadas, sem inventar formulações.
- Escopo global ampliado para alvos de lacunas de referência e o alvo CCRO-HORIZON-360.
- Novo módulo src/ccro_cycle/horizon.py cria um registro por alvo dentro do mesmo horizonte compartilhado.
- Validador exige investigação CC, metabolização RO, retorno recíproco, releveling 3D, revisão temporal e evidência verificável.
- CI passa a gerar arquivo de fila de horizonte com status pendente e a preservar a distinção entre fila e execução.
- Novo horizonte: 317 alvos previstos, cada um com cycle_executed=false até comprovação individual. Inclui E64–E71/E73, quatro conflitos e os 19 findings do preflight como alvos próprios.

Validação CI: run #51141376760, commit e30edb26894c128632844948525ef726df45e78c, 18/18 testes aprovados. O manifesto persistido e a fila gerada coincidem em 317 IDs/tipos e 31 categorias. Limite: a fila e os registros pendentes não demonstram a execução semântica dos 284 alvos.

## v0.4.0 — 2026-12-22 — CI aprovada
- Preservação integral do Manual Volume I — O Início (Brahma).
- Inclusão documental de RG-130–RG-134 e eventos E55–E59.
- 14 dimensões de auditoria com alvos individualizados.
- Quatro modos de consciência representados como modos analíticos, não compartimentos.
- Alvos globais explícitos para manual, eventos de erro e modelo de classificação de claims.
- Reconciliação histórica: declaração da fonte 134 versus 135 posições inclusivas RG-00..RG-134.
- Conflito TRIDEVI-002 preservado sem resolução inferida.
- Preflight RG-109: 19 findings, 19 rotas, 19 cartões RGA.
- 270 alvos enfileirados; execução semântica individual não demonstrada.
- CI aprovada no run #51136339592 e confirmada na sequência documental #51136529025.
