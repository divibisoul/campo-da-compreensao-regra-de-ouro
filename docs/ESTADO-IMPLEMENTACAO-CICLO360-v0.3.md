# Estado atual — Ciclo 360° / Engine 0.3

## Implementado
- RG-127: bloqueio tratado como finding/sinal, não estado terminal.
- RG-128: fila global inclui todas as RG conhecidas e as regras alternativas recém-geradas.
- RG-129: o motor não retorna `BLOQUEADO` como estado final do processo; persiste rota alternativa e Tocha sucessora.
- Rotas alternativas determinísticas em `recovery_routes/`.
- Cartões de regra alternativa `RGA-*` em `recovery_rules/`.
- Fila de reaplicação global em `reapplications/`.
- Persistência append-only de eventos em `events.jsonl`.
- Tocha sucessora versionada.
- Evidence Binding v0.3: caminho relativo dentro de `evidence/`, arquivo existente e SHA-256 conferido.

## Estado verificado
- CI: [run #51133177584 — success](https://github.com/divibisoul/campo-da-compreensao-regra-de-ouro/actions/runs/51133177584).
- 12 testes aprovados.
- Preflight RG-109: 19 findings, 19 rotas, 19 cartões RGA.
- Reaplicação global: 254 alvos, incluindo os 19 novos cartões RGA.
- Cycle ID: `CYC-690b2062defb46a0865e7ad2494cf24c`.
- Estado: `TRANSMUTADO_REAPLICACAO_INTEGRAL_PENDENTE`.
- `cycle_executed=false`; `terminal_blocked=false`.

## Ainda não executado
- Os 254 ciclos/aplicações individuais da fila global.
- Fechamento completo de RG-109.
- Recuperação literal das formulações originais RG-31, RG-32 e RG-99–RG-102.
- Recuperação de critérios dos três portões, 9 fases SDTAN, 14 dimensões e 8 estados.
- Persistência permanente, no Git, de cada resultado individual do lote; os detalhes desta execução estão em artefato externo com retenção de 90 dias e no log resumido versionado.

## Regra de interpretação
O que passou foi o mecanismo de transmutação de bloqueios, persistência de rotas e enfileiramento da reaplicação integral. Isso não é a mesma coisa que a execução integral dos 254 alvos.


## Atualização pelo Manual Volume I — 2026-12-22
- Texto integral recebido preservado em `docs/MANUAL-VOLUME-I-O-INICIO-BRAHMA-RECEBIDO.md`.
- Dados estruturados em `data/manual-volume-i-brahma.v1.json`.
- RG-130..RG-134 adicionadas ao índice do corpus; ciclo_executed=false.
- Contagem analítica recalculada: RG-00..RG-134 = 135 identificadores.
- Declaração original "RG totais 134" preservada como claim; conflito COUNT-005 registrado.
- 14 dimensões de auditoria do capítulo 7.3 adicionadas ao manifesto.
- Escopo de reaplicação previsto: 259 alvos (254 anteriores + 5 novas RG).
- Nenhum ciclo semântico individual foi declarado executado por esta atualização.
- E55–E59 e RG-130–RG-134 estão recebidas/documentadas, não validadas operacionalmente.
