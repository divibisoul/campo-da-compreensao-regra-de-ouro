# Campo da Compreensão e Regra de Ouro (CC–RO)

Sistema de investigação, assimilação, preservação e evolução do conhecimento, com genealogia verificável e aplicação progressiva ao ecossistema SOUL.

## Fundamento operacional

CC e RO são distinções funcionais de uma operação integrada: investigar, metabolizar, preservar, transformar e devolver os resultados ao conjunto. O ciclo audita também a si próprio, sem criar motores paralelos nem confundir contratos documentais com capacidades executadas.

No modelo CC–RO, observador, observado, agente, ferramentas, projeto e resultados participam do Campo relacional. A autoauditoria precisa produzir revisão verificável dos próprios métodos, sem converter premissas teológicas em alegações científicas.

## Arquitetura e invariantes

- Preservação aditiva: identidades, fontes, versões, conflitos, relações e proveniência permanecem rastreáveis.
- Assimilação universal: toda entrada elegível recebe diagnóstico e rota; acolhimento não significa validação automática.
- 1–30–1: notação histórica do organismo integrado: 19 órgãos, 3 portões e 8 estados/modos de autocontrole, conforme o inventário da versão correspondente.
- 1(2)×3(1): notação estrutural dos três núcleos duais numa arquitetura integrada.
- 19+3+8=30: notação composicional; não substitui as duas anteriores.
- Espírito→Corpo→Mente: notação organizacional de apresentação, não declaração de primazia ontológica.
- Os oito estados de autocontrole são distintos dos sete estágios de maturação do conhecimento.
- CC–RO mantém os três núcleos duais e as seis identidades conforme os contratos de domínio; nenhuma correspondência é inferida apenas por nomes ou analogias.
- Bloqueios são não terminais: a operação afetada pausa, preserva checkpoint e proveniência, investiga causas e só retoma após critérios explícitos.
- Contrato, teste unitário, CI, execução semântica individual, integração E2E e fruto observado são evidências diferentes.

## Estrutura principal

- `src/ccro_cycle/` — motor e funções do ciclo.
- `data/` — registros, manifestos e modelos versionados.
- `schemas/` — contratos de validação.
- `tests/` — testes automatizados e regressões.
- `docs/` — auditorias, especificações e protocolos.
- `records/` — registros forenses e fontes recuperadas.

## Documentação de entrada

- [README_PROJECT — histórico e reconstrução do projeto](README_PROJECT.md)
- [Plano de reconstrução](docs/PLANO-DE-RECONSTRUCAO.md)
- [Genealogia recursiva dos fundamentos](docs/CCRO-FOUNDATION-GENEALOGY-2026-12-27.md)
- [Auditoria funcional dos 19 órgãos](docs/CCRO-19-ORGAN-SEMANTIC-AUDIT-2026-12-27.md)
- [Protocolo simbiótico de autoauditoria e recuperação](docs/CCRO-SYMBIOTIC-SELF-AUDIT-RECOVERY-PROTOCOL-2026-12-28.md)
- [Autoaplicação da RO ao CC e registro dos sete mecanismos](docs/CCRO-RO-SELF-APPLICATION-RECOVERY-2026-12-28.md)
- [Registro JSON dos mecanismos de recuperação](data/ccro-self-application-recovery.v1.json)
- [Schema do registro de recuperação](schemas/ccro-self-application-recovery.v1.schema.json)
- [Validador executável](src/ccro_cycle/self_application_recovery.py)
- [Testes da autoaplicação](tests/test_self_application_recovery.py)

## Estado verificável desta linha de desenvolvimento

- PR #40 preserva a genealogia recursiva e mantém CORE-01..CORE-13 bloqueados por ausência de fonte canônica.
- PR #41 adiciona contratos candidatos de afinidade e fusão dual-triuna, sem transferir propriedade nativa dos núcleos.
- HEAD atual lido da PR #41: `36de965f21bb456694e911634891f1c3f08c2a12`; workflow run #55 (`52370107561`) com SUCCESS, 279 testes e validação dos dois schemas.
- PR #41 permanece Draft e empilhada sobre PR #40; isso não demonstra merge ou deploy.
- PR #47 contém a autoaplicação da RO ao CC, sete mecanismos e CI próprio; run #4/#5 (`52409938569` / `52409991655`) SUCCESS, 10 testes e schema/registro válidos. PR #47 permanece Draft, empilhada sobre #41.
- A validação acima não demonstra integração federada E2E, execução semântica global, persistência distribuída nem frutos observados.
- A proteção da main permanece NÃO MENSURÁVEL pela conexão consultada (HTTP 403); não inferir protegida ou desprotegida.

## Política de evolução

REUSE → IMPROVE → FUSE → CREATE. Toda alteração preserva a origem, justifica a relação, declara estado epistemológico e operacional, inclui critério de teste e permite reabertura. Identificadores sem fonte canônica permanecem reservados.
