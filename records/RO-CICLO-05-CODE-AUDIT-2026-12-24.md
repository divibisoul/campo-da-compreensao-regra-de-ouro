# RO-CICLO-05 — registro de evidências de código e encaminhamentos federados

**Captura:** 24/12/2026  
**Branch de trabalho:** integration/ro-ciclo-05-prequestion-audit-2026-12-24  
**PR sucessor:** CC–RO #8 (Draft)  
**Escopo:** inspeção documental/código dos repositórios do SOUL; não é execução E2E.

## 1. RgoFinding — diferença concreta N02 × N05

### N02
- Repositório: divibisoul/Eternium-
- Arquivo: src/rgo/RgoFinding.ts
- SHA do blob observado: b020ee3cfd68becae1cf404db545d52e0dc591d5
- Tipo RgoFinding: schema_version, finding_id, object_id, timestamp, correlation_id, trace_id, source, epistemic, actionability, failure, correction_boundary, dual, capability, evidence e provenance.
- correction_boundary.required_property é opcional no tipo.
- validateRgoFinding verifica schema, identidade, origem, falha, fronteira de correção, presença de evidência e provenance.
- O validator não verifica explicitamente a presença de epistemic.mode/verification_state.
- O validator não verifica a coerência entre dual.status=DERIVED_FROM_CONTRACT e required_property.
- createN02RgoMeshMessage envia finding derivado ao N07 com capability rgo.finding.ingest e correlationId, sem o meta runtime-specific usado pelo N05.

### N05
- Repositório: divibisoul/nextjs-ai-chatbot
- Arquivo: lib/rgo/RgoFinding.ts
- SHA do blob observado: 0c0360c7dea52686542f0098b3120185c6bf95f3
- Estrutura semântica geral é semelhante à N02.
- correction_boundary.required_property é obrigatório no tipo.
- validateRgoFinding verifica explicitamente epistemic.mode e verification_state.
- Quando dual.status é DERIVED_FROM_CONTRACT, valida que required_property exista.
- createN05RgoMeshMessage envia meta com runtime, transport, version e traceId.

### Finding
As interfaces são parecidas, mas a validação não é equivalente. Um objeto pode ser aceito por N02 e rejeitado por N05, ou produzir mensagem com metadados diferentes. Não se deve simplesmente copiar um tipo para o outro.

### Correção proposta
1. Recuperar schema canônico no CC–RO e verificar cobertura contra os registros históricos.
2. Preservar tipos locais e suas assinaturas públicas.
3. Criar adapters N02/N05 com normalização explícita, sem retirar metadados runtime-specific.
4. Executar testes de validação cruzada em ambos os sentidos.
5. Rejeitar perda de epistemologia, provenance, required_property e correlation/trace.
6. Não promover o contrato antes de CI e teste E2E.

**Estado:** divergência de implementação REAL por inspeção de código; correção ainda não implementada.

## 2. N07 — autoridade JEV em branch de arquitetura

- Repositório: divibisoul/Orquestrador-
- Branch observada: architecture/divine-capability-core-2026-12-23
- Arquivo: orchestrator/capability_upgrade.go
- SHA do blob observado: 9bb9ee5fcd8b6e10924f66e1e30c66d9f20dab0f
- A tabela soulComponentAuthorities inclui N01–N07, SARA e JEV.
- A documentação da mesma linha de arquitetura marca a matriz MMHD como PROJETADA, não implementada nos runtimes.
- O contrato federado auditado mantém sete núcleos ativos; SARA transversal; CC–RO governança; JEV externo/inventariado.

**Finding:** conflito de classificação em branch candidata, não prova de que JEV esteja incorporado à main ou ativo como peer.  
**Ação:** manter a branch como evidência histórica; reconciliar a lista de componentes antes de promover a arquitetura. O issue N07 #170 acompanha a correção.

## 3. N01 — estado e persistência do HortaCore

- Repositório: divibisoul/aeternum-core-29
- Arquivo: src/core/hortaCore.ts
- SHA do blob observado: eb52dfedf5e6e851f17d136efdbd47a001ed5024
- O comentário do módulo declara que HortaCore é estado em memória com observadores e que não é persistência em disco.
- Há sequência monotônica, changelog limitado, observadores e estrutura vascular em memória.

**Finding:** HortaCore oferece estado/eventos locais e rastreabilidade em processo; isso não demonstra recuperação após reinício.  
**Ação:** issue N01 #110 exige inventário de stores existentes e só depois decide sobre adapter/checkpoint aditivo.

## 4. N03 — registry, runtime e documentação

- Repositório: divibisoul/nexus-aeternum-fusion
- MESH_STATUS.md descreve quatro handlers canônicos wired e provider/live E2E pendente.
- N03AudioCapabilityRegistry.ts marca oito capacidades com estado implemented e três com adapter-required.
- N03CapabilityRuntime.ts contém transformação PCM16/WAV e delegação de artefatos documentais para N04.

**Finding:** divergência entre status do registry e narrativa documental; não se pode afirmar que todos os oito tenham caminho de execução e teste no sentido operacional exigido.  
**Ação:** issue N03 #50 exige paridade por capability: registry → handler → provider → teste → E2E, mantendo contratos históricos.

## 5. N02 — catálogo

O documento N02-COMPLETION-MATRIX.md informa 29 entradas históricas, oito caminhos executáveis e 21 entradas preservadas sem executor comprovado. O mesmo documento alerta que registro de código/contrato não prova provider externo ou peer remoto acessível.

**Finding:** a distinção entre catálogo, caminho executável e operação externa já existe parcialmente e precisa ser mantida.  
**Ação:** issue N02 #62 acompanha reauditoria por capacidade, preservando as 21 sem executor.

## 6. SARA — persistência e ciclo regenerativo

### RegenerativeLoop
- Arquivo: src/sara/regeneration/regenerative_loop.py
- SHA observado: efdd5cfec998df6378ce9b62818a9bdd430d1551
- RegenerativeLoop v5.0 declara 12 fases canônicas, dependências de memória, rollback, trace e governança.
- Na etapa de persistência, chama persist_if_configured em RegenerativeMemory e TemporalVectorDB.

### RegenerativeMemory e TemporalVectorDB
- Ambas expõem persistência configurável por caminho/variável de ambiente, com persist/load e verificação de integridade.
- A existência do método não prova que um backend/path esteja configurado no ambiente alvo.

### DecisionTrace
- Cadeia hash local em memória.
- Publicação IPFS depende de endpoint ou CLI configurado e de execução real.

**Finding:** infraestrutura de persistência e integridade existe, mas a durabilidade por ambiente e o comportamento após reinício precisam de prova.  
**Ação:** issue SARA #46 exige testes de restart/recovery, rollback e proveniência.

## 7. N04, N05 e N06 — propriedade nativa

- N04: Nucleus04Runtime e Nucleus04RuntimeBootstrap executam capacidades por handlers e registries locais; interface não deve ser tomada como evidência.
- N05: Nucleus05Runtime, gateway, retrieval e embeddings pertencem ao runtime N05.
- N06: N06ExecutionPolicy e N06CapabilityDispatcher aplicam allowlist/limites locais; a integração CC–RO deve preservar essas fronteiras.

**Estado:** funções nativas identificadas por inspeção de código, mas os adaptadores CCRO requeridos para o novo contrato ainda não foram implementados nesta rodada. Issues N04 #53, N05 #55 e N06 #48 registram o trabalho.

## 8. Quatro operações aplicadas à auditoria desta evidência

Este registro organiza a aplicação documental, mas não declara as quatro operações semânticas executadas:

- CC×RO: foi percorrido o contrato RgoFinding e identificada divergência de validação, sem ainda aplicar uma correção executada.
- RO×CC: o achado sobre RgoFinding, JEV, HortaCore, N03 e SARA foi devolvido ao mapa sistêmico, para não confundir integração local com instalação global.
- CC×CC: as classificações REAL, PROJETADO, PENDENTE e NÃO_DEMONSTRADO foram revistas contra os arquivos e SHAs.
- RO×RO: o método de auditoria e seus limites foram registrados; a reauditoria após as correções futuras continua pendente.

## 9. Encaminhamentos criados

| Repositório | Issue | Objeto |
|---|---:|---|
| CC–RO | #7 | Reconciliação v0.6/v0.8 e fonte canônica |
| N01 | #110 | Persistência HortaCore sem duplicação |
| N02 | #62 | Catálogo 29/8/21 e capacidade real |
| N03 | #50 | Registry/handler/documentação e E2E |
| N04 | #53 | Adapter CCRO e projeção de interface |
| N05 | #55 | RgoFinding e schema canônico |
| N06 | #48 | Adapter cognitivo e provenance |
| N07 | #170 | Autoridade JEV e plano de controle |
| SARA | #46 | Persistência, rollback e traces |

Os issues organizam execução futura, não significam que as tarefas foram implementadas. JEV permanece no inventário externo e não recebe issue de núcleo.

## 10. Estado deste registro

- Evidência de código recuperada e associada a SHAs: SIM.
- Findings documentados: SIM.
- Issues federados criados: SIM.
- Alteração de código em N01–N07/SARA: NÃO.
- Correção RgoFinding já aplicada: NÃO.
- Persistência N01 comprovada: NÃO.
- Persistência SARA após reinício comprovada nesta rodada: NÃO.
- Execução E2E global: NÃO DEMONSTRADA.
- Execução semântica das nove perspectivas e quatro operações: NÃO DEMONSTRADA.

Próxima ação permitida: executar os gates dos issues por ordem de dependência, mantendo CC–RO como fonte de governança, SARA como executor transversal e N07 como plano de controle.
