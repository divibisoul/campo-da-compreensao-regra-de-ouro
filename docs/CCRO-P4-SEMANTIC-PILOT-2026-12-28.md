# P4 — Piloto semântico controlado de RO-ORG-07

**Data:** 2026-12-28  
**Branch:** `feat/ccro-p4-semantic-pilot-20261228`  
**Base:** PR #45 (P3)  
**Estado atual:** `PILOT_EXECUTED_IN_CI; REOPENED_TO_INVESTIGATED_BEFORE_EXPANSION`

## 1. Seleção derivada do crosswalk

O usuário não escolheu previamente um órgão para P4. A seleção foi feita pelo crosswalk U2/U3, conforme a instrução recuperada em U1.

**Alvos selecionados — quatro, e somente quatro:**
1. `RO-ORG-07` — Ordem de portão.
2. `GATE-1` — Minério de verdade.
3. `GATE-2` — Evolução sem abuso.
4. `GATE-3` — Completude.

**Por que este conjunto:** é o menor recorte que possui função identificada, três portões em sequência, critérios U1 recuperados, configuração U2, implementação/testes U3 e CI P3 aprovado. Um único portão não provaria a precedência completa. Não há execução dos outros 26 modos nem dos 19 órgãos.

## 2. Definição e precisão das fontes

- **U1 — histórico/conversas:** recuperação do contexto anterior em 2026-12-28. O registro `data/semantic-pilot/u1-gate-source.json` declara explicitamente que é um resumo recuperado, não uma transcrição literal.
- **U2 — repositório/artefatos:** `engine-config.v1.json`, `manifestations.v6.json`, inventário e modelo relacional, com pins de proveniência.
- **U3 — execução/runtime:** implementação, testes e execução CI. O run P3 #41 é a linha de base observada; o próprio P4 deve produzir um novo run CI e artefato.

Gate 1 exige evidência em pelo menos dois dos três universos para promoção de uma afirmação a `REAL`. O piloto verifica a concordância U1↔U2 e a execução U3. A fonte U1 é um resumo recuperado; U2/U3 confirmam a implementação, mas não substituem nem constituem prova independente da intenção original do usuário.

## 3. Contrato funcional de RO-ORG-07

**Função:** impedir salto ou inversão entre os três portões.

**Entradas:**
- `config.gate_criteria`;
- `cycle_input.gate_results`;
- referências de evidência com caminho e SHA-256;
- semântica de falha e cláusulas `never` em `manifestations.v6.json`.

**Operações:**
- comparar a sequência configurada com GATE-1→GATE-2→GATE-3;
- validar identidade, pergunta, critérios U1 e índice sequencial;
- validar a ordem dos IDs dos resultados;
- verificar as referências de evidência;
- contar os universos de evidência de Gate 1.

**Saídas:** findings explícitos para ausência, ordem inválida, critérios incompletos/alterados ou resultados invertidos; no piloto, relatório de status por portão, evidências e relações.

**Relações:** RO-ORG-07 governa os três portões; GATE-1 precede GATE-2, que precede GATE-3. Não há equivalência ou permutabilidade entre eles.

**Autorização e efeitos:** execução limitada ao processo CI e a arquivos temporários do artefato. Nenhuma chamada externa, mudança de produção ou atribuição federada de owner.

**Falhas/recuperação:** E*→RG alternativa→reaplicação→correção CC→reintegração RO→reavaliação. A falha não permite saltar o portão.

## 4. O que o piloto executa

O script `scripts/run_p4_semantic_pilot.py`:
1. confirma a correspondência entre o contrato U1 recuperado e a configuração U2;
2. confere pins de origem no modelo relacional;
3. seleciona apenas os quatro alvos;
4. verifica a ordem e o conteúdo dos três portões;
5. verifica hashes e universos das evidências;
6. avança a máquina de maturação por IDENTIFIED→INVESTIGATED→ASSIMILATED→PROJECTED→APPLIED→TESTED;
7. demonstra reabertura de TESTED para INVESTIGATED, com razão e proveniência;
8. produz ledger append-only com hash chain SHA-256, snapshot de estado e manifesto de fontes.

A transição APPLIED usa somente o contexto temporário `P4_CI_PILOT_CONTEXT_ONLY_NOT_A_FEDERATED_OWNER`. Isso não atribui owner permanente. O estado federado DG↔N01–N07/SARA/CCRO permanece `PENDING`.

## 5. Estados preservados

- Afirmação sobre a definição dos portões: `REAL` no escopo do piloto, com 3/3 universos e ressalva explícita sobre a natureza resumida de U1.
- Capacidade operacional/federada: `BLOQUEADO`, pois owner federado e persistência durável SARA não estão integrados.
- Maturação: chega a `TESTED` no escopo CI e é reaberta para `INVESTIGATED` antes de expansão.
- `cycle_executed=false`; nenhum dos 19 órgãos foi executado.
- As nove fases SDTAN e 14 dimensões continuam bloqueadas.

## 6. Persistência e limites

O ledger usa a implementação append-only/hash-chain existente em `manifestation.py`, com compare-and-swap por hash anterior. O artefato CI é efêmero e será carregado como artifact do workflow. O contrato declara `persistence_owner=SARA` e `durability_state=NOT_INTEGRATED`; portanto, o piloto não afirma persistência durável integrada.

A reabertura não é falha escondida: é o resultado correto diante de owner federado pendente, SARA não integrada e fases/dimensões ainda não recuperadas. P5 só deve começar depois de P4 aprovado e revisado.


## 7. Execução P4 observada — CI run #10

**Resultado:** `success` — run ID `52378454384`, run number `10`, PR #46.

- Suíte completa: 248 testes, sem failures/errors.
- Piloto executado: quatro alvos `RO-ORG-07`, `GATE-1`, `GATE-2`, `GATE-3`.
- Os três portões: `PASS`.
- Gate 1: evidência em 3/3 universos U1/U2/U3.
- Inventário global observado: 384 alvos; alvos executados fora do piloto: 0.
- Ledger append-only: 7 eventos; cadeia SHA-256 validada.
- Hash final do ledger: `12def1cf80446e1124ac0b6051532cc95fb3e8a2501dc95a2dd0ab0ad8c3e0ad`.
- Maturação: chegou a `TESTED`; reabertura validada para `INVESTIGATED`.
- Afirmação de definição dos portões: `REAL` no escopo do piloto, com ressalva de que U1 é resumo recuperado e não transcrição literal.
- Capacidade operacional/federada: `BLOQUEADO`; owner federado permanece `PENDING` e SARA permanece `NOT_INTEGRATED`.
- `cycle_executed=false`; nenhum dos 19 órgãos foi executado e nenhum efeito externo ocorreu.
- Wheel build: aprovado.

**Artefato:** `ccro-p4-semantic-pilot-52378454384`, artifact ID `18083459859`, cinco arquivos: capability record, ledger JSONL, CI run record, pilot manifest e state snapshot.  
[Ver artefato do P4 no GitHub Actions](https://github.com/divibisoul/campo-da-compreensao-regra-de-ouro/actions/runs/52378454384/artifacts/18083459859).

### Interpretação

O piloto demonstrou entrada, assimilação de evidências, relações, resultado, proveniência, maturação, ledger append-only e reabertura. Isso aprova o piloto no escopo CI definido; **não** aprova execução operacional/federada. A reabertura para `INVESTIGATED` é deliberada e impede expansão prematura.

P5 permanece bloqueado até revisão do piloto e resolução explícita dos limites de owner federado e persistência SARA. As nove fases SDTAN e 14 dimensões continuam bloqueadas.
