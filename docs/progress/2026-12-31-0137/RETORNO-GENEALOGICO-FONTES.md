# Descida retroativa: revisão das seis fontes ainda marcadas lacuna na genealogia v1
A versão `ccro-capability-genealogy.v1.json` (blob 4f77a92b...) é fato histórico preservado. Não a reescrevo. As seis referências marcadas CURRENT_LACUNA foram reabertas no histórico e comparadas aos arquivos dos donos atuais. Cinco arquivos de implementação têm o mesmo blob que no draft de recuperação histórico; Ravana tem uma alteração pontual que distingue três novas guardas de autorização, dimensão e parâmetros. Essa alteração foi realmente exercitada pelo teste atual.

## ECC
- Fonte histórica: `ef648e01899ba3e8dc6371642deaaf64b4477775`. [Formulação F/P/L/R original](https://github.com/divibisoul/Orquestrador-/blob/f01c2d9f2b8754dd77274aae22db0735f0f1eb98/docs/SOUL_ECC_LINEAGE_CURRENT_RESTORE_20261230.md), blob `6669dd87da22c2ec552893597a80c37871b58724`.
- [Implementação candidata histórica](https://github.com/divibisoul/Orquestrador-/blob/f01c2d9f2b8754dd77274aae22db0735f0f1eb98/orchestrator/ecc_lineage.go), [implementação no HEAD atual](https://github.com/divibisoul/Orquestrador-/blob/cace5325d3cba4fb08d232c4427cf69cbb667d5f/orchestrator/ecc_lineage.go). Igualdade de blob: sim.
- [Teste atual](https://github.com/divibisoul/Orquestrador-/actions/runs/52902165480/job/163779284207) · CURRENT_SOURCE_DERIVED_NATIVE_COMPARISON_AND_SIGNED_LOCAL_GATEWAY.
- Autoimunidade no caso: Four metadata drifts rejected; no hooks executed. Fruto de geração: Pinned baseline metadata alignment plus unrelated neural forward preserved. Limite: Local httptest signed envelope, not deployed or hook execution. Sem herança nativa global, implantação, promoção ou alteração de autoridade.

## Mycelium
- Fonte histórica: `26156b5e9f169e74c73848908ad5e3bad76cd6fa`. [Formulação F/P/L/R original](https://github.com/divibisoul/Orquestrador-/blob/1b759a23d0dd4403ccd8882232475a00f176af5a/docs/SOUL_MYCELIUM_CURRENT_RESTORE_20261230.md), blob `bcec97f7ed494944d223e9c81879ea51b0e45a56`.
- [Implementação candidata histórica](https://github.com/divibisoul/Orquestrador-/blob/1b759a23d0dd4403ccd8882232475a00f176af5a/protocol/executable_capabilities.go), [implementação no HEAD atual](https://github.com/divibisoul/Orquestrador-/blob/cace5325d3cba4fb08d232c4427cf69cbb667d5f/protocol/executable_capabilities.go). Igualdade de blob: sim.
- [Teste atual](https://github.com/divibisoul/Orquestrador-/actions/runs/52902165480/job/163779284207) · CURRENT_PINNED_SOURCE_WINDOW_AND_CACHE_GUARD.
- Autoimunidade no caso: Old refresh cannot delete newer generation; forged mapping cannot confer authority; invalid witness fails closed. Fruto de geração: Pinned source window fresh/stale/expired classified with local native checker. Limite: No live deployed adapter or new authority. Sem herança nativa global, implantação, promoção ou alteração de autoridade.

## Octos
- Fonte histórica: `26a916be14dee49bcc48fbc048947d018c7de6ba`. [Formulação F/P/L/R original](https://github.com/divibisoul/Orquestrador-/blob/49dffd07c7a9388037ebfbcf408b4945d525abf5/docs/SOUL_OCTOS_CURRENT_RECOVERY_20261230.md), blob `df6804d22c068c1ecb34473db4526f50669bc84f`.
- [Implementação candidata histórica](https://github.com/divibisoul/Orquestrador-/blob/49dffd07c7a9388037ebfbcf408b4945d525abf5/cognitive/octos_progress.go), [implementação no HEAD atual](https://github.com/divibisoul/Orquestrador-/blob/cace5325d3cba4fb08d232c4427cf69cbb667d5f/cognitive/octos_progress.go). Igualdade de blob: sim.
- [Teste atual](https://github.com/divibisoul/Orquestrador-/actions/runs/52902165480/job/163779284207) · CURRENT_UNREVIEWED_BINARY_REJECTION_ONLY.
- Autoimunidade no caso: Unreviewed binary rejected and output bound enforced. Fruto de geração: Historical diagnostic source retained, native progress not re-executed in current job. Limite: Exact reviewed binary absent; no fresh repetition measurement. Sem herança nativa global, implantação, promoção ou alteração de autoridade.

## Recuris
- Fonte histórica: `7d3745ab787b1206ccd981cb1511100476097266`. [Formulação F/P/L/R original](https://github.com/divibisoul/Orquestrador-/blob/6f60415c7cf2d95693534e430bfbf3219d2bc0e9/docs/SOUL_RECURIS_CURRENT_READONLY_20261230.md), blob `23b51579636f52b243544cf020e61fd75c046c3c`.
- [Implementação candidata histórica](https://github.com/divibisoul/Orquestrador-/blob/6f60415c7cf2d95693534e430bfbf3219d2bc0e9/orchestrator/recuris_readonly_ops.go), [implementação no HEAD atual](https://github.com/divibisoul/Orquestrador-/blob/cace5325d3cba4fb08d232c4427cf69cbb667d5f/orchestrator/recuris_readonly_ops.go). Igualdade de blob: sim.
- [Teste atual](https://github.com/divibisoul/Orquestrador-/actions/runs/52902165480/job/163779284207) · CURRENT_PARSER_AND_CONTRACT_BOUNDARIES_ONLY.
- Autoimunidade no caso: Duplicate and nonfinite rejected; contract authority false. Fruto de geração: Historical paired assessment implementation retained, no fresh 195-pair run. Limite: 6 captured-evidence tests explicitly skipped, historical paired fixture unavailable. Sem herança nativa global, implantação, promoção ou alteração de autoridade.

## Cognitive-Workspace
- Fonte histórica: `6740fc3b69a842ccc49663ac6c371600d0d9fc2e`. [Formulação F/P/L/R original](https://github.com/divibisoul/nextjs-ai-chatbot-2000/blob/a5f98a23898019a3ac63cb73c5d004ecdf2c370d/docs/SOUL_COGNITIVE_WORKSPACE_RECONCILIATION_20261230.md), blob `2749dfb6a4bbac4140ddcc6f49e7903b1e44e5bb`.
- [Implementação candidata histórica](https://github.com/divibisoul/nextjs-ai-chatbot-2000/blob/a5f98a23898019a3ac63cb73c5d004ecdf2c370d/lib/soul-core/N06ContextRanking.ts), [implementação no HEAD atual](https://github.com/divibisoul/nextjs-ai-chatbot-2000/blob/e022352b51c4405ec68425fdb41c653889f81b33/lib/soul-core/N06ContextRanking.ts). Igualdade de blob: sim.
- [Teste atual](https://github.com/divibisoul/nextjs-ai-chatbot-2000/actions/runs/52901968294/job/163778647373) · CURRENT_SOURCE_DERIVED_LEXICAL_SCORER.
- Autoimunidade no caso: False substring not selected, identities retained, forged bridge denied. Fruto de geração: Two whole-token matches selected using exact source score. Limite: Local scorer, no semantic truth or live service. Sem herança nativa global, implantação, promoção ou alteração de autoridade.

## Ravana
- Fonte histórica: `c5d5095b2f918657b9261a6b958e2f4f013305cb`. [Formulação F/P/L/R original](https://github.com/divibisoul/nextjs-ai-chatbot-2000/blob/64627aa3c264b0a1fd9e454dab3304809673daf1/docs/SOUL_RAVANA_CURRENT_RECOVERY_20261230.md), blob `45bd61b278a372e32baada7f9e8b618c720918da`.
- [Implementação candidata histórica](https://github.com/divibisoul/nextjs-ai-chatbot-2000/blob/64627aa3c264b0a1fd9e454dab3304809673daf1/lib/soul-core/N06RavanaReflection.ts), [implementação no HEAD atual](https://github.com/divibisoul/nextjs-ai-chatbot-2000/blob/e022352b51c4405ec68425fdb41c653889f81b33/lib/soul-core/N06RavanaReflection.ts). Igualdade de blob: não; alteração observada e validada dentro do recorte.
- [Teste atual](https://github.com/divibisoul/nextjs-ai-chatbot-2000/actions/runs/52901968294/job/163778647373) · CURRENT_SOURCE_DERIVED_AGGREGATION.
- Autoimunidade no caso: Three current guards separate from one observed transport-failure fixture; fabricated bridge denied. Fruto de geração: Native aggregation counts one technical error without LLM or training. Limite: Bounded source aggregation; fixture transport error deliberately supplied, not service failure today. Sem herança nativa global, implantação, promoção ou alteração de autoridade.


**Quatro mecanismos de fonte local efetivamente reexecutados no HEAD atual** (ECC, Mycelium, Cognitive Workspace, Ravana); outros dois testados apenas nas fronteiras disponíveis (Octos rejeição de binário não revisado, Recuris parser/contrato). Octos binário exato e Recuris 195 pares capturados continuam NÃO EXECUTADO neste recorte. OpenMind-Conductor sem pin e sem execução; permanece LACUNA. As oito outras referências da genealogia anterior não foram reexecutadas neste recorte.

N07 job de fonte passou; o loopback geral do HEAD cace5325 ainda precisa concluir separadamente. N06 job de fonte passou totalmente (6+3 e demonstração dos códigos atuais). A tentativa YAML inválida do N07, run52902070429, não executou nenhum job: o marcador de fim regex na composição de texto duplicou o restante do workflow. Reparação literal preservou as seções prévias, e o novo workflow executou as quatro fronteiras indicadas. Sem excluir testes ou modificar runtime. 
[Revisão estruturada](REVISAO-GENEALOGIA-FONTES.json). O registro é candidato de revisão de evidência, não ato de adoção. O código de validação será acrescentado ao mesmo CCRO após 25–27.
