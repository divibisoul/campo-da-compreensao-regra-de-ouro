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
