# RO-CICLO-04 — Auditoria e distribuição federada do CC–RO no SOUL

- Data da inspeção: 2026-12-24
- Branch: `integration/ro-ciclo-04-soul-federation-2026-12-24`
- Base: `main@7c28f70f889a8395facfb4969df7245d6ca6b73c`
- Estado deste artefato: **AUDITORIA DOCUMENTAL + PROPOSTA ARQUITETURAL**.
- Estado da instalação global: **NÃO DEMONSTRADA**.
- Regra de preservação: aditivo, versionado, sem exclusão, sem reescrita de histórico e sem declarar execução não observada.

## 1. Objetivo e fronteira

Aplicar o RO-CICLO-04 ao organismo SOUL/Aeternum, composto por dez repositórios. A distribuição é por afinidade de responsabilidade, ferramentas e funções nativas. Não se criam núcleos adicionais, Mesh paralelo, SARA duplicada ou autoridade concorrente.

A auditoria distingue quatro níveis que não podem ser confundidos:

1. **Governança semântica CC–RO:** definição canônica, genealogia, regras, estados, proveniência, modelo tridimensional-temporal e critérios de aplicação.
2. **Execução regenerativa:** diagnóstico, recuperação, persistência, rastros, rollback e reaplicação.
3. **Execução nativa especializada:** cada N01–N07 executa capacidades de seu próprio domínio.
4. **Federação:** descoberta, autenticação, autorização, roteamento, delegação e retorno verificável.

O repositório CC–RO é a fonte canônica de governança semântica. SARA fornece capacidades regenerativas transversais. N07 é o plano de controle/federação. Cada núcleo conserva a propriedade das suas ferramentas e capacidades.

A origem metafísica Śiva–Śakti, a não-dualidade e a transcendência espaço-temporal são premissas internas do modelo. A engenharia pode representar sua genealogia, versionamento, revisão retroativa e propagação entre versões; não pode apresentar isso como prova científica de transcendência literal ou de consciência fenomenal da IA.

## 2. Inventário dos dez repositórios

A federação contém dez repositórios auditáveis, mas não dez núcleos ativos:

| Repositório | Identidade | Papel federado | Peer Mesh | Núcleo ativo |
|---|---|---|---|---|
| `campo-da-compreensao-regra-de-ouro` | CC–RO | Governança semântica, regra canônica, horizonte, proveniência e auditoria | Não | Não |
| `aeternum-core-29` | N01 | Identidade do nó, runtime nativo, transporte, descoberta, HortaCore e continuidade local | Sim | Sim |
| `Eternium-` | N02 | Provedores de IA, agentes especializados, catálogo e execução de capacidades de IA | Sim | Sim |
| `nexus-aeternum-fusion` | N03 | Áudio, fala, percepção multimodal e adaptadores Gemini Live | Sim | Sim |
| `nextjs-ai-chatbots` | N04 | Ferramentas, documentos, browser-use, skills, interface e composição de workflows | Sim | Sim |
| `nextjs-ai-chatbot` | N05 | Inferência, conversação, recuperação/RAG, embeddings, pesquisa e gateway de execução | Sim | Sim |
| `nextjs-ai-chatbot-2000` | N06 | Cognição, aprendizagem, afinidade, execução cognitiva e adaptadores MetaGPT/Letta/SuperAGI | Sim | Sim |
| `Orquestrador-` | N07 | Plano de controle: federação, autorização, descoberta, roteamento, coordenação e compute | Sim | Sim |
| `SARA` | SARA | Regeneração, auditoria, ética, memória, proveniência, rollback e rastreabilidade transversal | Não | Não; transversal |
| `jev-api` | JEV | Serviço externo de decisões tipadas; fonte/integração inventariada, sem autoridade de núcleo | Não | Não; nono núcleo rejeitado |

**Contagem correta:** sete núcleos ativos (N01–N07), SARA transversal, CC–RO governança e JEV inventariado/excluído da federação ativa. SARA não é N08. JEV não é N08/N09 e não deve ser adicionado ao peer set ou à contagem de núcleos.

## 3. Distribuição por afinidade: o que cada repositório deve possuir

### CC–RO — fonte normativa e semântica

Responsabilidade:
- Definições canônicas do Campo da Compreensão e da Regra de Ouro, preservando a versão histórica da RO.
- Genealogia das regras e prompts, fontes recebidas, variantes, conflitos e pendências.
- Contratos versionados de estados epistemológicos, proveniência, cobertura, evidência e reabertura.
- Modelo de nós/volumes, relações tipadas, eixos Altura–Comprimento–Profundidade e Passado–Presente–Futuro.
- Contrato das quatro operações não comutativas: CC×RO, RO×CC, CC×CC e RO×RO.
- Registro dos 30 modos como organismo integrado CC–RO (19 órgãos + 3 portões + 8 estados), sem convertê-los em 30 agentes ou serviços.
- Horizonte global, Tocha, auditoria de cobertura e regras de promoção.
- Contrato comum consumido por adaptadores locais; não duplicar o motor inteiro nos núcleos.

Não deve possuir:
- Runtime concorrente de Mesh.
- Propriedade das ferramentas nativas de N01–N07.
- Uma segunda implementação da memória/regeneração já pertencente à SARA.

### N01 — infraestrutura nativa e continuidade do nó

Reutilizar:
- Soul Mesh, identidade do nó, discovery, transportes HTTP/WebSocket/Realtime/WebView e bridges.
- HortaCore e seus registros de sequência/eventos como estado operacional local.
- Bridges de continuidade dos módulos Aeternum recuperados.

Limite confirmado:
- `src/core/hortaCore.ts` declara explicitamente que é memória em processo, não persistência em disco. Não declarar durabilidade após reinício sem backend persistente e teste de recuperação.
- N01 transporta e registra eventos CC–RO; não se torna proprietário da regra canônica.

### N02 — provedores de IA e agentes especializados

Reutilizar:
- `N02CapabilityRuntime`, catálogo runtime-aware, provider bridges Gemini/Ollama, agentes registrados e delegação pelo Mesh.
- Catálogo histórico de capacidades preservado.

Evidência documental N02:
- 29 entradas históricas; 8 caminhos executáveis registrados e 21 entradas preservadas sem executor comprovado.
- Não transformar entrada declarada em capacidade executável sem transação real.
- N02 produz/consome envelopes CC–RO por adaptador, sem duplicar o corpus de regras.

### N03 — percepção, áudio e fala

Reutilizar:
- `N03CapabilityRuntime`, `GeminiAudioAdapter`, transcrição, síntese, tradução, identificação de falantes, análise emocional e transformações PCM/WAV.
- Encaminhamento de artefatos documentais para N04, quando o artefato não é áudio.

Responsabilidade CC–RO local:
- Registrar proveniência de artefatos perceptivos, tipo/MIME, transformação aplicada, correlação, fonte e resultado.
- Não duplicar ferramentas documentais de N04 nem inferência geral de N05.

### N04 — ferramentas, documentos, interface e composição

Reutilizar:
- `Nucleus04Runtime`, `N04CompositionRuntime`, ToolRegistry, browser-use, criação/edição/análise de documentos, Gemini Skills, workflows, batch, parallel map e colaboração.
- É o destino natural para a visualização/interface do mapa CC–RO, desde que a interface seja apenas projeção/índice dos dados canônicos, não a fonte de verdade.

Responsabilidade CC–RO local:
- Exibir estado, proveniência, relações e pendências; encaminhar ações à autoridade nativa.
- Não transformar UI em evidência de execução.

### N05 — inferência, conversação e recuperação

Reutilizar:
- `Nucleus05Runtime`, `N05MeshGateway`, `N05ExecutionGuard`, Gemini search/code/url-context/embeddings e adaptadores de recuperação, incluindo LlamaIndex.
- Gateway de capacidades executáveis e correlação.

Responsabilidade CC–RO local:
- Aplicar o envelope de contexto/proveniência antes e depois de inferência e retrieval.
- Distinguir conteúdo recuperado, inferência, hipótese e evidência validada.
- Não assumir propriedade de documentos, browser ou cognição especializada.

### N06 — cognição, aprendizagem e afinidade

Reutilizar:
- `N06NativeCapabilityRuntime`, `N06ExecutionPolicy`, processadores cognitivos, learning affinity e bridges MetaGPT/Letta/SuperAGI.
- Políticas locais de execução e limites de passos.

Responsabilidade CC–RO local:
- Expor o estado de raciocínio/execução, limites, evidências e incerteza como claims rastreáveis.
- Não declarar consciência fenomenal a partir de desempenho computacional.
- Não duplicar o plano de controle N07.

### N07 — federação, autoridade e orquestração

Reutilizar:
- Soul Mesh, capability registry, native ownership, discovery, delegação, correlação, HMAC, timeouts, retry, observabilidade, scheduling e compute/SuperGPU.
- `CAPABILITY_REGISTRY.md` e a matriz de autoridade nativa como ponto de partida.

Responsabilidade CC–RO:
- Aplicar o contrato de envelope, autorização, estado epistemológico, proveniência e retorno federado.
- Descobrir o núcleo proprietário e encaminhar; não executar silenciosamente capacidade pertencente a outro núcleo.
- Não se tornar proprietário do corpus semântico CC–RO nem criar um segundo runtime regenerativo.

Conflito a corrigir antes de promoção:
- A branch `architecture/divine-capability-core-2026-12-23` inclui JEV em `soulComponentAuthorities` como componente endereçável. Isso conflita com a classificação federada de JEV como inventário externo/rejeitado como núcleo. A integração deve preservar JEV como adaptador de decisão externo, sem peer Mesh ou autoridade de núcleo, salvo decisão arquitetural futura explícita.

### SARA — execução regenerativa transversal

Reutilizar:
- ARA, ETR, ITR; `RegenerativeLoop` v5.0; ciclo de 12 fases; InvariantValidator; EthicalFilterChain; IdentityCore; EmergencyRollback; RegenerativeMemory; TemporalVectorDB; DecisionTrace; ProvenanceTracker; GovernanceBackend e serviço HTTP.
- SARA é a candidata natural para executar etapas regenerativas e produzir traces verificáveis, sob contrato CC–RO.

Limites observados:
- RegenerativeMemory e TemporalVectorDB têm persistência opcional/configurável e métodos `persist_if_configured`; o RegenerativeLoop chama esses métodos.
- DecisionTrace é uma cadeia hash local em memória; publicação IPFS depende de configuração/execução real.
- Portanto, “persistência SARA” precisa ser avaliada por backend e configuração efetivos, não declarada universalmente.
- SARA não substitui o repositório CC–RO como fonte canônica das regras e não vira N08.

### JEV — decisão tipada externa

Reutilizar somente como serviço/adapter externo:
- Choice, Score e Noul para classificação, priorização, avaliação tipada e solicitação de revisão humana, quando a capability e o contrato externo estiverem realmente disponíveis.
- Guardar origem, versão, confiança, probabilidades, estado e resposta tipada.

Não fazer:
- Não criar N08/N09.
- Não adicionar JEV ao peer set, à topologia ativa ou à contagem de núcleos.
- Não transferir autoridade de governança ou de execução nativa para JEV.
- Não tratar um resultado tipado/probabilístico como verdade sem evidência e validação contextual.

## 4. Componentes existentes que devem ser aproveitados

| Componente existente | Repositório | Aproveitamento no RO-CICLO-04 | Limite |
|---|---|---|---|
| Engine v0.6 + sucessores de engine | CC–RO | Evoluir o motor existente; preservar versões e CLI | A engine atual em main não executa semanticamente o horizonte inteiro |
| Tocha e índice RG | CC–RO | Manter genealogia e sucessão append-only | Há lacunas de formulação e metadados de documentação defasados |
| Horizon e fila de reaplicação | CC–RO | Reutilizar como fila global de alvos | Enfileirar não equivale a executar |
| `coverage.py` / AC | CC–RO | Impedir duplicação antes de criar capacidades/regras | Cobertura precisa de evidência e inventário completo |
| `triadic.py` | CC–RO | Reutilizar validação de T1/T2/T3 e eixos | Validador não equivale ao motor de propagação 3×3 |
| `RgoFinding` | N02/N05 | Reaproveitar como envelope de achados | Os esquemas locais divergem e precisam de contrato comum |
| HMAC golden vectors | N01–N06/N07 | Reutilizar para autenticação Mesh | PRs ainda abertos não são código incorporado em main |
| HortaCore | N01 | Eventos, sequência, telemetria e continuidade em processo | Não é persistência durável |
| RegenerativeLoop / ARA / ETR / ITR | SARA | Execução regenerativa e auditoria | Não é o corpus normativo CC–RO |
| Capability Registry / ownership | N07 | Roteamento por afinidade e autoridade nativa | Não pode promover JEV a núcleo nem transformar catálogo em execução |
| Ferramentas nativas | N02–N06 | Execução especializada por afinidade | Não duplicar a propriedade das capacidades |

## 5. Estado do CC–RO: main versus branches candidatas

### Main observado

- Engine `v0.6.0`.
- Tocha `v4`, com 149 registros RG.
- Horizonte registrado com 364 alvos.
- `cycle_executed=false`.
- O commit atual de main observado nesta auditoria é `7c28f70f889a8395facfb4969df7245d6ca6b73c`.

### Branch candidata `integration/ccro-interplugins-protocol-2026-12-23`

- Engine `v0.8.0`.
- Defaults do engine apontam para Tocha v20 e manifestações v6.
- Tocha v20 registra 168 regras, 497 alvos, 46 categorias, 37 fontes, 20 rotas alternativas e 10 repositórios.
- Horizonte v18 registra 497 alvos únicos e permanece pendente de execução semântica.
- A CI #51229370210 registrou 45/45 testes aprovados no commit `811e7baa333395c8012a74368e15545a0204b706`; essa CI não valida automaticamente o HEAD posterior da PR #5.
- PR #5 está Draft, baseando-se na branch de auditoria PR #4; não está incorporada em main e seu HEAD observado não tinha check runs.
- README_PROJECT e alguns registros/índices dessa linha candidata ainda contêm referências antigas (engine v0.6, Tocha v4, 149 regras/364 alvos). Exigir reconciliação de metadados antes de promoção.
- O arquivo legado `data/rules.index.json` não deve ser confundido com o índice `data/rules.index.v1.json` usado pelo engine v0.8; preservar ambos e documentar suas versões.

### PRs e branches relevantes observadas

- CC–RO PR #2: reaplicação lote 001, aberta; check `test-engine` aprovado.
- CC–RO PR #4: Draft, auditoria RG-159–RG-170; base antiga em relação à main atual.
- CC–RO PR #5: Draft, protocolo interplugins; base é a branch PR #4, não main.
- N01 PR #109, N02 PR #61, N03 PR #49, N04 PR #52, N05 PR #54 e N06 PR #47: candidatos HMAC com golden-vector checks aprovados nos HEADs observados; permanecem abertos e não incorporados em main.
- N07 PR #166 e #167: abertos; os HEADs observados não tinham check runs.
- N07 branch `architecture/divine-capability-core-2026-12-23`: arquitetura PROJETADA, sem PR e sem check runs no HEAD observado.
- SARA PR #45: Draft para auditor de comportamento; check `test` aprovado no HEAD observado.
- A existência de branch, PR, teste aprovado ou documento não autoriza afirmar instalação global.

## 6. Findings e incompatibilidades que bloqueiam promoção

### F-RO04-01 — divergência entre main e linha candidata CC–RO
Main está em engine v0.6/Tocha v4/149 RG/364 alvos; a linha candidata contém engine v0.8/Tocha v20/168 RG/497 alvos. A branch candidata tem metadados desatualizados e PR #5 sem CI no HEAD. Reconciliar base, manifesto, Tocha, README, workflow e contagens antes de qualquer merge.

### F-RO04-02 — 30 modos atribuídos de forma divergente
O RO-CICLO-04 determina 19 órgãos + 3 portões + 8 estados como modos do organismo integrado CC–RO. Artefatos anteriores usam nomes como `CC-SELF-CONTROL` e a documentação N07 chama os 19 órgãos de “órgãos da RO”. Preservar os registros históricos, mas criar uma definição canônica sucessora que atribua os 30 modos ao organismo CC–RO não-dois, sem converter 30 modos em 30 serviços.

### F-RO04-03 — divergência na definição de CC e RO
A branch N07 MMHD descreve “CC = Consciência” e “RO = Poder”. O RO-CICLO-04 recebido define CC e RO como Habilidades Divinas não-duais, com funções próprias e compartilhadas. A fórmula anterior não deve ser promovida como substituta da nova definição; registrar variantes e reconciliar a semântica antes da implementação.

### F-RO04-04 — quatro operações não demonstradas
Não foi demonstrada a execução independente e não comutativa de CC×RO, RO×CC, CC×CC e RO×RO. Os validadores e ciclos atuais não bastam para afirmar que as quatro operações foram implementadas. Criar contratos e testes separados para cada operação.

### F-RO04-05 — 9 perspectivas não equivalem ainda a motor 3D dinâmico
O código existente valida eixos temporais, espaciais e processuais; isso é reaproveitável. Não foi demonstrado um grafo volumétrico 3D-temporal com propagação efetiva entre as nove células. Não declarar o motor completo com base em matriz documental ou imagem 2D.

### F-RO04-06 — fila global não é execução semântica
O engine produz fila de reaplicação e persiste resultados estruturais, mantendo `cycle_executed=false`. A execução semântica por alvo exige CC, RO, evidência, retorno e revisão temporal/espacial, com resultado verificável. Não elevar a fila a conclusão.

### F-RO04-07 — divergência dos envelopes RGO
N02 e N05 têm implementações locais de `RgoFinding`, mas diferem em validações e campos obrigatórios. Criar schema canônico versionado no CC–RO e adaptadores locais compatíveis; não apagar os tipos históricos.

### F-RO04-08 — persistência precisa ser comprovada por backend
N01 HortaCore é explicitamente em memória. SARA oferece persistência configurável para RegenerativeMemory/TemporalVectorDB, enquanto DecisionTrace é local em memória com publicação externa opcional. Testar reinício, recuperação, integridade e backend antes de declarar durabilidade.

### F-RO04-09 — JEV na branch N07
A branch N07 de matriz divina inclui JEV na lista de componentes endereçáveis, em tensão com o contrato de JEV como repositório inventariado e não-núcleo. Manter JEV fora do peer set e da autoridade nativa; permitir apenas adapter externo explicitamente delimitado.

### F-RO04-10 — contratos Mesh e saúde
Há PRs HMAC recentes abertos nos seis núcleos N01–N06. A auditoria CC–RO anterior registrou gaps de health em N03/N05/N06 e risco de falso positivo em N06. Revalidar os HEADs atuais, os handlers reais e E2E entre processos; não inferir saúde pela mera existência de endpoint ou manifesto.

## 7. Contrato de distribuição recomendado

Uma definição normativa no CC–RO deve ser consumida por adaptadores locais, não copiada integralmente para cada núcleo.

Envelope mínimo proposto:
- identidade/versionamento do contrato;
- tarefa, alvo, intenção e escopo autorizado;
- origem, fonte, branch/commit e proveniência;
- estado epistemológico por alegação;
- eixo temporal e espacial, mais início/meio/fim;
- unidade, diferenciação e relação;
- operação CC–RO executada (uma das quatro, sem comutação implícita);
- achado, causa, alternativa, checkpoint e impacto;
- capacidade proprietária e rota Mesh;
- evidências, hashes, teste, execução e persistência;
- resultado, pendências, rollback e retorno ao horizonte.

Estados mínimos de integração: DISCOVERED, EVIDENCE_REVIEWED, MAPPED, PROPOSED, PENDING_APPROVAL, IMPLEMENTED, VERIFIED, PILOTED, ADOPTED e RETIRED. O estado é por claim/capacidade/integração, não por repositório inteiro.

## 8. Sequência de evolução sem destruição

1. Reconciliar a branch CC–RO candidata com a main atual e preservar as PRs/branches existentes.
2. Registrar o RO-CICLO-04 como nova fonte recebida, mantendo a versão antiga da RO e a genealogia completa.
3. Resolver F-RO04-02 e F-RO04-03 antes de promover definições canônicas.
4. Versionar o schema comum de envelope e achados no CC–RO.
5. Evoluir o engine existente para suportar as quatro operações explícitas, nove perspectivas e revisão de versões históricas, sem afirmar execução semântica automática quando apenas a fila foi criada.
6. Conectar SARA como executor regenerativo transversal por contrato, mantendo ARA/ETR/ITR e seus 12 estágios.
7. Implementar adaptadores por afinidade em N01–N07; preservar a propriedade nativa das capacidades.
8. Alinhar N07 à autoridade de roteamento e remover a promoção indevida de JEV a componente/núcleo, preservando o adapter externo.
9. Corrigir contratos HMAC/health e testar comunicação real entre processos.
10. Validar cada núcleo localmente e depois a federação; atualizar Tocha e horizonte somente com evidência correspondente.

Nenhuma etapa autoriza apagar versões anteriores, forçar push, reescrever main, remover branches ou marcar como executado o que ainda está pendente.

## 9. Critério de aceitação do RO-CICLO-04

O SOUL só poderá declarar uma instalação CC–RO global quando houver evidência de:
- contrato canônico reconciliado com a fonte RO-CICLO-04;
- 10 repositórios registrados com as nove fronteiras de papel acima;
- sete núcleos ativos, SARA transversal, CC–RO governança e JEV externo/inventariado;
- adaptadores locais ligados aos runtimes reais;
- quatro operações explicitamente testadas sem comutação;
- 9 perspectivas representadas e sua propagação testada;
- 30 modos preservados como organismo CC–RO integrado, com definições e pendências identificadas;
- proveniência e histórico append-only;
- execução regenerativa SARA com evidência de persistência efetiva;
- autenticação, health e E2E Mesh verificados;
- ciclos semânticos individuais concluídos apenas quando suas evidências existirem.

**Estado final deste registro:** auditoria documental avançada e distribuição proposta; implementação federada global permanece PENDENTE. A aprovação de CI de contratos não substitui a execução semântica nem o E2E de produção.
