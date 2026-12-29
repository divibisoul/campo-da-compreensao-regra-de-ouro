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
