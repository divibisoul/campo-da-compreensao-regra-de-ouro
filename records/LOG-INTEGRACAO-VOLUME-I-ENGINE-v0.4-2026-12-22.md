# Registro de integração — Manual Volume I / Engine v0.4.0

Data: 2026-12-22

## Fonte preservada
- `docs/MANUAL-VOLUME-I-O-INICIO-BRAHMA-RECEBIDO.md` — texto integral recebido.
- `data/manual-volume-i-brahma.v1.json` — estrutura por capítulo, eventos, regras, estados e pendências.
- `docs/AUDITORIA-VOLUME-I-E55-E59.md` — auditoria de claims, dimensões, contagens e conflito Tridevi.

## Corpus
- RG-130–RG-134 adicionadas a partir de E55–E59.
- RG-00..RG-134 = 135 IDs inclusivos.
- A declaração original de 134 permanece preservada como claim; COUNT-005 registra a divergência.
- Seis formulações históricas (RG-31, RG-32, RG-99..RG-102) continuam ausentes; rotas alternativas não são equivalentes às fontes originais.

## Alterações no escopo
- 14 dimensões de auditoria individualizadas.
- Quatro modos analíticos de consciência (fenomenal, acesso, autoconsciência, meta) individualizados, sem confundir com as 14 dimensões de auditoria.
- Manual Volume I, E55–E59 e modelo de classificação de claims adicionados como alvos.
- Slots de estado descritos como estados de claims, com definições canônicas ainda pendentes.

## CI
- Engine/package: 0.4.0.
- Workflow: [#51136339592 — success](https://github.com/divibisoul/campo-da-compreensao-regra-de-ouro/actions/runs/51136339592).
- Commit validado: `60274b962876a7a05caee0673e61af71334c8c05`.
- 12 testes aprovados.
- Preflight RG-109: 19 findings, 19 rotas, 19 cartões RGA.
- Ciclo: `CYC-07856d1e7c5d427995d1d19d505af855`.
- Reaplicação: `REAPPLY-CYC-07856d1e7c5d427995d1d19d505af855`.
- Alvos: 270; estado `ENQUEUED_NOT_EXECUTED`.
- Artefato ID `17579781825`; SHA-256 `804900e203ba2e0f1c10a100019c3a1510bc62b9ffa9d61038e22ba6be58476c`; expiração 2027-03-22.

## Conflito preservado
TRIDEVI-002: a função de integração atribuída a Parvati na preservação de Vishnu contrasta com a associação explícita de Parvati a Shiva e a existência de Lakshmi como Śakti paralela de Vishnu. Não resolvido por inferência.

## Limite operacional
O CI validou o motor, o preflight, a persistência e o enfileiramento. Os 270 alvos ainda não foram executados individualmente. Nenhuma regra nova recebeu `cycle_executed=true`.
