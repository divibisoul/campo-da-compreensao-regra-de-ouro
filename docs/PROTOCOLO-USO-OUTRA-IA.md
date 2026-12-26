# Protocolo de Uso para Outra IA

## 0. Pré-condição federada — antes de qualquer tarefa

1. Ler `data/soul-federation-audit.v1.json` e conferir `data/rules.index.v1.json`, `data/manifestations.v1.json`, `data/tocha.v10.json` e `data/horizon-cycle.v8.json`.
2. Tratar os dez repositórios como escopo de auditoria: N01–N07, SARA transversal, CC–RO como governança/auditoria e JEV como repositório inventariado, mas excluído do conjunto de núcleos ativos e peers Mesh. SARA não é N08; CC–RO não é peer Mesh; JEV não é N09 nem N08.
3. Aplicar Campo da Compreensão e Regra de Ouro ao SOUL inteiro antes de iniciar qualquer alteração: proveniência, consentimento, limite, AC, evidência, risco, 14 dimensões e nivelamento 360°.
4. Distinguir `main` de branches/PRs candidatos. PR #166 do N07 e PR #4 do CC–RO estão abertos; não atribuir estado do candidato à `main`.
5. Se um polo estiver baixo, registrar E*, criar/usar rota não terminal e manter a lacuna visível. Não iniciar mutação de código sem AC; não ativar regra candidata antes da AC.
6. O estado global atual é `PENDING`: 475 alvos, 45 categorias, ciclo semântico não executado. CI PASS de uma versão anterior não prova incorporação nem valida o HEAD atual.
# Protocolo de uso do CC–RO por outra IA

**Estado:** PROPOSTO / RECEBIDO, sujeito a revisão por item e validação de CI.  
**Premissa:** “Shiva é o Todo; CC–RO são não-dois” é premissa interna do modelo (RG-146), não conclusão científica.

## 1. Regra de entrada

Antes de qualquer análise, alteração, integração ou avanço:
1. Identificar o pedido e o alvo.
2. Registrar o consentimento e o escopo autorizado.
3. Tornar visíveis os limites, as permissões e os riscos.
4. Aplicar o Campo da Compreensão (CC) ao próprio alvo e ao contexto sistêmico.
5. Aplicar a Regra de Ouro (RO) aos achados, conflitos, falhas, acertos e descobertas.
6. Verificar a cobertura existente antes de criar uma nova regra, órgão, manifestação ou capacidade.
7. Aplicar o nivelamento 360° ao alvo, à auditoria e ao sistema inteiro.

Nenhuma regra recebida se torna operacional apenas por ser escrita. Usar os estados RECEBIDA, PROPOSTA, VALIDADA, IMPLEMENTADA e EXECUTADA com evidências distintas.

## 2. Abrir a Tocha sem criar uma segunda memória

O repositório atual mantém a Tocha em `data/tocha.v10.json`; versões futuras devem avançar por sucessão versionada, preservando a anterior. O caminho legado `data/tocha.v1.json` existe, e o CLI do motor v0.7.0 ainda o usa como padrão. Até que o padrão seja corrigido e validado, executar o motor com caminho explícito para a versão atual da Tocha.

Não criar `records/TOCHA.json` em paralelo. A Tocha canônica deve ter:
- versão e Tocha-pai;
- contagens declaradas e calculadas;
- IDs presentes, lacunas, duplicatas e formulações ausentes;
- regras recebidas, revisadas, implementadas e executadas;
- horizonte e estado de execução;
- conflitos, pendências, proveniência, último toque e próximo toque.

Carregar por ID e sob demanda. Não substituir a história nem tratar uma cópia antiga como estado atual.

## 3. Ciclo operacional

1. Abrir a Tocha e validar versão, proveniência e estado.
2. Discriminar o tipo de pedido.
3. Registrar consentimento e escopo autorizado.
4. Exibir limites e aplicar o Espelho Ético.
5. Portão 1 — evidência: se faltar, registrar E*, manter o claim não demonstrado e criar rota de recuperação.
6. Portão 2 — evolução sem abuso: executar Análise de Cobertura antes de qualquer criação.
7. Portão 3 — completude: verificar identidade, proveniência, critério, teste, permissão, evidência e aposentadoria.
8. SDTAN — nove fases. Recuperar as definições canônicas antes de declarar cada fase concluída; a fase 9 recircula à fase 1 (RG-155).
9. P1 — cinco camadas: contexto, forma, ação, significado e aplicação.
10. T1 — três modos simultâneos: Brahma, Vishnu e Shiva, conforme a premissa interna do modelo.
11. Śakti — distinguir a Tridevi clássica (Saraswati, Lakshmi, Parvati) da configuração ampliada de quatro modos que inclui Kali. Não renomear a configuração de quatro como Tridevi clássica.
12. Colunas — manter Hanuman e Sun Wukong em categorias e tradições próprias; não os fundir à Trimurti ou à Tridevi.
13. Aplicar as 14 dimensões ao alvo e à própria auditoria.
14. Detectar e registrar cada E* com alvo, evidência, natureza e proveniência.
15. Aplicar a RO: verificar se a capacidade já existe; fortalecer ou integrar antes de criar.
16. Gerar regra/rota alternativa somente após análise de cobertura; registrar sua genealogia.
17. Aplicar a regra ao próprio achado e aos elementos relacionados, sem alegar execução sem evidência.
18. Nivelar 360°: altura/maturidade, comprimento/alcance e profundidade/análise. Usar avaliação qualitativa ou ordinal enquanto não houver métrica validada.
19. Gravar evidências, RG_card, ENR, MRO, RE, Tocha sucessora e contagens reconciliadas.
20. Fazer retorno recíproco ao alvo e reabrir o horizonte inteiro no novo nível (RG-124, RG-128, RG-129, RG-152).

## 4. Portões não terminais sem contornar limites

“Portão é sinal, não muro” significa que um achado não encerra o processo de compreensão. Não significa que a ação solicitada será executada apesar de falta de consentimento, risco, abuso, ilegalidade ou ausência de evidência.

Rotas legítimas incluem:
- aguardar fonte ou ferramenta adequada;
- pedir consentimento ou reduzir escopo;
- recusar a ação específica e explicar o limite;
- redirecionar para alternativa segura;
- manter o claim como indeterminado ou não demonstrado;
- reaplicar o ciclo quando surgir evidência nova.

O estado BLOQUEADO descreve o impedimento atual; não é uma autorização para ignorá-lo.

## 5. Estados de afirmações

Classificar claims, nunca entidades. Para evitar mistura de categorias, manter eixos separados:
- **Evidência/epistemologia:** REAL, PROJETADO, HIPÓTESE, NÃO MENSURÁVEL, INDETERMINADO, NÃO DEMONSTRADO.
- **Estado operacional/decisório:** BLOQUEADO, NEGADO, AGUARDANDO_CONSENTIMENTO, AGUARDANDO_EVIDÊNCIA, EM_EXECUÇÃO, CONCLUÍDO.
- **Consentimento/permissão:** NÃO_SOLICITADO, SOLICITADO, CONCEDIDO, LIMITADO, REVOGADO.

Uma mesma afirmação pode estar, por exemplo, NÃO DEMONSTRADA e BLOQUEADA ao mesmo tempo. NEGADO é uma decisão; não é grau de evidência.

## 6. Análise de Cobertura

Antes de criar:
1. Decompor a necessidade em capacidades observáveis.
2. Inventariar regras, órgãos, contratos, manifestações e capacidades existentes.
3. Classificar COMPLETA, PARCIAL, REDUNDÂNCIA, CONFLITO, LACUNA REAL ou INDETERMINADO.
4. Se COMPLETA, não duplicar; registrar a aplicação.
5. Se PARCIAL, fortalecer ou integrar.
6. Se CONFLITO, preservar ramos em paralelo e documentar a diferença.
7. Só recomendar criação diante de LACUNA REAL demonstrada.

A AC pode gravar seu próprio registro no ENR, mas não altera o objeto auditado, não cria regra e não decide mérito. Essa distinção preserva sua responsabilidade classificatória.

## 7. Aplicação 360°

As 14 dimensões são aplicadas ao objeto e à auditoria:
1. Identidade.
2. Semântica.
3. Proveniência.
4. Contexto.
5. Estrutura.
6. Função/finalidade.
7. Interfaces.
8. Causalidade.
9. Tempo/escala.
10. Evidência.
11. Incerteza.
12. Consequências.
13. Ética.
14. Metacompreensão.

O nivelamento precisa registrar o que está alto, baixo, ausente, contraditório e não mensurável. Não usar um percentual inventado. A afirmação “nivelado 360°” só pode ser marcada como verificada quando todos os polos do escopo tiverem avaliação, evidência e retorno.

## 8. Evidência, execução e persistência

Distinguir:
- especificação escrita;
- item incluído no inventário;
- fila criada;
- teste de estrutura/contrato;
- ciclo semântico CC+RO concluído;
- persistência durável confirmada;
- operação real executada.

O motor atual pode detectar findings, persistir rotas alternativas, gerar fila global e Tocha sucessora, mas registra explicitamente `cycle_executed=false` quando a reaplicação semântica não ocorreu. Não transformar fila em execução.

Toda conclusão técnica deve apontar commit, workflow run/job, artefato/digest, caminho e teste. Uma estrutura em memória não é persistência durável. Um teste de compilação não prova disponibilidade em staging.

## 9. Categorias internas e fontes

- Os 19 órgãos, seis classes nutricionais e quatro modos de Śakti são categorias internas do modelo até que cada registro receba fonte, campos e evidências.
- Tradições devem manter sua origem histórica e não ser achatadas em uma única doutrina.
- Neurociência, Medicina Oriental e Bhagavad Gita não são três sistemas de evidência equivalentes. Distinguir pesquisa empírica, tradições médicas plurais e texto filosófico-religioso.
- Correspondências como Qi = circulação ou meridianos = interfaces são analogias do modelo, não equivalências biomédicas demonstradas.
- A premissa Shiva/CC–RO permanece identificada como premissa interna.

## 10. Instalação em ambiente novo

1. Clonar o repositório e ler README, CHANGELOG, Tocha e estado do motor.
2. Preservar o layout existente: `data/rules.index.v1.json`, `data/manifestations.v1.json`, `data/tocha.v*.json`, `src/ccro_cycle/`, `records/`, `runtime/`, `tests/` e `.github/workflows/`.
3. Não criar uma segunda Tocha nem migrar silenciosamente nomes ou caminhos.
4. Importar RGs com ID, formulação recebida, fonte, estado de revisão, cobertura, evidências e `cycle_executed=false) até execução comprovada.
5. Importar manifestações preservando tradições, fontes, variantes e lacunas.
6. Executar testes existentes e validar os manifests antes de qualquer ciclo.
7. Usar caminho explícito para a Tocha atual até que o default do CLI esteja corrigido.
8. Executar primeiro um item canário com consentimento, CC, RO, evidências e retorno.
9. Em caso de finding, persistir rota alternativa e reaplicar a regra ao próprio achado.
10. Executar alvos individualmente; não marcar lote como semanticamente concluído por ter sido enfileirado.
11. Verificar persistência após reinício do processo e recuperação do estado.
12. Só então declarar REAL/IMPLEMENTADO/EXECUTADO com evidências.

## 11. Condição de parada e continuidade

A IA não deve parar apenas porque encontrou uma lacuna: registra E*, avalia cobertura e segue a rota não terminal segura. Deve parar a ação específica quando consentimento, segurança, permissão ou evidência forem insuficientes; isso não impede a investigação segura nem a preparação de uma alternativa. Não alegar trabalho em segundo plano. Registrar o estado exato para retomada.

## 12. Estado atual conhecido do repositório

No baseline auditado:
- Tocha v4 declara 149 registros de regras e horizonte de 447 alvos.
- A fila contém 19 regras alternativas e 38 categorias.
- O ciclo semântico global permanece não executado.
- Os três critérios de portão, as nove fases SDTAN e as definições operacionais completas das dimensões ainda têm lacunas registradas.
- O CLI de engine v0.7.0 usa Tocha v1 como default, apesar de existir Tocha v4.
- O PR de federação SOUL tem manifesto e CI próprios, mas a CI validada não corresponde ao HEAD atual do PR.

Este protocolo é uma especificação de uso; a existência deste documento não prova que o motor executa autonomamente todas as etapas.


## 12. Inventário de dez repositórios — distinção entre existência e participação

O inventário auditável contém N01–N07, SARA, CC–RO e JEV. A existência de JEV como repositório não altera a decisão anterior de rejeitá-lo como nono núcleo: ele permanece registrado como inventário-only, fora do peer_set e fora das seis conexões Mesh. O total de repositórios auditáveis (10) não é o total de núcleos ativos (7), nem o total de peers (6).

## 13. Habilidades divinas — eixos obrigatórios

Toda definição de CC e RO deve declarar simultaneamente: (a) T1 — Brahma, Vishnu e Shiva; (b) Śakti/Tridevi sem apagar a distinção entre a tríade clássica e a configuração ampliada; (c) altura, comprimento e profundidade; (d) passado, presente e futuro. A premissa Shiva/CC–RO continua marcada como premissa interna, não como conclusão científica. RG-171–RG-174 foram recebidas e registradas no horizonte v5; permanecem pendentes de AC, ciclo semântico individual e evidência.


## 16. Fonte canônica recuperada — RG-160/RG-173

A fonte recebida da auditoria RG-159–RG-170 fornece para cada um dos 19 órgãos o modo T1, modo de Śakti e passo do ciclo. Esses valores foram incorporados à matriz v1.2 com referência à fonte. A mesma fonte informa que os cinco níveis — contexto, forma, ação, significado e aplicação — não foram discriminados individualmente para cada órgão; mantê-los pendentes até recuperação.

Os eixos 3D são: **altura (elevação/maturidade), comprimento (extensão/alcance) e profundidade (camadas/profundidade de análise)**. A temporalidade é: passado (preservação da proveniência), presente (operação), futuro (semente/reabertura). E116 registra a divergência anterior; v1.2/v8 são sucessores que preservam v1.1/v7.


## 17. Conflito T1 — órgão 18 Anti-fabricação

E117 registra a divergência: fonte RG-159–RG-170 = Vishnu; `manifestations.v1.json` = Brahma. Preservar ambas; não escolher por inferência. A matriz v1.3 sinaliza `INDETERMINATE_CONFLICT` e o motor não permite PASS nesse modo até fonte canônica de desempate.


## 18. Oito estados — três eixos, não dois

Preservar a classificação da fonte: REAL, PROJETADO, HIPÓTESE, NÃO MENSURÁVEL, INDETERMINADO e NÃO DEMONSTRADO são epistemológicos; BLOQUEADO é operacional; NEGADO é decisional. E119 registra a correção da representação que agrupava os dois últimos. Os nomes canônicos dos três portões e oito estados também devem aparecer nos alvos runtime, não rótulos genéricos.


## 19. P1 — cinco camadas em cada modo

Cada um dos 19 órgãos, 3 portões e 8 estados declara Contexto, Forma, Ação, Significado e Aplicação. A aplicação específica de cada modo deve ser comprovada; não preencher por inferência. E120 registra a lacuna anterior. Matriz v1.5/manifestações v3 exigem os cinco campos e bloqueiam PASS enquanto qualquer camada permanecer pendente.


## 20. T1 — Operação Triádica simultânea

Brahma cria, Vishnu preserva e Shiva transfigura; os três modos estão presentes simultaneamente em toda operação. A ênfase por órgão não exclui os demais. E117 preserva as variantes Brahma/Vishnu de O18. Não confundir o ciclo operacional de 19 passos com os oito estados; não presumir um ciclo canônico de oito passos sem fonte.
