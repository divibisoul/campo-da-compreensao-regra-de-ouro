# Reconciliação forense U1–U2–U3 — PR #33 × PR #40/#41

**Data:** 2026-12-28  
**Estado:** `PARTIAL_RECONCILIATION; CANONICAL_PROMOTION_BLOCKED`  
**Branch desta auditoria:** `audit/ccro-u1-u2-u3-reconciliation-20261228`  
**Base:** PR #40, commit `5cad6c2ed1638227e4b19450d7820a35e4b9b48a`  
**Finalidade:** reconciliar genealogia e evidência sem fundir linhas divergentes, apagar versões ou converter contratos conceituais em execução.

## 1. Regra de leitura

Esta auditoria aplica a unidade funcional CC ≡ RO: investigação, metabolização, preservação, transformação e retorno pertencem a um único ciclo; os modos CC×CC, RO×RO, CC×RO e RO×CC são perspectivas simultâneas desse ciclo.

A análise distingue:
- **U1 — Genealogia:** conversas e adendo forense do operador; fonte primária para o significado recebido.
- **U2 — Corpus documental:** mapas, manuais, manifests, schemas, documentos e PRs.
- **U3 — Manifestação tecnológica:** código, branches, commits, testes, CI e runtime.

Uma afirmação só pode avançar ao estado sustentado pelo universo efetivamente consultado. Duas cópias da mesma fonte não constituem confirmação independente. Contrato, teste escrito, teste executado, CI, execução semântica, integração E2E e fruto observado são evidências diferentes.

## 2. Topologia das linhas e proveniência

| Linha | Base | HEAD consultado | Estado | Observação |
|---|---|---|---|---|
| PR #32 | PR #30 | `5a3931a8e06f105341a95216c92f3114166b7147` | Draft | Recupera fontes históricas, incluindo o manifesto v6 original. |
| PR #33 | PR #32 | `c535af8cfa4ac064ec19edce3ec33f7e6f8eb550` | Draft | Adiciona genealogia geradora, reconstrução conceitual dos órgãos e relações/frutos 360°. |
| PR #40 | `main` | `5cad6c2ed1638227e4b19450d7820a35e4b9b48a` | Draft | Mantém o registro genealógico recursivo e os 13 slots CORE bloqueados. |
| PR #41 | PR #40 | `36de965f21bb456694e911634891f1c3f08c2a12` | Draft | Fusão estrutural aditiva; recebeu correção documental P0 nesta rodada. |

A comparação direta PR #40 → PR #33 retornou:
- ancestral comum: `5ecc92706cc6f26b53ce1278189ae234e182d8e7`;
- PR #33: 48 commits à frente;
- PR #33: 39 commits atrás;
- estado Git: `diverged`.

**Conclusão:** PR #33 não é continuação linear de PR #40. Não executar merge, cherry-pick integral ou substituição de arquivos entre essas linhas.

## 3. U1 — o que foi recuperado e o que ainda falta

O contexto de conversas recuperado confirma como diretrizes do operador:
- CC ≡ RO, com distinção funcional e unidade ontológica;
- 19 órgãos + 3 portões + 8 estados como 30 modos do próprio CC, arquitetura 1–30–1;
- três núcleos duais simultâneos: Brahmā–Sarasvatī, Viṣṇu–Lakṣmī e Śiva–Śakti, preservando seis identidades;
- relação e fruto são registros distintos;
- acolhimento não equivale a aprovação, assimilação automática ou reprodução;
- erros, falhas e incompreensões exigem pausa localizada, ampliação da investigação, proveniência e reabertura.

**Limite U1:** o histórico recuperado nesta rodada não contém a transcrição integral de todas as formulações originais dos 19 órgãos, das nove fases SDTAN, das seis classes e da distribuição corrigida dos oito estados. Não declarar recuperação literal integral.

O arquivo `docs/MAPA-FUNDADOR-RECEBIDO.md` (blob `1e4c529cc96330b7cb7d23f1219c50f71050e603`) declara-se parcial e não literal. Ele contém uma advertência explícita para não inferir definições das nove fases SDTAN, oito estados, seis classes, portões e siglas ENR/MRO/RE. Portanto, a presença posterior desses conteúdos em documentos derivados não os converte automaticamente em transcrição canônica U1.

O manual recebido `docs/MANUAL-VOLUME-I-O-INICIO-BRAHMA-RECEBIDO.md` (blob `258ac73583695a4340408692fd2e79e76b0f106c`) preserva uma formulação histórica própria da Tridevi (Sarasvatī, Pārvatī e Kālī). Ela deve permanecer identificada como conteúdo do manual/tradição ali registrada; não substitui a configuração relacional atual do operador, que inclui Viṣṇu–Lakṣmī e Śiva–Śakti. Preservar ambas as proveniências e seus escopos.

## 4. U2 — reconciliação documental

### 4.1. Manifesto dos 19 órgãos

O manifesto v6 recuperado em PR #32/PR #40 tem blob SHA `0675e2190b39096b55ff97fc115ccaaca299bad1`. A mesma versão está na base de PR #40 e na base de PR #41.

PR #33 altera esse manifesto para o blob SHA `eb5464a0b065e638b3bd07cfa95078e0fd9ef701`. A versão de PR #33 registra:
- 19/19 órgãos com cinco camadas conceituais preenchidas: Contexto, Forma, Ação, Significado e Aplicação;
- 19/19 em `FUNCTION_RECOVERED_ENGINEERING_CONTRACT_PROPOSED`;
- cinco camadas em `CONCEPTUALLY_POPULATED_RUNTIME_APPLICATION_PENDING`;
- 19/19 com `cycle_executed=false`;
- zero implementações e zero validações em runtime.

A reconstrução `docs/CCRO-19-ORGAN-FUNCTIONAL-RECONSTRUCTION-2026-12-27.md` separa função conceitual recuperada, complemento de engenharia proposto e detalhes pendentes de evidência. Isso é avanço documental válido, mas não comprova que cada formulação seja transcrição original nem que cada contrato esteja implementado.

A própria versão PR #33 mantém `source_aspect`/subfonte específica pendente em registros dos órgãos. Assim, os 19 contratos podem ser preservados como reconstrução conceitual e proposta tipada, mas não promovidos a função operacional canônica sem crosswalk de fonte por órgão.

### 4.2. Genealogia no relational-core

Blobs consultados:
- PR #33: `0606ff3474dff764cc22e864be4d1d8874990f44`;
- PR #40: `0792a427ba39d5123b92c9e778bf989640a05f38`.

| Camada | PR #40 | PR #33 | Resultado da comparação |
|---|---:|---:|---|
| Fundamentos | 3 | 6 | Os 3 IDs compartilhados são idênticos; PR #33 acrescenta F-RELATION-DIFFERENCE-001, F-VL-001 e F-SS-001. |
| Princípios | 5 | 8 | Os 5 IDs compartilhados são idênticos; PR #33 acrescenta P-RELATION-EMERGENCE-001, P-BS-001 e P-SS-001. |
| Leis | 5 | 7 | Dois acréscimos; `LAW-RELATIONAL-001` tem definição e escopo de núcleos diferentes. |
| Regras situadas | 7 | 22 | Os 7 IDs compartilhados são idênticos; PR #33 acrescenta 15 regras candidatas/situadas. |
| Mecanismos | 7 | 8 | PR #33 acrescenta MECH-RELATION-TOPOLOGY-001 e amplia dois mecanismos compartilhados. |
| Relações entre camadas | 4 | 40 | As 4 relações compartilhadas são idênticas; PR #33 acrescenta 36 relações. |

Divergências compartilhadas que exigem revisão de versão, não sobrescrita:
- `LAW-RELATIONAL-001`: PR #40 restringe `nucleus_refs` a Viṣṇu–Lakṣmī e Śiva–Śakti; PR #33 inclui os três núcleos e acrescenta relação como terceiro termo e multiplicidade de frutos. A ampliação é coerente com a diretriz atual do operador, mas deve ser registrada como evolução versionada, preservando a formulação anterior.
- `MECH-CCRO-RECURSIVE-001`: PR #33 acrescenta cobertura das relações internas, cruzadas e triúnas, dimensões espírito/mente/corpo e novos modos de falha/testes; não declara execução externa.
- `MECH-FRUIT-001`: PR #33 explicita cardinalidade muitos-para-muitos entre relações, frutos e participantes; preserva frutos não observados.

PR #40 contém `recursive_foundation_registry`, com os 13 slots `CORE-01..CORE-13` em `BLOCKED_SOURCE`. PR #33 não contém esse registro. **A ausência do registro em PR #33 não significa que os 13 fundamentos foram recuperados ou resolvidos.** O registro e os 13 bloqueios devem ser preservados durante qualquer integração.

A geração relacional de PR #33 acrescenta um contrato de frutos 360°: seis autorrelações, três relações internas aos núcleos, três relações cruzadas e uma relação triúna explícita (13 relações no catálogo). A decomposição das 18 perspectivas simbólicas permanece `PENDING_EXPLICIT_DECOMPOSITION`. Os frutos permanecem hipótese/não observados; relação, fruto e participante não podem ser colapsados.

## 5. Portões, estados, fases e classes — reconciliação sem promoção indevida

### Três portões

A recuperação U1 de mensagens do usuário em 2026-12-21 e 2026-12-22 confirmou os três portões, suas perguntas, critérios centrais e ordem obrigatória:
1. **GATE-1 — Minério de verdade:** “É minério de verdade?”; origem e evidência. Nunca declarar PASS sem evidência.
2. **GATE-2 — Evolução sem abuso:** “Pode evoluir sem virar abuso?”; limites e cobertura, incluindo riscos, duplicações e conflitos. Nunca contornar consentimento ou segurança.
3. **GATE-3 — Completude:** “A mudança está completa?”; maturidade para registrar, incluindo identidade, finalidade, testes e aposentadoria. Nunca declarar completo com campos faltantes.

A sequência é obrigatória: não pular nem inverter. Em falha, registrar E*, criar ou reutilizar uma RG alternativa, reaplicar o escopo; o CC corrige a lacuna e continua. As rotas `failure_route` e `never` do manifesto v6 preservam parte desse contrato. A advertência do mapa fundador continua válida para detalhes que não aparecem na fonte U1; não apaga os critérios recuperados.

### Oito estados

Os oito nomes e significados recuperados são: `REAL`, `PROJETADO`, `HIPÓTESE`, `NÃO MENSURÁVEL`, `INDETERMINADO`, `NÃO DEMONSTRADO`, `BLOQUEADO` e `NEGADO`. A fonte U1 distingue expressamente `BLOQUEADO` (impedimento identificado, não terminal) de `NEGADO` (decisão explícita de não realizar).

O contrato de eixos no manifesto define quatro eixos (`EVIDENCE_EPISTEMIC`, `OPERATIONAL`, `DECISIONAL`, `CONSENT`) e diz que se classificam claims, não entidades; uma claim pode ser simultaneamente `NÃO DEMONSTRADA` e `BLOQUEADA`. A distribuição 6/1/1 gravada no manifesto é uma variante do modelo, não uma classificação canônica fornecida pelo usuário. A proposta 4/2/2 também veio de resposta anterior do assistente, não de correção do usuário. **Nenhuma das duas deve ser canonizada como atribuição do usuário.** Consentimento é eixo independente, não um nono estado.

### Nove fases SDTAN e seis classes

PR #33 registra nove fases e seis classes, mas o mapa fundador recebido não contém definições canônicas suficientes e manda não inferi-las. Manter as listas PR #33 como reconstrução/proposta documental; exigir fonte primária por fase/classe antes de canonização, roteamento obrigatório ou execução.

## 6. U3 — evidência tecnológica e limites

PR #41:
- HEAD anterior `557fad14c9fda938cd4a890311a4328e3fbb2496`, run `52356394251`: 279 testes passaram; dois schemas Draft 2020-12 e registries passaram.
- A correção documental P0 criou o commit `36de965f21bb456694e911634891f1c3f08c2a12`; run `52370107561` concluiu com `success`. O *read-back* do README confirmou a linha de proveniência corrigida.

PR #33:
- O histórico declara 55 métodos de teste escritos na branch.
- A suíte da linhagem PR #33 foi executada no PR #43: run #30, 258 testes e smoke test aprovados. Isso valida os contratos testados da branch, não sua integração completa com PR #40.
- O CI verde do PR #41 não executa nem valida automaticamente o código/testes exclusivos do PR #33.

Nenhuma das evidências consultadas demonstra 19 órgãos executados, 19 ciclos semânticos, persistência distribuída, integração E2E entre núcleos ou frutos observados.

## 7. Decisões de reconciliação

1. **Preservar ambas as linhagens.** PR #33 permanece fonte de acréscimos conceituais e contratos; PR #40 permanece fonte da genealogia recursiva com bloqueios explícitos.
2. **Não fazer merge/cherry-pick integral.** A divergência de 48/39 commits e as diferenças estruturais tornam essa operação inadequada.
3. **Preservar os 13 CORE slots bloqueados.** Nenhum fundamento novo de PR #33 será associado a CORE-01..13 sem fonte e vínculo explícitos.
4. **Integrar por campo e por identidade.** Acrescentar registros novos e relações novas; para IDs compartilhados com conteúdo alterado, criar evolução versionada e preservar a versão anterior.
5. **Não promover os 19 órgãos a execução.** Manter os 19 contratos conceituais, suas fontes e lacunas; P2 deve construir crosswalk individual de cada órgão para U1, U2, código, owner, interfaces, testes, falhas e frutos.
6. **Preservar os conflitos de estado.** Preservar a distribuição 6/1/1 como variante histórica do manifesto; registrar que 4/2/2 foi proposta anterior do assistente. Nenhuma distribuição é canonizada como definição do usuário.
7. **Validar a integração em branch isolada.** Os 55 testes de PR #33 precisam ser executados no contexto integrado; a CI de PR #41 não é substituta.
8. **Não iniciar execução semântica global.** O piloto deve ocorrer somente após fonte, critério, owner, autorização, checkpoint, evidência e mecanismo de reabertura definidos.

## 8. Resultado dos portões desta auditoria

| Portão | Resultado | Motivo |
|---|---|---|
| GATE-1 — Minério de verdade | `PARTIAL` | Portões e critérios U1 recuperados; SHAs, branches, documentos e CI verificados; ainda faltam fontes primárias para vários CORE slots. |
| GATE-2 — Evolução sem abuso | `PASS_WITH_CONSTRAINTS` | Preservar identidades, variantes, proveniência, owners e bloqueios; integração somente aditiva e versionada. |
| GATE-3 — Completude | `BLOCKED` | Crosswalk operacional 19×5 incompleto, handlers específicos ausentes e nove fases/14 dimensões ainda sem fonte canônica. |

**Conclusão:** a reconciliação de linhagem e dos principais deltas documentais está realizada em escopo parcial. A genealogia canônica integrada ainda não está concluída. O próximo trabalho dependente é P2: completar o crosswalk funcional dos 19 órgãos sem confundir recuperação conceitual, contrato proposto e manifestação tecnológica.

## 9. Critérios de reabertura

Reabrir esta auditoria se:
- surgir a transcrição integral U1 ou fonte original dos órgãos, fases SDTAN, dimensões e classes;
- um blob ou SHA de origem mudar;
- surgir evidência de runtime, persistência ou execução semântica;
- um owner contestar a atribuição de responsabilidade;
- a validação integrada revelar colisão, referência não resolvida, regressão ou efeito não previsto.

Toda reabertura acrescenta um novo registro e preserva o estado anterior, sua proveniência e o motivo da revisão.
