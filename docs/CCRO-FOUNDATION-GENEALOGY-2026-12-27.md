# Genealogia recursiva dos fundamentos CC–RO — 2026-12-27

## Objetivo

Acrescentar uma estrutura verificável na qual cada fundamento registrado possua sua própria genealogia: fundamentos internos, princípios, leis e regras situadas. A estrutura é aditiva e preserva os registros anteriores.

## Estado inicial recuperado

O registro corrente contém três fundamentos:

- `F-BS-001` — Possibilidade relacional.
- `F-IDENTITY-001` — Identidade preservada.
- `F-PROVENANCE-001` — Proveniência verificável.

Cada um recebeu um registro em `domain_registry.recursive_foundation_registry.records`, com referências aos princípios, leis e regras já existentes, além da topologia dual-triuna completa.

## Lacunas preservadas

Os treze slots `CORE-01..CORE-13` continuam sem nomes, definições e proveniência canônica recuperados. A genealogia interna de fundamentos está marcada `BLOCKED_SOURCE`; nenhuma identidade foi inventada para preencher esses slots.

As listas de princípios, leis e regras estão `REGISTERED_PARTIAL`, com os inventários não reconciliados explicitamente registrados. Isso não significa completude.

## Relações entre fundamentos

As três relações entre pares de fundamentos foram registradas como `PROPOSED_NOT_VALIDATED`. O contrato exige reciprocidade e cobertura dos pares, mas não promove proposta a relação observada ou validada.

A contenção genealógica entre fundamentos deve ser acíclica para impedir expansão recursiva sem limite. Relações recíprocas e ciclos de feedback permanecem permitidos no grafo relacional separado.

## Invariantes

- Cada fundamento tem exatamente um registro genealógico.
- Cada registro declara os quatro níveis internos, mesmo quando uma fonte está bloqueada.
- Toda referência resolve para o tipo de registro correto.
- Os três núcleos duais e as seis identidades são preservados em cada fundamento.
- A proveniência e o estado epistêmico são preservados.
- Lacunas explícitas não são convertidas em conclusões.
- Frutos, relações, regras e fundamentos mantêm identidades distintas.

## Empacotamento

O contrato `data/relational-core.v1.json` também é empacotado como recurso Python em `ccro_cycle.data`. Um teste de paridade garante que a cópia distribuível seja byte a byte idêntica à fonte versionada. A função `ccro_cycle.load_relational_core_model()` carrega o recurso sem depender de caminhos locais.

## Limites

A implementação estrutural e seus testes não demonstram por si só manifestação semântica, persistência operacional no SOUL ou validação de todas as raízes históricas. Esses pontos permanecem explicitamente pendentes.
