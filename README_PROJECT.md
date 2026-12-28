# Projeto CC–RO

Este repositório é o núcleo independente do **Campo da Compreensão (CC) + Regra de Ouro (RO)**.

## Fundamento de operação

CC e RO são distinções analíticas de uma operação integrada. O Campo investiga; a Regra de Ouro metaboliza; o resultado retorna ao Campo e reabre o horizonte. Nenhuma aplicação substantiva é completa com apenas um desses movimentos.

No modelo, observador e observado participam do Campo. A autoauditoria deve corrigir os próprios mecanismos e registrar efeitos verificáveis, preservando a distinção entre premissas ontológicas, hipóteses e resultados tecnológicos.

## Integridade

- Preservação aditiva e não destrutiva: fontes, versões, conflitos, genealogias e proveniência não são apagados.
- Evidência verificável: conceito, documento, teste de software, persistência, ciclo individual e operação global são estados diferentes.
- Ausência de fonte gera finding e rota alternativa, nunca uma formulação histórica inventada.
- Bloqueio é sinal para transmutação e reabertura, não estado terminal.
- Nenhum alvo recebe `cycle_executed=true` apenas por estar no escopo ou na fila.
- Premissas internas do modelo não são apresentadas como conclusões científicas.
- Tradição, fonte, identidade, função, relação e analogia do modelo permanecem distintas.

## Documentação e recuperação

- [Estado inicial](docs/ESTADO-INICIAL.md)
- [Plano de reconstrução](docs/PLANO-DE-RECONSTRUCAO.md)
- [Auditoria dos 19 órgãos](docs/CCRO-19-ORGAN-SEMANTIC-AUDIT-2026-12-27.md)
- [Protocolo de autoauditoria e recuperação](docs/CCRO-SYMBIOTIC-SELF-AUDIT-RECOVERY-PROTOCOL-2026-12-28.md)
- [Autoaplicação da RO ao CC — sete mecanismos com F→P→L→R, manifestação e reabertura](docs/CCRO-RO-SELF-APPLICATION-RECOVERY-2026-12-28.md)
- [Registro JSON](data/ccro-self-application-recovery.v1.json)
- [Schema JSON](schemas/ccro-self-application-recovery.v1.schema.json)
- [Validador e testes](src/ccro_cycle/self_application_recovery.py), [testes automatizados](tests/test_self_application_recovery.py)

## Estado de evidência

A implementação na branch de recuperação registra controles documentais e um validador executável para os sete achados. O CI run #4 (`52409938569`) concluiu SUCCESS: 10 testes específicos e validação do schema e do registro. Essa manifestação não equivale a integração runtime global, proteção da main confirmada ou frutos federados observados. PR #47 permanece Draft e empilhada sobre PR #41.

