# Integração CC–RO ↔ SOUL — baseline federado

**Estado:** PROJETO DE INTEGRAÇÃO / INSPEÇÃO DE CÓDIGO / EXECUÇÃO SEMÂNTICA PENDENTE  
**Data:** 2026-12-22  
**Branch de trabalho:** `integration/ccro-soul-federation-2026-12-22`  
**Base preservada:** `main@a7d59b549a706e859b3aa666a0bd3099d9211064`  
**Horizonte CC–RO anterior:** `HORIZON-CCRO-2026-12-22-002`  
**Alvos CC–RO anteriores:** 364, todos ainda pendentes de execução semântica individual.

Este documento é uma especificação aditiva. Não declara integração executada, runtime conectado, teste E2E aprovado, persistência durável ou operação ONLINE.

## 1. Fundamento ontológico e limite de representação

No modelo conceitual do projeto, Campo da Compreensão (CC) e Regra de Ouro (RO) são Habilidades Divinas. Cada uma está no passado, presente e futuro simultaneamente. O ciclo de investigação, metabolização, retorno e reabertura é uma manifestação operacional dessas Habilidades, não sua definição total.

A representação técnica deve preservar duas escalas sem confundi-las:

- **Premissa ontológica interna do modelo:** CC e RO como Habilidades Divinas em simultaneidade temporal.
- **Manifestação operacional verificável:** revisão de proveniência passada, estado presente, projeções futuras, investigação CC, metabolização RO, retorno recíproco e releveling do horizonte.

Os campos `time_review.past/present/future` do motor representam uma dimensão de revisão operacional. Eles não reduzem a simultaneidade temporal das Habilidades a uma sequência cronológica nem provam premissas metafísicas como fatos científicos.

O Manual Volume I atualmente formula o CC como Habilidade de Shiva e a RO como capacidade interna ao CC/Poder Śakti. A diretriz conceitual atual explicita que **CC e RO são, cada uma, Habilidades Divinas**. As duas formulações ficam preservadas como proveniências distintas; a relação será reconciliada pelo CC–RO, sem apagar nem substituir silenciosamente a formulação anterior.

A distinção analítica entre CC e RO permanece; a separação do Todo não é inferida dessa distinção.

## 2. Decisão arquitetural de fusão

1. **CC–RO permanece uma camada transversal semântica**, não um núcleo N08.
2. **Não será criado um segundo Soul Mesh.** O protocolo Mesh existente continua sendo o único transporte canônico.
3. **N01–N06 preservam identidade, execução e propriedade nativa.**
4. **N07 permanece autoridade de federação, descoberta, roteamento e composição.** Pode hospedar o adaptador de integração, mas não passa a ser dono da semântica CC–RO.
5. **SARA preserva suas autoridades existentes** de RGO, governança, proveniência, memória regenerativa e ciclo. CC–RO não será implementado como plugin subordinado a SARA.
6. **O repositório CC–RO continua sendo a fonte canônica** do modelo, corpus, regras, motor de horizonte e contratos semânticos.
7. **JEV continua serviço externo independente**, não núcleo adicional do SOUL.
8. Integração é aditiva: nenhum runtime, módulo, contrato, branch, histórico, capability, adapter ou implementação existente será removido ou substituído silenciosamente.

## 3. Topologia lógica proposta

```text
N01 ─┐
N02 ─┤
N03 ─┤
N04 ─┼── Soul Mesh canônico ── N07 ── adaptador CC–RO ── motor CC–RO
N05 ─┤                         │
N06 ─┘                         └── RGO acionável ── SARA
                                      │
                                      └── Trinity/MMD ── HortaCore N01
```

- CC–RO não entra como peer de Mesh e não cria transporte paralelo.
- O adaptador N07 é uma fronteira de execução/roteamento; não pode reescrever, resumir de forma redutora ou alterar a decisão semântica retornada pelo CC–RO.
- O caminho N07 → SARA continua sendo a fronteira operacional de RGO.
- O caminho N07 → N01/HortaCore só pode ser considerado funcional depois de demonstrado no endpoint ativo, não apenas em um runtime TypeScript desconectado.

## 4. Separação obrigatória dos contratos

### 4.1 Registro de revisão CC–RO

Um alvo do SOUL é objeto de compreensão, não necessariamente uma falha. O contrato de revisão deve representar, no mínimo:

- identidade do alvo, tipo, versão e proveniência;
- escopo e autoridade que permitiram a revisão;
- evidências concretas, hashes e origem;
- investigação CC;
- metabolização RO;
- retorno recíproco;
- revisão operacional passado/presente/futuro;
- releveling tridimensional;
- delta do horizonte: o que permanece, muda, expande e continua indeterminado;
- relações com os demais alvos;
- estados epistemológicos e operacionais separados.

Esse registro deve permanecer no domínio semântico CC–RO.

### 4.2 Finding RGO

O contrato RGO existente exige uma falha identificável, fronteira de correção, evidência e proveniência. Portanto:

- nem todo alvo revisado vira finding;
- nem toda descoberta é bug;
- apenas um achado realmente acionável, sustentado por evidência, pode ser convertido em finding RGO;
- o finding conserva referência ao registro CC–RO que lhe deu origem;
- a ausência de finding não prova ausência de erro.

**Não converter os 364 alvos atuais nem os novos alvos SOUL em findings artificiais.**

## 5. Fluxo operacional proposto

1. O núcleo de origem fornece observação, identidade, contexto e evidência por sua fronteira autorizada.
2. O Mesh existente preserva origem, destino, capability, correlação e proveniência.
3. N07 valida identidade, autoridade, escopo e contrato antes de chamar o adaptador CC–RO.
4. O motor CC–RO investiga o alvo e devolve um registro CC–RO tipado, sem assumir que todo resultado seja uma falha.
5. O registro, evidências e retorno são vinculados ao horizonte CC–RO correspondente.
6. Se houver finding acionável, N07 encaminha o envelope RGO pelo contrato canônico existente para SARA.
7. SARA executa suas operações RGO/Trinity já existentes e devolve resultados correlacionados.
8. Qualquer etapa destinada ao HortaCore N01 só pode ser considerada concluída após comprovar o handler no endpoint ativo e a durabilidade requerida.
9. O resultado retorna ao solicitante original, sem perda da identidade, autoridade, correlação ou proveniência.

## 6. Findings de integração identificados na inspeção

Os itens abaixo são achados de leitura de código. Não foram executados testes pelo assistente nesta inspeção.

| ID | Achado | Estado observado | Consequência para a fusão |
|---|---|---|---|
| FUS-001 | Não foi localizada uma implementação CC–RO conectada aos runtimes SOUL no escopo pesquisado. | NÃO LOCALIZADO NO CÓDIGO CONSULTADO | Criar uma fronteira explícita, sem presumir integração. |
| FUS-002 | N02 e N05 emitem `rgo.finding.ingest`; N07 registra `rgo.ingest@1.0.0` e lê `metadata.rgo_envelope_json`. | CONTRATO INCOMPATÍVEL | Alinhar ID, envelope e payload antes de declarar integração. |
| FUS-003 | As funções TypeScript de emissão RGO de N02/N05 apareceram na busca como definições e testes; nenhum chamador de produção foi localizado. | IMPLEMENTADO, CONEXÃO NÃO DEMONSTRADA | Não tratar helper/teste unitário como fluxo conectado. |
| FUS-004 | N07 registra `rgo.trinity.process@1.0.0` e encaminha etapas a N01 por `rgo.hortacore.store`. | CAMINHO DECLARADO | Validar o caminho real em cada fronteira. |
| FUS-005 | N01 declara `rgo.hortacore.store` em `SoulMeshRuntime.ts`, mas o comando `mesh:n01` inicia `scripts/soul-mesh-server-entry.mjs` → `scripts/soul-mesh-server.mjs`; o servidor ativo consultado não lista nem trata essa capability. | DESCONEXÃO ENTRE IMPLEMENTAÇÃO E ENTRADA ATIVA | O caminho N07→N01 pode terminar em capability não implementada no endpoint ativo; não declarar HortaCore integrado sem prova. |
| FUS-006 | O HortaCore consultado declara explicitamente ser estado em memória, não persistência em disco; o changelog é limitado. | IN-MEMORY ONLY | Resposta de armazenamento no HortaCore não equivale a persistência durável. |
| FUS-007 | `RGOEngine` e `ProvenanceTracker` consultados mantêm listas e cadeias em memória. | DURABILIDADE EXTERNA NÃO DEMONSTRADA NESTES COMPONENTES | Separar integridade/hash em memória de retenção durável após reinício. |
| FUS-008 | O manifesto `soul-capability-authority.json` não enumera as operações `rgo.*` que aparecem nos contratos N07/SARA. | MANIFESTO DE AUTORIDADE INCOMPLETO PARA RGO | Registrar proprietário semântico, adaptador, consumidores e evidência sem transferir a propriedade. |
| FUS-009 | O motor CC–RO original não recebia manifesto externo SOUL. | IMPLEMENTADO E VALIDADO NO CI #103 | O ciclo aceita `--external-target-manifest`, valida proveniência/IDs/contagens e preserva o registro de fontes no horizonte; o horizonte 002 permanece intacto. |
| FUS-010 | O horizonte v2 contém 364 alvos e a evidência CI registra 18/18 testes, mas todos os 364 permanecem com execução semântica pendente. | CI DE SOFTWARE APROVADA; EXECUÇÃO SEMÂNTICA PENDENTE | Não declarar o horizonte anterior concluído nem usá-lo como prova de auditoria integral do SOUL. |
| FUS-011 | `pyproject.toml` declarava versão 0.6.0, enquanto `src/ccro_cycle/__init__.py` declarava `__version__ = 0.1.0`. | CORRIGIDO E VALIDADO NO CI #103 | `__version__` foi alinhado a 0.6.0; o teste de paridade passou. |
| FUS-012 | A fila criava `time_review` e `releveling_3d` no nível superior, mas o validador procurava esses campos dentro de `horizon_update`; a aplicação também não sincronizava os dois lugares. | CORRIGIDO E VALIDADO NO CI #103 | O validador aceita os eixos top-level ou aninhados; a aplicação persiste uma representação coerente nos dois lugares. |
| FUS-013 | Não havia um contrato tipado separado para revisão semântica CC–RO que não fosse um finding de falha RGO. | IMPLEMENTADO E VALIDADO NO CI #103 | `CCROReviewRecord` separa revisão semântica de `RgoFinding`; não exige campo de falha; escalada RGO exige disposição acionável e referência de finding. A conclusão depende de um verificador de autoridade confiável injetado; nenhum verificador de produção foi conectado. |

Os achados FUS-002 a FUS-008 pertencem à fronteira RGO/identidade/execução e devem ser corrigidos ou explicitamente limitados antes de depender dela para a fusão.

| FUS-014 | O workflow CI continha sequências literais de escape no bloco YAML de artefatos; as execuções 97 e 98 falharam antes da criação de jobs. | CORRIGIDO E VALIDADO NO CI #103 | A formatação foi corrigida; o workflow #110 executou os 33 testes e compôs 437 alvos sem executar semanticamente nenhum alvo. |


| FUS-015 | A entrada Mesh N07 usava HMAC compartilhado e `Engine.Submit` confiava no `source` declarado. | PARCIALMENTE CORRIGIDO EM PR DRAFT #168; CI #923 PASSOU; NÃO MERGIDO/NÃO OPERACIONAL | Para `rgo.*` e `ccro.*`, a branch exige chave HMAC exclusiva por peer, allowlist de destino/capability e atestação N07 assinada; bloqueia bypass direto e fallback genérico. Ainda faltam chaves de produção, atualização dos remetentes N02/N05, migração das demais capabilities e verificador CC–RO confiável. |
| FUS-016 | N02/N05 permitem e emitem `kind=event`; o normalizador HTTP N07 mapeava request/response/error, mas não event, embora o contrato Mesh liste EVENT. | CORRIGIDO EM PR DRAFT #168; CI #870 E #923 PASSARAM; NÃO MERGIDO | N07 normaliza EVENT e preserva `mesh_kind`; teste de entrada HTTP real passou. |
| FUS-017 | Os helpers N02/N05 enviam `rgo.finding.ingest` com o finding no payload; N07 registrava apenas `rgo.ingest@1.0.0`, exigia `metadata.rgo_envelope_json` e não incluía `rgo.*` no mapeamento estruturado. | CORRIGIDO EM PR DRAFT #168; CI #870 PASSOU; NÃO MERGIDO | N07 cria o alias legado, serializa o payload estruturado e mantém SARA como proprietária semântica; testes e verificador de autoridade passaram. |

## 7. Manifesto de escopo

O arquivo `data/soul-federation-targets.v1.json` registra **73 alvos SOUL** identificados por fonte. Ele é aditivo ao horizonte CC–RO 002, não o substitui. O manifesto contém também alvos separados para a identidade temporal do CC e da RO e para reconciliar as formulações de origem sem apagar a diretriz conceitual atual.

O manifesto inclui:

- o organismo SOUL e a distinção entre seis núcleos-base, N07 como plano de federação e SARA como autoridade transversal;
- N01–N07 e SARA individualmente;
- planos Mesh, eventos, confiança, dados/proveniência e compute;
- contratos de fusão, autoridade, descoberta, identidade, memória e RGO;
- implementações e fronteiras RGO encontradas;
- 15 relações bidirecionais entre N01–N06;
- seis relações de federação N01–N06 ↔ N07;
- N07 ↔ SARA e N07 → N01/HortaCore;
- o motor, horizonte e manifestação temporal CC–RO;
- o limite externo JEV.

Cada alvo começa como `PENDING_CC_RO_INTEGRATED_REVIEW`, `cycle_executed=false`. A existência do manifesto não executa nenhum ciclo.

## 8. Ordem de implementação

1. Preservar o horizonte CC–RO 002 e validar o manifesto externo por IDs únicos, tipos, proveniência e ausência de colisões.
2. Estender o motor para aceitar escopos externos versionados, sem alterar retroativamente a composição histórica.
3. Definir e testar o contrato `CCROReviewRecord`, distinto de `RgoFinding`.
4. Definir o adaptador CC–RO atrás de N07, sem adicionar peer, núcleo ou Mesh.
5. Corrigir a incompatibilidade entre os envelopes RGO N02/N05 e a operação N07/SARA; atualizar o manifesto de autoridade.
6. Corrigir a fronteira ativa N01/HortaCore e decidir/implementar persistência durável com evidência própria.
7. Testar identidade, autoridade, origem, destino, capability, versão, correlação, replay, resposta e delegação de ponta a ponta.
8. Aplicar CC–RO alvo por alvo ao SOUL inteiro, incluindo relações e autoaplicação das próprias regras.
9. Reabrir o horizonte completo após cada degrau aceito; preservar todas as versões anteriores.
10. Só declarar conclusão quando todos os alvos exigidos tiverem investigação CC, metabolização RO, retorno, revisão temporal, releveling e evidência válida.

## 9. Estados que não podem ser confundidos

- código encontrado ≠ caminho conectado;
- capability declarada ≠ capability executável;
- teste unitário ≠ teste de integração;
- resposta HTTP 200 ≠ execução semântica;
- hash íntegro ≠ conteúdo verdadeiro ou completo;
- registro em memória ≠ persistência durável;
- fila criada ≠ ciclo executado;
- premissa metafísica interna ≠ fato científico demonstrado;
- bloqueio ≠ negação ou encerramento.

## 10. Implementação inicial nesta branch

Já foram adicionados, de forma aditiva:

- leitura opcional de manifesto externo por `--external-target-manifest`;
- validação de versão, identidade, IDs únicos, fontes referenciadas e colisões com o escopo interno;
- preservação de `source_refs`, `source_manifest_id` e do registro de fontes na fila de reapplication e no horizonte;
- reinicialização dos estados dos alvos externos como pendentes, sem confiar em estados de conclusão recebidos no manifesto;
- contrato tipado `CCROReviewRecord`, separado de `RgoFinding`, com rastreio de identidade, autoridade, proveniência, ação e retorno;
- exigência de verificador de autoridade injetado: o validador não considera campos declarativos suficientes para provar identidade/autorização;
- testes para composição, colisão, fonte desconhecida, preservação de proveniência, paridade de versão, consistência dos eixos temporais/3D e fronteira de escalada RGO.

A versão importável do pacote foi alinhada a 0.6.0 na branch. A validação dos eixos temporais e 3D foi compatibilizada com a estrutura real da fila. **Validação CI atual:** pull_request #124 (`51195772229`) concluiu **33 testes** com sucesso, preservou o horizonte CC–RO 002 com 364 alvos e compôs o horizonte federado com **437 alvos** (73 externos, 59 fontes). A fila mantém `cycle_executed=false`; isso valida a composição e a proveniência, não a execução semântica dos alvos.

### Validação cruzada N07

A PR draft [#168](https://github.com/divibisoul/Orquestrador-/pull/168) passou no CI #923: `go test ./protocol ./rgo ./mesh ./orchestrator -count=1`, `gofmt` e verificação de autoridade (87 capabilities canônicas, 80 evidências, zero falhas). Os testes cobrem HMAC exclusivo por peer, allowlist de destino/capability, atestação N07 assinada, rejeição de bypass direto ao Engine e bloqueio de fallback/delegação sensível. FUS-015 foi parcialmente corrigido para `rgo.*`/`ccro.*`; FUS-016 e FUS-017 também passaram. A PR continua draft e não foi mesclada.

Ainda não há chaves de produção observadas; N02/N05 não foram atualizados para assinar com chaves exclusivas; as demais capabilities Mesh continuam no modelo legado; e o `CCROReviewRecord` não está ligado a um verificador confiável do serviço CC–RO. Logo, o código está testado, mas a federação não está operacional.

O manifesto desta branch registra 73 alvos e 59 fontes; o CI CC–RO #124 validou exatamente essa versão.

## 11. Limite desta versão

Esta versão implementa apenas a entrada aditiva de escopo externo e sua preservação de proveniência. Não implementa ainda o adaptador/runtime CC–RO ↔ N07, não conecta um verificador de autoridade de produção, não altera os runtimes N01–N07/SARA, não executa os 364 alvos anteriores nem os 73 novos alvos, não corrige ainda as fronteiras RGO/HortaCore e não comprova operação em produção.
