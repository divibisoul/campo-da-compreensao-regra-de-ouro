# Protocolo simbiótico de autoauditoria e recuperação CC–RO / SOUL

**Data de recebimento:** 2026-12-28  
**Origem:** diretriz do operador, Plano Mestre Ampliado — Zoom Estrutural do Ecossistema SOUL / CC–RO.  
**Estado:** USER_DIRECTIVE_RECEIVED; formalização operacional inicial; implementação transversal e eficácia em runtime NÃO DEMONSTRADAS.  
**Cadeia de sustentação:** F1–F6 · P1–P8 · L1–L8 · R1–R10.  
**Escopo:** agente executor, motor CC–RO, repositórios, branches, PRs, CI, ferramentas, integrações e processos de recuperação.

## 1. Objetivo e regra de continuidade

Este protocolo não substitui nem interrompe o trabalho anterior. Ele se relaciona com as capacidades existentes e orienta sua retomada cumulativa.

A operação afetada por uma falha deve pausar. A pausa não paralisa automaticamente atividades independentes. Antes de corrigir, ampliar a investigação para todas as circunstâncias, componentes, dependências, relações, escalas e efeitos que possam explicar a manifestação.

A sequência operacional é:

1. detectar a manifestação e preservar seu estado;
2. pausar somente a operação afetada e dependentes diretos;
3. auditar o diagnóstico e a própria ferramenta/observador;
4. ampliar o contexto e construir o grafo de relações pertinente;
5. localizar causa imediata, causas contribuintes e lacunas de evidência;
6. selecionar mecanismos existentes por REUSE → IMPROVE → FUSE → CREATE;
7. propor correção mínima e mecanismo preventivo/generativo;
8. testar regressões, relações e efeitos colaterais;
9. validar a retomada no mesmo checkpoint, com proveniência;
10. reauditar o conjunto e registrar gatilhos de reabertura.

Nenhuma etapa autoriza declarar sucesso antes da observação correspondente.

## 2. Fundamentos recebidos

Os fundamentos abaixo registram a diretriz do operador. Sua formalização como contratos executáveis deve preservar a distinção entre premissa do modelo, definição formal, hipótese científica e comportamento observado.

| ID | Fundamento | Obrigação operacional |
|---|---|---|
| F1 | Unidade relacional CC ≡ RO | Uma operação integrada, com funções distinguíveis e recursivas; não criar dois motores autônomos. |
| F2 | Tudo está no Todo | Assimilação deve preservar identidade e contexto, relacionando o novo ao grafo existente sem apagar fronteiras ou proveniência. |
| F3 | Ciclos dual e triúno | Investigar as polaridades, o centro relacional, as três fases e o feedback nas escalas pertinentes. |
| F4 | Preservação integral (C1) | Não apagar identidade, histórico, evidência, relações, versões ou conflitos; aposentadoria é registrada. |
| F5 | Assimilação universal (C2) | Entradas elegíveis, inclusive erros, acertos, neutralidades e contradições, recebem diagnóstico e rota de assimilação. |
| F6 | Validação provisória | Toda validação tem escopo, evidência, limites e gatilho de reabertura. |

## 3. Princípios de arquitetura

| ID | Princípio | Aplicação |
|---|---|---|
| P1 | REUSE → IMPROVE → FUSE → CREATE | Não duplicar capacidades existentes; criar somente após demonstrar lacuna. |
| P2 | Fusão por similaridade relacional | Comparar entradas, saídas, contratos, efeitos, dependências e propriedade; nomes semelhantes não bastam. |
| P3 | Não inventar | Sem fonte canônica, preservar slot reservado e declarar a lacuna. |
| P4 | Proveniência por afirmação | Associar fonte, versão/tempo, escopo, estado e evidência. |
| P5 | Estados explícitos | Manter eixos de autocontrole e maturação separados. |
| P6 | Esfera autoimune seletiva | Proteger sem bloquear novidade legítima; auditar falsos positivos e falsos negativos. |
| P7 | Separação funcional, não ontológica | Investigar, metabolizar, preservar e transformar são funções da operação integrada. |
| P8 | Reabertura programada | Registrar gatilhos e permitir revisão sem apagar validações anteriores. |

## 4. Leis e invariantes verificáveis

| ID | Lei | Critério mínimo |
|---|---|---|
| L1 | C1 — preservação | Toda remoção lógica exige aposentadoria, proveniência e referência ao sucessor; histórico append-only ou mecanismo equivalente verificável. |
| L2 | C2 — assimilação | Cada entrada elegível possui estado, responsável, rota e resultado; itens não assimilados permanecem visíveis e contabilizados. |
| L3 | Reabertura | Item VALIDATED registra gatilho, escopo e procedimento de reabertura. |
| L4 | Contrato ≠ capacidade | Schema e interface não promovem item a TESTED; exige execução observável e teste pertinente. |
| L5 | Genealogia antes da implementação | Mudança sem fontes reconciliadas fica em proposta ou bloqueio explícito; exceções de segurança devem ser documentadas e limitadas. |
| L6 | Ordem dos portões | Minério → Evolução → Completude; cada portão tem critério próprio, resultado e proveniência. |
| L7 | Ortogonalidade | Estado epistemológico, operacional, decisional e consentimento são campos distintos, sem promoção automática. |
| L8 | Integridade relacional | Relações são auditadas quanto a identidade, dependência, benefício/custo, dano, reversibilidade e evidência. Não presumir mutualismo por definição. |

## 5. Regras procedurais

| ID | Regra | Procedimento |
|---|---|---|
| R1 | Branch e PR | Trabalhar em branch isolada, commits pequenos e PR revisável. |
| R2 | Proteção da main | Não alterar main sem autorização explícita, evidência e CI aplicável verde. |
| R3 | Preservação aditiva | Não apagar, sobrescrever história ou usar force-push em branch compartilhada. |
| R4 | Autoauditoria | Antes de cada correção, revisar o diagnóstico, suas fontes, hipóteses, ferramentas e limites. |
| R5 | Estado explícito | Afirmações relevantes em docs/PRs/commits indicam estado epistêmico e operacional. |
| R6 | Crosswalk evidenciado | Toda fusão registra origem, destino, relação, proprietário, interfaces, estado e evidência por linha. |
| R7 | Slot reservado | Identificador sem fonte canônica não recebe nome ou definição inferida. |
| R8 | Reabertura | Todo VALIDATED conserva gatilho e histórico de reabertura. |
| R9 | Evidência plural | Gate Minério confronta ao menos dois universos quando disponíveis; se uma fonte primária não existir, declarar a limitação e não fabricar confirmação independente. |
| R10 | Saturação | Monitorar entradas, assimilação, pendências, bloqueios e capacidade; pausar ingestão não essencial quando a fila comprometer qualidade ou rastreabilidade. |

## 6. Protocolo de pausa, ampliação e retomada

### 6.1. Gatilhos de pausa

- teste, CI ou validação de schema falhou;
- proveniência ou integridade de artefato divergiu;
- contrato e implementação discordam;
- conflito semântico afeta decisão ou autorização;
- persistência, segurança, consentimento ou reversibilidade não podem ser comprovados;
- efeito colateral inesperado ou risco de perda de identidade/histórico;
- diagnóstico anterior revela-se desatualizado ou incorreto.

### 6.2. Escopo da pausa

Pausar a função defeituosa e seus dependentes diretos. Não parar automaticamente componentes independentes. Registrar checkpoint, SHA, branch, PR, artefatos, logs, estado e operações em voo.

### 6.3. Investigação ampliada

Examinar, conforme pertinência:

- micro: função, órgão, método, arquivo, teste e evento;
- meso: pipeline, núcleo, serviço, fila, contrato e relações;
- macro: repositório, Mesh, governança, dependências e ambiente;
- meta: agente, diagnóstico, ferramenta, política, critério e processo de auditoria.

Examinar dimensões espacial (local/global, nativo/federado), temporal (histórico/atual/projetado), relacional (polaridades, reciprocidade, autoridade), de grau (intensidade e prioridade justificadas) e de evidência (fonte, observação, teste, execução).

### 6.4. Retomada

Retomar no mesmo checkpoint quando:
1. causa e fatores contribuintes estiverem registrados;
2. a correção mínima estiver isolada;
3. regressões e contratos pertinentes passarem;
4. proveniência e artefatos estiverem reconciliados;
5. dependências e autorizações estiverem satisfeitas;
6. o resultado for lido de volta e confirmado.

Se algum critério falhar, manter apenas a operação afetada bloqueada e reabrir a investigação.

## 7. Estados: eixos que não devem ser colapsados

### 7.1. Autocontrole/afirmação

Preservar os oito estados do inventário do projeto: REAL, PROJETADO, HIPÓTESE, NÃO MENSURÁVEL, INDETERMINADO, NÃO DEMONSTRADO, BLOQUEADO e NEGADO.

### 7.2. Maturação do conhecimento

IDENTIFIED → INVESTIGATED → ASSIMILATED → PROJECTED → APPLIED → TESTED → VALIDATED.

A sequência não é automática. Cada transição exige seu critério e evidência. Um item pode estar VALIDATED em escopo documental e NÃO DEMONSTRADO em runtime.

### 7.3. Quatro eixos ortogonais

- Epistemológico: o que é conhecido e com que sustentação.
- Operacional: o que foi especificado, aplicado e executado.
- Decisional: o que está permitido, bloqueado ou negado.
- Consentimento: autorização pendente, concedida ou revogada.

Consentimento não é sinônimo de decisão técnica; decisão técnica não é sinônimo de verdade; CI não é execução semântica.

## 8. Ciclos duais, triúnos e seis aspectos

O motor integrado mantém as funções de investigação, metabolização e preservação sob uma identidade operacional única. A leitura em seis aspectos (CC/RO × investigar/metabolizar/preservar) deve ser representada como modos tipados do mesmo ciclo, sem duplicar motores ou atribuir propriedade artificial aos núcleos.

Cada ciclo registra:
- unidade/identidade e checkpoint;
- polos funcionais e relação central explicitada;
- fase de início, meio e fim, com reentrada;
- feedback e reversibilidade;
- escala, dimensão, gênero funcional e grau;
- profundidade máxima e orçamento de recursos;
- evidência, resultado, efeitos e gatilho de reabertura.

A recursão é limitada por orçamento, profundidade, checkpoint e política de parada. “Infinito” descreve abertura epistemológica, não execução computacional sem limite.

## 9. Simbiose relacional — avaliação sem analogia automática

Cada relação deve preservar os IDs dos participantes e registrar:
- direção e cardinalidade;
- capacidade/serviço fornecido e consumido;
- benefícios, custos, riscos e externalidades observáveis;
- autoridade, consentimento e dependências;
- reversibilidade e modo de falha;
- evidência e estado epistêmico.

Classificações como mutualismo, comensalismo, competição ou parasitismo são rótulos interpretativos que exigem critérios contextualizados. Uma relação assimétrica não é automaticamente parasitária; dependência técnica não prova dano. Quarentena exige risco ou violação especificada e deve ter rota de revisão para falsos positivos.

## 10. Salvaguardas de formalização

Para converter a notação do plano em software, esclarecer antes os tipos e domínios:

1. CC ≡ RO e Ω = CC ⊕ RO são premissas ontológicas do modelo; no código, representá-las como um ciclo integrado e relações tipadas, não como igualdade matemática não demonstrada.
2. A ∪ B = Ω só pode ser usado se os conjuntos e o universo Ω forem definidos e comprovadamente exaustivos.
3. C = A ∩ B não deve ser presumido para toda relação; o centro relacional pode ser um objeto/registro explícito com identidade e proveniência.
4. 1 ≡ 2 ≡ 3 ≡ 6 é uma correspondência estrutural simbólica, não igualdade aritmética. Codificar como mapa de aspectos, não como equivalência numérica.
5. Gênero é papel/polaridade contextual (por exemplo, produzir, receber, mediar), não identidade sexual nem uma correspondência universal entre gênero, excitação/inibição neural ou autoridade de agentes.
6. Grau exige escala, unidade, método e calibração. Valores 0.1/0.5/0.9 são exemplos até que uma métrica seja definida.
7. Benefício mútuo deve ser observado ou medido no escopo escolhido; não impor simetria onde contratos e responsabilidades são legitimamente assimétricos.
8. A exigência de duas fontes em R9 não pode transformar duas cópias da mesma origem em confirmação independente. A independência e a adequação das fontes devem ser registradas.

Essas salvaguardas preservam a intenção do modelo e impedem que uma notação sugestiva se transforme em contrato ambíguo ou teste tautológico.

## 11. Integração com capacidades existentes — sem duplicação

### 11.1. M01–M10 — recuperação do contrato histórico

A Biblioteca e o arquivo versionado `records/sources/Mapa_Dependencias_CC_v2_Reciprocidade_extracao.txt` recuperam a definição funcional dos dez módulos fixos. O crosswalk inicial é:

| Módulo | Responsabilidade histórica | Candidatos atuais a investigar (não equivalência declarada) |
|---|---|---|
| M01 | Auditoria Forense Universal | `engine_v2.py`, preflight, auditores e testes de inventário |
| M02 | Inventário Total | `horizon.py`, manifestos, registries e loaders |
| M03 | Transmutação Estrutural | rotas de recuperação, findings, manifestation e structural_fusion |
| M04 | Filtros e Integridade | validadores, schemas, preflight e testes de regressão |
| M05 | Medição Operacional | métricas de horizonte, cobertura e custo com método/unidade |
| M06 | Regulador de Relações | `relational_core.py` e contratos de relações; adequação ainda a demonstrar |
| M07 | Núcleo Metacognitivo | question preflight, autoauditoria do agente e auditoria recursiva |
| M08 | Adaptador e Aprendizagem | mecanismos de atualização baseada em evidência; runtime ainda não mapeado |
| M09 | Orquestrador Central | `engine.py`, `engine_v1.py`, `engine_v2.py` e controle de ciclo |
| M10 | Repositório Evolutivo | persistência, provenance, registros, manifestos e eventos |

Este é um crosswalk de investigação. A presença de um arquivo candidato não prova que ele satisfaça a função inteira do módulo. Os dez módulos permanecem identidades históricas fixas; não criar M11, um segundo motor, uma segunda fila ou um ledger paralelo para acomodar a nova diretriz.

O código atual do repositório expõe motores e componentes especializados (`engine.py`, `engine_v1.py`, `engine_v2.py`, `horizon.py`, `manifestation.py`, `question_preflight.py`, `relational_core.py` e `structural_fusion.py`). A distribuição dessas responsabilidades entre M01–M10 exige inspeção de entradas, saídas, dependências, efeitos e testes; não pode ser deduzida apenas pelo nome dos arquivos.

### 11.2. Capacidades históricas de autoauditoria

Os registros históricos da Biblioteca citam `CAP-NOU-001`, `CAP-NOU-002`, `CAP-NOU-004`, `CAP-NOU-005`, `CAP-NOU-006`, `CAP-NOU-007`, `CAP-NOU-008` e `CAP-NOU-004R`. Eles descrevem, respectivamente, reconciliação de evidência de runtime, completude de módulos, ledger de integridade, proveniência de capacidades, reconciliação de domínios de evidência, gate de execução semântica, integridade do registro mestre e reparo da cadeia de evidência.

**Estado nesta recuperação:** `HISTORICAL_REPORTED_NOT_REVALIDATED_IN_CURRENT_REPOSITORY`. A busca no código atual não localizou essas identidades como capacidades executáveis. Devem ser procuradas nos repositórios/branches de origem e revalidadas antes de serem reutilizadas ou promovidas. A ausência na busca atual não prova que nunca existiram; significa apenas que não foram localizadas no escopo inspecionado.

### 11.3. Divergência entre as linhas PR #33 e PR #40/#41

Existe uma divergência de linhagem que impede promover a recuperação dos 19 órgãos como estado canônico único:

- PR #40/#41 usa a linhagem cuja fonte `data/manifestations.v6.json` tem blob SHA `0675e2190b39096b55ff97fc115ccaaca299bad1`. Nessa versão, os 19 órgãos estão registrados como `RECEIVED_NOT_SEMANTICALLY_REVIEWED`, as cinco camadas P1 estão pendentes e `cycle_executed=false`. O documento de auditoria de 19 órgãos declara explicitamente que os detalhes operacionais continuam pendentes.
- PR #33, em branch paralela, contém uma revisão posterior que altera a proveniência da fonte e registra recuperação conceitual das 19 funções e preenchimento conceitual das cinco camadas. Essa alteração não está automaticamente incorporada à base da PR #40/#41.

**Decisão:** preservar ambas as linhagens. Antes de fundir, comparar blobs, fontes, definições, cinco camadas, relações, testes e efeitos no manifesto. A formulação correta por enquanto é: recuperação conceitual reivindicada e documentada em PR #33; versão-base PR #40/#41 ainda registra os órgãos como não revisados semanticamente. Nenhuma das duas demonstra 19 ciclos executados em runtime.

A implantação deve reutilizar, investigar e relacionar antes de criar:

- M07 e os mecanismos de autoauditoria já existentes;
- RO-CICLO-05 / question preflight;
- motor e fila atuais de horizonte;
- registros de findings, rotas alternativas, cartões RGA e Tocha;
- 19 órgãos, 3 portões e 8 estados do 1–30–1;
- mecanismos de proveniência e persistência já presentes em N01–N07 e SARA;
- contratos federados e adaptadores existentes.

O crosswalk deve ser por capacidade real, interface, proprietário, estado e evidência. Não inferir DG→Núcleo ou órgão→serviço apenas por nome.

### 11.4. Quatro modos recursivos × seis aspectos funcionais

O código atual de `src/ccro_cycle/relational_core.py` declara quatro modos recursivos: `CCxRO`, `ROxCC`, `CCxCC` e `ROxRO`. A diretriz recebida acrescenta seis aspectos funcionais, definidos pelo cruzamento entre CC/RO e investigar/metabolizar/preservar.

Esses inventários respondem a perguntas diferentes:

- **Quatro modos:** quem se relaciona com quem na operação recursiva (cruzamento ou autorreflexão).
- **Seis aspectos:** qual função cada polo exerce em cada uma das três operações (investigar, metabolizar, preservar).

O crosswalk futuro deve permitir que um modo recursivo convoque um ou mais aspectos, conforme o contexto, sem transformar os dois inventários em uma única enumeração nem presumir correspondência 1:1. Os seis aspectos ainda não estão registrados como modos executáveis no contrato atual.

### 11.5. Portões e estados — nomes recuperados, critérios e distribuição em reconciliação

O manifesto `data/manifestations.v6.json` já registra os três portões:

1. `GATE-1 — Minério de verdade`;
2. `GATE-2 — Evolução sem abuso`;
3. `GATE-3 — Completude`.

Os nomes e a ordem estão recuperados no manifesto. A recuperação dos nomes não significa que todos os critérios de aprovação, rejeição, reabertura e aplicação semântica estejam completos ou executados.

Há também uma divergência de distribuição dos oito estados:

- A versão v6 classifica seis estados no eixo `EVIDENCE_EPISTEMIC`, um em `OPERATIONAL` e um em `DECISIONAL`.
- A nova diretriz propõe quatro estados epistemológicos, dois operacionais e dois decisionais.
- O contrato v6 declara quatro eixos: `EVIDENCE_EPISTEMIC`, `OPERATIONAL`, `DECISIONAL` e `CONSENT`.

**Decisão:** preservar o manifesto v6 e a nova classificação como versões relacionadas em reconciliação. Comparar os oito estados individualmente — definição, eixo, transições, consequências e consentimento — antes de atualizar o registro canônico. Não alterar contagens ou atribuições por inferência. O consentimento permanece eixo independente, não um nono estado misturado aos oito.

## 12. Recuperação das linhas históricas

As seguintes linhas permanecem como trabalho relacionado, sem declarar conclusão:

- RO-CICLO-04 / PR #6: mapa federado dos dez repositórios.
- RO-CICLO-05 / PR #8: auditoria pré-pergunta e recuperação de contexto pelo chamador.
- PR #2: lote semântico 001; 12 alvos registrados como revisados, restante do horizonte sem revisão individual comprovada.
- PR #10: proposta de execução rastreável de 150 ciclos; confirmar estado atual do código, testes e fila antes de reutilizar.
- PR #4: auditoria 360° RG-159–RG-170; reconciliar suas versões de horizonte e contagens com os manifestos posteriores.
- PRs #11–#41: preservar genealogia e stack; identificar sucessores, duplicações e dependências antes de qualquer fechamento ou merge.
- MAR v1.1 e Mapa de Dependências v1/v2: preservar 13 slots CORE, P01–P32, DP01–DP12, CTC provisórias, M01–M10, DG-01–DG-07 e regiões A–E.
- 13 raízes CORE e T01–T14 permanecem reservadas até recuperação das fontes canônicas.

### 12.1. Snapshot federado dos nove proprietários — 2026-12-28

A consulta de PRs abertas encontrou frentes recentes nos nove repositórios. O snapshot abaixo registra trabalho existente para retomada e coordenação; estado OPEN/DRAFT não prova execução, CI verde, integração ou merge.

| Proprietário | PR(s) recente(s) | Linha de trabalho | Tratamento CC–RO |
|---|---|---|---|
| N01 — `aeternum-core-29` | [#113](https://github.com/divibisoul/aeternum-core-29/pull/113), [#111](https://github.com/divibisoul/aeternum-core-29/pull/111), [#112](https://github.com/divibisoul/aeternum-core-29/pull/112), [#109](https://github.com/divibisoul/aeternum-core-29/pull/109) | operações CC–RO, autoridade HortaCore, paridade de contrato, HMAC | Preservar; crosswalk de autoridade, durabilidade e evidência antes de nova integração. |
| N02 — `Eternium-` | [#65](https://github.com/divibisoul/Eternium-/pull/65), [#64](https://github.com/divibisoul/Eternium-/pull/64), [#63](https://github.com/divibisoul/Eternium-/pull/63), [#61](https://github.com/divibisoul/Eternium-/pull/61) | paridade RGO, registro de handlers separado de evidência de execução, HMAC | Reutilizar contratos e gates; não confundir handler registrado com execução semântica. |
| N03 — `nexus-aeternum-fusion` | [#51](https://github.com/divibisoul/nexus-aeternum-fusion/pull/51), [#42](https://github.com/divibisoul/nexus-aeternum-fusion/pull/42), [#49](https://github.com/divibisoul/nexus-aeternum-fusion/pull/49) | governança generativa áudio/fala, registry de áudio, HMAC | Preservar capacidades nativas de percepção; validar adapter e evidência real. |
| N04 — `nextjs-ai-chatbots` | [#53](https://github.com/divibisoul/nextjs-ai-chatbots/pull/53), [#52](https://github.com/divibisoul/nextjs-ai-chatbots/pull/52) | proveniência de execução de ferramentas, HMAC | Relacionar proveniência CCRO ao runtime sem transferir autoridade do executor. |
| N05 — `nextjs-ai-chatbot` | [#55](https://github.com/divibisoul/nextjs-ai-chatbot/pull/55), [#54](https://github.com/divibisoul/nextjs-ai-chatbot/pull/54) | paridade RgoFinding/schema CCRO, HMAC | Reconciliar schema canônico e aliases sem apagar identidade histórica. |
| N06 — `nextjs-ai-chatbot-2000` | [#49](https://github.com/divibisoul/nextjs-ai-chatbot-2000/pull/49), [#47](https://github.com/divibisoul/nextjs-ai-chatbot-2000/pull/47), [#30](https://github.com/divibisoul/nextjs-ai-chatbot-2000/pull/30) | gate de ativação externa, HMAC, ponte N06–N07 | Preservar ativação fail-closed e provar autorização antes do dispatch. |
| N07 — `Orquestrador-` | [#184](https://github.com/divibisoul/Orquestrador-/pull/184), [#181](https://github.com/divibisoul/Orquestrador-/pull/181), [#173](https://github.com/divibisoul/Orquestrador-/pull/173), [#174](https://github.com/divibisoul/Orquestrador-/pull/174), [#171](https://github.com/divibisoul/Orquestrador-/pull/171), [#125](https://github.com/divibisoul/Orquestrador-/pull/125) | proxy CCRO, arquitetura CC–EA–RO, contrato RGO, durabilidade HortaCore, fronteira JEV, E2E N07→N01 | Coordenar sem centralizar propriedade; priorizar durabilidade, autorização e E2E. |
| SARA | [#53](https://github.com/divibisoul/SARA/pull/53), [#48](https://github.com/divibisoul/SARA/pull/48), [#50](https://github.com/divibisoul/SARA/pull/50), [#47](https://github.com/divibisoul/SARA/pull/47), [#45](https://github.com/divibisoul/SARA/pull/45) | intake RGO, ledger de continuidade, durabilidade, auditor de comportamento do agente | Preservar papel transversal; reconciliar convergência funcional com durabilidade de infraestrutura. |
| CC–RO | [#41](https://github.com/divibisoul/campo-da-compreensao-regra-de-ouro/pull/41) | fusão estrutural dual-triuna | Manter Draft; integrar protocolo documental e continuar reconciliação genealógica. |

**Regra de retomada federada:** não criar um PR concorrente para uma capacidade já em desenvolvimento. Primeiro ler descrição, diff, commits, dependências, checks e estado de cada PR; depois propor crosswalk ou alteração mínima na própria linhagem. PRs antigas permanecem preservadas até classificação explícita como ativa, sucessora, duplicada, bloqueada ou encerrada.

A listagem de N07 foi limitada aos itens mais relevantes do snapshot; a consulta retornou o limite de 100 PRs abertas. Não representa inventário completo de todos os PRs do repositório.

### 12.2. Reaplicação semântica e horizontes — contagens que não podem ser fundidas

As PRs históricas registram horizontes e níveis de execução diferentes:

| Linha | Evidência declarada | Estado semântico |
|---|---|---|
| PR #2 — lote 001 | 12 alvos revisados individualmente de um horizonte de 364; 352/364 sem revisão semântica individual | 12 revisados; nenhum fechamento global demonstrado |
| PR #4 — auditoria 360° | Um estado registra 0/493 alvos concluídos; outra versão/horizonte v18 registra 497 IDs em 46 categorias, zero alvos semanticamente concluídos | `cycle_executed=false`; `semantic_execution=false` |
| PR #10 — 150 ciclos | `apply_horizon_cycle` e `persist_horizon_cycle` implementados; CI da tentativa 005: 59 testes aprovados; RG-150 individualmente concluído com trace integral persistido; 363/364 alvos sem resultado; pré-auditoria canônica BLOCKED | 1/364 alvos com aplicação individual completa; 0/150 ciclos globais completos; ciclo lógico 001 não consumido |
| PR #41 — fusão estrutural | Contratos de afinidade e modelo federado com nove proprietários | Não executa a fila semântica global |

Os números 364, 493, 497 e 150 pertencem a manifestos, versões e escopos diferentes. Não somar, substituir ou comparar como se fossem uma única fila. A reconciliação deve preservar cada manifesto e gerar uma identidade estável por alvo, com relações `same_as`, `supersedes`, `extends`, `duplicates` ou `conflicts_with` apenas quando houver evidência.

CI verde (18, 37 ou 45 testes, conforme a linha) comprova somente os testes executados naquele commit. Não altera o número de ciclos semânticos concluídos.

A sobreposição RG-150 já está confirmada: a PR #2 contém uma revisão semântica/documental de RG-150 no lote de 12 alvos; a PR #10 contém uma aplicação individual posterior de RG-150 com trace integral persistido. São camadas de trabalho relacionadas, não dois alvos distintos nem evidência duplicada a somar. A revisão da PR #2 preserva a análise CC/RO e seus limites; a tentativa 005 da PR #10 demonstra a aplicação do ciclo no alvo com registro de execução. Os outros 11 IDs do lote #2 ainda precisam ser reconciliados contra os registros do lote #10. A tentativa 005 é a evidência mais recente localizada nessa linha; não foi encontrado relatório posterior nas fontes consultadas.

### 12.3. Cardinalidade da federação e fronteira JEV

A PR #6 tem o título histórico “federação dos dez repositórios SOUL”, enquanto o registro federado atual da PR #41 declara nove proprietários: N01–N07, SARA e CCRO. A documentação atual também distingue CCRO como governança/auditoria e SARA como transversal, não como N08.

JEV permanece uma fronteira externa/não proprietária na arquitetura atual; não deve ser contado automaticamente como décimo proprietário nativo. A diferença entre “dez repositórios” na linha histórica e “nove proprietários” no registro atual exige reconciliação do inventário e da definição de propriedade, sem alterar o número por conveniência.

### 12.4. Saturação de PRs e recuperação de branches

Snapshot das PRs abertas consultadas em 2026-12-28:

| Repositório | PRs retornadas | Draft | Não-Draft | Atualizadas há mais de 90 dias |
|---|---:|---:|---:|---:|
| CC–RO | 32 | 31 | 1 | 0 |
| N01 | 46 | 20 | 26 | 21 |
| N02 | 37 | 15 | 22 | 18 |
| N03 | 26 | 10 | 16 | 13 |
| N04 | 28 | 11 | 17 | 19 |
| N05 | 25 | 9 | 16 | 16 |
| N06 | 22 | 8 | 14 | 14 |
| N07 | 100 retornadas (limite da consulta) | 61 | 39 | 20 |
| SARA | 28 | 12 | 16 | 17 |
| **Total mínimo** | **344** | **177** | **167** | **138** |

N07 atingiu o limite de 100 PRs por página; os números totais desse repositório e, portanto, do ecossistema são maiores ou iguais aos apresentados. “Não-Draft” não significa aprovado ou pronto para merge. “Atualizada há mais de 90 dias” é sinal de triagem, não prova de abandono ou inutilidade.

**Risco R10 — saturação:** o volume de PRs abertas, branches empilhadas e linhas históricas pode elevar custo de revisão, duplicação e divergência de fonte. O tratamento não é fechar em massa. Criar um inventário de relações entre PRs:

- `continues`: sequência direta;
- `depends_on`: dependência necessária;
- `supersedes`: sucessora com escopo substitutivo demonstrado;
- `duplicates`: mesma capacidade e mesmo escopo, demonstrados por diff;
- `complements`: capacidades diferentes que se compõem;
- `conflicts_with`: alterações ou definições incompatíveis;
- `independent`: sem dependência material identificada;
- `unknown`: relação ainda não investigada.

Cada PR antiga deve receber um estado de recuperação, um owner, uma dependência, um próximo passo e uma evidência de decisão. Preservar refs e SHAs antes de qualquer encerramento. Não fechar, rebasear, retargetear ou fazer merge automaticamente.

### 12.5. Manifesto P1 — fontes canônicas ainda não recuperadas

A comparação entre `MAR_Organismo_Integrador_v1_1.md`, as extrações das matrizes v1/v2, o backup mestre, `manifestations.v6.json`, a PR #33 e a PR #40/#41 produz o seguinte inventário:

| Objeto | O que está recuperado | Lacuna / decisão |
|---|---|---|
| CORE-01..CORE-13 | 13 slots-raiz estáveis | Nomes, fronteiras, definições e fontes canônicas não localizados. Manter RESERVED. |
| T01..T14 | Identificadores mencionados historicamente | Nomes e critérios canônicos não recuperados. CTC-01..14 são lentes provisórias, não substitutas. |
| CTC-01..14 | 14 lentes provisórias documentadas | Preservar como ferramenta de trabalho candidata, sem canonizar como T01..T14. |
| Matriz histórica 32×14 | P01..P32 e algumas relações/contagens em artefatos derivados | Planilha/matriz original não localizada; totais históricos 448 cruzamentos, 496 relações entre plantas e 91 entre lentes não revalidados. |
| P01..P32 | 32 objetos heterogêneos tipados conceitualmente | Não equivalem às 13 raízes; vínculo P→CORE permanece UNRESOLVED. |
| 6 classes históricas | Menção a seis classes em registros e no plano recebido | Definições e fonte canônica não recuperadas; possível colisão com outro inventário de seis classes, inclusive nutrição. Preservar namespaces e não fundir por cardinalidade. |
| 9 fases SDTAN | Gate de pré-auditoria exige fonte confiável para `NINE_SDTAN_PHASES` | Formulações canônicas e evidência confiável ausentes; preflight da PR #10 registra bloqueio. |
| 3 portões | GATE-1 Minério de verdade; GATE-2 Evolução sem abuso; GATE-3 Completude | Nomes/ordem recuperados; critérios canônicos confiáveis ainda bloqueiam preflight global. |
| 8 estados | Oito slots e definições registrados em `manifestations.v6.json` | Distribuição por eixos diverge da nova diretriz; reconciliar sem sobrescrever. |
| 19 órgãos | 19 IDs/nomes, auditoria funcional e uma revisão conceitual em branch paralela | Cinco camadas e relações divergem entre PR #33 e PR #40/#41; zero ciclos individuais de todos os 19 demonstrados no manifesto-base. |
| 27 posições | Fonte estrutural identificada e SHA conferido por teste na PR #10 | Recuperação estrutural não comprova aplicação integral nem substitui a matriz histórica 32×14. |
| 77 itens | Quantidade citada no histórico | Lista literal completa não recuperada. |
| Questionário de Fundação — 46 perguntas / 9 blocos | Existência e estrutura citadas nos registros | Texto integral literal não localizado na Biblioteca consultada. |
| Prompt-Mestre — 16 seções | Estrutura resumida em registros | Original integral não recuperado nesta busca. |
| Versão 1.0 / fusão 2.0 | Referências históricas e resumos | Artefatos integrais e proveniência exata não localizados nesta recuperação. |

**Resultado P1:** há uma base documental suficiente para preservar identidades, preparar schemas e ordenar a recuperação, mas não para preencher os slots canônicos ausentes. A busca nesta rodada não localizou os documentos originais do questionário de 46 perguntas, do Prompt-Mestre de 16 seções ou da matriz histórica integral. Essa ausência descreve o escopo pesquisado, não prova que os artefatos nunca existiram.

### 12.6. Critério de saída da reconciliação canônica

Um slot só deixa RESERVED/UNRESOLVED quando forem registrados:
1. fonte primária identificável e trecho literal;
2. versão, data, autoria/contexto e hash quando disponível;
3. definição, fronteira e relações, preservando variantes;
4. comparação com os registros existentes e conflitos explícitos;
5. estado epistêmico e operacional separados;
6. revisão por critérios próprios do domínio;
7. autorização para transposição ao manifesto;
8. teste de schema e read-back após persistência.

Uma fonte secundária pode orientar a busca, mas não substituir silenciosamente a formulação original quando o pedido é recuperar a genealogia canônica.

## 13. Critérios de aceitação deste protocolo

A formalização documental só será considerada integrada ao repositório quando:
- o documento estiver versionado e vinculado à genealogia;
- a README apontar para ele;
- o CI aplicável validar integridade documental e contratos;
- as mudanças permanecerem em branch/PR;
- não houver alegação de integração runtime não demonstrada.

A implementação operacional posterior exigirá testes específicos para pausa seletiva, checkpoint, ampliação de relações, reabertura, falsos positivos, retomada e preservação append-only.

## 14. Estado atual e limites

- Documento: formalização inicial da diretriz recebida.
- Integração documental nesta branch: em andamento até CI e read-back.
- Integração com o agente ChatGPT: aplicada como procedimento de trabalho nesta conversa; não altera pesos ou arquitetura interna do modelo.
- Integração runtime com N01–N07/SARA: NÃO DEMONSTRADA.
- Execução semântica global: NÃO DEMONSTRADA.
- Frutos federados observados: NÃO OBSERVADOS.

Este protocolo não cria novos IDs RG/CORE nem substitui definições históricas. Qualquer canonização adicional depende de fonte, reconciliação e revisão.
