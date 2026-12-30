# Lote 005 — aplicação triádica às regras governantes RG-127, RG-128 e RG-129

**Data:** 2026-12-26  
**Fonte:** índice candidato RG-168, commit `4ffa6b6a4dd8a6c2e1bb9c4a48e18db7fbd7bb76` (branch PR #4), campos `summary`, `specification_state=FORMULACAO_RECEBIDA` e `source=correcao_usuario_2026-12-22`.  
**Evidência de aplicação:** CI #51880380877, artifact `ccro-cycle-runtime-evidence`, ID `17885607302`.  
**Escopo:** RG-127, RG-128, RG-129, que governam as 19 propostas RGA derivadas de RG-109.  
**Estado:** P/F/Pu documental; há efeitos de infraestrutura e persistência observados, mas o ciclo global permanece incompleto.

## 1. RG-127 — bloqueio como sinal de transmutação

**Formulação recebida:** “Bloqueio é sinal de transmutação: todo bloqueio gera finding, regra/rota alternativa e novo ciclo; não é destino terminal.”

### Princípio (P)

Bloqueio deve ser tratado como sinal de investigação e transmutação, não como destino terminal nem como justificativa para abandonar o alvo.

### Fundamento (F)

O estado BLOQUEADO descreve uma detecção momentânea. O achado precisa produzir finding, diagnóstico, rota/regra alternativa e novo ciclo. A transmutação não autoriza contornar consentimento, segurança ou exigência de evidência; quando a alternativa depende de fonte/consentimento, o estado correto é aguardar.

### Propósito (Pu)

Converter bloqueios em capacidades corretivas e preventivas reutilizáveis, mantendo o alvo e sua responsabilidade no horizonte.

### Como funciona / o que faz

1. Registrar finding individual com código, detalhe, alvo, fonte e impacto.
2. Diagnosticar a causa.
3. Reutilizar, melhorar ou fundir capacidade existente antes de criar.
4. Gerar regra/rota alternativa com limite e condição de uso.
5. Persistir proposta, proveniência e vínculo ao finding.
6. Enfileirar reaplicação e aguardar evidência/consentimento quando necessário.
7. Testar, validar e reauditar antes de promover estado.

### Aplicação observada

O ciclo RG-109 produziu 19 findings, 19 regras alternativas RGA e 19 rotas alternativas persistidas. As 19 RGA permanecem propostas não executadas; o ciclo semântico do alvo RG-109 não foi concluído.

### Aplicação NOU-RGO / memória

O bloqueio é acolhido e investigado; a ausência de evidência não é tratada como inexistência nem como PASS. A proposta e o finding permanecem preservados até recuperação, autorização, teste e validação.

**Estado:** transmutação documental/persistida demonstrada; execução das rotas nos alvos pendente.

## 2. RG-128 — reaplicação integral no escopo global

**Formulação recebida:** “Após nova regra gerada por erro/bloqueio, enfileirar reaplicação integral sobre todos os elementos do escopo global definido.”

### Princípio (P)

Toda regra nova derivada de erro ou bloqueio deve ser reaplicada a todos os elementos pertinentes do escopo global definido, com resultado individual rastreável.

### Fundamento (F)

Uma correção local pode alterar dependências, relações e comportamentos em outros alvos. A reaplicação exige manifesto explícito, IDs únicos, critérios de pertinência, resultados e evidências por alvo. Fila criada não equivale a ciclo executado.

### Propósito (Pu)

Propagar a correção de forma completa e proporcional, evitando que um núcleo ou alvo local seja tratado como solução global.

### Como funciona / o que faz

1. Fixar versão e escopo do manifesto.
2. Identificar alvos-base, derivados, relações e rotas alternativas.
3. Criar fila com estado individual por alvo.
4. Aplicar a regra e registrar evidência, resultado e efeito.
5. Reconciliar os resultados com o snapshot anterior.
6. Manter pendentes os alvos sem entrada/evidência.
7. Declarar conclusão global somente após todos os critérios.

### Aplicação observada

O ciclo RG-109 criou uma fila de 364 alvos, estado `ENQUEUED_NOT_EXECUTED`. O artefato da fila preserva 364 alvos pendentes. A tentativa RG-150 posterior registrou um ciclo individual concluído e 363 sem resultado, mas o snapshot original da fila não foi atualizado; a finding `STATE-RECONCILIATION-RG150-QUEUE-001` exige um sucessor de fila, sem sobrescrever o original.

### Aplicação NOU-RGO / memória

A nova regra é reaplicada ao horizonte inteiro, mas a falta de resultado em um alvo não prova que ele nunca foi examinado; exige busca e reconciliação. Não contar como concluído sem trace individual.

**Estado:** fila global persistida; reaplicação semântica integral não executada.

## 3. RG-129 — bloqueio não terminal e transição responsável

**Formulação recebida:** “Nenhum item permanece congelado como resultado final; BLOQUEADO descreve detecção momentânea e deve avançar para rota alternativa, reaplicação ou estado de espera por evidência.”

### Princípio (P)

BLOQUEADO é um estado transitório de diagnóstico. O sistema deve buscar uma rota alternativa, enfileirar reaplicação ou aguardar evidência/consentimento, sem congelar o item como resultado final.

### Fundamento (F)

A ausência de fonte, critério, consentimento ou persistência exige espera explícita; não autoriza bypass nem PASS. A transição deve preservar o motivo do bloqueio e a condição necessária para avançar.

### Propósito (Pu)

Manter a evolução possível sem transformar bloqueios em terminais e sem violar limites de segurança, consentimento ou evidência.

### Como funciona / o que faz

- `BLOCKED → ALTERNATIVE_ROUTE` quando há alternativa segura e sustentada.
- `BLOCKED → REAPPLICATION_QUEUED` quando existe regra nova e escopo definido.
- `BLOCKED → WAITING_FOR_EVIDENCE` quando falta fonte, critério, autorização ou recibo.
- `BLOCKED_WITH_REASON` permanece até que a condição de transição seja satisfeita.
- Cada transição recebe evento, fonte, responsável, critério e resultado; nenhum estado é promovido por silêncio.

### Aplicação observada

As 19 rotas alternativas persistidas e a fila de 364 alvos demonstram caminhos não terminais. Oito pré-requisitos canônicos continuam bloqueando o fechamento global; esses bloqueios devem permanecer explícitos e avançar por recuperação de fonte, não por bypass.

### Aplicação NOU-RGO / memória

A ausência de registro ou lembrança gera busca e reintegração; se a fonte não for recuperada, o item permanece UNRESOLVED_SOURCE/WAITING_FOR_EVIDENCE, não é apagado nem declarado inexistente.

**Estado:** rotas e fila persistidas; oito pré-requisitos bloqueados; conclusão global pendente.

## 4. Resultado do lote 005

| Medida | Resultado |
|---|---:|
| Regras governantes RG | 3 |
| Regras com P/F/Pu documental neste lote | 3 |
| Regras alternativas RGA derivadas por RG-127 | 19 |
| Rotas alternativas persistidas | 19 |
| Alvos enfileirados por RG-128 | 364 |
| Ciclos semânticos globais executados | 0 |
| Ciclos individuais concluídos no horizonte mais recente | 1 (RG-150) |
| Alvos sem resultado no resumo da tentativa 005 | 363 |
| Pré-requisitos canônicos bloqueando | 8 |

## 5. Limites e relações

- RG-127, RG-128 e RG-129 estão em estado `FORMULACAO_RECEBIDA` no índice; este adendo organiza P/F/Pu, sem afirmar validação integral.
- As 19 RGA permanecem propostas derivadas persistidas; sua triadização no lote 004 não as torna ativas.
- RG-128 exige manifesto e resultados por alvo; o snapshot original de 364 pendentes permanece imutável.
- RG-129 não elimina bloqueios de consentimento, segurança ou evidência; transforma-os em espera/rota explícita.
- O ciclo RG-109 produziu artefatos persistidos, mas `cycle_executed=false`.
- RG-150 possui um ciclo individual concluído, mas o ciclo global permanece `global_semantic_cycle_completed=false`.
- O conflito 129/134/135/149/168 e os horizontes 270/364/497 continuam abertos.

**Fechamento:** RG-127–129 receberam P/F/Pu e aplicação evidenciada. O ciclo global continua aberto e as findings de sincronização/contagem permanecem pendentes.
