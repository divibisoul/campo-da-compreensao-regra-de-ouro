# Estruturas empíricas externas — matriz de integração aditiva CC–RO

**Registro:** CCRO-EMPIRICAL-ADAPTERS-2026-12-23  
**Versão:** 0.1.0 — levantamento inicial, não fechamento da revisão  
**Branch:** `audit/rg159-170-soul-360-2026-12-22`  
**Estado:** PROJETADO para integração; evidência externa heterogênea; execução semântica CC–RO não demonstrada.

## 1. Objetivo e invariantes

Este documento acrescenta estruturas externas de engenharia, ciência da qualidade, avaliação de evidências, segurança sociotécnica e confiabilidade de software ao Campo da Compreensão–Regra de Ouro (CC–RO).

A incorporação é federada e não destrutiva:
- nenhuma RG, órgão, portão, estado, dimensão, fase SDTAN, classe nutricional, manifestação, conflito, horizonte, Tocha ou fonte anterior é removido, renomeado para desaparecer ou substituído;
- estruturas externas permanecem identificadas por sua tradição, domínio, fonte e limites;
- semelhança estrutural não é identidade ontológica;
- adoção, popularidade ou longevidade não equivalem a eficácia causal;
- resultados de teste de software não demonstram compreensão semântica;
- uma fonte externa pode informar um adaptador, mas não passa a ser regra canônica do CC–RO sem análise de cobertura, proveniência, compatibilidade e AC;
- a Trimurti v5, o contrato 1–30–1 (RG-175–177), T1/T2/T3 e os eixos temporal, espacial e processual continuam vigentes.

## 2. Síntese da evidência inicial

### 2.1 GRADE — certeza da evidência e transparência decisória

**Mecanismo externo:** avaliação explícita da certeza do conjunto de evidências e separação entre qualidade/certidão da evidência e força da recomendação; frameworks Evidence-to-Decision organizam benefícios, danos, recursos, valores, aceitabilidade e viabilidade.

**Evidência examinada:** desenvolvimento e adoção metodológica internacional; checklist piloto aplicado a 29 meta-análises de ensaios randomizados, com concordância considerada boa em cerca de 70% dos itens. Indireção foi uma área de maior julgamento e menor concordância.

**Limite:** GRADE é uma estrutura para evidência e decisão em saúde, não uma medida universal da verdade, consciência ou qualidade espiritual. A checklist piloto não prova que toda decisão resultante seja correta.

**Adaptação CC–RO proposta:** criar um perfil de certeza por claim/fonte, mantendo os oito estados existentes. Anexar domínios de risco de viés, inconsistência, indireção, imprecisão e viés de publicação, com justificativa por domínio e discordâncias entre avaliadores. A força de recomendação fica separada da certeza da evidência.

**Interfaces:** dimensões evidência, incerteza, contexto, consequências e ética; T2 (enquadramento); passado (genealogia da fonte) e presente (dados observados); futuro (cenários, sem promovê-los a fatos).

**Estado de eficácia para CC–RO:** NÃO DEMONSTRADO. A adaptação ainda precisa de piloto e avaliação de concordância.

Referências:
- GRADE EtD, diretrizes clínicas: https://scispace.com/papers/grade-evidence-to-decision-etd-frameworks-a-systematic-and-2fqukclq04
- Checklist de consistência/reprodutibilidade GRADE: https://scispace.com/papers/a-checklist-designed-to-aid-consistency-and-reproducibility-1lsq6jbzh8
- Sistemas de graduação de evidência, GRADE Working Group: https://scispace.com/papers/systems-for-grading-the-quality-of-evidence-and-the-strength-505d1wlv6h

### 2.2 STPA / STAMP — análise sistêmica de perigos e restrições de controle

**Mecanismo externo:** modelar sistema, controladores, processos controlados, feedback, restrições de segurança e cenários em que uma ação de controle ausente, inadequada ou tardia contribui para um perigo. Examina interações e condições sistêmicas, não apenas falhas isoladas de componentes.

**Evidência examinada:** experimento controlado comparou STPA, FMEA e FTA em três sistemas críticos, com 21 estudantes treinados. STPA identificou maior variedade de requisitos de segurança no experimento, mas exigiu mais tempo. A amostra pequena e não profissional limita generalização. Estudos de caso em sistemas aeroespaciais e software acrescentam plausibilidade, mas não substituem avaliação ampla independente.

**Limite:** não declarar STPA universalmente superior. A evidência comparativa disponível nesta rodada é preliminar. FMEA continua útil para modos de falha de componentes; FTA para decomposição lógica de eventos; métodos podem ser complementares.

**Adaptação CC–RO proposta:** criar uma análise de restrições e feedback por interface crítica: controlador, controlado, ação, feedback esperado, atraso/ausência, condição perigosa, restrição necessária e evidência de validação. Usar STPA para relações e interações; manter FMEA/FTA como lentes adicionais quando pertinentes.

**Interfaces:** dimensões estrutura, função, interfaces, causalidade, contexto, consequências e ética; 19 órgãos, 3 portões, dependências do SOUL e contratos entre núcleos; T1 simultâneo (criar restrição, preservar feedback/proveniência, transfigurar controle inadequado).

**Estado de eficácia para CC–RO:** NÃO DEMONSTRADO. Proposta de adaptação, ainda sem piloto comparativo.

Referências:
- Experimento controlado STPA/FMEA/FTA: https://scispace.com/papers/a-controlled-experiment-for-the-empirical-evaluation-of-37rpij24nu
- STPA em nave espacial complexa: https://scispace.com/papers/hazard-analysis-of-complex-spacecraft-using-systems-35mdgr3uay
- Comparação de FMEA e STPA em estudo de caso: https://scispace.com/papers/comparison-of-the-fmea-and-stpa-safety-analysis-methods-a-1d3lwis7nt

### 2.3 PDSA/PDCA — melhoria iterativa com teste e estudo explícitos

**Mecanismo externo:** planejar mudança e previsão, testar em escala limitada, observar dados, estudar resultados frente à previsão e decidir adaptar, adotar ou abandonar; repetir ciclos documentados.

**Evidência examinada:** revisão sistemática de 120 projetos PDSA publicados em 2015–2016 encontrou que 98% relataram alguma melhoria, mas somente 27% tinham objetivo quantitativo específico e o atingiram; entre os projetos suficientemente documentados para avaliação, apenas 4% atenderam a todos os quatro atributos metodológicos considerados (ciclos iterativos, coleta contínua de dados, teste em pequena escala e fundamento teórico). Outra revisão recente de CQI/FMEA encontrou potencial de redução de eventos adversos, mas certeza da evidência muito baixa em 93% dos processos avaliados.

**Limite:** não usar “PDSA” como selo de qualidade. Resultados autorrelatados, desenho antes/depois, publicação seletiva e falta de controle de confundidores limitam inferência causal. A simples repetição de ciclos não prova melhora.

**Adaptação CC–RO proposta:** conectar PDSA ao T3 sem reduzir T3 a PDSA. Cada mudança proposta recebe hipótese/previsão, linha de base, indicador, escala do teste, período, dados observados, efeitos adversos, comparação com previsão, decisão, responsável e possibilidade de reversão. O T3 continua exigindo transfiguração em capacidade demonstrável ou justificativa explícita de não aplicabilidade.

**Interfaces:** 9 fases SDTAN, seis classes nutricionais, T3, eixo passado/presente/futuro, arco início/meio/fim e dimensão consequências.

**Estado de eficácia para CC–RO:** NÃO DEMONSTRADO. A literatura recomenda rigor; não autoriza presumir que a adaptação será eficaz.

Referências:
- Revisão sistemática PDSA: https://scispace.com/papers/systematic-review-of-the-application-of-the-plan-do-study-5fn4z4j4ja
- Revisão de rigor metodológico em 120 projetos: https://scispace.com/papers/can-quality-improvement-improve-the-quality-of-care-a-3iykrsiusk
- Revisão sistemática CQI/FMEA e certeza GRADE: https://pubmed.ncbi.nlm.nih.gov/41854879/

### 2.4 Safety cases / argumentação estruturada por claims e evidências

**Mecanismo externo:** decompor uma afirmação de segurança em subclaims, argumentos, pressupostos, contexto, estratégias e evidências que sustentam (ou não) a conclusão.

**Adaptação CC–RO proposta:** cada conclusão importante deve poder ser percorrida como claim → argumento → evidência → fonte → método → limitação → condição de validade. Evidência contraditória e pressupostos permanecem visíveis. A argumentação não transforma evidência fraca em forte por organização gráfica.

**Interfaces:** proveniência, semântica, contexto, evidência, incerteza e metacompreensão; T2; RG e AC; histórico de mudanças.

**Limite:** argumentos de segurança podem permanecer qualitativos e depender de julgamento; a existência de um safety case não garante segurança.

Referências:
- Revisão sobre provisão de evidências para certificação de segurança: https://scispace.com/papers/an-extended-systematic-literature-review-on-provision-of-28b8j905uh
- Confiança em safety cases: https://scispace.com/papers/towards-measurement-of-confidence-in-safety-cases-12rbw8j4qy

### 2.5 Engenharia de resiliência — monitorar, responder, aprender e antecipar

**Mecanismo externo:** compreender como um sistema sustenta operações sob variação, perturbações e condições inesperadas, examinando capacidade de monitorar, responder, aprender e antecipar.

**Evidência examinada:** revisão sistemática de 36 estudos de Resilient Health Care encontrou definições relativamente convergentes, mas predominância de métodos qualitativos e ausência de estratégia-padrão de avaliação. Uma revisão de organizações de alta confiabilidade encontrou somente cinco estudos empíricos que aplicaram HRO como teoria unificada; a literatura é maior para princípios isolados do que para validação da teoria inteira.

**Limite:** não declarar Safety-II, Resilience Engineering ou HRO comprovados como pacote universal. Medidas e instrumentos variam por domínio; eficácia comparativa e causal ainda precisam de demonstração.

**Adaptação CC–RO proposta:** acrescentar quatro perguntas de capacidade ao ciclo: o que é monitorado; como se responde; como o sistema aprende; como antecipa. Medir também adaptação, recuperação e efeitos colaterais, sem substituir análise de falhas e prevenção.

**Interfaces:** presente/futuro, contexto, função, causalidade, consequências, ética, 19 órgãos e 30 modos do CC.

Referências:
- Revisão sistemática de Resilient Health Care: https://scispace.com/papers/resilient-health-care-a-systematic-review-of-593iguobve
- Revisão empírica HRO: https://www.sciencedirect.com/science/article/pii/S0925753523001200

### 2.6 Rastreabilidade de engenharia de software / CI

**Mecanismo externo:** associar requisitos, alterações, testes, builds, releases e incidentes por identificadores e relações verificáveis; manter cadeia de evidência ao longo do ciclo de vida.

**Evidência examinada:** estudo industrial do framework Eiffel para rastreabilidade em CI/CD reportou redução da coleta de dados de rastreabilidade de dias para minutos em alguns casos. Isso sustenta benefício operacional situado, não uma garantia universal de qualidade do software.

**Adaptação CC–RO proposta:** cada finding, regra, adaptação, teste, CI, artefato e decisão deve ter IDs estáveis, relações de origem e estado de validação. Diferenciar: arquivo persistido, teste automatizado, execução semântica individual, operação real e eficácia longitudinal.

**Interfaces:** proveniência, estrutura, interfaces, tempo, evidência; RG-175–177; T1/T2/T3; manifesto/horizonte/Tocha e PR.

**Limite:** rastreabilidade torna o histórico auditável, mas não torna verdadeiro o conteúdo rastreado.

Referência:
- Eiffel, rastreabilidade em CI/CD: https://scispace.com/papers/achieving-traceability-in-large-scale-continuous-integration-52lyqfzoqv

### 2.7 Lean / Toyota Production System — melhoria contextual e participação do trabalho

**Mecanismo externo:** fluxo, trabalho padronizado, detecção visual de anomalias, interrupção/escalonamento (andon), redução de desperdício e melhoria contínua (kaizen).

**Evidência examinada:** estudos longitudinais e literatura de operações mostram adoção prolongada e resultados favoráveis em certos contextos industriais; também há evidência de dependência do contexto e críticas sobre custo humano, intensificação do trabalho e transferência inadequada para outros domínios.

**Adaptação CC–RO proposta:** adotar somente mecanismos que possam ser justificados no contexto: sinalização visível de bloqueio, escalonamento sem punição, observação do trabalho real, melhoria incremental e padronização revisável. Nenhuma padronização pode silenciar exceções, suprimir dissenso ou reduzir o sistema a métricas de produtividade.

**Limite:** não importar o TPS como pacote nem presumir que resultados fabris se transferem para cognição, ética, saúde ou consciência.

Referências:
- Estudo longitudinal de dados industriais sobre TPS: https://scispace.com/papers/the-effect-of-tps-on-us-manufacturing-during-1981-1998-296bd8la79
- Revisão histórica de Lean: https://scispace.com/papers/how-did-the-publication-of-the-book-the-machine-that-changed-1gg50ywsns
- Crítica sobre custos humanos do Lean: https://scispace.com/papers/the-darker-side-of-lean-an-insider-s-perspective-on-the-36dfs661qw

## 3. Matriz de compatibilidade com o CC–RO

| Estrutura externa | Contribuição candidata | Conexões CC–RO | Evidência inicial | Decisão |
|---|---|---|---|---|
| GRADE / EtD | perfil explícito de certeza + decisão | 8 estados, 14 dimensões, T2, evidência/ética | método maduro; piloto de checklist; limites de julgamento | ADAPTAR como perfil anexo |
| STPA / STAMP | restrições, feedback e perigos de interação | interfaces, causalidade, órgãos, contratos e 3 portões | experimento pequeno + estudos de caso | ADAPTAR como lente de sistema |
| PDSA / PDCA | teste pequeno, previsão, dados, estudo e decisão | T3, SDTAN, 6 classes, tempo | revisão mostra baixa fidelidade de aplicação | ADAPTAR com critérios rigorosos |
| Safety case | claim–argumento–evidência–limite | proveniência, AC, T2, metacompreensão | uso regulatório em domínios críticos; confiança ainda difícil de quantificar | ADAPTAR como cadeia argumentativa |
| Resiliência | monitorar, responder, aprender, antecipar | futuro, contexto, consequências, 30 modos | revisão com 36 estudos; sem padrão-ouro | ADAPTAR como perguntas de capacidade |
| CI/traceability | cadeia verificável de artefatos e testes | RG, horizonte, Tocha, CI, T1–T3 | estudo industrial com ganho de tempo localizado | ADAPTAR como metadados de proveniência |
| TPS/Lean/Kaizen | sinalização, escalonamento, melhoria contextual | RO, ciclos, bloqueios, feedback | evidência longitudinal contextual e crítica | ADAPTAR seletivamente |

## 4. Aplicação federada aos contratos atuais

### T1 — operação triádica simultânea
- Brahma: criar mapa de sistema, claims, hipóteses, cenários e alternativas.
- Vishnu: preservar proveniência, estado anterior, feedback, restrições, evidências e divergências.
- Shiva: retirar validade de inferências inadequadas, revisar controles e transfigurar achados em capacidade testável.
- As três funções devem aparecer na mesma operação; não converter em três fases sequenciais.

### T2 — enquadramento epistemológico
- Oito estados CC–RO permanecem inalterados.
- Perfil GRADE é metadado complementar de certeza por claim/desfecho, nunca substituto dos estados.
- “BLOQUEADO” exige sujeito/causa/condição; “NEGADO” continua decisão distinta.
- Incluir divergência entre avaliadores e justificativa para julgamentos subjetivos.

### T3 — erro em capacidade
- PDSA fornece disciplina experimental; STPA fornece investigação de interações e restrições; safety case fornece argumento verificável; rastreabilidade mantém genealogia.
- Correção sem teste de eficácia continua correção proposta, não capacidade comprovada.
- Resultado nulo, adverso ou inconclusivo também é resultado válido e precisa ser preservado.
- Nenhum finding é encerrado apenas porque uma ação foi implementada.

### Eixos temporais, espaciais e processuais
- Passado: origem, versões, incidentes, fontes, contexto e linha de base.
- Presente: comportamento observado, telemetria, testes, restrições e feedback real.
- Futuro: cenários, antecipação, riscos e hipóteses explicitamente projetadas.
- Altura: maturidade e níveis, sem inferir verdade a partir de hierarquia.
- Comprimento: alcance e cadeia de interfaces, sem inferir qualidade por quantidade de relações.
- Profundidade: causas, dependências e mecanismos, sem inferir correção por complexidade.
- Início/meio/fim: delimitação do ciclo e seus critérios de entrada, execução e encerramento; não substitui os três eixos temporais.

## 5. Ordem de integração recomendada

1. **Rastreabilidade + safety case:** estabilizar a cadeia claim–fonte–evidência–decisão–teste–resultado antes de novas conclusões.
2. **GRADE/EtD:** adicionar perfil de certeza e decisão por claim, com discordância e limites explícitos.
3. **STPA:** aplicar às interfaces de maior risco e aos contratos federados; mapear restrições e feedback.
4. **PDSA conectado a T3:** só depois da linha de base e dos indicadores definidos; executar pequenos pilotos com reversibilidade.
5. **Resiliência:** medir monitoramento, resposta, aprendizagem e antecipação em conjunto com prevenção.
6. **Lean/Kaizen seletivo:** somente mecanismos localmente testados, com proteção contra intensificação e silenciamento.

## 6. Critérios para promoção de candidato a contrato oficial

Nenhum candidato vira regra oficial apenas por esta revisão. Exigir:
1. fonte primária e metadados bibliográficos verificáveis;
2. síntese de evidência e qualidade metodológica;
3. análise de limites, viés, transferibilidade e efeitos adversos;
4. mapeamento de cobertura contra RG existentes, em especial RG-109, RG-139, RG-141, RG-142, RG-144, RG-145 e RG-177;
5. demonstração de não duplicidade e preservação das distinções;
6. especificação de identidade, evidência de nascimento, critério, permissão mínima, registro, dose/raio de impacto e aposentadoria;
7. contrato de teste e AC;
8. piloto em branch de trabalho, readback e CI;
9. execução semântica individual comprovada antes de marcar qualquer alvo concluído;
10. reaplicação recursiva ao próprio adaptador e ao CC–RO inteiro.

## 7. Estado desta versão

- Pesquisa acadêmica inicial: REAL como busca e extração realizada.
- Fontes e resumos listados: REAL como registros recuperados, sujeitos a checagem bibliográfica completa.
- Compatibilidade e mapeamentos: PROJETADO.
- Adaptações em runtime: NÃO IMPLEMENTADAS nesta versão.
- Eficácia dos adaptadores no CC–RO: NÃO DEMONSTRADA.
- Execução semântica do horizonte v18: continua pendente; este documento não altera nenhum alvo para concluído.
- Revisão abrangente do agente de literatura: em andamento; seus achados deverão ser anexados em versão sucessora, sem sobrescrever este registro.

