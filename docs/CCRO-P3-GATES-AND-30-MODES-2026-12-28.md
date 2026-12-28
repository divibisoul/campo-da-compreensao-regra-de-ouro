# P3 — Contrato dos três portões e da estrutura 1–30–1

**Data:** 2026-12-28  
**Branch:** `feat/ccro-gate-order-contract-stack-20261228`  
**Base:** PR #42, reconciliação U1–U2–U3  
**Estado:** `IMPLEMENTED_PENDING_CI`

## 1. Fonte U1 recuperada

O usuário definiu três perguntas, critérios centrais e ordem obrigatória:

| Ordem | Portão | Pergunta | Critérios definidos pelo usuário |
|---:|---|---|---|
| 1 | **Minério de verdade** | É minério de verdade? | Origem e evidência. |
| 2 | **Evolução sem abuso** | Pode evoluir sem virar abuso? | Limites e cobertura, incluindo riscos, duplicações e conflitos. |
| 3 | **Completude** | A mudança está completa? | Identidade, finalidade, testes e aposentadoria. |

A ordem não pode ser invertida nem saltada. Não basta ter três resultados: cada resultado deve identificar o portão correto e respeitar a sequência.

### Falha, recuperação e reentrada

Quando um portão não passa:
1. registrar o evento E* e a lacuna;
2. criar ou reutilizar uma RG alternativa;
3. reaplicar o escopo;
4. o CC corrige a lacuna;
5. a RO reintegra a correção;
6. reavaliar o portão antes de retomar.

Restrições preservadas:
- GATE-1: nunca declarar PASS sem evidência;
- GATE-2: nunca contornar consentimento ou segurança;
- GATE-3: nunca declarar completo com campos faltantes.

As rotas `failure_route` e as cláusulas `never` de `manifestations.v6.json` continuam sendo a fonte de detalhes adicionais. Os checks técnicos novos são marcados como proposta de engenharia, não como nova definição canônica do usuário.

## 2. Implementação U3 nesta branch

### 2.1. Configuração

`data/engine-config.v1.json` agora contém:
- os três portões na ordem U1;
- nome e pergunta exatos;
- `user_defined_criteria` separados de `proposed_operational_checks`;
- rotas de falha e cláusulas `never`;
- `gate_sequence` explícita;
- ciclo de recuperação E*→RG→reaplicação→correção CC→reintegração RO.

As verificações técnicas propostas (por exemplo, hash de fonte, cobertura e resolução de duplicações) não são apresentadas como texto original do usuário.

### 2.2. Validação de sequência e conteúdo

`src/ccro_cycle/engine_v2.py`:
- fixa `EXPECTED_GATE_SEQUENCE=(GATE-1,GATE-2,GATE-3)`;
- valida a ordem da configuração;
- valida nome, pergunta e critérios U1 de cada portão;
- valida a ordem de `gate_results` quando os três resultados estão presentes;
- recusa inversão, salto, ID ausente ou conteúdo alterado;
- mantém os requisitos já existentes de status e evidência.

A ausência de `gate_results` continua sendo uma lacuna de artefato, não um resultado PASS nem uma inversão fictícia.

### 2.3. Estrutura 1–30–1

`build_global_reapplication_targets` mantém os 30 modos no mesmo horizonte:
- 19 órgãos;
- 3 portões;
- 8 claim-state slots.

Os alvos agora carregam os nomes/definições disponíveis em `manifestations.v6.json`:
- os portões carregam nome, pergunta, critérios U1, rota de falha e sequência;
- os oito slots carregam nome e significado recuperados;
- o campo `model_axis_variant` preserva a classificação antiga como variante;
- `axis_assignment_status=NOT_USER_CANONICAL` impede tratar essa distribuição como definição do usuário.

A presença dos 30 alvos em uma estrutura não significa que 30 mecanismos tenham sido executados. Todos permanecem `cycle_executed=false`.

## 3. Oito claim states: limite epistêmico

Nomes recuperados:
`REAL`, `PROJETADO`, `HIPÓTESE`, `NÃO MENSURÁVEL`, `INDETERMINADO`, `NÃO DEMONSTRADO`, `BLOQUEADO`, `NEGADO`.

O contrato de eixos descreve quatro eixos: `EVIDENCE_EPISTEMIC`, `OPERATIONAL`, `DECISIONAL` e `CONSENT`. Ele classifica claims, não entidades, e permite que uma claim ocupe mais de um eixo.

- `BLOQUEADO` é um impedimento não terminal;
- `NEGADO` é uma decisão explícita de não realizar;
- `BLOQUEADO ≠ NEGADO`;
- a distribuição 6/1/1 do manifesto é uma variante histórica do modelo;
- 4/2/2 foi proposta anterior do assistente, não uma correção do usuário;
- nenhuma distribuição de classes é canonizada como atribuição do usuário.

A máquina de sete estados de conhecimento em `relational_core` continua separada dos oito claim-state slots.

## 4. Limites que permanecem bloqueados

- Nove fases SDTAN: `sdtan_phases=null`; definições canônicas ainda não recuperadas.
- Quatorze dimensões de auditoria: `audit_dimensions=null`; faltam nomes, critérios, métodos e evidências.
- Aposentadoria, Quarentena e reparo de falso positivo continuam gaps dos órgãos RO-ORG-05, RO-ORG-11 e RO-ORG-12.
- Nenhum ciclo semântico individual dos 19 órgãos foi executado.
- Nenhum fruto foi promovido de hipótese/não observado.

## 5. Testes adicionados

- configuração correta e resultados na ordem U1;
- rejeição de inversão/salto nos resultados;
- rejeição de ordem alterada na configuração;
- rejeição de nome/pergunta/critérios alterados;
- verificação dos 3 portões, 8 nomes e 19 órgãos no mesmo conjunto de 30 alvos;
- confirmação de `cycle_executed=false` para os 30 modos.

O modelo relacional canônico e a cópia empacotada foram atualizados juntos para preservar igualdade byte a byte; source pins de código/teste foram atualizados.

## 6. Critério de saída

P3 só passa após:
1. suíte completa verde;
2. smoke test verificar a ordem GATE-1→GATE-2→GATE-3;
3. smoke test verificar 19+3+8=30 alvos e `cycle_executed=false`;
4. source pins e cópia empacotada conferidos;
5. nenhuma promoção das fases/dimensões ainda desconhecidas.

**P4 não deve começar antes da validação deste gate.**


## 7. Primeira execução de CI e correções

O primeiro run do PR #45 executou 246 testes e encontrou 2 failures:
1. o teste antigo exigia `BLOCKED_SOURCE` para todos os 30 alvos; foi corrigido para distinguir 19 órgãos bloqueados, três portões com fonte/definição recuperada e oito nomes/significados de claim-state recuperados;
2. um teste de preflight ainda esperava 24 source refs, embora o contrato agora registre 27; a expectativa foi atualizada.

Os source pins dos dois testes foram atualizados no modelo relacional e a cópia empacotada foi sincronizada byte a byte. O HEAD posterior ainda precisa de uma nova execução; P3 permanece `IMPLEMENTED_PENDING_CI`.


### 7.1. Segunda execução de CI e correção do fallback

O run #23 executou 246 testes e encontrou 1 failure: o teste passava um `repository_root` temporário para isolar proveniência; o fallback semântico procurava `manifestations.v6.json` somente nesse diretório e não encontrava os oito estados completos.

Correção: o loader agora procura primeiro no root informado e, se ausente, no root canônico do repositório. Assim, a proveniência de um fixture temporário não elimina a semântica canônica dos portões/estados.

O source pin de `engine_v2.py` foi atualizado no modelo relacional e a cópia empacotada foi sincronizada. O HEAD posterior ainda requer CI.


### 7.2. Terceira execução de CI e correção da expectativa de inventário

O run #32 executou 246 testes e encontrou 1 failure: o teste ainda esperava estados fixos `RECEIVED_NOT_SEMANTICALLY_REVIEWED` e `CONTENT_PENDING_FOR_ALL_19`, enquanto o inventário de fixture fornece `ALL_19_RECEIVED_NOT_SEMANTICALLY_REVIEWED_CYCLE_NOT_EXECUTED` e `SCHEMA_RECEIVED_PER_ORGAN_CONTENT_PENDING_FOR_ALL_19`.

Tratamento: o teste agora compara a saída propagada com os estados reais da fonte do inventário. Isso preserva a distinção entre proveniência ausente no fixture (`MISSING`) e o conteúdo de estado recebido; não inventa valores.

Source pin do teste atualizado no modelo relacional e cópia empacotada sincronizada. Nova CI ainda necessária.


### 7.3. Quarta execução de CI — P3 aprovado com restrições

O run #41 (`52375776694`) concluiu `success` no HEAD `fc244cce...`:
- 246 testes executados sem failures/errors;
- wheel build aprovado;
- smoke test confirmou 30 alvos: 19 órgãos, 3 portões, 8 claim-state slots;
- ordem GATE-1→GATE-2→GATE-3 confirmada;
- source provenance `VERIFIED`;
- `cycle_executed_count=0`;
- `canonicality=BLOCKED_SOURCE` para os órgãos.

**Resultado:** P3 aprovado para configuração, ordem, identidade e inventário estrutural. Permanece sem execução semântica dos 19 órgãos; as nove fases SDTAN e 14 dimensões continuam bloqueadas. O PR permanece Draft.
