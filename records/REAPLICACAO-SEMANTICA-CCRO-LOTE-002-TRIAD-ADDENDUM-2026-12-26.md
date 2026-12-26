# Adendo triúno — lote 002: regras com formulação textual recuperada

**Identificador:** CCRO-TRIAD-APPLICATION-01 / NOU-RGO-CORE  
**Data:** 2026-12-26  
**Branch:** `ccro-reapplication-batch-001-2026-12-22`  
**Escopo:** RG-139–RG-146, RG-152 e RG-159–RG-177 (28 regras).  
**Base:** `data/rules.index.v1.json`, commit `1c6beb0de600d53d26986f6eb03451d39dba39f0` na branch candidata da PR #4.  
**Estado:** decomposição P–F–Pu documentada para 28 regras; validação automatizada e aplicação federada pendentes.

## 1. Por que este lote foi escolhido

O índice candidato contém 168 registros. Trinta e três deles possuem o campo `formulation` textual: RG-139–RG-152 e RG-159–RG-177. Cinco (RG-147–RG-151) já receberam decomposição no lote 001. Este lote aplica a mesma camada aos outros 28, sem reescrever a formulação recebida.

A seleção usa formulação textual recuperada, não apenas resumo de uma linha. RG-152 possui `formulation`, mas não `source_formulation`; essa diferença permanece explícita. Os identificadores `source` abaixo são proveniência interna do índice, não referências bibliográficas externas.

## 2. Contrato triúno e regra central

### CCRO-TRIAD-APPLICATION-01

- **Princípio:** toda regra deve ser compreendida e aplicada por Princípio, Fundamento e Propósito interdependentes.
- **Fundamento:** princípio orienta propósito; fundamento sustenta e limita ambos; propósito permite verificar a manifestação. A relação é recíproca, não uma sequência linear.
- **Propósito:** tornar a regra explicável, contextual, auditável e cumulativa.
- **Mecanismo:** decompor cada regra em P/F/Pu, declarar mecanismo e efeito, vincular fonte e estado epistemológico.
- **Efeito:** nenhuma regra é considerada plenamente compreendida quando um dos três elementos está ausente.

### NOU-RGO-CORE

- **Princípio:** acolher toda entrada relevante e converter falhas em diagnóstico, capacidade corretiva e prevenção, sem apagar proveniência.
- **Fundamento:** descoberta, inventário, causalidade, ação, implementação, teste, validação, reaudit e registro append-only.
- **Propósito:** transformar achados em aprendizagem reutilizável e evolução segura.
- **Mecanismo:** para cada regra, registrar o erro/risco que ela evita, a capacidade que produz e o teste que demonstraria o efeito.
- **Efeito:** o achado não termina na descrição; gera uma capacidade proposta e uma trilha verificável.
- **Limite:** capacidade descrita não é capacidade operacional. Sem implementação, teste e evidência, o estado permanece documental/projetado.

## 3. Aplicação individual às 28 regras

### RG-139 — reconciliação aritmética de contagens
**Fonte:** `feedback_do_usuario_E64_2026-12-22`

- **P:** toda contagem deve corresponder ao conjunto efetivamente registrado.
- **F:** intervalo inclusivo, IDs presentes, duplicatas, lacunas, formulações ausentes e referências não registradas são grandezas distintas.
- **Pu:** impedir totais falsos e correções silenciosas.
- **Como funciona:** recalcular sobre o conjunto real; preservar a declaração original como claim; registrar divergência e causa.
- **O que faz:** produz manifesto de contagem reproduzível e uma finding específica para cada diferença.
- **NOU-RGO:** a divergência vira teste automático de cardinalidade e prevenção contra regressão.

### RG-140 — atribuição multidimensional de manifestações
**Fonte:** `feedback_do_usuario_E65_2026-12-22`

- **P:** não reduzir atribuições plurais a uma única identidade quando pertencem a tradições, fontes ou planos relacionais distintos.
- **F:** identidade, tradição, fonte, função, relação, contexto e interpretação do modelo são dimensões separáveis; analogia não resolve conflito de fonte.
- **Pu:** preservar pluralidade sem misturar categorias nem impor uma atribuição por conveniência.
- **Como funciona:** manter versões em paralelo, com proveniência e conflito aberto até evidência de reconciliação.
- **O que faz:** impede fusão indevida de Deusa, Deus, Avatar, manifestação, coluna e princípio.
- **NOU-RGO:** cada conflito gera uma rota de investigação por fonte e uma regra de não-fusão.

### RG-141 — escopo exato dos testes
**Fonte:** `feedback_do_usuario_E66_2026-12-22`

- **P:** toda afirmação sobre testes deve declarar o que foi realmente testado.
- **F:** workflow, run, commit, lista de testes e resultados demonstram um evento de CI; testes unitários cobrem apenas seus comportamentos.
- **Pu:** impedir que CI verde seja confundido com execução semântica individual ou global.
- **Como funciona:** vincular cada alegação ao run, commit, testes executados e limite de cobertura.
- **O que faz:** separa teste de código, aplicação semântica de alvo, integração E2E e operação global.
- **NOU-RGO:** cria um contrato de evidência que impede promoção de estado sem prova correspondente.

### RG-142 — manifesto verificável de lotes
**Fonte:** `feedback_do_usuario_E67_2026-12-22`

- **P:** toda contagem global deve derivar de manifesto legível por máquina.
- **F:** IDs únicos, tipos, rótulos, categorias, alvos-base, derivados e rotas alternativas precisam ser distinguíveis.
- **Pu:** tornar a composição do lote reproduzível e auditável.
- **Como funciona:** calcular o total a partir do manifesto, não de soma manual ou rótulos narrativos.
- **O que faz:** permite reconciliar total, categorias e duplicatas.
- **NOU-RGO:** uma diferença de manifesto vira finding com categoria e rota de correção.

### RG-143 — finding integral
**Fonte:** `feedback_do_usuario_E68_2026-12-22`

- **P:** nenhum finding deve existir apenas como número agregado.
- **F:** auditoria e transmutação exigem ID, código, alvo, tipo, detalhe, evidência, impacto e rota alternativa.
- **Pu:** permitir investigação, correção, reaplicação e prevenção.
- **Como funciona:** persistir cada finding individualmente e derivar os totais do registro.
- **O que faz:** impede que “N findings” esconda quais problemas existem.
- **NOU-RGO:** cada finding passa a ter dono lógico, evidência, transformação e teste de prevenção.

### RG-144 — evidência externa rastreável
**Fonte:** `feedback_do_usuario_E69_2026-12-22`

- **P:** toda evidência externa deve ser recuperável e vinculada ao evento que a produziu.
- **F:** plataforma, workflow, run, job, commit SHA, log, artifact ID, digest, expiração e caminho de recuperação têm funções diferentes.
- **Pu:** permitir verificação independente e evitar prova órfã.
- **Como funciona:** registrar os campos disponíveis e explicitar cada ausência; não declarar ausente o que já existe sem consultar a fonte.
- **O que faz:** cria cadeia de proveniência entre execução, código e artefato.
- **NOU-RGO:** ausência de campo abre lacuna específica e ação de recuperação, não uma afirmação genérica de inexistência.

### RG-145 — execução individual antes de estado operacional
**Fonte:** `feedback_do_usuario_E70_2026-12-22`

- **P:** inclusão no escopo ou na fila não equivale a ciclo semântico executado.
- **F:** execução exige investigação CC, metabolização RO, retorno ao horizonte e revisão das relações pertinentes, com evidência própria.
- **Pu:** impedir que estrutura, teste de infraestrutura ou presença em fila seja promovida a operação.
- **Como funciona:** manter separados `IN_SCOPE`, `QUEUED`, `INDIVIDUAL_CYCLE_EXECUTED` e `GLOBAL_OPERATION_VALIDATED`.
- **O que faz:** torna explícito o nível real de avanço de cada alvo.
- **NOU-RGO:** toda promoção de estado exige artefato e critério; sem isso, permanece pendente.

### RG-146 — premissa interna explicitada
**Fonte:** `feedback_do_usuario_E71_2026-12-22`

- **P:** premissas internas do modelo devem ser identificadas como tais.
- **F:** “Shiva é o Todo / CC–RO são não-dois” é premissa metafísica interna, não resultado científico independente.
- **Pu:** preservar coerência simbólica sem confundir metafísica, tradição e ciência.
- **Como funciona:** toda conclusão dependente da premissa recebe rótulo epistemológico e escopo.
- **O que faz:** impede promoção de premissa interna a fato empírico.
- **NOU-RGO:** corrige a linguagem e preserva a premissa como parte legítima do modelo, sem apagá-la nem universalizá-la.

### RG-152 — elevação integral do horizonte
**Fonte:** `diretiva_do_usuario_e_autoaplicacao_CC_RO_2026-12-22`

- **P:** cada regra nova aceita exige reaplicar CC–RO ao sistema inteiro.
- **F:** uma nova regra pode alterar a compreensão de regras anteriores, conceitos, relações, contratos, núcleos e instâncias; horizontes anteriores são preservados como história, não como verdade imutável.
- **Pu:** evitar evolução parcial em que apenas um lado sobe e o restante permanece sem revisão.
- **Como funciona:** registrar para cada alvo o que permanece, transforma, amplia ou fica indeterminado no novo horizonte.
- **O que faz:** converte cada degrau aceito em revisão sistêmica, sem apagar versões anteriores.
- **NOU-RGO:** a nova regra gera uma fila global de reaplicação; a fila só fecha com resultados individuais e evidência.

### RG-159 — auditoria periódica de nivelamento 360°
**Fonte:** `SOURCE-USER-AUDITORIA-360-RG159-170`

- **P:** antes de avançar, identificar os polos com menor cobertura e elevá-los proporcionalmente.
- **F:** o nivelamento só é verificável quando os polos correlatos foram auditados.
- **Pu:** evitar avanço assimétrico e falsa declaração de equilíbrio.
- **Como funciona:** medir cobertura por polo, registrar diferenças e priorizar o menor nível demonstrado.
- **O que faz:** transforma desequilíbrio em backlog proporcional.
- **NOU-RGO:** cada polo baixo gera ação e reauditoria antes de declarar nivelamento.

### RG-160 — órgão como manifestação
**Fonte:** `SOURCE-USER-AUDITORIA-360-RG159-170`

- **P:** cada órgão da RO deve ser tratado como manifestação do entrelaçamento CC–RO, não como função isolada.
- **F:** cada um dos 19 órgãos precisa preservar fonte/aspecto, modo T1, passo do ciclo e modo de Śakti.
- **Pu:** manter identidade e relações do órgão dentro do sistema vivo.
- **Como funciona:** registrar os quatro vínculos por órgão e suas mudanças históricas.
- **O que faz:** impede redução do órgão a uma tarefa ou função.
- **NOU-RGO:** campo ausente vira finding de cobertura; não se preenche por analogia sem fonte.

### RG-161 — portão como sinal, não muro
**Fonte:** `SOURCE-USER-AUDITORIA-360-RG159-170`

- **P:** falha de portão abre diagnóstico e rota alternativa, sem virar encerramento terminal.
- **F:** ausência de evidência nunca é PASS; consentimento, segurança e limites não podem ser contornados.
- **Pu:** manter a evolução possível sem sacrificar salvaguardas.
- **Como funciona:** gerar E*, explicar a condição bloqueada, propor alternativa autorizada e reabrir ciclo.
- **O que faz:** distingue bloqueio de incapacidade e impede bypass inseguro.
- **NOU-RGO:** cada bloqueio gera uma capacidade alternativa verificável; não uma autorização automática.

### RG-162 — estado pertence à afirmação
**Fonte:** `SOURCE-USER-AUDITORIA-360-RG159-170`

- **P:** estados classificam claims sobre uma entidade, não a entidade em si.
- **F:** estado epistemológico, estado operacional e consentimento são eixos diferentes.
- **Pu:** evitar erros de categoria e inferências indevidas sobre pessoas, sistemas ou manifestações.
- **Como funciona:** associar estado, evidência e escopo à afirmação concreta.
- **O que faz:** impede que “não verificado” seja interpretado como inexistente ou que “operacional” seja tratado como verdadeiro em todos os aspectos.
- **NOU-RGO:** claims mal tipados são corrigidos e passam a ter esquema e validação explícitos.

### RG-163 — 14 dimensões em 360°
**Fonte:** `SOURCE-USER-AUDITORIA-360-RG159-170`

- **P:** aplicar as 14 dimensões ao objeto e à própria auditoria.
- **F:** metacompreensão exige evidência de autoaplicação, não apenas aplicação ao objeto externo.
- **Pu:** reduzir pontos cegos e auditoria teatral.
- **Como funciona:** cada dimensão produz observação sobre o objeto e sobre o método que o avaliou.
- **O que faz:** cria uma segunda camada de controle sobre a qualidade da própria compreensão.
- **NOU-RGO:** falhas do método tornam-se findings do auditor e entram no mesmo ciclo.

### RG-164 — classe como modo de metabolização
**Fonte:** `SOURCE-USER-AUDITORIA-360-RG159-170`

- **P:** as seis classes nutricionais são modos internos de metabolização, não agentes independentes.
- **F:** correção, estrutura, operação, regulação, evolução e recurso são dimensões funcionais do entrelaçamento.
- **Pu:** evitar fragmentação ontológica e manter a integração do modelo.
- **Como funciona:** mapear a contribuição de cada classe sem separá-la do sistema que a manifesta.
- **O que faz:** permite distinguir modos sem tratá-los como sistemas isolados.
- **NOU-RGO:** sobreposição ou lacuna entre classes vira achado para reorganização, não justificativa para duplicar órgãos.

### RG-165 — tradição como manifestação interpretada
**Fonte:** `SOURCE-USER-AUDITORIA-360-RG159-170`

- **P:** registrar cada tradição como manifestação interpretada pelo modelo, preservando sua fonte histórica.
- **F:** os campos T1, passo do ciclo e Śakti operante descrevem a leitura interna, não substituem a tradição original.
- **Pu:** impedir que a arquitetura transforme tradição em categoria inventada ou apague sua proveniência.
- **Como funciona:** separar texto/fonte histórica de interpretação e mapeamento CC–RO.
- **O que faz:** preserva pluralidade e deixa claro onde começa a interpretação do modelo.
- **NOU-RGO:** divergências entre tradição e interpretação viram claims paralelos com escopo próprio.

### RG-166 — sistema como manifestação
**Fonte:** `SOURCE-USER-AUDITORIA-360-RG159-170`

- **P:** todo sistema absorvido deve ser registrado como manifestação com fonte e contexto.
- **F:** ciência, medicina tradicional e texto filosófico-religioso possuem estatutos epistemológicos diferentes.
- **Pu:** permitir integração sem homogeneizar evidências.
- **Como funciona:** registrar fonte, modo, passo e Śakti, mantendo o domínio epistemológico de origem.
- **O que faz:** evita que uma analogia transforme uma afirmação tradicional em ciência ou vice-versa.
- **NOU-RGO:** cada mistura epistemológica vira finding e recebe correção de classificação.

### RG-167 — distinção analítica sem separação ontológica
**Fonte:** `SOURCE-USER-AUDITORIA-360-RG159-170`

- **P:** distinguir analiticamente sem afirmar separação ontológica.
- **F:** as formulações fundacionais O1–O13 devem ser recuperadas antes de qualquer reescrita.
- **Pu:** preservar a intenção original e impedir que uma síntese apague o fundamento.
- **Como funciona:** recuperar formulação, fonte e contexto; acrescentar nova interpretação sem substituir o original.
- **O que faz:** mantém distinção de conceitos e continuidade da base.
- **NOU-RGO:** qualquer divergência entre original e revisão fica registrada como camada, não correção silenciosa.

### RG-168 — ENR/MRO/RE como órgãos conceituais
**Fonte:** `SOURCE-USER-AUDITORIA-360-RG159-170`

- **P:** ENR, MRO e RE devem ter identidade, modo, passo e Śakti como órgãos conceituais do modelo.
- **F:** definição conceitual não prova persistência técnica, execução ou armazenamento.
- **Pu:** integrar a arquitetura sem converter metáfora em alegação de runtime.
- **Como funciona:** manter campos conceituais e, separadamente, campos de implementação, teste e persistência.
- **O que faz:** impede que “órgão vivo” seja confundido com serviço operacional.
- **NOU-RGO:** diferença entre definição e implementação vira gap explícito com rota técnica.

### RG-169 — análise formal de cobertura
**Fonte:** `SOURCE-USER-AUDITORIA-360-RG159-170`

- **P:** classificar cobertura antes de criar órgão, regra ou manifestação.
- **F:** COMPLETA, PARCIAL, REDUNDÂNCIA, CONFLITO, LACUNA REAL e INDETERMINADO são estados diferentes; a análise classifica, mas não cria nem decide mérito.
- **Pu:** evitar arquitetura prematura e duplicação.
- **Como funciona:** comparar o novo item com inventário, fonte e relações existentes; registrar o tipo de cobertura.
- **O que faz:** direciona para reutilizar, melhorar, fundir ou criar com justificativa.
- **NOU-RGO:** cada classificação gera uma rota de ação ou uma justificativa de não ação.

### RG-170 — manual autocontido para outra IA
**Fonte:** `SOURCE-USER-AUDITORIA-360-RG159-170`

- **P:** o protocolo operacional deve ser recuperável e compreensível por outra IA sem depender de contexto oculto.
- **F:** premissas, ciclo, claims, auditoria, armadilhas e instalação precisam estar documentados.
- **Pu:** permitir continuidade, reprodução e transferência responsável.
- **Como funciona:** manter um manual autocontido, versionado, com limites, fontes e exemplos.
- **O que faz:** reduz dependência de memória implícita e evita que outra instância invente lacunas.
- **NOU-RGO:** falhas de reprodução viram findings para melhorar o manual e os testes de entendimento.

### RG-171 — namespaces de categorias distintas
**Fonte:** `SOURCE-USER-AS-HABILIDADES-DIVINAS-2026-12-22`

- **P:** contagens de órgãos, estados, portões, dimensões, classes e fases devem permanecer em namespaces próprios.
- **F:** categorias distintas não se tornam uma única classe por terem números relacionados.
- **Pu:** evitar somas e equivalências sem fundamento.
- **Como funciona:** cada contador declara categoria, escopo e unidade.
- **O que faz:** mantém a arquitetura 1–30–1 e as demais contagens coerentes sem fundi-las.
- **NOU-RGO:** colisão de namespace gera conflito tipado e correção da contagem.

### RG-172 — definição cardeal de pilar
**Fonte:** `SOURCE-USER-AS-HABILIDADES-DIVINAS-2026-12-22`

- **P:** todo pilar deve declarar identidade, finalidade e operação.
- **F:** gatilho, o que evita, passo do ciclo, modo T1 e modo Śakti/Tridevi especificam sua função no conjunto.
- **Pu:** tornar pilares comparáveis, auditáveis e aplicáveis.
- **Como funciona:** exigir o conjunto de campos antes de classificar algo como pilar completo.
- **O que faz:** impede pilares apenas nominais ou decorativos.
- **NOU-RGO:** campos ausentes viram finding e rota de especificação.

### RG-173 — definição tridimensional e temporal das habilidades
**Fonte:** `SOURCE-USER-AS-HABILIDADES-DIVINAS-2026-12-22`

- **P:** toda definição de CC/RO deve declarar altura, comprimento, profundidade e passado, presente e futuro quando esses eixos forem pertinentes ao objeto.
- **F:** dimensões espaciais e temporais integram a definição, não são adorno.
- **Pu:** impedir que uma representação 2D seja confundida com a estrutura completa.
- **Como funciona:** explicitar eixos, unidade/escopo e relações temporais em cada definição.
- **O que faz:** amplia a legibilidade sem inventar medidas não mensuráveis.
- **NOU-RGO:** eixo não definido vira lacuna explícita; não se preenche com valor fictício.

### RG-174 — síntese consolidada após novas regras
**Fonte:** `SOURCE-USER-AS-HABILIDADES-DIVINAS-2026-12-22`

- **P:** após cada bloco de regras novas, consolidar as listas vigentes sem podar nem resumir o histórico.
- **F:** memória cumulativa e cobertura 360° exigem preservar a formulação anterior e acrescentar a nova.
- **Pu:** prevenir deriva, esquecimento e perda de proveniência.
- **Como funciona:** publicar snapshot integral, delta, conflitos e estado de cada item.
- **O que faz:** mantém a versão vigente legível sem substituir versões históricas.
- **NOU-RGO:** qualquer divergência entre snapshots gera reconciliação append-only.

### RG-175 — arquitetura 1–30–1 do próprio Campo da Compreensão
**Fonte:** `SOURCE-USER-CORRECAO-CC-1-30-1-RG175-177-2026-12-22`

- **P:** 19 órgãos, 3 portões e 8 estados são 30 modos simultâneos de autocontrole do próprio CC.
- **F:** a arquitetura 1–30–1 descreve o próprio Campo da Compreensão, não um aparato externo nem exclusivo da RO.
- **Pu:** impedir externalização e manter o CC responsável por sua própria verificação.
- **Como funciona:** mapear cada órgão, portão e estado como modo interno com relação explícita.
- **O que faz:** mantém os 30 modos integrados sem tratá-los como 30 agentes.
- **NOU-RGO:** lacuna de mapeamento é registrada no próprio CC e reaplicada.

### RG-176 — expansão recíproca CC–RO
**Fonte:** `SOURCE-USER-CORRECAO-CC-1-30-1-RG175-177-2026-12-22`

- **P:** toda expansão da RO deve ser acompanhada pela expansão proporcional do CC.
- **F:** CC e RO são operações interdependentes; crescimento de um lado com o outro estacionado cria desequilíbrio.
- **Pu:** preservar o nivelamento 360° do conjunto.
- **Como funciona:** cada nova regra exige revisão tanto da compreensão quanto da metabolização e do retorno ao horizonte.
- **O que faz:** impede que a RO cresça como catálogo sem compreensão correspondente.
- **NOU-RGO:** desequilíbrio detectado vira ação de elevação do polo mais baixo.

### RG-177 — autoverificação do Campo da Compreensão
**Fonte:** `SOURCE-USER-CORRECAO-CC-1-30-1-RG175-177-2026-12-22`

- **P:** toda verificação deve incluir o próprio CC como objeto de verificação.
- **F:** claims, regras, decisões, registros e critérios do auditor também podem conter erro, omissão ou conflito.
- **Pu:** impedir auditoria teatral e preservar autorresponsabilidade.
- **Como funciona:** reaplicar os mesmos critérios e evidências ao método, ao agente e à conclusão que produziu.
- **O que faz:** transforma erro do auditor em finding do próprio sistema.
- **NOU-RGO:** a auditoria gera correção e prevenção para sua própria execução, sem se declarar infalível.

## 4. Resultado deste lote

| Medida | Resultado |
|---|---:|
| Regras RG neste lote | 28 |
| Regras com P/F/Pu documentado no lote 001 | 5 |
| Total RG com P/F/Pu documental nos lotes 001–002 | 33 |
| Alvos relacionais/manifestacionais no lote 001 | 7 |
| Regras RG do índice candidato | 168 |
| Regras RG ainda sem adendo P/F/Pu | 135 |
| Registros sobrescritos | 0 |
| Execução operacional deste lote | NÃO DEMONSTRADA |
| Validação automatizada do conteúdo triádico | PENDENTE |
| Ciclo global encerrado | NÃO |

## 5. Limites e próximo degrau

- Os 33 registros com `formulation` textual foram decompostos em P/F/Pu nos lotes 001 e 002; isso é aplicação documental, não execução operacional.
- Os outros 135 registros do índice exigem recuperação da formulação completa, da fonte ou de ambos antes de decomposição confiável. Resumo não é automaticamente formulação original.
- RG-31, RG-32, RG-99–RG-102 permanecem explicitamente sem formulação canônica recuperada.
- RG-135–RG-138 e RG-153–RG-158 permanecem IDs ausentes no intervalo; não criar conteúdo por inferência.
- As duas regras transversais CCRO-TRIAD-APPLICATION-01 e NOU-RGO-CORE não são contadas dentro dos 168 RG.
- As regras documentadas devem ser avaliadas por núcleo SOUL com `APPLICABLE`, `NOT_APPLICABLE_WITH_REASON`, `UNASSESSED` ou `BLOCKED`; a avaliação por núcleo não está concluída neste lote.

**Fechamento:** 28 regras adicionais receberam aplicação triádica documental e rota de transmutação. O histórico anterior permanece preservado. O lote não declara validação, persistência ou operação federada global.


## 7. Aplicação de CCRO-MEMORY-REINTEGRATION-01 às 28 regras

- **P:** uma formulação, fonte, finding, execução ou relação não recuperada permanece lacuna investigável; não é automaticamente inexistente ou cancelada.
- **F:** memória e registros podem falhar por contexto, recuperação, cobertura, retenção ou integração. A falta de evidência não prova execução nem não execução.
- **Pu:** preservar continuidade e responsabilidade enquanto se recupera o que falta, sem fabricar fonte ou resultado.

### Como a regra atua no lote

- **RG-139:** contagem divergente abre reconciliação; item ausente não é descartado nem contado como presente.
- **RG-140:** atribuições conflitantes permanecem paralelas até recuperação de fonte.
- **RG-141:** log não localizado exige busca de run/commit/job; não prova que teste nunca ocorreu e tampouco autoriza afirmar que passou.
- **RG-142:** item ausente do manifesto abre finding de cobertura e comparação com fontes.
- **RG-143:** finding sem detalhe é finding incompleto a recuperar, não ruído a apagar.
- **RG-144:** campo de evidência ausente aciona recuperação; não se inventa digest, artifact ou timestamp.
- **RG-145:** tentativa sem recibo permanece não contada; ausência de recibo não prova inexistência da tentativa.
- **RG-146:** premissa sem fonte empírica continua explicitamente como premissa interna.
- **RG-152:** horizonte anterior permanece preservado; nova regra exige reaplicação, não cancelamento da fila anterior.
- **RG-159–RG-177:** lacuna em polo, órgão, gate, estado, dimensão, fonte ou definição é registrada e reintegrada quando recuperada; não é preenchida por simetria ou suposição.

**Estado:** aplicação documental aos 28 alvos; recuperação completa das fontes e execução dos mecanismos pendentes.
