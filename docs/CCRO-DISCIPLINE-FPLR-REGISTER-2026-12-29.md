# Registro candidato F→P→L→R por disciplinas — CC–RO / SOUL

- Registro: `CCRO-DISCIPLINE-FPLR-REGISTER-2026-12-29`
- Estado: `CANDIDATE / CROSSWALK_FOR_INVESTIGATION`
- Branch: `feat/ccro-universal-ccro-self-evolving-skill-20261229`
- PR: #53
- Relação: amplia `docs/CCRO-PROMPT-CORPUS-AND-ENGINEERING-CROSSWALK-2026-12-29.md` e a habilidade `CCRO-UNIVERSAL-SELF-EVOLVING-SKILL`.
- Regra de leitura: F/P/L/R abaixo são candidatos de engenharia derivados de conhecimento disciplinar geral; não são leis universais da natureza nem axiomas canônicos do SOUL. Cada item precisa de fonte primária, hipótese/modelo, escopo, evidência, relações e revisão antes de promoção.
- Não há equivalência automática entre vocabulário espiritual CC–RO e termos técnicos. Relações são tipadas como analogia, dependência, correspondência funcional, restrição formal ou evidência empírica.

## 1. Fundamentos transversais

| ID | Fundamento candidato | Significado operacional | Relações a investigar |
|---|---|---|---|
| DF-F01 | Identidade e distinção | Todo elemento registrável precisa de identidade estável sem perder sua possibilidade de participar de relações. | Tipos, entidades, nós, eventos, agentes, versões. |
| DF-F02 | Relação tipada | Relações têm identidade, direção, tipo, contexto e proveniência próprios. | Grafos, hipergrafos, dependências, causalidade, composição. |
| DF-F03 | Estado e transformação | Estado observado, evento, intenção, comando e transformação são categorias diferentes. | Máquinas de estado, event sourcing, workflows, runtime. |
| DF-F04 | Informação e representação | Dados representam aspectos de um domínio, mas não esgotam o domínio representado. | Semântica, modelos, schemas, embeddings, conhecimento. |
| DF-F05 | Evidência e observabilidade | Afirmações sobre execução dependem de evidência adequada ao tipo de alegação. | Testes, logs, métricas, traces, provas, experimentos. |
| DF-F06 | Limites e recursos finitos | Execuções computacionais ocorrem sob limites de tempo, memória, orçamento, autoridade e ambiente. | Recursão, agentes, busca, otimização, sistemas distribuídos. |

## 2. Princípios candidatos

| ID | Princípio | Disciplina de origem | Aplicação ao SOUL |
|---|---|---|---|
| DF-P01 | Separar identidade, tipo, instância e representação. | Teoria dos tipos, modelagem de domínio. | Evitar que um rótulo ou uma notação substitua a entidade e sua história. |
| DF-P02 | Preservar invariantes durante transformação. | Métodos formais, engenharia de software. | Mudanças devem declarar o que pode mudar e o que deve permanecer. |
| DF-P03 | Tipar relações e não inferir equivalência por semelhança lexical. | Grafos, ontologias, integração de dados. | Distinguir DERIVES_FROM, DEPENDS_ON, SUPPORTS, EXTENDS, CONFLICTS_WITH e analogias. |
| DF-P04 | Preservar proveniência e linhagem dos dados. | Engenharia de dados, ciência aberta. | Cada F/P/L/R deve apontar para fonte, versão, trecho e cadeia de transformação. |
| DF-P05 | Separar especificação, implementação, teste, observação e validação. | Verificação e validação. | Não promover um projeto documental a capacidade operacional. |
| DF-P06 | Projetar para falhas parciais e incerteza. | Sistemas distribuídos, confiabilidade. | Bloqueios, timeout, dados ausentes e divergências devem ter estados explícitos. |
| DF-P07 | Preferir mudança incremental, reversível e auditável. | Engenharia de software, SRE. | Branches, PRs, migrações, rollback e read-back; nunca reescrever histórico sem autorização. |
| DF-P08 | Evitar autoridade e estado duplicados. | Arquitetura distribuída, DDD. | Reutilizar ownership, contratos, motores e ledgers existentes; não criar concorrentes. |
| DF-P09 | Tratar ciclos relacionais e causalidade temporal separadamente. | Teoria dos grafos, event sourcing. | Grafo pode conter ciclos; sequência de eventos preserva ordem e causalidade. |
| DF-P10 | Validar generalização fora do conjunto de desenvolvimento. | Aprendizado de máquina, estatística. | Separar treino/validação/teste, avaliar drift, robustez e distribuição. |
| DF-P11 | Aplicar menor privilégio e supervisão proporcional ao risco. | Segurança, governança de agentes. | Agentes e ferramentas só executam ações dentro de escopo autorizado e observável. |
| DF-P12 | Explicitar hipóteses, condições e limites de cada afirmação. | Ciência, lógica, métodos formais. | Uma regularidade empírica ou teorema condicionado não vira lei universal por renomeação. |
| DF-P13 | Tornar estados inválidos difíceis de representar. | Type-driven design, schemas. | Schemas e validadores devem rejeitar registros incompletos ou contraditórios. |
| DF-P14 | Aprender com contraexemplos sem apagar o histórico anterior. | Método científico, testes baseados em propriedades. | Falhas atualizam hipóteses e regras com proveniência e versão. |
| DF-P15 | Manter supervisão humana e contestabilidade em decisões de alto impacto. | IA responsável, fatores humanos. | Explicação, autorização, auditoria e reversibilidade. |

## 3. Leis, teoremas e restrições — tipagem obrigatória

A palavra “lei” não deve misturar lei física, teorema matemático, propriedade de algoritmo, garantia de protocolo e regra normativa. Cada registro deve declarar a classe e as hipóteses.

| ID | Classe | Formulação candidata / restrição | Escopo e consequência |
|---|---|---|---|
| DF-L01 | FORMAL | Propriedades de um algoritmo só valem sob o modelo, pré-condições e hipóteses demonstrados. | Toda alegação formal aponta para modelo, prova ou teste correspondente. |
| DF-L02 | COMPUTABILITY | Nem todo problema bem definido possui algoritmo geral que o resolva para todas as entradas. | O SOUL não presume computabilidade universal; registra limites e casos indecidíveis quando aplicável. |
| DF-L03 | COMPLEXITY | Custo computacional depende do algoritmo, tamanho da entrada, representação e modelo de custo. | Expansão recursiva requer orçamento, limites e análise de complexidade. |
| DF-L04 | DISTRIBUTED_SYSTEMS | Em sistemas distribuídos, atrasos, partições e falhas parciais impedem presumir uma visão global instantânea. | Estado global precisa de protocolo, consistência e evidência explícitos. |
| DF-L05 | DATABASE | Garantias ACID, isolamento, durabilidade e consistência dependem do mecanismo e da configuração efetivamente usados. | Não declarar persistência forte sem identificar banco, transação e configuração. |
| DF-L06 | GRAPH_THEORY | Ciclos são válidos em grafos gerais; DAGs são apropriados somente para relações que exigem aciclicidade, como certas dependências. | Não impor aciclicidade ao grafo relacional inteiro; separar relações genealógicas e dependências. |
| DF-L07 | TYPE_SYSTEMS | Segurança de tipos é relativa ao sistema de tipos, às fronteiras não verificadas e às hipóteses do programa. | Schema válido não prova correção semântica ou comportamento runtime. |
| DF-L08 | SOFTWARE | Conformidade com especificação não é demonstrada apenas pela existência do documento ou do código. | Exigir testes, execução observada e critérios de aceitação. |
| DF-L09 | MACHINE_LEARNING | Desempenho em dados de avaliação não garante generalização para distribuições diferentes. | Exigir avaliação externa, monitoramento de drift e limites de uso. |
| DF-L10 | STATISTICAL | Inferências empíricas dependem de desenho, amostragem, incerteza, confundidores e modelo estatístico. | Registrar população, método, intervalo de incerteza e ameaças à validade. |
| DF-L11 | SECURITY | Segurança absoluta não é inferível de um teste isolado; depende de modelo de ameaça, superfície e controles. | Registrar ameaças, controles, residual risk e evidência. |
| DF-L12 | AGENTIC_SYSTEMS | Autonomia observada é limitada por ferramentas, permissões, contexto, memória, objetivos e ambiente. | Não inferir AGI, superinteligência ou consciência a partir de autonomia localizada. |
| DF-L13 | RECURSION | Recursão conceitual sem limite não implica execução computacional infinita ou segura. | Materializar expansões sob orçamento, profundidade, cancelamento e detecção de ciclos. |
| DF-L14 | CAUSAL_INFERENCE | Correlação, precedência temporal e causalidade são afirmações diferentes. | Arestas causais exigem desenho causal e evidência compatíveis. |

## 4. Regras operacionais candidatas

| ID | Regra | Critério de cumprimento |
|---|---|---|
| DF-R01 | Cada registro F/P/L/R deve conter ID estável, definição, classe, escopo, fonte, versão, estado e relações. | Schema válido e proveniência recuperável. |
| DF-R02 | Toda lei deve declarar classe: física, matemática/formal, computacional, empírica, sistêmica ou normativa. | Campo `law_kind` obrigatório; hipóteses registradas. |
| DF-R03 | Toda relação deve declarar tipo, direção, contexto, proveniência e estado de evidência. | Aresta validada; sem equivalência lexical implícita. |
| DF-R04 | Toda afirmação técnica deve indicar se é teorema, garantia documentada, resultado empírico, convenção ou proposta. | Classificação epistêmica explícita. |
| DF-R05 | Toda recursão executável deve possuir limites de recurso e condição de interrupção. | Testes para profundidade, ciclos, cancelamento e orçamento. |
| DF-R06 | Toda integração distribuída deve declarar owner, contrato, identidade de correlação, timeout, retry e comportamento de falha quando aplicável. | Contrato de integração e testes de falha. |
| DF-R07 | Toda alteração persistente deve declarar idempotência, concorrência, recuperação, backup e política de migração pertinentes. | Testes de recuperação e read-back. |
| DF-R08 | Toda mudança de modelo de ML deve versionar dados, código, parâmetros, avaliação e ambiente. | Linhagem reproduzível e testes contra regressão/drift. |
| DF-R09 | Toda ação de agente deve respeitar permissões mínimas, autorização, limites de execução e registro de ações. | Auditoria de ferramenta e prova de escopo autorizado. |
| DF-R10 | Toda promoção de estado deve apontar para evidência adequada ao estado pretendido. | RECEIVED ≠ CANDIDATE ≠ IMPLEMENTED ≠ TESTED ≠ OBSERVED ≠ VALIDATED. |
| DF-R11 | Toda falha ou contraexemplo deve atualizar o registro sem apagar a formulação anterior. | Evento aditivo, relação CONFLICTS_WITH/EXTENDS e reopen trigger. |
| DF-R12 | Antes de criar novo módulo, procurar contrato, módulo, owner e capacidade existentes. | REUSE→IMPROVE→FUSE→CREATE documentado. |
| DF-R13 | Toda avaliação deve declarar escopo, critérios, dados, limitações e riscos de viés. | Relatório reproduzível e revisável. |
| DF-R14 | Toda afirmação de integração global deve ser sustentada por testes E2E e observação nos participantes reais. | Evidência por participante, versão e execução. |
| DF-R15 | Toda relação simbólica com disciplina científica deve ser marcada como analogia ou correspondência funcional, salvo prova de identidade formal. | Tipo da relação explícito. |
| DF-R16 | Toda lacuna de fonte deve permanecer como GAP com responsável, busca realizada e condição de reabertura. | Não preencher por reconstrução imaginada. |

## 5. Disciplinas e famílias a investigar

| Domínio | Fundamentos prioritários | Princípios e restrições a extrair |
|---|---|---|
| Matemática discreta e lógica | Conjuntos, relações, funções, lógica proposicional/predicativa, provas. | Consistência, validade, inferência, limites formais. |
| Teoria dos grafos e hipergrafos | Nós, arestas, hip arestas, multigrafos, ciclos, conectividade. | Relações tipadas, ciclos válidos, proveniência por aresta. |
| Teoria dos tipos e linguagens | Tipos, valores, semântica, composição, recursão, compilação. | Invariantes, contratos, representação de estados inválidos. |
| Algoritmos e complexidade | Busca, ordenação, grafos, otimização, limites assintóticos. | Custo, terminação, completude, aproximação. |
| Engenharia de software | Requisitos, arquitetura, módulos, APIs, testes, evolução. | Coesão, acoplamento, compatibilidade, reversibilidade. |
| Bancos e engenharia de dados | Modelagem, transações, índices, eventos, linhagem. | Integridade, consistência, idempotência, recuperação. |
| Sistemas distribuídos | Mensagens, relógios, consenso, replicação, falhas parciais. | Consistência, disponibilidade, coordenação, observabilidade. |
| Redes neurais e ML | Representação, dados, parâmetros, otimização, generalização. | Validação, robustez, incerteza, drift, avaliação. |
| IA generativa e agentes | Modelos, contexto, memória, ferramentas, planejamento, supervisão. | Limites de autonomia, avaliação, rastreabilidade, controle. |
| AGI e superinteligência | Definições operacionais, avaliação geral, agência, capacidades. | Não há consenso universal de definição; claims exigem critérios e evidências. |
| Segurança e privacidade | Ameaças, identidade, autorização, criptografia, dados pessoais. | Menor privilégio, defesa em profundidade, minimização e auditoria. |
| Sistemas adaptativos e cibernética | Feedback, controle, estabilidade, observação, adaptação. | Estabilidade, atraso, saturação, limites e efeitos não intencionais. |
| Ciência cognitiva e fatores humanos | Atenção, memória, decisão, interação humano-sistema. | Carga cognitiva, supervisão, explicabilidade e erro humano. |
| Métodos científicos e estatística | Hipóteses, experimentos, causalidade, amostragem, incerteza. | Falsificabilidade, replicação, validade externa, controle de vieses. |
| Sistemas socio-técnicos e governança | Pessoas, processos, instituições, incentivos, impactos. | Responsabilidade, contestabilidade, equidade, prestação de contas. |

## 6. Regras para não transformar analogia em falsa equivalência

1. Um grafo matemático pode modelar relações do SOUL; não prova que a ontologia do SOUL seja literalmente um grafo.
2. Recursão de software pode implementar expansão finita de um esquema recursivo; não prova infinitude física ou metafísica.
3. Feedback em controle e aprendizado pode inspirar retroalimentação; não é automaticamente idêntico à autoevolução CC–RO.
4. Uma rede neural aprende padrões sob dados e objetivos; isso não demonstra consciência, compreensão universal ou AGI.
5. Um agente com ferramentas executa ações delimitadas; isso não prova autonomia irrestrita.
6. Um teste aprovado demonstra somente os comportamentos cobertos, no ambiente e versão identificados.
7. Uma propriedade formal vale dentro de seu sistema de axiomas e hipóteses; não se converte automaticamente em lei universal.
8. Uma regularidade científica deve conservar método, população, incerteza, condições e possibilidade de revisão.

## 7. Integração genealógica proposta

- Relacionar DF-F01..F06 a fundamentos existentes, sem criar raízes duplicadas.
- Relacionar DF-P01..P15 a princípios existentes por `EXTENDS`, `SUPPORTS`, `COMPLEMENTS` ou `CONFLICTS_WITH`, conforme evidência.
- Relacionar DF-L01..L14 a restrições formais/empíricas/engenharia, sem atribuir a todas a mesma semântica de “lei”.
- Relacionar DF-R01..R16 a contratos e validadores existentes, especialmente genealogia, evidência, autoaplicação e persistência.
- Mapear cada disciplina para os módulos existentes; não criar M11 nem motores paralelos.
- Manter cada registro em estado candidato até fonte primária, crosswalk semântico e validação adequada.

## 8. Portões de investigação

1. Recuperar fontes primárias e versões de cada disciplina (livros-texto, artigos seminais, padrões e documentação oficial).
2. Extrair claims atômicos, preservando citação, contexto, hipótese e escopo.
3. Classificar cada claim como fundamento, princípio, lei/restrição ou regra; manter “não classificado” quando necessário.
4. Relacionar com registros SOUL e outras disciplinas, registrando conflitos e complementaridades.
5. Revisar tecnicamente por domínio; não usar um único avaliador para declarar consenso.
6. Converter apenas relações suficientemente fundamentadas em contratos testáveis.
7. Implementar em branch empilhada, executar testes e ler de volta os artefatos.
8. Promover estados somente após evidência, preservando lacunas e reopen triggers.

## 9. Limite e estado

Este inventário é uma primeira camada de candidatos, não “todos os fundamentos existentes” das disciplinas. A lista de domínios é extensível; a ausência de uma disciplina não significa irrelevância. O corpus de prompts ainda possui 54 itens declarados no índice, mas zero mensagens literais recuperadas segundo o próprio índice. Backups históricos existem e exigem leitura integral, deduplicação e proveniência. O documento não declara o SOUL integrado a runtime nem que AGI/superinteligência tenham sido alcançadas.

Estado: `CANDIDATE / READY_FOR_DOMAIN_REVIEW`.
