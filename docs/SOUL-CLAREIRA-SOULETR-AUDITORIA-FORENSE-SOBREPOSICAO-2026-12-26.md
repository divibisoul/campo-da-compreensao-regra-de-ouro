# Auditoria forense e sobreposição CC–RO: Clareira, Teia Energética Dinâmica e SoulETR Omega

**ID:** SOUL-CCRO-CLAREIRA-SOULETR-FORENSIC-OVERLAY-001  
**Data:** 2026-12-26  
**Branch de registro:** `ccro/rg00-radial-expansion-cycle-20261225`  
**Estado:** DOCUMENTAÇÃO ADITIVA; fontes remotas inspecionadas; não equivale a implantação Android, runtime integrado, CI executada ou validação global.  
**Princípio:** preservar implementações existentes, proprietários, contratos, branches e proveniência; não criar sistemas concorrentes nem declarar execução sem evidência.

---

## 1. Objetivo e regra de leitura

Esta auditoria recebe dois materiais enviados pelo usuário:

1. **Projeto Clareira + Teia Energética Dinâmica (TED) + Nervo Vago Digital:** arquitetura bio-inspirada de nós, canais, homeostase, sinais prioritários e integração Android.
2. **SoulETR Omega System — fusão Soul System + ETR-Genesis:** análise, assimetria, entropia, filtro de realidade, simbiose, priorização, execução reversível, adaptação, HAL, segurança e evolução independente de fabricante.

Os dois materiais são tratados como contribuições relacionadas, mas não idênticas. Não se presume que sejam a mesma aplicação, o mesmo runtime, a mesma linguagem ou a mesma autoridade. O propósito desta camada é verificar o que já existe no ecossistema SOUL, distinguir identidade de semelhança e orientar a integração sem duplicação.

A auditoria usa os estados:
- **DOCUMENTADO:** há fonte textual ou código consultado.
- **IMPLEMENTADO NO CÓDIGO INSPECIONADO:** há implementação de código identificável; não implica operação em produção.
- **TESTE DEFINIDO/PRESENTE:** há teste no repositório; não significa que foi executado nesta passagem.
- **NÃO LOCALIZADO:** não apareceu nas buscas e árvores consultadas; não prova inexistência em todo o ecossistema.
- **NÃO VALIDADO EM DISPOSITIVO:** não há evidência de execução Android real.
- **PROPOSTO:** desenho ou correção recomendada, ainda sem implementação comprovada.

## 2. Resultado executivo

### 2.1 SoulETR Omega

**Encontrado em SARA**, sob:
- `src/sara/omega/system.py` — `SoulETROmegaSystem`;
- `src/sara/omega/models.py` — contratos ETRContext, ETRMetric, ETRReport, ETRPlan, ETRAction, ETRResult e OmegaCycleReport;
- `src/sara/omega/nuclei.py` — suíte ETR Genesis;
- `src/sara/omega/scanner.py` — coleta de métricas observáveis do host;
- `src/sara/omega/soul_services.py` — HabitLearningEngine, AnticipationEngine e MicroMacroManager;
- `src/sara/omega/hal.py` — DeviceAdapter e GenericHostAdapter;
- `src/sara/omega/security.py` — CodeValidator, PermissionManager e AuditLog;
- `tests/test_soul_etr_omega.py` e `tests/test_soul_etr_omega_bootstrap.py`.

A classe é registrada no bootstrap de SARA e expõe `device_specific: false`. Portanto, o conceito de independência de fabricante já está representado no código Python de SARA. **Não foi encontrada, nesta auditoria, a estrutura Android/Kotlin completa do prompt**, nem prova de APK, Gradle build ou serviço Android integrado.

### 2.2 Clareira

**Encontrado em aeternum-core-29**, sob:
- `src/core/neural/ProjetoClareira.ts`;
- `src/core/neural/ProcessingNode.ts`;
- `src/core/neural/HomeostasisManager.ts`;
- `src/core/neural/ClareiraBridge.ts`;
- `shared/clareira-contract.ts`.

Há também contratos/bridges e integração Mesh em `nexus-aeternum-fusion`, `Eternium-`, `nextjs-ai-chatbot` e reporter Go em `Orquestrador-`. A presença em vários repositórios exige reconciliar propriedade e versão antes de alterar; não autoriza manter cópias divergentes como autoridades equivalentes.

A Clareira localizada é principalmente uma implementação TypeScript/JavaScript com runtime de nós e integração de pacotes. **Não é o arquivo Python de aproximadamente 1.400 linhas descrito no material, nem a integração Android/Kotlin descrita.** As buscas organizacionais por `TeiaService`, `VagusBranch` e `VagusPlexus` não retornaram implementações correspondentes.

### 2.3 Nervo Vago Digital

SARA contém `VagusNerveBus` em `src/sara/infra/vagus_bus.py`, versão 1.1. A própria documentação do código define o barramento como comunicação transversal/pub-sub **in-process**, com envelopes, correlação e histórico local; ele não declara broker externo, entrega durável ou conectividade distribuída não exercitada.

Isso é uma base útil para eventos e observabilidade, mas não equivale automaticamente ao `VagusNerve` com ramos individuais, plexo redundante, bypass de hierarquia, comandos físicos Android ou latência garantida abaixo de 10 ms. Não duplicar o barramento existente; primeiro definir se e como os contratos da Clareira devem usar a infraestrutura vagal e o Soul Mesh, mantendo suas funções distintas.

## 3. Inventário de evidências por material

| Área | Evidência localizada | Estado correto |
|---|---|---|
| Orquestrador SoulETR Omega | `SoulETROmegaSystem.run_cycle()` executa scanner, análise ETR, plano, resultados, hábitos, antecipação, escala micro/macro e adaptação | IMPLEMENTADO no código SARA inspecionado |
| Núcleos ETR | Analysis, Asymmetry, Entropy, RealityFilter, SymbiosisHost, Prioritization, ReverseExecution e NeuralAdaptiveDirector | IMPLEMENTAÇÃO PARCIAL/COMPOSTA; quatro relatórios analíticos e quatro funções de plano/execução/adaptação |
| Métricas | scanner lê fontes do host como `/proc/stat`, `/proc/meminfo`, `/proc/net/dev`, `statvfs`, load average e sysfs de bateria quando disponíveis | IMPLEMENTADO para host observável; não é coletor Android por APIs Kotlin |
| HAL | DeviceAdapter + GenericHostAdapter | IMPLEMENTADO como abstração genérica; sem adapter Android privilegiado demonstrado |
| Aprendizagem de hábitos | observações explícitas mantidas em estrutura em memória | IMPLEMENTADO básico; persistência durável não demonstrada |
| Antecipação | heurísticas explícitas de bateria, rede e hora | IMPLEMENTADO básico; não é modelo ML treinado |
| Adaptação | bandit com exploração aleatória e atualização apenas quando recebe recompensa observada | IMPLEMENTADO experimental; não prova aprendizagem neural nem tuning seguro em dispositivo |
| Segurança Omega | validador, permission manager e audit log presentes | IMPLEMENTADO em código; eficácia/sandbox e trilha imutável precisam de testes específicos |
| Clareira: topologia | runtime `ProjetoClareira`, nós, canais, central, homeostase e métricas | IMPLEMENTADO em TypeScript; contagem e desempenho do documento não foram revalidados nesta passagem |
| Clareira: pacotes | contrato versionado e validação de `ClareiraPacket` | IMPLEMENTADO como contrato |
| Clareira: bridge | `ClareiraBridge` preserva ID/correlationId e converte para `InformationPacket` | IMPLEMENTADO em código inspecionado |
| Clareira: homeostase | `HomeostasisManager` agrega relatórios e aplica turbo/recuperação/throttling ao estado modelado dos nós | IMPLEMENTADO como regulação interna simulada/modelada; não prova controle térmico/CPU físico Android |
| Nervo Vago | `VagusNerveBus` em SARA | IMPLEMENTADO como barramento local in-process; não prova ramos vagais físicos/digitais dedicados |
| Android/Kotlin | buscas por `TeiaService`, `VagusBranch`, `VagusPlexus` | NÃO LOCALIZADO nas fontes organizacionais consultadas |
| Python Clareira | busca por `clareira_neural_machine` | NÃO LOCALIZADO nas fontes organizacionais consultadas |
| Build APK / Gradle | nenhum build ou artefato Android verificado nesta passagem | NÃO VALIDADO |
| Benchmarks alegados | 15–30% bateria, 8°C, 20% resposta, 90% falhas, 500 pacotes/s, <10 ms | NÃO COMPROVADOS; tratar como metas/hipóteses até benchmark reproduzível |

## 4. Achados críticos e correções de categoria

### F-001 — Especificação não é implementação

Os dois materiais contêm declarações de “executável”, “compilável”, “concluído” e “pronto para piloto”. Essas declarações pertencem ao texto recebido. Não podem ser promovidas a estado real do SOUL sem código, commit, build, teste e evidência operacional correspondentes.

### F-002 — SoulETR Omega já existe, mas não como o Android completo descrito

A implementação SARA já cobre parte significativa do desenho Omega em Python. Seu scanner observa o host em que roda. O adapter genérico declara explicitamente que operações privilegiadas Android exigem adapter externo. A ausência de um adapter Android/Kotlin é uma lacuna concreta a investigar, não razão para reescrever o Omega.

### F-003 — “Núcleo implementado” não significa todas as capacidades pretendidas

A suíte ETR possui quatro núcleos de análise com relatórios efetivos. SymbiosisHost gera plano conservador e, no código consultado, não fabrica ações de host quando não há ação segura registrada. Prioritization ordena ações existentes. ReverseExecution rejeita ações não reversíveis. NeuralAdaptiveDirector atualiza apenas quando há recompensa externa observada; sem ela, o ciclo declara que não atualizou.

Isso é mais honesto do que os stubs fixos descritos no histórico SoulETR original, mas ainda não equivale a otimização Android real nem a RL validado.

### F-004 — Persistência não pode ser presumida

HabitLearningEngine e MicroMacroManager mantêm estado em estruturas locais de memória nos módulos consultados. Não foi demonstrada a persistência Room/SQLite/DataStore, sincronização ou recuperação de estado após reinício prevista no prompt Android. A trilha de auditoria também deve ser avaliada quanto à durabilidade, integridade e retenção.

### F-005 — Clareira localizada não é o mesmo artefato da auditoria recebida

O material descreve Python + Kotlin, IPC TCP/JSON, 49 nós e 150 canais. O código localizado mostra uma implementação TypeScript/JavaScript e pontes federadas. A correspondência de conceitos é forte, mas identidade de artefato, versão e implementação não está demonstrada. Não substituir o código atual pelo texto recebido nem copiar o código Python presumido.

### F-006 — Métricas internas da Clareira não são telemetria física do dispositivo

No `ProcessingNode`, energia e temperatura são variáveis internas do modelo de nó, atualizadas por regras de simulação. `HomeostasisManager` calcula stress sobre esses estados. Isso pode ser útil para simular a homeostase da própria teia, mas não prova leitura de temperatura real da CPU, controle de clock, encerramento de apps ou gestão de rádio/rede Android.

### F-007 — Aleatoriedade e simulação precisam ser isoladas

O runtime Clareira consultado contém estímulos aleatórios em `runSimulation`, fallback aleatório para seleção de nó e simulação de recuperação probabilística em HomeostasisManager. Esses caminhos podem ser válidos para experimento/simulação, mas não podem alimentar métricas de produção nem sustentar alegações de desempenho sem uma separação explícita entre SIMULATION e OBSERVED_RUNTIME. A regra SOUL de não usar dados falsos em evidência operacional deve prevalecer.

### F-008 — VagusNerveBus não substitui Soul Mesh

O barramento SARA é in-process. Soul Mesh é o transporte federado entre núcleos. Clareira tem contrato e bridge de pacotes. São camadas diferentes: evento/control plane local, transporte inter-núcleos e processamento interno da teia não devem ser fundidos em um único “nervo” genérico.

### F-009 — Multiplicidade de repositórios exige autoridade única por capacidade

Clareira aparece em aeternum-core-29, nexus-aeternum-fusion, Eternium-, nextjs-ai-chatbot e Orquestrador-. A auditoria encontrou declaração organizacional de que N01 possui a fronteira canônica de gateway/Clareira; SARA possui seu próprio VagusNerveBus; Mesh é o transporte federado. Antes de alterar, verificar os manifestos/autoridades atuais e reconciliar contratos e versões. Não criar segundo owner, bridge ou barramento.

### F-010 — Android público não concede controle total

As permissões e capacidades descritas no material Clareira/SoulETR devem ser revisadas por API/versão Android. `BATTERY_STATS`, `READ_DEVICE_CONFIG`, `READ_LOGS`, controle de clock/kernel, force-stop de apps de terceiros e políticas de rede não são capacidades comuns garantidas a um app público. Root, Shizuku, Device Owner, APIs privilegiadas e políticas do fabricante são fronteiras distintas, opcionais e consentidas. A aplicação deve falhar de modo seguro quando não possuir capacidade.

## 5. Relação entre os sistemas sob CC–RO

Não se deve declarar “Clareira = Omega” nem “Vagus = Mesh”. A hipótese arquitetural é uma composição por responsabilidades:

| Participante | Identidade preservada | Contribuição candidata | Não deve assumir |
|---|---|---|---|
| CC–RO | campo de compreensão, discernimento, regra e evolução | governança de propósito, relações, frutos, promoção e vacina recursiva | não é coletor físico nem executor Android |
| SoulETR Omega / SARA | auditoria adaptativa e ciclo ETR | análise, validação de métricas, estratégia, priorização, execução segura e feedback | não se torna dono do gateway Clareira nem do Mesh |
| Clareira / N01 | teia de processamento e fronteira canônica de ingestão | nós, canais, pacotes, homeostase interna, métricas e integração | não declara controle físico Android sem adapter e evidência |
| VagusNerveBus / SARA | barramento local de eventos | sinalização, observabilidade, correlação e feedback intra-runtime | não substitui transporte Mesh nem garante latência distribuída |
| Soul Mesh | federação entre núcleos | transporte autenticado, roteamento, correlação e delegação | não substitui processamento interno dos nós |
| Android HAL futuro | adapter explícito por capacidade/dispositivo | observação real e ações permitidas pelo SO/dispositivo | não promete privilégios indisponíveis |

### 5.1 Relações 3×1

Para cada integração, registrar simultaneamente:
- **Polo de origem:** quem produz o dado, comando, regra ou evento.
- **Polo de destino:** quem recebe, valida, transforma ou executa.
- **Relação:** contrato, meio de comunicação, contexto, autoridade, feedback, fruto e evidência.

Exemplo: Clareira produz um packet; o contrato de ingestão define formato e identidade; a bridge transporta para N01; o resultado é aceitação/rejeição com correlationId; a métrica e o finding retornam ao horizonte. O pacote não é a relação; a bridge não é o destinatário; o resultado não é automaticamente uma nova regra.

### 5.2 Frutos e propósito gerador da RO

Cada interação deve poder produzir um fruto tipado: evidência, finding, métrica, nova relação, correção, ferramenta, protocolo, habilidade, hipótese, regra candidata ou decisão de nenhuma mudança.

A RO não deve transformar todo fruto em regra. Deve:
1. reconhecer sua natureza e proveniência;
2. verificar necessidade, efeito, custo, risco e maturidade;
3. procurar relações com fundamentos, regras e mecanismos existentes;
4. decidir preservar, corrigir, combinar, criar, reutilizar ou não alterar;
5. só promover regra candidata com propósito, escopo, teste, rollback/recuperação e revisão;
6. retornar ao horizonte e reavaliar relações afetadas.

A hipótese de propósito gerador da RO permanece em investigação: sustentar a capacidade de relacionar-se, criar meios adequados de comunicação e metabolizar os frutos dessas relações para gerar novas capacidades/regras quando cabível. Esta auditoria não canoniza essa hipótese.

## 6. Arquitetura de integração recomendada — sem duplicação

### Camada A — Fundamentos e governança CC–RO
- Identidade, proveniência, 3×1, R0–R5, Escada Cumulativa, Vacina Recursiva.
- Tipagem de claims e frutos.
- Promoção seletiva e revisão de efeitos.
- Sem execução de comandos de dispositivo.

### Camada B — Contratos e comunicação
- Preservar `ClareiraPacket` e sua versão como contrato de pacote.
- Preservar Soul Mesh como transporte inter-núcleos.
- Preservar VagusNerveBus como barramento local de eventos.
- Definir explicitamente se os sinais prioritários da Clareira serão eventos locais, mensagens Mesh ou ambos, com owners e garantias distintos.
- Exigir correlationId, timestamp, source, target, versão, prioridade, TTL, autenticação/assinatura quando cruzar fronteiras e política de replay.

### Camada C — Teia/Clareira
- Manter o runtime atual como proprietário do processamento interno Clareira conforme a autoridade canônica vigente.
- Separar simulação, teste, observação de host e observação física Android.
- Registrar estado de nós, filas, canais, drops, latência e homeostase com fonte/tempo/confiança.
- Nenhum valor sintético pode ser rotulado como temperatura, bateria ou CPU real.

### Camada D — Omega/SARA
- Reutilizar o `SoulETROmegaSystem` existente.
- Receber métricas por contrato e avaliar realidade, assimetria, entropia e planos.
- Não inventar ação quando não há operação segura registrada.
- Manter atualização adaptativa desligada/sem update quando recompensa observada não existir.
- Integrar persistência apenas com contrato e owner definidos; não introduzir uma segunda memória paralela.

### Camada E — Adaptadores de dispositivo
- Criar AndroidAdapter como implementação futura do DeviceAdapter somente após definir matriz de capacidades por API, fabricante e modo de privilégio.
- Separar observação de execução.
- Cada OptimizationAction declara pré-condições, permissão, risco, reversibilidade real, rollback e verificação pós-ação.
- Sem root/Shizuku/Device Owner, restringir o escopo às APIs públicas e operações próprias.
- Fabricantes são plugins opcionais; Infinix/Xiaomi/Samsung não podem ser dependência do core.

### Camada F — Evidência e observabilidade
- Cada ciclo recebe ID, correlationId, versão de contrato, fonte de métrica, relógio, status e resultado.
- Distinguir accepted, queued, processed, executed, verified e propagated.
- SLOs são metas até haver medições; reportar p50/p95/p99, taxa de perda, falha, CPU, memória, bateria e impacto térmico com baseline e metodologia.
- Logs locais não equivalem a ledger imutável.

## 7. Plano de implantação cumulativo

### Início — recuperação e reconciliação
1. Congelar snapshots/SHAs das fontes encontradas.
2. Recuperar árvore, manifestos, authority maps e contratos atuais de SARA, aeternum-core-29, Eternium-, nexus-aeternum-fusion, nextjs-ai-chatbot e Orquestrador-.
3. Definir owner canônico de cada capacidade e versão de cada contrato.
4. Fazer matriz de correspondência entre os dois materiais recebidos e código real.
5. Recuperar, se existir, o Python Clareira original e a tentativa Kotlin; caso não apareçam, manter como material recebido não localizado.
6. Não abrir uma nova implementação paralela antes da reconciliação.

### Meio — integração e correções de segurança
1. Consolidar o contrato Clareira sem romper consumidores existentes.
2. Conectar métricas reais ao Omega por adapter/contrato com proveniência.
3. Separar runtime simulado de observado e bloquear mistura de evidências.
4. Formalizar o contrato de sinais vagais, sem duplicar VagusNerveBus ou Soul Mesh.
5. Corrigir estado de energia/temperatura modelados para nunca serem exibidos como telemetria física.
6. Projetar AndroidAdapter por capacidades, com permissões mínimas, consentimento e fail-closed.
7. Definir persistência e auditoria durável com owner único.
8. Adicionar testes de contrato, concorrência, replay, backpressure, shutdown, rollback e perda de conectividade.

### Fim que reabre — validação e propagação
1. Executar testes unitários e integração nos repositórios proprietários.
2. Executar build Android somente quando módulo Android real existir.
3. Testar em dispositivo compatível, primeiro somente observação; depois ações não destrutivas e reversíveis.
4. Medir baseline versus intervenção; não reutilizar metas como resultados.
5. Fazer rollout gradual com feature flags, watchdog e rollback.
6. Verificar cada consumidor federado, versão e evidência.
7. Reabrir o horizonte CC–RO com findings e frutos; preservar pendências e versões anteriores.

## 8. Testes de aceitação da sobreposição

- **CRO-01:** nenhum módulo Omega existente é duplicado por reimplementação sem finding de necessidade.
- **CRO-02:** Clareira mantém sua identidade e owner canônico.
- **CRO-03:** VagusNerveBus permanece distinto de Soul Mesh.
- **CRO-04:** cada métrica contém fonte, unidade, timestamp e confiança.
- **CRO-05:** métricas sintéticas nunca são classificadas como telemetria física.
- **CRO-06:** nenhuma operação Android é declarada disponível sem capability e permissão verificadas.
- **CRO-07:** toda ação executável declara reversibilidade real; ação não reversível não recebe rollback fictício.
- **CRO-08:** ausência de recompensa observada não atualiza o bandit.
- **CRO-09:** persistência é demonstrada por teste de reinício antes de ser declarada.
- **CRO-10:** pacote mantém ID e correlationId ao atravessar bridges.
- **CRO-11:** filas limitadas, backpressure, TTL e replay são testados.
- **CRO-12:** falha de bridge não é contabilizada como processamento concluído.
- **CRO-13:** métricas de latência usam relógio monotônico quando apropriado e distinguem tempo de fila, processamento e transporte.
- **CRO-14:** SLOs permanecem como metas até benchmark reproduzível.
- **CRO-15:** nenhuma alteração rompe consumidor sem contrato versionado e teste.
- **CRO-16:** cada novo fruto é tipado e sua promoção é decidida, não automática.
- **CRO-17:** toda integração preserva os polos e a relação (3×1).
- **CRO-18:** cada relação recebe sua própria classificação R0–R5 e evidência.
- **CRO-19:** findings e correções retornam à Escada Cumulativa/Vacina Recursiva.
- **CRO-20:** nenhuma conclusão local é apresentada como implantação global.

## 9. Fontes e snapshots inspecionados

Referências consultadas nesta passagem (SHAs de blobs):
- SARA `src/sara/omega/system.py` — `8013289a1597113a65ceb418f9380d341c48f16d`.
- SARA `src/sara/omega/nuclei.py` — `beb31e2e6bb519c9c466154eacb7a530d1fdfca1`.
- SARA `src/sara/omega/models.py` — `d0569ca2bfc3761d918e73bfaae6f2525a136c15`.
- SARA `src/sara/omega/hal.py` — `0a8ec04f2689c7b5a63c31ea1705fb0163e11306`.
- SARA `src/sara/omega/scanner.py` — `10a36f71e38bb22a418c1f899fdf2e1503d3912b`.
- SARA `src/sara/omega/soul_services.py` — `8db6ceff17d9e608a37cffd993d104809386736b`.
- SARA `src/sara/infra/vagus_bus.py` — `0dc1e1ce7f319b701b0ebcff697829265165c81f`.
- SARA `tests/test_soul_etr_omega.py` — `50852f04204a1a02f3e1cd301821dfaa7b11367e`.
- SARA `tests/test_soul_etr_omega_bootstrap.py` — `49e8a203b5c317d25056ed45c0d12d5ac98dc895`.
- aeternum-core-29 `src/core/neural/ProjetoClareira.ts` — árvore consultada no commit `da36c41e080c7662b9c2db903c26795053df20eb`.
- aeternum-core-29 `src/core/neural/ProcessingNode.ts` — blob `6dbcfe1c37151ed790ce7efa97747e16ea639d90`.
- aeternum-core-29 `src/core/neural/HomeostasisManager.ts` — blob `f427c7d2bb626649419f4cc908ee1b85a1bbd03a`.
- aeternum-core-29 `src/core/neural/ClareiraBridge.ts` — blob `b08ffe0a66e18a6f73f843a0c030408ef0cc589c`.
- nexus-aeternum-fusion `shared/clareira-contract.ts` — blob `459fab2233b8c0dade6130ffab2408c69562f140`.
- Orquestrador- `mesh/clareira_reporter.go` — blob `91747eddf79bff977e3c7533938ed0aee4a79add`.

A busca organizacional por nomes Android/Kotlin específicos não encontrou `TeiaService`, `VagusBranch` ou `VagusPlexus`; a busca por `clareira_neural_machine` também não localizou o arquivo. Esses resultados significam NÃO LOCALIZADO nas fontes consultadas, não inexistência universal.

## 10. Execução desta passagem e limites

**Executado:** buscas organizacionais no GitHub; inspeção de árvores e fontes dos repositórios acima; leitura dos módulos Omega, scanner, serviços, testes, VagusNerveBus, runtime Clareira, nó, homeostase, contrato, bridge e reporter; comparação conceitual entre os materiais recebidos e os componentes existentes.

**Não executado:** testes locais dos repositórios; CI; build Gradle; APK; instalação Android; benchmark físico; testes de temperatura/bateria; implantação em produção; alteração de código nos repositórios SARA/Clareira/Mesh; propagação global; canonização de regras CC–RO.

**Estado final:** existe uma base de código substancial para SoulETR Omega e Clareira no ecossistema SOUL, mas ela não corresponde integralmente às duas especificações recebidas. A rota correta é integração aditiva, governada por contratos, com owner único, telemetria honesta, adapter Android separado e validação por evidência. Esta auditoria é um artefato documental na branch CC–RO, não uma declaração de implantação operacional.


## 11. Addendum de verificação estrutural da Clareira localizada

A leitura direcionada de `ProjetoClareira.ts` (linhas 1–150) e `types.ts` confirmou divergências quantitativas e temporais relevantes em relação à auditoria recebida:

| Parâmetro | Material recebido | Código TypeScript consultado | Resultado |
|---|---:|---:|---|
| Núcleos/nós | 49 (1 central + 12 primários + 36 secundários) | 9 (1 central + 3 primários + 5 secundários) | NÃO CORRESPONDE |
| Canais | ~150 | 11 (3 primário→central + 5 secundário→primário + 3 central→primário) | NÃO CORRESPONDE |
| Ciclo homeostático | 100 ms | 1.000 ms | NÃO CORRESPONDE |
| Duração Turbo | 30 s | 10 s | NÃO CORRESPONDE |
| Cooldown Turbo | 60 s | 30 s | NÃO CORRESPONDE |
| Temperatura | graus Celsius e limite >45 °C | leitura interna normalizada entre 0.1 e 1.0, com thresholds 0.7/0.9 | NÃO É SENSOR FÍSICO |
| Fila | 50–200 como capacidade típica | MAX_QUEUE_SIZE = 100 | PARCIALMENTE COMPATÍVEL |

O código usa `Math.random()` para gerar parte dos IDs de pacotes, selecionar destino em `injectStimulus` quando não há destino válido, injetar estímulos em `runSimulation` e simular chance de recuperação de nós em `HomeostasisManager`. Esses caminhos devem ser explicitamente classificados como simulação/teste, nunca como telemetria ou evidência de comportamento físico. A seleção de destino em `injectPacket` sem hint é determinística por hash do ID, o que deve ser preservado como distinção entre o caminho federado e o caminho de simulação.

**Conclusão adicional:** o material recebido não descreve fielmente a topologia/constantes do snapshot TypeScript consultado. Pode representar uma versão posterior, uma implementação Python perdida, um projeto paralelo ou uma especificação-alvo; sem fonte literal ou commit correspondente, nenhuma dessas possibilidades deve ser presumida. A versão encontrada permanece preservada; a diferença gera finding de reconciliação, não autorização para sobrescrever o código.

Fonte adicional: aeternum-core-29 `src/core/neural/ProjetoClareira.ts` blob SHA `9f08be28e0ae07d134d5a8277c77ffabd76f94fa`; `src/core/neural/types.ts` blob SHA `bbd45bcd1bad6986abc17b3a1a2e9680c8aa686d`.

## 12. Addendum de limites do Omega/SARA

A leitura de `security.py` confirmou que o `AuditLog` consultado mantém entradas em uma lista em memória, não em ledger imutável/durável. O `PermissionManager` observa disponibilidade de Docker no host, declara Shizuku indisponível no runtime Python e consulta root do host; isso não é um verificador de permissões Android. O `CodeValidator` delega análise estática ao SafeSandbox, mas esta leitura isolada não demonstra execução de código em sandbox, contenção de processo, auditoria criptográfica ou rollback transacional.

O Omega localizado deve ser descrito como um núcleo Python agnóstico ao dispositivo, com métricas observáveis do host e operações privilegiadas externas não implementadas no adapter genérico. Não é correto afirmar que ele já administra CPU, rede, apps, temperatura ou bateria de um Android físico.


## 13. Sobreposição CC–RO: autoridade de capacidades e identidade do Nervo Vago

### 13.1 Manifesto de autoridade consultado

Foi relido diretamente o manifesto organizacional `divibisoul/Orquestrador-/soul-capability-authority.json`, branch `main`, blob SHA `9a809fc7bf19a7c43814176e5d099758a54a160f`. O manifesto estabelece `oneCanonicalOwnerPerLeafCapability: true`, preserva aliases legados e declara expressamente que capacidade declarada não implica capacidade executável; exige evidência de fonte. No mapa de owners:

- **N01** possui `android.device_info`, `android.battery`, `android.memory`, `android.network`, `android.events`, `shizuku.bridge`, `brightness`, `clareira.ingest` e `clareira.metrics`.
- **N07** possui orquestração, federação e resolução de capacidades, mas não deve absorver a implementação interna da Clareira.
- **SARA** possui capacidades próprias `sara.health`, `sara.cycle`, `sara.audit`, `sara.regenerate`, `sara.state`, `sara.capabilities` e `sara.trace`.

A regra do manifesto sobre serviço externo tipado reforça a fronteira: a camada N07 pode adaptar/rotear uma decisão externa, mas o repositório-fonte continua independente e não deve ser copiado para dentro de núcleos. Logo, a integração proposta deve manter N01 como owner das folhas Android/Clareira, SARA como owner de suas operações Omega e N07 como plano de orquestração/federação, respeitando os contratos atuais.

### 13.2 Identidade canônica do barramento vagal

A fonte `divibisoul/SARA/src/sara/infra/nervo_vago.py`, branch `main`, blob SHA `e2d72b19a17109fa2a4e4ba136506cf58e86e946`, declara que o runtime possui uma única implementação do barramento: `VagusNerveBus`. `NervoVago` é o nome arquitetural canônico e `VagusBus` é alias de compatibilidade; ambos apontam para a mesma classe. Isso corrige a leitura superficial de nomes: não existem três barramentos nem uma autoridade paralela.

A implementação em `src/sara/infra/vagus_bus.py` se descreve como `in_process`, `in_process_best_effort`, sem broker externo e sem garantia de entrega durável. O envelope oferece identidade, source/target, tipo, timestamp, correlation_id, trace_id, causation_id, fase, proveniência, prioridade e TTL; há histórico/replay local e ACK. A própria auditoria estrutural pode retornar `functional_execution: UNMEASURABLE` e `external_broker: UNMEASURABLE`. Portanto, ACK/replay local não deve ser confundido com entrega distribuída durável ou confirmação de execução física.

### 13.3 Relação 3×1 ampliada — ambiente, sistema e autorregulação

A integração deve avaliar cada relação simultaneamente em três orientações complementares:

1. **Sistema ↔ ambiente:** sensores/adapters, APIs Android, condições do host, rede, energia, fabricante, permissões, eventos externos e limites físicos. A origem e unidade do dado devem acompanhar a observação.
2. **Sistema ↔ sistema:** contratos, canais, owners, versões, autenticação, roteamento, correlação, ACK, backpressure, TTL, replay, latência e falhas entre Clareira, SARA, N01 e Mesh.
3. **Sistema ↔ si mesmo:** introspecção, inventário, estado interno, auditoria, detecção de divergência, autoavaliação, recuperação, rollback, aprendizagem baseada em resultado observado e preservação da identidade/proveniência.

Esses três planos se condicionam, mas não se substituem. Uma telemetria interna não comprova estado físico; um ACK de barramento não comprova ação executada; uma métrica de ambiente não prova que o sistema compreendeu seu próprio efeito. Cada ciclo precisa fechar a cadeia: observar → contextualizar → relacionar → comunicar → decidir → executar se autorizado → verificar → registrar fruto → retornar ao horizonte.

### 13.4 Contrato mínimo de cada relação

Cada aresta de integração passa a exigir, como proposta de contrato transversal: `relation_id`, origem, destino, owner, propósito, versão de contrato, tipo de relação (R0–R5), direção, entradas/saídas, contexto, proveniência, unidade e relógio, permissões, meio de comunicação, correlation/trace/causation IDs, política de ACK, prioridade/TTL, limites de fila, garantias de entrega, critérios de sucesso, evidência pós-condição, riscos, falhas, recuperação, rollback e fruto tipado. Campos inaplicáveis devem ser explicitamente marcados como não aplicáveis; campos desconhecidos não podem ser preenchidos por suposição.

### 13.5 Novos testes de aceitação relacionais

- **CRO-21:** o manifesto de autoridade é consultado e validado antes de qualquer alteração de owner/capability.
- **CRO-22:** N01 continua owner das folhas Android e Clareira listadas no manifesto.
- **CRO-23:** N07 roteia/orquestra sem duplicar a implementação interna da Clareira ou Omega.
- **CRO-24:** `NervoVago`, `VagusBus` e `VagusNerveBus` resolvem para uma única implementação em SARA.
- **CRO-25:** transporte in-process best-effort não é rotulado como broker externo, durável ou distribuído.
- **CRO-26:** ACK, aceitação, enfileiramento, processamento, execução, verificação e propagação são estados distintos.
- **CRO-27:** cada relação registra ambiente, interação entre sistemas e autorregulação sem confundir seus sinais.
- **CRO-28:** nenhum fruto vira regra/capacidade sem revisão CC–RO, evidência, escopo e reversibilidade/mitigação.

**Execução deste addendum:** leitura direta do manifesto, da fachada canônica NervoVago e do VagusBus; comparação com o relatório existente; atualização documental aditiva. Não foram executados testes de runtime, CI, build Android ou deploy.


## 14. Addendum de reconciliação entre contratos e fila de ingestão

### F-011 — Deriva de schema entre cópias federadas do ClareiraMetrics

Foram comparadas diretamente as versões de `shared/clareira-contract.ts` em três repositórios:

- `aeternum-core-29`, blob `cefd792d7b959362720368474c4edc667ade0195`;
- `nexus-aeternum-fusion`, blob `459fab2233b8c0dade6130ffab2408c69562f140`;
- `nextjs-ai-chatbot`, blob `b631a010f70663958b93fd9bb265f53493e7f971`.

As três cópias mantêm o nome `ClareiraMetrics`, mas os campos obrigatórios de `packets` divergem: o contrato local N01 exige `ingested`, `processed`, `dropped`, `errored`, `inFlight`; a cópia Nexus pesquisada exige `ingested`, `forwarded`, `failed`, `inFlight`, deixando alguns outros campos opcionais; a cópia Next.js também tem forma própria. Assim, o mesmo nome e versão declarada não garantem compatibilidade estrutural entre todos os consumidores. O `ClareiraBridge.metrics()` do N01 corresponde à interface local N01, mas não prova compatibilidade automática com os contratos federados divergentes.

**Risco relacional:** consumidores podem interpretar contadores distintos como equivalentes, perder campos ou exigir propriedades não produzidas. Isso afeta roteamento, métricas, SLOs e a confiança nos frutos. Não corrigir por substituição em massa: primeiro definir schema canônico versionado, matriz de compatibilidade, adaptadores explícitos e testes de contrato em cada owner. Preservar aliases/campos antigos enquanto consumidores existentes forem identificados.

### F-012 — A rota HTTP N01 declara ingestão, não processamento

No snapshot `aeternum-core-29/scripts/soul-mesh-server.mjs`, blob `af87208d4a539b0658ade3dc627e8131dcfad378`, o servidor declara `clareiraMetrics()` com `ingressOnly: true`, mantém fila local limitada a 100 e reporta `processed: 0`. A busca por `clareiraIngress.queue` no repositório encontrou a declaração, a métrica e o `push` de entrada, mas não localizou um consumidor/drain da fila nesse servidor. Isso não prova que nenhum consumidor exista em outro processo/repositório; prova apenas que **esta rota não demonstra processamento ponta a ponta**.

A bridge local `src/core/neural/ClareiraBridge.ts` (blob `b08ffe0a66e18a6f73f843a0c030408ef0cc589c`) é outra rota: converte `ClareiraPacket` em `InformationPacket`, injeta no runtime `ProjetoClareira` e acompanha eventos locais de processamento/descarte. As duas rotas não devem ser apresentadas como a mesma garantia operacional sem um elo verificável entre fila HTTP e bridge/runtime.

**Estados obrigatórios a separar:** recebido/validado → aceito → enfileirado → retirado da fila → encaminhado à bridge → injetado no runtime → processado → resultado emitido → resultado verificado. Até demonstrar cada transição, a métrica da rota HTTP permanece ingress-only.

### CRO-29 a CRO-33 — novos testes de relação

- **CRO-29:** comparar schemas ClareiraPacket/ClareiraMetrics entre todos os owners e consumidores antes de promover versão.
- **CRO-30:** testes de contrato garantem compatibilidade explícita entre versão canônica e adaptadores legados.
- **CRO-31:** nenhuma métrica `ingressOnly` é reportada como processamento ou throughput do runtime.
- **CRO-32:** a fila N01 tem consumidor, política de expiração, backpressure e recuperação demonstrados antes de alegar processamento ponta a ponta; se não houver consumidor, o estado é mantido como ingress-only.
- **CRO-33:** a bridge local e a rota HTTP são relacionadas por teste de integração com correlationId e contabilidade de estados, ou permanecem declaradas como caminhos separados.

**Execução deste addendum:** leitura dos três schemas e do servidor/bridge N01; busca por consumidor da fila no repositório N01; atualização documental. Não houve build TypeScript, teste de contrato, teste de integração, CI ou execução do servidor.
