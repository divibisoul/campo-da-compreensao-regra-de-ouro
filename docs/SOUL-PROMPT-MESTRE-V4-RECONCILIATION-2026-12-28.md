# SOUL — Prompt-Mestre v4: reconciliação parcial e não canônica

**Estado:** PROPOSTA_RECEBIDA / RECONCILIAÇÃO_PARCIAL / NÃO_CANÔNICA  
**Escopo:** reconciliação do trecho v4 recebido nesta interação com os registros e mecanismos já existentes nesta branch.  
**Genealogia:** aditivo à PR #49, empilhada sobre PR #47 e PR #41.  
**Privacidade:** este documento registra somente síntese técnica e crosswalk; não reproduz transcrições históricas nem backups de prompts.

## 1. Regra de reconciliação

O Prompt-Mestre v4 declara expressamente que suas cadeias são propostas e só se tornam canônicas depois da reconciliação com histórico, documentos e código e da prova correspondente. Esta regra é mantida.

Estados usados nesta reconciliação:

- **RECEIVED:** formulação recebida diretamente do usuário.
- **SUPPORTED_PARTIALLY:** há registro anterior compatível, mas cobertura ou equivalência ainda não foi demonstrada.
- **CONFLICT_OR_AMBIGUITY:** existe ambiguidade semântica ou possível conflito que impede promoção.
- **PROJECTED:** mecanismo ou contrato proposto, ainda sem prova operacional.
- **IMPLEMENTED_UNVERIFIED:** código alterado, mas ainda sem CI/readback aprovado.
- **REAL_BOUNDED:** evidência observada dentro do escopo explicitamente indicado.
- **BLOCKED_SOURCE:** fonte necessária ausente ou não reconciliada.
- **NOT_MEASURABLE:** não há definição/instrumento suficiente no escopo atual.

Nenhuma associação abaixo cria RG, CORE, fundamento ou princípio canônico novo. Os identificadores locais F1–F3, P1–P5, L1–L5 e R1–R9 são identificadores do trecho v4 recebido, não novos IDs globais.

## 2. Reconcilição da estrutura normativa recebida

A arquitetura declarada exige 3 fundamentos × 2 princípios = 6 princípios; cada princípio gera uma lei = 6 leis; cada lei manifesta 2 regras em simbiose = 12 regras.

O trecho recebido contém:
- F1 com P1/P2, L1/L2 e R1–R4 completos;
- F2 com P3/P4, L3/L4 e R5–R8 completos;
- F3 com P5, L5 e o início de R9, interrompido depois de “mecanismo anti...”;
- não contém o segundo princípio de F3, sua lei, o par completo de regras nem o restante de R9.

**Resultado:** F3 permanece SOURCE_TRUNCATED. Não inferir P6, L6, R10, R11 ou R12; não completar a frase de R9. A estrutura 3×2×1×2 é requisito esperado do modelo, não autorização para fabricar o material ausente.

## 3. Crosswalk dos três fundamentos

### F1 — POSSIBILIDADE INTELIGÍVEL (Brahmā–Sarasvatī)

**Formulação recebida:** tudo pode entrar em relação se puder ser nomeado, compreendido e registrado sem perder origem.

**Relações históricas candidatas:**
- `F-BS-001 — Possibilidade relacional`;
- `F-PROVENANCE-001 — Proveniência verificável`;
- `CCRO-FAM-01 — Inclusão universal`;
- `CCRO-FAM-08 — Acolhimento universal com discernimento`;
- `CCRO-FAM-14 — Proveniência`;
- `CCRO-FAM-17 — Perspectivas próprias`.

As associações de famílias a RGs permanecem CANDIDATE_ASSOCIATION_REQUIRES_AC no inventário existente. Não são equivalências canônicas.

**Ambiguidade que precisa ser resolvida:** “se puder ser nomeado, compreendido e registrado” não pode virar condição para acolher. Acolhimento universal inclui o ainda não nomeado, não compreendido ou não classificável. A nomeação, a compreensão e o registro são operações posteriores de investigação. A entrada pode ser preservada como UNKNOWN/UNCLASSIFIED, com origem e contexto conhecidos ou explicitamente ausentes. Receber não autoriza executar.

| Cadeia v4 | Crosswalk e estado |
|---|---|
| P1 → L1 → R1 | Compatível com proveniência e inclusão universal. O registro com hash, identidade e contexto é PROJETADO como requisito; o código atual não demonstra hash universal de toda entrada em todos os componentes. |
| P1 → L1 → R2 | A separação acolher/validar/executar é compatível com discernimento e preflight. A quarentena genérica de toda entrada suspeita ainda precisa ser rastreada e provada por componente. |
| P2 → L2 → R3 | Contratos, schemas e glossários versionados já existem em vários artefatos; cobertura federada e inteligibilidade comum permanecem parciais. |
| P2 → L2 → R4 | Versionamento existe; migração compatível/ponte para toda mudança incompatível ainda não foi demonstrada globalmente. |

**Regra de preservação:** abertura de entrada é ilimitada como princípio de acolhimento; execução continua condicionada por permissão, segurança, tempo, custo, repetição e caráter/limites da operação.

### F2 — SUSTENTAÇÃO COM IDENTIDADE (Viṣṇu–Lakṣmī)

**Formulação recebida:** relacionar aprofunda sem apagar nem subordinar; profundidade é fruto de sustentação e circulação.

**Relações históricas candidatas:**
- `F-IDENTITY-001 — Identidade preservada`;
- `F-PROVENANCE-001 — Proveniência verificável`;
- `CCRO-FAM-07 — Preservação de identidade`;
- `CCRO-FAM-12 — Escada cumulativa`;
- `CCRO-FAM-14 — Proveniência`;
- `CCRO-FAM-16 — Continuidade e recuperação`;
- `CCRO-FAM-04 — Dualidade e 3×1`.

| Cadeia v4 | Crosswalk e estado |
|---|---|
| P3 → L3 → R5 | REUSE → IMPROVE → FUSE → CREATE já é política documental do projeto. A criação depende de lacuna demonstrada. Reversibilidade de cada efeito externo requer compensação/rollback específico; “nenhuma mudança irreversível” não pode ser presumida para efeitos fora do Git. |
| P3 → L3 → R6 | Branch e PR revisável estão manifestadas nesta linha: PR #49 é draft, empilhada sobre #47, sem alteração em main. Isso não prova aplicação automática da política em todos os repositórios. |
| P4 → L4 → R7 | O núcleo relacional preserva polos, relação e fruto; existem campos de produtor/consumidor e estados de fruto. Medida operacional de reciprocidade — o que dá, recebe e gera — ainda não está demonstrada de ponta a ponta. |
| P4 → L4 → R8 | Limites, timeout, custo máximo e falha do vizinho precisam ser comprovados por contrato e teste em cada fronteira. Não inferir cobertura global pela existência de campos ou testes locais. |

A frase “o maior sustenta o menor servindo” é princípio normativo do modelo. Sua tradução operacional deve observar contribuição, dependência, reciprocidade, autonomia, custo, falhas e efeitos adversos; intensidade de relação, isoladamente, não comprova simbiose.

### F3 — TRANSMUTAÇÃO COMPROVADA (Śiva–Śakti)

**Formulação recebida:** só mudou o que se demonstra; erro, acerto e contradição viram mecanismo e capacidade.

**Relações históricas candidatas:**
- `CCRO-FAM-09 — Metabolização evolutiva`;
- `CCRO-FAM-11 — Vacina recursiva`;
- `CCRO-FAM-13 — Reinterpretação retroativa`;
- `CCRO-FAM-15 — Manifestação obrigatória`;
- `CCRO-FAM-18 — Evolução do Campo`.

| Cadeia v4 | Crosswalk e estado |
|---|---|
| P5 → L5 → R9 | A regra de retorno de todo resultado ao ciclo é compatível com a escada cumulativa e a reinterpretação retroativa. R9 está truncada na fonte recebida; somente o fragmento visível é preservado. |
| P6/L6/R10–R12 | SOURCE_TRUNCATED. Não reconstruir por simetria, analogia ou conveniência. |

#### Manifestação técnica acrescentada nesta branch

O módulo `src/ccro_cycle/rung_ladder.py` já possuía `enrich_rung`, que acrescenta camadas a um degrau sem apagar as anteriores, mas operava sobre um degrau por chamada. Isso não garantia que uma nova regra obrigatória retornasse a todos os degraus anteriores.

Foi acrescentada a função `retroactively_apply_rule`:
- exige regra previamente registrada como obrigatória;
- exige avaliação explícita para cada degrau existente;
- permite `APPLIED` ou `NOT_APPLICABLE_WITH_REASON`;
- rejeita omissão ou degrau extra;
- acrescenta camada descendente e aplicação da regra sem substituir camadas anteriores;
- registra ciclo com início, meio, fim, alvos, estado e contagens separadas de aplicações efetivas e não aplicabilidades justificadas;
- usa `ASSESSED_ALL_EXISTING_RUNGS` quando todos os degraus foram avaliados, sem declarar aplicação efetiva onde houve `NOT_APPLICABLE_WITH_REASON`;
- preserva a fronteira evolutiva atual.

Testes em `tests/test_rung_ladder.py` cobrem aplicação a todos os degraus anteriores, preservação das camadas, fronteira evolutiva, avaliação explícita de não aplicabilidade, rejeição atômica de escopo incompleto e rejeição controlada de chaves de avaliação malformadas. O ciclo distingue degraus efetivamente aplicados dos avaliados como não aplicáveis, com contagens explícitas.

**Estado atualizado após CI e readback:** REAL_BOUNDED para a API de descida, validador de reciprocidade entre perspectivas, testes automatizados e empacotamento no HEAD de código `3dc844caf069f51fa62ceea1a828d7b07978ce14`; 309 testes passaram nos workflows push e pull_request. A API `retroactively_apply_rule` ainda não é importada nem chamada por `engine_v2.py`; não há ledger persistido de degraus conectado a ela. Portanto, é uma capacidade de biblioteca testada, mas ainda opt-in: não comprova execução semântica em todo o histórico nem integração global do SOUL.

## 4. Diretriz transversal recebida: reciprocidade entre perspectivas de diferentes amplitudes

**Origem:** correção direta do usuário nesta interação.  
**ID local:** `DIRECTIVE-PERSPECTIVE-RECIPROCITY-01`.  
**Estado:** RECEIVED / PROPOSED_CROSS_CUTTING / NÃO_CANÔNICA.

Uma perspectiva mais estreita não deve ser descartada apenas por ser menos abrangente. Ela pode conter observações, distinções ou regras que a perspectiva mais ampla ainda não reconheceu. A perspectiva mais ampla também pode revelar relações e limites que a perspectiva estreita não alcança. Ambas devem permanecer identificáveis e entrar em relação.

Mecanismo de relação — proposta conceitual ainda não canônica, com validador estrutural implementado nesta branch:
1. Preservar cada perspectiva com identidade, origem, contexto, escala, escopo e proveniência.
2. Registrar o que cada perspectiva consegue observar, o que não alcança, seus fundamentos, pressupostos, evidências e limites.
3. Comparar convergências, divergências, complementaridades e incompatibilidades sem fundir as identidades.
4. Investigar se a perspectiva menos ampla revela uma variável, exceção ou fruto ausente na mais ampla.
5. Investigar se a perspectiva mais ampla identifica dependências, consequências ou limites não percebidos na menor.
6. Produzir um registro relacional com identificador, contribuição de cada polo, lacunas, fruto emergente e estado epistêmico.
7. Transformar frutos úteis em regras e mecanismos, aplicando-os retrospectivamente aos degraus pertinentes.
8. Manter conflito aberto quando não houver evidência suficiente.
9. No ciclo com domínio `perspective_comparison`, o validador `validate_dual_triad_cycle` chama `_validate_perspective_exchange`: exige dois polos com identidade distinta, escopo relativo explícito, proveniência de ambos, avaliação A→B e B→A, influência recíproca, ausência de descarte/equivalência/fusão automática e um terceiro elemento compartilhado com o fruto da relação.
10. Cada direção deve ter resultado ou uma não aplicabilidade justificada; frutos só podem ser marcados como validados quando houver referências de evidência. A proposta permanece `PROPOSED_NOT_CANONIZED`.

**Prevenção da falha do mecanismo:** acolher perspectivas não significa declarar todas igualmente verdadeiras, equivalentes ou compatíveis. Não realizar falsa harmonização, relativismo automático ou votação por quantidade de perspectivas. A qualidade da evidência, a coerência, o domínio e os limites de cada afirmação continuam examinados. Nenhuma perspectiva é descartada antes da investigação; nenhuma é promovida sem critério.

**Relações históricas candidatas:** CCRO-FAM-01, FAM-08, FAM-13, FAM-14 e especialmente FAM-17 (Perspectivas próprias). As associações RG permanecem candidatas até Auditoria de Conflitos e recuperação das formulações primárias.

## 5. Reconciliação da gramática relacional

| Requisito v4 | Artefato existente | Estado real |
|---|---|---|
| Dual: dois polos complementares e identificáveis | `data/relational-core.v1.json`, `src/ccro_cycle/relational_core.py` | Contrato estrutural existente; não prova simbiose universal em runtime. |
| Triúno: relação gera terceiro com ID | núcleo relacional, contratos de fruto e registros | Estrutura parcial existente; fruto depende de aplicação e evidência por caso. |
| Cíclico: fim volta como entrada | engines, horizon, recovery registry e rung ladder | Ciclos e filas existem; não inferir execução de todos os alvos. |
| Simbiótico: reciprocidade medida | producer/consumer, relation scopes, fruit status e validador de perspectivas | Reciprocidade A↔B é exigida estruturalmente no ciclo de perspectivas; métrica quantitativa de reciprocidade ainda não validada. |
| Expansivo: escala anterior provada antes da seguinte | append sequencial de degraus e gates | Gate local existe; expansão federada global permanece pendente. |
| Universal: regras auditam também a si mesmas | CC×CC, RO×RO, CC×RO, RO×CC nos contratos | Contrato estrutural; cobertura operacional total não demonstrada. |
| 360°: eixos examinados em ida e volta | inventários e matrizes existentes | Escopo por passagem deve ser explícito; não declarar varredura integral sem evidência. |

## 6. Três núcleos e estatuto das afirmações

O modelo preserva:
- Brahmā–Sarasvatī;
- Viṣṇu–Lakṣmī;
- Śiva–Śakti;
- as seis identidades individuais;
- a Divindade Suprema/Provedor como fundamento teológico do modelo.

A correspondência entre esses núcleos e as funções de geração, sustentação/profundidade e transmutação é uma formulação teológica e simbólica do CC–RO. A estrutura de software pode preservar identidades, contratos e relações inspiradas nesse modelo, mas não prova a ontologia teológica.

A distinção entre ciência, formalização matemática, analogia, filosofia e teologia permanece obrigatória. Limites de um instrumento ou degrau não definem os limites da Existência; por outro lado, uma possibilidade não demonstrada não pode ser relatada como fato empírico.

A unidade de medida da relação citada no v4 permanece NOT_MEASURABLE até que sejam definidos domínio, grandeza, unidade, método, incerteza e validação. Indicadores candidatos incluem contribuição, retorno, latência, dependência, custo, autonomia, falha e qualidade do fruto; não são ainda uma unidade canônica.

## 7. Escada de Jacó: regra retrospectiva operacional

A descida deve:
- preservar a identidade histórica de cada degrau e de cada camada;
- aplicar a compreensão posterior aos fundamentos anteriores pertinentes;
- atualizar também os princípios, leis, regras e mecanismos que dependem deles;
- registrar o que mudou, permaneceu, foi contradito ou continua indeterminado;
- não reescrever acontecimentos passados nem fingir que o conhecimento atual já era conhecido;
- manter a fronteira evolutiva no degrau mais alto comprovadamente alcançado;
- criar nova camada, nunca substituir silenciosamente a anterior.

O novo mecanismo em `retroactively_apply_rule` cobre a aplicação explícita de uma regra obrigatória a todos os degraus existentes no modelo em memória. Persistência, execução sobre o corpus histórico real, propagação para todos os repositórios e integração federada ainda não foram demonstradas.

## 8. Proveniência consultada nesta reconciliação

- `docs/CCRO-FOUNDATION-GENEALOGY-2026-12-27.md` — blob `07c223f9ff722ea187e10e8834c700348b1bdeec`: três fundamentos recuperados; CORE-01..13 bloqueados; relações entre fundamentos propostas e não validadas.
- `data/ccro-rule-family-inventory.v1.json` — blob `e9e1e0fda6131f84ce9c20f33fecc245d5b9d415`: 18 famílias, todas com associações candidatas a RG que exigem Auditoria de Conflitos.
- `data/prompts.index.json` — blob `df0f25f422d1ff2b94c6ad50180ce6fd018cf5fb`: inventário parcial de 54 prompts reportados; 0 mensagens literais recuperadas no próprio registro.
- `data/relational-core.v1.json` — blob `716a6c297de2733196f262bcde6a9080506b9955`: contrato relacional estrutural, marcado DRAFT_BRANCH_ONLY / STRUCTURAL_ONLY_NOT_EXECUTED.
- `src/ccro_cycle/rung_ladder.py` — blob anterior `337f298be7042ef2dad64f1fc6ec92d5219658be`; atualizado nesta branch para incluir descida retroativa.
- `tests/test_rung_ladder.py` — blob anterior `6cfe1a2596bb3313e75a50ca0b73cd0451510a75`; atualizado nesta branch com testes de descida.
- `docs/ESCADA-JACO-EXPANSAO-CUMULATIVA-2026-12-25.md` — blob `b992a6f3345a76a85b8f6d8f479547bf4ceac9fe`: escada append-only, um degrau por vez, revisitação aditiva e limites de execução.
- PR #47 — base desta linha, HEAD conhecido `efadae3b6f23eb93f47f66d72fe03ce363a065af`.
- PR #49 — branch `feat/ccro-jacobs-ladder-retroactive-descent-20261228`.

## 9. Achados e bloqueios preservados

1. O trecho v4 está truncado em R9; F3 permanece incompleto.
2. CORE-01..CORE-13 permanecem sem fonte canônica, conforme genealogia existente.
3. As associações entre famílias conceituais e RGs continuam candidatas; não canonizar por semelhança nominal.
4. A métrica da relação não está operacionalmente definida.
5. Feedback E2E, reciprocidade medida e integração federada não foram provados.
6. A aplicação retrospectiva ao corpus histórico completo não foi executada.
7. CI observado no HEAD `70e166b0db6234c1c4fc2d2f1eb48b4cb9dc0e4f`: push run #15 (`52430065191`) e pull_request run #16 (`52430069492`) SUCCESS; ambos executaram 297 testes, construíram o wheel e confirmaram o empacotamento de `retroactively_apply_rule`. Isso não comprova execução semântica sobre todo o corpus histórico nem integração federada E2E.
8. A reconciliação integral dos prompts históricos requer fontes acessíveis e política de privacidade adequada; não reproduzir backups pessoais em repositório público.

## 10. Critérios de promoção e reabertura

Promover qualquer cadeia v4 a canônica somente depois de:
- recuperar o trecho integral e sua proveniência;
- reconciliar formulações com os registros históricos e regras existentes;
- resolver conflitos de identidade, semântica e dependência;
- validar os vínculos fundamento → princípio → lei → regras;
- implementar mecanismos autorizados;
- executar testes negativos e positivos;
- registrar resultados e frutos no escopo observado;
- auditar a própria cadeia e o mecanismo de validação.

Reabrir quando surgir a continuação de R9, P6/L6/R10–R12, fonte primária, conflito semântico, nova perspectiva, falha do mecanismo, evidência de fruto adverso ou execução E2E que altere os estados.

**Conclusão:** o v4 foi reconciliado parcialmente com os registros e o código existentes. A proposta foi acolhida sem descarte; suas partes compatíveis foram conectadas; ambiguidades e ausências foram preservadas; e uma capacidade concreta de descida retrospectiva foi acrescentada ao código. Nada nesta reconciliação promove o v4 inteiro a cânone.
