# Registro de fontes primárias e normativas — CC–RO / SOUL

Data da recuperação: 29/12/2026
Estado: `RECEIVED_NOT_SEMANTICALLY_REVIEWED`

Este registro inicia a recuperação de fontes externas para o crosswalk interdisciplinar. Ele não transforma fontes de tipos diferentes em leis equivalentes. Cada item conserva tipo epistemológico, escopo, limites e estado de crosswalk.

## Fontes recuperadas

| ID | Fonte | Tipo epistemológico | Domínio | Estado |
|---|---|---|---|---|
| DISCIPLINE-SRC-01 | [Guide to the Software Engineering Body of Knowledge (SWEBOK Guide), Version 4.0a](https://ieeecs-media.computer.org/media/education/swebok/swebok-v4.pdf) | CURATED_DISCIPLINE_KNOWLEDGE | software engineering, software architecture, software operations, software security | UNMAPPED_SOURCE_REVIEW_PENDING |
| DISCIPLINE-SRC-02 | [PROV-DM: The PROV Data Model](https://www.w3.org/TR/prov-dm/) | CONCEPTUAL_DATA_MODEL | data engineering, data provenance, knowledge representation | UNMAPPED_SOURCE_REVIEW_PENDING |
| DISCIPLINE-SRC-03 | [PROV-O: The PROV Ontology](https://www.w3.org/TR/prov-o/) | OWL2_ONTOLOGY | data provenance, semantic web, knowledge representation | UNMAPPED_SOURCE_REVIEW_PENDING |
| DISCIPLINE-SRC-04 | [Brewer’s Conjecture and the Feasibility of Consistent, Available, Partition-Tolerant Web Services](https://doi.org/10.1145/564585.564601) | IMPOSSIBILITY_RESULT_UNDER_STATED_MODEL | distributed systems, consistency, availability | UNMAPPED_SOURCE_REVIEW_PENDING |
| DISCIPLINE-SRC-05 | [On Computable Numbers, with an Application to the Entscheidungsproblem](https://cs.stanford.edu/people/trevisan/cs172-07/turing36.pdf) | FORMAL_COMPUTABILITY_RESULT | mathematical logic, computability, theoretical computer science | UNMAPPED_SOURCE_REVIEW_PENDING |
| DISCIPLINE-SRC-06 | [The Complexity of Theorem-Proving Procedures](https://doi.org/10.1145/800157.805047) | POLYNOMIAL_REDUCTION_AND_NP_COMPLETENESS_RESULT | computational complexity, algorithms, mathematical logic | UNMAPPED_SOURCE_REVIEW_PENDING |
| DISCIPLINE-SRC-07 | [Impossibility of Distributed Consensus with One Faulty Process](https://doi.org/10.1145/3149.214121) | DISTRIBUTED_CONSENSUS_IMPOSSIBILITY_RESULT | distributed systems, fault tolerance, consensus | UNMAPPED_SOURCE_REVIEW_PENDING |
| DISCIPLINE-SRC-08 | [Learning Representations by Back-Propagating Errors](https://doi.org/10.1038/323533a0) | NEURAL_NETWORK_LEARNING_METHOD | neural networks, machine learning, optimization | UNMAPPED_SOURCE_REVIEW_PENDING |
| DISCIPLINE-SRC-09 | [Attention Is All You Need](https://arxiv.org/abs/1706.03762) | EMPIRICAL_MODEL_ARCHITECTURE | machine learning, neural networks, sequence modeling | UNMAPPED_SOURCE_REVIEW_PENDING |
| DISCIPLINE-SRC-10 | [Artificial Intelligence Risk Management Framework (AI RMF 1.0)](https://doi.org/10.6028/NIST.AI.100-1) | RISK_GOVERNANCE_FRAMEWORK | AI safety, AI governance, risk management | UNMAPPED_SOURCE_REVIEW_PENDING |
| DISCIPLINE-SRC-11 | [Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile (NIST AI 600-1)](https://doi.org/10.6028/NIST.AI.600-1) | RISK_PROFILE_AND_SUGGESTED_ACTIONS | generative AI, AI safety, AI lifecycle governance | UNMAPPED_SOURCE_REVIEW_PENDING |
| DISCIPLINE-SRC-12 | [Secure Software Development Framework (SSDF) Version 1.1: Recommendations for Mitigating the Risk of Software Vulnerabilities (NIST SP 800-218)](https://csrc.nist.gov/pubs/sp/800/218/final) | HIGH_LEVEL_SECURITY_PRACTICES | software engineering, software security, secure SDLC | UNMAPPED_SOURCE_REVIEW_PENDING |
| DISCIPLINE-SRC-13 | [ISO/IEC 25010:2023 — Systems and software engineering: Product quality model](https://www.iso.org/standard/25010) | PRODUCT_QUALITY_REFERENCE_MODEL | software quality, systems engineering, quality assurance | UNMAPPED_SOURCE_REVIEW_PENDING |

## Distinções que o SOUL deve preservar

1. **SWEBOK** é um corpo de conhecimento consensual e evolutivo, não um teorema nem uma norma que prove a qualidade de uma implementação. A versão recuperada é V4.0a, lançada em setembro de 2025, com 18 áreas de conhecimento.
2. **PROV-DM/PROV-O** são modelo de dados e ontologia de proveniência. Permitem representar entidades, atividades, agentes, derivações e relações; não certificam a verdade das afirmações registradas.
3. **CAP** é um resultado de impossibilidade sob hipóteses de rede assíncrona e partições. Não deve ser reduzido sem qualificação ao slogan “escolher dois”.
4. **FLP** é um resultado de impossibilidade de terminação garantida para consenso determinístico em um modelo assíncrono com um processo defeituoso; não se aplica indistintamente a todos os modelos de sincronismo/falhas.
5. **Turing e Cook** são resultados formais de computabilidade e complexidade, com hipóteses e objetos matemáticos próprios. Cook não resolveu P versus NP.
6. **Backpropagation e Transformer** são métodos/arquiteturas de aprendizagem demonstrados em contextos experimentais; não são leis universais da cognição nem provas de AGI.
7. **NIST AI RMF, NIST GAI Profile e SSDF** são frameworks/perfis/recomendações. Orientam governança e prática; não substituem evidência de implementação nem garantem segurança.
8. **ISO/IEC 25010** é um modelo de qualidade de produto; especificar características não demonstra que o produto as satisfaz.

## Crosswalk com F/P/L/R candidatos

Nenhuma das 13 fontes foi ainda ligada como suporte validado a um DF-F/P/L/R individual. A relação temática inicial serve apenas para priorizar a revisão. O estado permanece `UNMAPPED_SOURCE_REVIEW_PENDING`; não criar arestas genealógicas nem promover candidatos por semelhança lexical.

## Próximas verificações por fonte

- Extrair definições formais, hipóteses, escopo, contraexemplos e limitações de cada fonte.
- Identificar quais DF-F/P/L/R recebem suporte direto, indireto, complementar ou em tensão.
- Registrar relação específica e mecanismo, não apenas correspondência de nomes.
- Diferenciar resultado formal, evidência empírica, recomendação, padrão e corpo de conhecimento.
- Só depois propor crosswalks e testes no SOUL.

O arquivo estruturado correspondente é `data/ccro-discipline-primary-sources.v1.json`.

## Segunda expansão — sistemas, biologia, neurociência, epistemologia e humanidades

| ID | Fonte | Tipo epistemológico | Domínio | Estado |
|---|---|---|---|---|
| DISCIPLINE-SRC-14 | [A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) | MATHEMATICAL_INFORMATION_THEORY | information theory, communications, statistics | UNMAPPED_SOURCE_REVIEW_PENDING |
| DISCIPLINE-SRC-15 | [Cybernetics: Or Control and Communication in the Animal and the Machine](https://mitpress.mit.edu/9780262537841/cybernetics-or-control-and-communication-in-the-animal-and-the-machine/) | CYBERNETIC_THEORY_AND_SYNTHESIS | cybernetics, control theory, biology, communication | UNMAPPED_SOURCE_REVIEW_PENDING |
| DISCIPLINE-SRC-16 | [An Introduction to Cybernetics](https://www.ashby.info/bibliography.html) | FORMAL_REGULATION_AND_VARIETY_THEORY | cybernetics, control theory, systems theory | UNMAPPED_SOURCE_REVIEW_PENDING |
| DISCIPLINE-SRC-17 | [A Quantitative Description of Membrane Current and Its Application to Conduction and Excitation in Nerve](https://doi.org/10.1113/jphysiol.1952.sp004764) | BIOPHYSICAL_NEURON_MODEL | neuroscience, neurophysiology, biophysics | UNMAPPED_SOURCE_REVIEW_PENDING |
| DISCIPLINE-SRC-18 | [The Organization of Behavior: A Neuropsychological Theory](https://www.mpi.nl/publications/item2346268/organization-behavior-neuropsychological-theory) | THEORETICAL_NEUROPSYCHOLOGICAL_MODEL | neuroscience, neuropsychology, learning | UNMAPPED_SOURCE_REVIEW_PENDING |
| DISCIPLINE-SRC-19 | [Causal Diagrams for Empirical Research](https://doi.org/10.1093/biomet/82.4.669) | CAUSAL_INFERENCE_FRAMEWORK | causal inference, statistics, decision science | UNMAPPED_SOURCE_REVIEW_PENDING |
| DISCIPLINE-SRC-20 | [A Behavioral Model of Rational Choice](https://doi.org/10.2307/1884852) | BOUNDED_RATIONALITY_MODEL | decision theory, economics, cognitive science | UNMAPPED_SOURCE_REVIEW_PENDING |
| DISCIPLINE-SRC-21 | [On the Origin of Species by Means of Natural Selection](https://wellcomecollection.org/works/ytv5whr6) | EVOLUTIONARY_THEORY | evolutionary biology, adaptation, ecology | UNMAPPED_SOURCE_REVIEW_PENDING |
| DISCIPLINE-SRC-22 | [The Logic of Scientific Discovery](https://ci.nii.ac.jp/ncid/BA43938418?l=en) | EPISTEMOLOGICAL_PROPOSAL | epistemology, philosophy of science, scientific methodology | UNMAPPED_SOURCE_REVIEW_PENDING |
| DISCIPLINE-SRC-23 | [ACM Code of Ethics and Professional Conduct](https://www.acm.org/code-of-ethics) | NORMATIVE_PROFESSIONAL_GUIDANCE | ethics, computer science, technology governance | UNMAPPED_SOURCE_REVIEW_PENDING |
| DISCIPLINE-SRC-24 | [Syntactic Structures](https://doi.org/10.1515/9783112316009) | GENERATIVE_GRAMMAR_THEORY | linguistics, formal language theory, cognitive science | UNMAPPED_SOURCE_REVIEW_PENDING |
| DISCIPLINE-SRC-25 | [Autopoiesis and Cognition: The Realization of the Living](https://doi.org/10.1007/978-94-009-8947-4) | AUTOPOIETIC_SYSTEMS_THEORY | theoretical biology, cognition, philosophy of biology | UNMAPPED_SOURCE_REVIEW_PENDING |
| DISCIPLINE-SRC-26 | [Theory of Games and Economic Behavior](https://press.princeton.edu/books/paperback/9780691130613/theory-of-games-and-economic-behavior) | FORMAL_STRATEGIC_INTERACTION_MODEL | game theory, economics, decision theory | UNMAPPED_SOURCE_REVIEW_PENDING |
| DISCIPLINE-SRC-27 | [Time, Structure and Fluctuations](https://www.nobelprize.org/uploads/2018/06/prigogine-lecture.pdf) | NON_EQUILIBRIUM_THERMODYNAMICS_SYNTHESIS | thermodynamics, non-equilibrium systems, complexity | UNMAPPED_SOURCE_REVIEW_PENDING |
| DISCIPLINE-SRC-28 | [General System Theory: Foundations, Development, Applications](https://books.google.com/books/about/General_system_theory.html?id=yepEAAAAIAAJ) | GENERAL_SYSTEMS_THEORY_SYNTHESIS | systems theory, biology, psychology, social sciences | UNMAPPED_SOURCE_REVIEW_PENDING |

### Distinções adicionais

- **Shannon:** informação matemática, entropia e capacidade de canal não são sinônimos de significado semântico.
- **Wiener e Ashby:** cibernética, feedback e variedade regulatória exigem preservar as hipóteses e o modelo de controle; não transformar “variedade requerida” em slogan sem condições.
- **Hodgkin–Huxley e Hebb:** um modelo biofísico de potencial de ação e uma teoria neuropsicológica de assemblies são tipos diferentes de evidência; nenhum é uma lei universal de cognição.
- **Pearl:** diagramas causais explicitam pressupostos e identificabilidade; correlação isolada não autoriza causalidade.
- **Simon:** racionalidade limitada é modelo descritivo/teórico, não uma regra normativa para toda decisão.
- **Darwin:** seleção natural é uma teoria biológica sustentada e desenvolvida desde 1859; não deve ser reduzida a uma metáfora de competição individual.
- **Popper:** falsificabilidade é uma proposta epistemológica influente e debatida, não um algoritmo único para separar todo conhecimento válido de inválido.
- **ACM:** código profissional normativo, não lei científica nem substituto da legislação aplicável.
- **Chomsky:** teoria gerativa influente e contestada; não assumir equivalência com arquitetura de linguagem de IA.
- **Maturana–Varela:** autopoiese é uma teoria de organização biológica; não equiparar auto-modificação de software à vida sem mecanismo demonstrado.
- **Von Neumann–Morgenstern:** teoria formal de interações estratégicas depende de pressupostos de jogadores, estratégias, informação e utilidade.
- **Prigogine:** estruturas dissipativas e não-equilíbrio dependem de condições termodinâmicas; não implicam auto-organização universal.
- **Bertalanffy:** teoria geral de sistemas é uma síntese transversal; semelhança estrutural não prova identidade de mecanismos.

O registro passa a conter 28 fontes em 15 áreas de conhecimento relacionadas. Nenhuma fonte foi ainda vinculada como suporte validado a um DF-F/P/L/R individual; o estado continua `UNMAPPED_SOURCE_REVIEW_PENDING`.

## Crosswalks de fonte para F/P/L/R — estados distintos

Foram registrados 49 vínculos fonte→registro DF-F/P/L/R. Após revisão das Recomendações W3C, o estado é **47 candidatos não validados e 2 suportes parciais validados**. Cada relação possui identidade, justificativa, não-equivalência, pressupostos e limite de escopo.

| ID | Fonte | Registro candidato | Relação/estado | Mecanismo que motiva a relação |
|---|---|---|---|---|
| XW-SRC02-DF-P04 | DISCIPLINE-SRC-02 | DF-P04 | SUPPORTS / VALIDATED_PARTIAL_SUPPORT | O PROV-DM define entidades, atividades, agentes e derivações para expressar proveniência; isso oferece um mecanismo concreto para linhagem de registros. |
| XW-SRC02-DF-R03 | DISCIPLINE-SRC-02 | DF-R03 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | PROV-DM tipa relações de proveniência e suas direções, oferecendo uma base formal para exigir tipo, contexto e linhagem em arestas. |
| XW-SRC03-DF-P04 | DISCIPLINE-SRC-03 | DF-P04 | SUPPORTS / VALIDATED_PARTIAL_SUPPORT | PROV-O formaliza classes e propriedades interoperáveis para representar proveniência e extensão por domínio. |
| XW-SRC03-DF-R03 | DISCIPLINE-SRC-03 | DF-R03 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | PROV-O oferece propriedades tipadas e extensíveis para relações entre entidades, atividades e agentes. |
| XW-SRC04-DF-L04 | DISCIPLINE-SRC-04 | DF-L04 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | A prova CAP formaliza limites de consistência e disponibilidade sob partições em um modelo assíncrono. |
| XW-SRC04-DF-P06 | DISCIPLINE-SRC-04 | DF-P06 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | O resultado CAP mostra por que partições e falhas parciais precisam ser tratadas explicitamente no desenho distribuído. |
| XW-SRC04-DF-R06 | DISCIPLINE-SRC-04 | DF-R06 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | O artigo evidencia a necessidade de declarar modelo de rede, consistência e comportamento durante partições em integrações distribuídas. |
| XW-SRC05-DF-L02 | DISCIPLINE-SRC-05 | DF-L02 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | Turing fornece um modelo formal de computação e resultados sobre limites de decisão algorítmica. |
| XW-SRC05-DF-P12 | DISCIPLINE-SRC-05 | DF-P12 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | O trabalho de Turing torna explícitos modelo de máquina, codificação e hipóteses ao estabelecer resultados de computabilidade. |
| XW-SRC06-DF-L03 | DISCIPLINE-SRC-06 | DF-L03 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | Cook estabelece reduções polinomiais e um resultado fundamental de completude que fundamenta a classificação de complexidade. |
| XW-SRC06-DF-P12 | DISCIPLINE-SRC-06 | DF-P12 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | O resultado de Cook depende de classes, reduções e modelos definidos, ilustrando a necessidade de declarar hipóteses formais. |
| XW-SRC07-DF-L04 | DISCIPLINE-SRC-07 | DF-L04 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | FLP demonstra limites de terminação para consenso determinístico em um modelo assíncrono com processo defeituoso. |
| XW-SRC07-DF-P06 | DISCIPLINE-SRC-07 | DF-P06 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | FLP mostra que projeto resiliente precisa explicitar falhas, liveness e garantias de progresso. |
| XW-SRC07-DF-R06 | DISCIPLINE-SRC-07 | DF-R06 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | O resultado justifica declarar owner, timeouts, retries e comportamento de falha em integrações que dependem de consenso. |
| XW-SRC10-DF-P11 | DISCIPLINE-SRC-10 | DF-P11 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | O NIST AI RMF inclui governança, responsabilidades e gestão de risco ao longo do ciclo de vida de IA. |
| XW-SRC10-DF-P15 | DISCIPLINE-SRC-10 | DF-P15 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | O RMF orienta responsabilidades, accountability e consideração dos impactos sobre pessoas e sociedade. |
| XW-SRC10-DF-R09 | DISCIPLINE-SRC-10 | DF-R09 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | O RMF fornece orientação de governança para responsabilidades e controles sobre sistemas de IA e seus usos. |
| XW-SRC10-DF-R13 | DISCIPLINE-SRC-10 | DF-R13 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | O RMF organiza atividades de mapear, medir e gerenciar riscos, apoiando avaliações com escopo e critérios explícitos. |
| XW-SRC11-DF-P15 | DISCIPLINE-SRC-11 | DF-P15 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | O perfil GAI identifica riscos e ações sugeridas que envolvem pessoas, usos e contextos ao longo do ciclo de vida. |
| XW-SRC11-DF-R13 | DISCIPLINE-SRC-11 | DF-R13 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | O perfil NIST GAI oferece categorias de risco e ações sugeridas que podem alimentar avaliações documentadas. |
| XW-SRC12-DF-P07 | DISCIPLINE-SRC-12 | DF-P07 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | O SSDF recomenda integrar práticas seguras ao ciclo de desenvolvimento e reduzir vulnerabilidades por mudanças repetíveis. |
| XW-SRC12-DF-P11 | DISCIPLINE-SRC-12 | DF-P11 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | O SSDF inclui práticas de proteção de ambientes, ferramentas e artefatos de desenvolvimento. |
| XW-SRC12-DF-R06 | DISCIPLINE-SRC-12 | DF-R06 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | O SSDF orienta práticas de segurança e gestão de fornecedores no desenvolvimento, complementando contratos de integração. |
| XW-SRC12-DF-R07 | DISCIPLINE-SRC-12 | DF-R07 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | O SSDF trata proteção e integridade de componentes e artefatos, relevante para controles de mudança e recuperação. |
| XW-SRC13-DF-F05 | DISCIPLINE-SRC-13 | DF-F05 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | ISO/IEC 25010 fornece um modelo de características de qualidade que podem ser especificadas e avaliadas. |
| XW-SRC13-DF-P05 | DISCIPLINE-SRC-13 | DF-P05 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | O modelo de qualidade pode apoiar separação entre requisitos de qualidade, implementação, avaliação e resultados. |
| XW-SRC13-DF-R13 | DISCIPLINE-SRC-13 | DF-R13 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | ISO/IEC 25010 fornece características para estruturar escopo e critérios de avaliação de produto. |
| XW-SRC14-DF-F04 | DISCIPLINE-SRC-14 | DF-F04 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | Shannon formaliza informação, incerteza e capacidade de canal, apoiando a dimensão quantitativa da representação. |
| XW-SRC15-DF-F03 | DISCIPLINE-SRC-15 | DF-F03 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | A cibernética de Wiener descreve feedback e regulação em sistemas biológicos e mecânicos, oferecendo um modelo para estados e respostas. |
| XW-SRC15-DF-P02 | DISCIPLINE-SRC-15 | DF-P02 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | Feedback e regulação oferecem mecanismos para corrigir desvios e preservar invariantes de funcionamento. |
| XW-SRC15-DF-P06 | DISCIPLINE-SRC-15 | DF-P06 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | A cibernética destaca perturbação, ruído e resposta regulatória em sistemas com feedback. |
| XW-SRC16-DF-P06 | DISCIPLINE-SRC-16 | DF-P06 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | A lei da variedade requerida relaciona variedade do regulador, perturbação e variedade residual sob condições formais. |
| XW-SRC19-DF-L14 | DISCIPLINE-SRC-19 | DF-L14 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | Pearl formaliza diagramas causais e condições de identificabilidade, distinguindo inferência causal de associação estatística. |
| XW-SRC19-DF-P09 | DISCIPLINE-SRC-19 | DF-P09 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | Diagramas causais ajudam a separar dependências temporais e causais de ciclos genéricos em grafos relacionais. |
| XW-SRC19-DF-R03 | DISCIPLINE-SRC-19 | DF-R03 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | A abordagem de Pearl usa relações e condições explícitas para que inferências sejam válidas sob hipóteses declaradas. |
| XW-SRC20-DF-F06 | DISCIPLINE-SRC-20 | DF-F06 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | Simon descreve limites de informação e capacidade de cálculo na escolha, apoiando a consideração de recursos finitos. |
| XW-SRC20-DF-P12 | DISCIPLINE-SRC-20 | DF-P12 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | O modelo de Simon explicita simplificações e limites que condicionam o processo de escolha. |
| XW-SRC22-DF-P12 | DISCIPLINE-SRC-22 | DF-P12 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | Popper enfatiza hipóteses testáveis e risco empírico, apoiando a explicitação de condições e limites. |
| XW-SRC22-DF-P14 | DISCIPLINE-SRC-22 | DF-P14 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | A crítica por contraexemplos pode atualizar hipóteses sem apagar formulações históricas anteriores. |
| XW-SRC22-DF-R10 | DISCIPLINE-SRC-22 | DF-R10 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | A distinção entre corroboração e prova apoia estados de validação provisórios e reabríveis. |
| XW-SRC23-DF-P11 | DISCIPLINE-SRC-23 | DF-P11 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | O código ACM estabelece princípios profissionais sobre evitar dano, honestidade, justiça, privacidade e responsabilidade. |
| XW-SRC23-DF-P15 | DISCIPLINE-SRC-23 | DF-P15 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | O código ACM orienta a consideração do bem público e dos stakeholders afetados por sistemas computacionais. |
| XW-SRC23-DF-R09 | DISCIPLINE-SRC-23 | DF-R09 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | O código ACM fornece critérios normativos para responsabilidade e conduta de profissionais e operadores. |
| XW-SRC24-DF-F04 | DISCIPLINE-SRC-24 | DF-F04 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | A gramática formal de Chomsky trata representação estrutural da linguagem, oferecendo um caso de estudo para modelos formais de representação. |
| XW-SRC24-DF-P01 | DISCIPLINE-SRC-24 | DF-P01 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | A distinção entre estrutura gramatical e expressão observável ilustra a necessidade de separar representação e instância. |
| XW-SRC26-DF-F06 | DISCIPLINE-SRC-26 | DF-F06 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | A teoria dos jogos formaliza decisões estratégicas sob conjuntos de estratégias e estruturas de utilidade. |
| XW-SRC26-DF-P12 | DISCIPLINE-SRC-26 | DF-P12 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | Os resultados de teoria dos jogos dependem de hipóteses explícitas sobre preferências, informação e racionalidade. |
| XW-SRC28-DF-F02 | DISCIPLINE-SRC-28 | DF-F02 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | A teoria geral de sistemas fornece vocabulário para relações, organização e interdependência entre componentes. |
| XW-SRC28-DF-P03 | DISCIPLINE-SRC-28 | DF-P03 | POTENTIAL_CROSSWALK_TO / CANDIDATE_UNVALIDATED | A comparação sistêmica pode revelar correspondências estruturais, desde que as relações sejam tipadas e não inferidas por nomes. |

Os crosswalks não formam relações genealógicas F→P→L→R. São hipóteses de suporte funcional entre fonte e registro candidato. Os dois suportes W3C são parciais: DF-P04 permanece CANDIDATE, e os crosswalks para DF-R03 permanecem candidatos porque PROV não impõe todos os campos exigidos pela regra. Nenhuma relação DERIVES_FROM foi criada a partir dessas fontes.

## Revisão semântica 01 — proveniência W3C

Duas relações passaram de candidatas a suporte parcial validado, após leitura das Recomendações W3C:

| Crosswalk | Relação | Evidência | Escopo validado |
|---|---|---|---|
| XW-SRC02-DF-P04 | `SUPPORTS / VALIDATED_PARTIAL_SUPPORT` | [PROV-DM](https://www.w3.org/TR/prov-dm/) | Entidades, atividades, agentes, derivações e relações de proveniência sustentam a parte de origem/linhagem de DF-P04. |
| XW-SRC03-DF-P04 | `SUPPORTS / VALIDATED_PARTIAL_SUPPORT` | [PROV-O](https://www.w3.org/TR/prov-o/) | Classes, propriedades e restrições OWL2 oferecem representação interoperável do modelo PROV, sustentando a parte de representação da linhagem de DF-P04. |

A decisão é parcial: PROV-DM define proveniência como informação sobre entidades, atividades e agentes envolvidos na produção de dados/artefatos e organiza seis componentes, incluindo derivação e responsabilidade; PROV-O expressa o modelo por classes e propriedades OWL2 para representação e intercâmbio. Nenhum dos dois prova a verdade do conteúdo, a correção da atribuição ou a persistência operacional do SOUL. PROV-DM remete a uma especificação complementar de constraints para validar instâncias.

Os dois vínculos para DF-R03 continuam candidatos: o modelo tipa relações, mas não impõe por si só todos os campos exigidos pelo DF-R03 (tipo, direção, contexto, proveniência e estado de evidência). O próprio DF-P04 continua `CANDIDATE`; validar suporte parcial não canoniza o princípio.

Estado após a revisão: 47 crosswalks candidatos, 2 suportes parciais validados, 0 relações genealógicas F→P→L→R promovidas por essa revisão.
