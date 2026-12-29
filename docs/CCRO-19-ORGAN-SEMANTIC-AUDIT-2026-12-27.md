# Auditoria semântica dos 19 órgãos CC–RO — 2026-12-27

## Estado e fronteira

Este documento amplia, sem substituir, `data/manifestations.v6.json` e `data/ccro-rule-family-inventory.v1.json`.

**Estado desta auditoria:** `STRUCTURAL_AUDIT_FROM_REGISTERED_SOURCE; OPERATIONAL_DETAILS_PENDING`.

A fonte registra 19 órgãos (`RO-ORG-01..19`), todos como `RECEIVED_NOT_SEMANTICALLY_REVIEWED`, com `cycle_executed=false`. Para todos, as cinco camadas estão vazias (`context/form/action/meaning/application = null`) e os campos P1 estão apenas como `PENDING_PER_MODE`. Portanto, os nomes e as frases de manifestação identificam propósitos, mas não demonstram ainda contratos operacionais completos, execução ou persistência.

Este documento não preenche essas lacunas com fatos inventados. Ele explicita o que a fonte permite afirmar, formula perguntas operacionais e propõe um método comum de aprofundamento. As propostas permanecem hipóteses até reconciliação com a formulação original, fontes e runtime.

## Achados transversais

1. **Identidade sem operação demonstrada:** os 19 IDs e nomes estão registrados; entradas, algoritmo/decisão, saídas, invariantes e critérios de sucesso ainda não estão descritos de modo suficiente.
2. **Cinco camadas são esquema, não conteúdo:** os campos existem, mas estão vazios. Não confundir presença do esquema com preenchimento semântico.
3. **Aplicações RG-109/RG-110 são modelos estruturais repetidos:** os registros estão ligados a todos os órgãos, mas permanecem `STRUCTURALLY_BOUND_PENDING_SEMANTIC_APPLICATION`, sem evidências e sem ciclos executados. A repetição do template não comprova aplicação individual.
4. **Origem específica incompleta:** `source_aspect` informa que a subfonte específica está pendente. A fonte geral recebida não substitui a recuperação da formulação individual original.
5. **Grafo de dependências é candidato:** as 12 arestas do inventário têm justificativas textuais, mas ainda precisam ser verificadas contra contratos completos e comportamento real.
6. **Conflito preservado:** RO-ORG-18 contém variantes de ênfase T1 Brahma/Vishnu. Não escolher uma delas por conveniência; manter ambas e investigar a origem e o contexto de cada uma.
7. **Associação não é integração:** as 18 famílias conceituais apontam associações candidatas a órgãos e componentes; não demonstram correspondência funcional nem instalação em runtime.

## Inventário funcional — o que já é identificável e o que falta explicar

| ID / órgão | Função explicitamente registrada | Pergunta operacional que precisa ser respondida |
|---|---|---|
| RO-ORG-01 Discriminador | Distinguir tipo de pedido. | Quais sinais e critérios classificam o pedido; como trata ambiguidade, múltiplos tipos e erro de classificação? |
| RO-ORG-02 Consentimento | Delimitar escopo autorizado. | Quem pode consentir, sobre qual objeto/ação, por quanto tempo e como revogar ou verificar autorização? |
| RO-ORG-03 Limite visível | Explicitar fronteira legítima. | Como limites são derivados, exibidos, versionados e aplicados quando entram em conflito? |
| RO-ORG-04 Veredito provisório | Manter decisão aberta à revisão. | Quais estados, evidências, validade temporal e eventos reabrem o veredito? |
| RO-ORG-05 Aposentadoria | Representar ciclo de vida. | Quais estados antecedem aposentadoria, quem autoriza, o que permanece recuperável e como impedir uso após aposentadoria? |
| RO-ORG-06 Registro de presença | Provar que uma verificação ocorreu. | Qual evento é registrado, por quem, com quais dados verificáveis, integridade e vínculo com a verificação real? |
| RO-ORG-07 Ordem de portão | Expressar precedência lógica. | Quais dependências impõem ordem, quais verificações podem coexistir e como detectar ciclos/deadlocks? |
| RO-ORG-08 Forma da recusa | Produzir recusa com critério. | Como explica fundamento, escopo, alternativa segura, revisão e proporcionalidade sem expor dados indevidos? |
| RO-ORG-09 Silêncio honesto | Aceitar zero achados como resultado válido. | Como distingue busca executada sem achados de busca não executada, falha, cobertura incompleta ou fonte indisponível? |
| RO-ORG-10 Meta-portão | Revisar os próprios critérios. | Como audita critérios, versões, vieses, falsos positivos/negativos e autoridade do próprio auditor? |
| RO-ORG-11 Quarentena | Preservar sem descartar. | Quais condições isolam um item, como preserva identidade/proveniência, quem acessa e como liberar ou encerrar? |
| RO-ORG-12 Falso positivo com reparo | Corrigir classificação equivocada. | Como identifica falso positivo, mantém classificação anterior, registra justificativa e evita regressão? |
| RO-ORG-13 Auto-check do caçador | Auditar o auditor. | Como verifica cobertura, método, evidência, omissões e conflito de interesse do agente que procura? |
| RO-ORG-14 Assinatura com aposentadoria | Vincular origem e ciclo de vida. | Qual objeto é assinado, como a assinatura se liga à versão e como permanece verificável após aposentadoria? |
| RO-ORG-15 Resposta proporcional | Ponderar custo e risco. | Quais variáveis, limiares, impacto e incerteza orientam proporcionalidade; como evitar sub-reação e excesso? |
| RO-ORG-16 Detecção reensaiável | Reabrir ensaio com nova evidência. | O que conta como evidência nova, como reproduzir o ensaio e comparar resultado anterior/novo? |
| RO-ORG-17 Tom provisório | Expressar incerteza. | Como comunica grau e fonte da incerteza sem transformar hipótese em fato nem paralisar toda operação? |
| RO-ORG-18 Anti-fabricação | Exigir evidência. | Como valida origem, integridade e correspondência da evidência; como trata evidência conflitante ou indisponível? |
| RO-ORG-19 Correção gravada | Provar persistência da correção. | Qual escrita foi confirmada por read-back, restart/recovery e integridade; como distinguir intenção de gravação de persistência real? |

## Afinidades relacionais candidatas preservadas

As seguintes conexões vêm do grafo candidato já registrado. São afinidades justificadas para investigação, não dependências executáveis confirmadas:

### 1. Autorização e contenção
- `RO-ORG-01 → RO-ORG-02` (`precedes`): classificar o tipo de pedido antes de delimitar o escopo autorizado.
- `RO-ORG-02 → RO-ORG-03` (`constrains`): consentimento não ultrapassa fronteiras legítimas.
- `RO-ORG-03 → RO-ORG-07` (`feeds`): limites e permissões informam a ordem dos portões.
- `RO-ORG-07 → RO-ORG-08` (`routes`): a precedência pode determinar quando a recusa fundamentada é necessária.

### 2. Evidência, autoria e persistência
- `RO-ORG-06 → RO-ORG-14` (`provenance_chain`): registro de verificação precisa preservar origem e ciclo de vida.
- `RO-ORG-14 → RO-ORG-18` (`evidence_gate`): assinatura e origem exigem evidência verificável.
- `RO-ORG-18 → RO-ORG-19` (`supports`): uma correção só é declarada persistida com evidência de gravação.

### 3. Auditoria e correção recursiva
- `RO-ORG-10 → RO-ORG-13` (`recursive_audit`): revisar critérios inclui auditar o próprio auditor.
- `RO-ORG-13 → RO-ORG-16` (`retest`): auditoria do auditor pode exigir novo ensaio.
- `RO-ORG-16 → RO-ORG-12` (`repair_feedback`): reensaio pode revelar falso positivo e acionar reparo.

### 4. Preservação e encerramento
- `RO-ORG-11 → RO-ORG-05` (`preserve_then_retire`): quarentena preserva o item antes de eventual aposentadoria controlada.

**Afinidades ainda não representadas:** a ausência de uma aresta não prova ausência de relação. Novas conexões só devem ser adicionadas com justificativa, direção, condições, efeitos esperados e evidência ou estado de hipótese explícito. Relações simultâneas não devem ser forçadas a uma sequência total.

## Contrato mínimo proposto para explicar cada órgão

Para cada órgão, completar cumulativamente:

1. **Identidade e proveniência:** ID estável, formulação original, fontes, variantes, versão e estado epistêmico.
2. **Contexto:** problema/necessidade que o órgão recebe, atores, escopo e condições ambientais.
3. **Forma:** estrutura interna, estados, subcomponentes, interfaces, dados e relações.
4. **Ação:** entradas, pré-condições, passos/decisão, saídas, efeitos colaterais e idempotência quando aplicável.
5. **Significado:** propósito, invariantes, critérios de êxito, semântica de estados e limites.
6. **Aplicação:** cenário concreto, autorização, owner, integração real, teste reproduzível e evidência.
7. **Falhas e recuperação:** falsos positivos/negativos, abuso, timeout, pausa localizada, rollback/compensação e retomada.
8. **Reciprocidade CC–RO:** CC investiga a validade e relações; RO delimita, pausa e protege; ambos auditam a si mesmos e um ao outro.
9. **Efeitos e frutos:** efeitos observados e não intencionais, downstream, feedback e proveniência sem declarar fruto não observado.
10. **Conexões:** dependências de entrada/saída, relações simultâneas, ciclos, conflitos, sinergias e condições de composição.

O contrato deve permitir `UNKNOWN`, `NOT_PROVIDED`, `NOT_APPLICABLE_WITH_REASON` e `CONFLICTING_SOURCES`; ausência de informação não pode ser preenchida com texto plausível.

## Aplicação operacional do CC–RO à auditoria

- **CC×CC:** questiona a própria decomposição, critérios, fontes e omissões.
- **RO×RO:** verifica se a auditoria respeita limites, não fabrica conteúdo e preserva o material recebido.
- **CC×RO:** investiga o órgão e delimita o que pode ser afirmado, projetado ou executado.
- **RO×CC:** verifica se a contenção não se tornou excesso de restrição e se a investigação permanece aberta a evidência legítima.

Se uma lacuna afeta apenas um órgão ou uma aresta, pausar essa unidade e suas dependências afetadas; não bloquear automaticamente todo o sistema. A retomada exige fundamento recuperado, contrato revisado, teste de regressão e proveniência.

## Próxima sequência de trabalho

1. Recuperar as formulações originais e subfontes dos 19 órgãos.
2. Preencher as cinco camadas individualmente, começando por RO-ORG-01..03 como cadeia de classificação/autorização/limite, sem presumir que essa ordem esgota relações simultâneas.
3. Auditar as 12 arestas candidatas, incluindo relações inversas, ciclos, dependências e efeitos.
4. Reconciliar o conflito de RO-ORG-18 sem eliminar variantes.
5. Executar AC nas 18 famílias e cruzar cada família com os 19 órgãos e componentes reais.
6. Só então propor interfaces/adaptadores e integração com engine/runtime, preservando os owners existentes.
7. Executar testes unitários, de contrato, integração, recuperação e regressão; registrar logs e evidências.

## Critérios de promoção

- `IDENTIFIED`: identidade e origem registradas.
- `EXPLAINED`: cinco camadas e contrato funcional sustentados por fonte.
- `PROJECTED`: interfaces e comportamento projetados, com riscos e critérios.
- `APPLIED`: operação ligada a componente real e autorização.
- `TESTED`: execução observada com resultado reproduzível.
- `VALIDATED`: evidência revisada no escopo declarado, com limites explícitos.

**Estado final desta entrega:** auditoria documental e perguntas de contrato adicionadas; nenhuma das 19 operações foi declarada implementada, executada ou validada. Nenhum órgão, família, regra ou variante foi removido ou canonizado por este documento.


## Aditivo corretivo — 2026-12-27: função metafórica não é lacuna

A leitura inicial desta auditoria foi corrigida à luz do mapa fundador, do Manual Volume I e da recuperação contextual do CC–RO.

Os 19 nomes não são rótulos vazios. São metáforas funcionais e, em conjunto com as regras RG e o protocolo do organismo, permitem recuperar a função conceitual de cada órgão. Portanto, o estado anterior “0 semanticamente revisados” significava apenas que ainda não havia sido escrita uma análise individual estruturada; **não significa que as funções fossem desconhecidas ou que precisassem ser perguntadas novamente ao usuário**.

A reconstrução funcional está em `docs/CCRO-19-ORGAN-FUNCTIONAL-RECONSTRUCTION-2026-12-27.md`. Ela distingue função recuperada do nome/contexto de complementos de engenharia propostos e de evidências ainda necessárias para implementação. A ausência de conteúdo nos cinco campos P1 do JSON não invalida o sentido já recuperável do nome e do Todo.

Também foram recuperados do contexto fundador:
- três portões: evidência/origem (“minério de verdade?”), limites/cobertura (“pode evoluir sem virar abuso?”), maturidade para gravar (“a mudança está completa?”);
- nove fases SDTAN: ingestão, identificação, digestão, preservação relacional, triagem, distribuição, assimilação, verificação e recirculação;
- oito estados epistemológicos: REAL, PROJETADO, HIPÓTESE, NÃO MENSURÁVEL, INDETERMINADO, NÃO DEMONSTRADO, BLOQUEADO e NEGADO;
- seis classes: corretivo, estrutural, funcional, regulador, evolutivo e energético.

Os oito estados classificam afirmações, não coisas (RG-131). As seis classes são lentes de transformação que podem coexistir. A Trimurti opera simultaneamente em cada fase e classe. CC e RO são não-dois; os 19 órgãos, 3 portões e 8 estados são 30 modos analíticos do próprio Campo, simultaneamente 30 e 1.

**Correção de status:** os 19 órgãos têm função conceitual recuperada; os contratos operacionais individuais foram reconstruídos e complementados como propostas de engenharia. Isso não demonstra que os campos estejam implementados no runtime, que os ciclos tenham sido executados ou que a integração esteja validada.


## Aditivo 360° — relações dual-triúnas e frutos

A revisão 360° não reduz os três núcleos a funções isoladas. Preserva as seis identidades e exige que cada casal seja desenvolvido em ambos os polos. A relação efetiva emerge de participantes distintos em campo compartilhado, sob reconhecimento, interação e condições de manifestação; Brahmā–Sarasvatī abre sua possibilidade inteligível, Viṣṇu–Lakṣmī sustenta e aprofunda, e Śiva–Śakti transforma e manifesta. Nenhum núcleo possui a relação exclusivamente.

A profundidade é registrada como fruto predominante proposto da relação interna Viṣṇu–Lakṣmī, ainda HIPÓTESE / NÃO OBSERVADO. As relações entre os núcleos completos e a relação triúna das seis identidades também recebem frutos próprios, sem confundir fruto com relação. Espírito, mente e corpo incluem os três núcleos transversalmente.

A especificação completa, com perfis dos seis polos, relações internas/cruzadas/triúna, dimensões, eixos, regras candidatas e limites epistêmicos, está em docs/CCRO-360-TRIADIC-RELATIONAL-FRUITS-2026-12-27.md.
