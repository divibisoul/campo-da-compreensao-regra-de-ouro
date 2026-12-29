# Regra da Recursividade dos Mecanismos — especificação de trabalho

**Identidade:** CCRO-MECHANISM-RECURSIVITY-001  
**Estado:** HIPÓTESE / PROPOSTA NÃO CANONIZADA  
**Escopo:** contrato relacional e validação estática do ciclo gerador; sem alegação de persistência ou execução no runtime distribuído.

## Objetivo

Manter cada mecanismo — preventivo, generativo ou de outra classe registrada — sujeito à investigação dos próprios efeitos, sem permitir que proteção se torne rigidez ou que geração se torne instabilidade.

## Fundamentos operacionais

1. Reconhecer não é assimilar; assimilar não é transmutar.
2. Acolhimento permanece ativo durante todos os estágios e reabre a investigação quando surgem relações, evidências, contradições ou efeitos novos.
3. A progressão identificada → investigada → assimilada → projetada → aplicada → testada → validada exige evidência própria em cada transição.
4. A reavaliação pode reabrir um estado anterior, mas deve preservar motivo, proveniência e histórico append-only.
5. Todo mecanismo é auditável, inclusive os mecanismos de auditoria, proteção e evolução.
6. Mecanismos preventivos devem testar excesso de restrição, falsos positivos e supressão de possibilidades legítimas.
7. Mecanismos generativos devem testar mudança sem sustentação, instabilidade, deriva e mutação sem limites.
8. Prevenção e geração auditam seus próprios efeitos e os efeitos uma da outra.
9. Efeitos adversos ou não sustentados pausam somente o mecanismo/alegação afetada; retomada exige análise da causa, condições revisadas, testes de regressão, evidência e proveniência.

## Contratos

- `continuous_welcome`: acolhimento ativo nos sete estágios, com reabertura por novas relações, evidências, efeitos, contradições ou limites.
- `knowledge_state_machine`: sete estados ordenados e seis transições adjacentes; validação sempre limitada ao escopo e evidência declarados.
- `mechanism_recursivity`: cobertura de todos os mecanismos registrados, auditoria própria e recíproca, modos de falha preventivos/generativos, gate de pausa e condições de retomada.

## Interfaces

- `validate_knowledge_state_transition(state_machine, current_state, next_state, evidence)`: valida uma única transição adjacente e os campos probatórios exigidos.
- `validate_knowledge_state_reopening(state_machine, current_state, target_state, reason, provenance)`: permite reabrir estado anterior com justificativa e proveniência, sem apagar histórico.
- `validate_domain_registry`: integra os três contratos ao preflight já existente.

## Limites e não objetivos

- Não canonizar a regra proposta.
- Não alterar os 19 órgãos, três portões, oito estados ou inventários históricos sem fonte canônica.
- Não criar log persistente, ledger de eventos ou runtime novo nesta alteração.
- Não declarar eficácia, validação universal ou implantação em N01–N07/SARA.
- Não converter analogias ou premissas metafísicas em evidência empírica.

## Critérios de aceitação

1. Contratos incompletos, cobertura de mecanismos incompleta e bypass de autoauditoria falham fechados.
2. A transição de estado só avança um passo e exige todas as evidências definidas para esse passo.
3. Reabertura para estado anterior exige motivo e proveniência e declara preservação append-only.
4. O acolhimento cobre todos os sete estágios e não termina na entrada.
5. Cada mecanismo registrado está incluído na cobertura auditável.
6. Documentação distingue contrato/validador de execução persistente.


## Semântica dos estados

- `IDENTIFIED`: elemento reconhecido, ainda não assimilado.
- `INVESTIGATED`: relações, condições, limites, possibilidades, efeitos e proveniência examinados.
- `ASSIMILATED`: elemento integrado com coerência a fundamentos e relações existentes.
- `PROJECTED`: capacidade desenhada, ainda não aplicada.
- `APPLIED`: capacidade usada em operação concreta.
- `TESTED`: saídas examinadas contra critérios definidos.
- `VALIDATED`: evidência suficiente somente dentro do escopo declarado.

A transição é adjacente e evidence-gated. Reabertura para estado anterior requer motivo, proveniência e histórico append-only.

## Matriz recíproca

A auditoria é quatro vias: preventivo audita preventivo; preventivo audita generativo; generativo audita preventivo; generativo audita generativo. O próprio mecanismo de auditoria está incluído no conjunto de mecanismos auditados.
