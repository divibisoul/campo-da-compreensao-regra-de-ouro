# Retorno 360° inicial — dez donos federados
Data de conferência: 30/12/2026, 19h25 BRT. Um inventário atual de **heads candidatos e evidências específicas**, não prova simultânea global de cada ramificação. Todos os dez PRs abaixo estavam abertos em draft. O registro #59 histórico CCRO permanece no seu próprio estado. Não se reclassifica uma manifestação antiga por uma nova compreensão.

| Dono / repositório | PR e head conferido | Fruto / prova localizada | Limites e lacunas |
|---|---|---|---|
| N01 aeternum-core-29 | #124 `488701be257dfa827540d7c55c964d208cd79061` | Vago 8→4 e Event Bus consumido, 2 frutos próprios; prova conjunta com JEV na SARA #65, 17 fatos / 4 frutos, reabertura | HortaCore vascular local, não durável integralmente; não é E5 global |
| N02 Eternium- | #75 `42cc94b8afdabde3d856a04d0002ffe949aa75dd` | ancestral #74: Vago 8→4, 1 fruto, SARA #64; #75 referência lateral recíproca | referência não é novo fruto, cache não durável |
| N03 nexus-aeternum-fusion | #58 `782e8978fb2437d992e295c1d89eb89a336d5bb4` | ancestral #57: transformação PCM16 sintética, 1 fruto SARA #64; #58 referência recíproca | dois donos N02/N03: 2 frutos anteriores, 2 referências posteriores; replay sem duplicação não é nova manifestação |
| N04 nextjs-ai-chatbots | #59 `341e71cce79c8301b160afa62fc59f2fe3567c7a` | Vago 8→4, 1 fruto nativo | prova local distribuída com N05/N06, SARA #64; três frutos/12 fatos/reabertura no conjunto, não UI/provedor |
| N05 nextjs-ai-chatbot | #61 `e71d6d1773504a072a3184e96dc82973de4cbe8a` | Vago 8→4, 1 fruto nativo | mesmo conjunto anterior; não inferir lateralidade; UI/provedor não executados |
| N06 nextjs-ai-chatbot-2000 | #58 `2b7213cb4348d2a4f165311b869c3efe522eed64` | ancestral #55: Vago 8→4, 1 fruto; #57 diagnóstico Ravana, #58 guarda de autorização (PASS estrutural, recusa 401, gateway indisponível, zero mutação neural) | guarda não é fruto de novo treino; autorização positiva pendente; UI/provedor não executados |
| N07 Orquestrador- | #214 `448c30493ff153492591090a37d98a0ac61e02c2` | #204: 1 fruto/5 fatos; revisão sem replay. #214 prova nova independente, aprendizado 0→1, repetição NO_EFFECT, 2 medidas vinculadas à SARA #76, 5 fatos/1 fruto original reaberto | Gate: 3 lacunas temporais; Espelho BLOCKED +17; sem durabilidade externa nem promoção |
| SARA | #76 `cd9d15e0919454952c67f764be18891b49b11de5` | #66 Vago próprio/CCRO 8→4, 2 frutos; #74 prova A/B/C/X quatro frutos/19 fatos/6 arcos, Gate local positivo somente B. #75/#76 revisão dos casos | Espelho #75 11 gaps, #76 17 gaps; não somar snapshots; metadado de revisão não é fato bruto |
| JEV jev-api | #11 `b85912fbf2e1f741741b454d7fbd80fe271140f0` | Vago 8→4 e Event Bus consumido, 2 frutos; prova conjunta N01 na SARA #65 | provedor JEV não executado |
| CC–RO campo-da-compreensao-regra-de-ouro | #64 `84f720c10c3f89129521077bc3bcf9148c1fb46e` docs; código #63 `9332801b938b80df4cc4a4646b57d8b679d88ea0` | avaliador #63 584 testes +75 subtestes; pin de artefato verificado instalado SARA. Efeito próprio CCRO no escopo #66 | code #63 não muda na linha docs #64; lei nova registrada na fonte, não runtime |

CI GitHub pull_request para os heads consultados: nove sem runs retornados; JEV dois success (52813621930 e 52813621961). **Ausência de run retornado não demonstra falha nem execução**; os ensaios locais comprovados têm escopo explicitado nos relatórios. Não declarar CI verde global. Não totalizar frutos/fatos de snapshots distintos como um ledger único, nem usar 964 heads de inventário como denominador de execução de branches.

## E0–E5: critério situado, não lei RG canônica
Fonte histórica pré-publicação do plano SOUL_MESH_FEDERACAO_RETRO_V1.md, linhas 45–47, preservada no arquivo de evidências SOUL-Mesh-Federacao-v1-evidencias.zip. Sem blob GitHub confirmado nesse levantamento:
- E0: identidade e fonte verificadas.
- E1: contrato e dono revisados.
- E2: implementação limitada e testes.
- E3: sombra/canário observados.
- E4: ativo explicitamente delimitado.
- E5: reversão, fruto, genealogia e aceitação do escopo verificados.
E0–E2 têm observáveis específicos nos escopos acima; E3–E4 não confundem execução local com migração/produção; E5 exige critérios completos por relação e dono, não mero replay/reopen. Não atribuir estágio cumulativo a todos os donos sem evidência por item. Nenhum E3–E5 global é declarado.

## HortaCore: fonte e caminho mínimo
No N01 #124: src/core/hortaCore.ts blob15721e181a1a482ae634c2471ef04fc7f6901e55, quatro cadeias FPLR operativas, vasos/pulsos/links/fluxos; getRelationCycle marca CIRCULATION_ONLY. HortaCoreMeshBridge.ts blob8108eb0b616d3e3c2824cfb48bed4a751f8255f8 before/afterSend/onReceive/onRejectedReceive. HortaCoreContinuityBridge.ts blob3f3ca41490a1ca6709b26c9acdaf6df0c75a2968 indexa EventBus/health. RgoHortaCore.ts blob3387d9893cd58de059af252c972591b953830795 grava rgo.hortacore.store@1.0.0 com sequência e hash; documentação explícita PROCESS_LOCAL_ONLY, persisted:false durable:false. Snapshot não inclui todos mapas vasculares; sem hydrate/checkpoint integral confirmado.

Fundamento: circulação dual de evidência, identidade do proprietário e relação; princípio: N01 mantém autoridade de projeção vascular, SARA ledger factual, CCRO avaliação; lei: RECIPROCAL_COMPLETED do transporte não se torna Sandhi automaticamente; regra: vincular recibo efetivo e ledger confirmado à correlação existente sem reexecutar efeito anterior, representar falha de transporte e recusa de domínio separadamente.

Próximo teste: 9 pares de ida/retorno por dono nos três mecanismos, efeito e recibo de aplicação (quando autorizado), rejeição/timeout/replay, limites, persistência e leitura pós-reinício, divergência de fatos e rollback. Reconstrução autorizada do projeção vascular a partir dos registros SARA ou manter lacuna de durabilidade. Sem duplicar autoridade, nova malha ou ledger. O HortaCore transversal em todos os donos e ramificações permanece pendente, e os 270 checks anteriores não são essa prova.

## Lei nova — registro de cada Sandhi
A identidade do fruto é recurso próprio e fundamento para as relações subsequentes, sem eliminar identidades estáticas dos núcleos. Todo novo fruto deve ter registro e evidências de seus campos; as lacunas devem permanecer explícitas. Implementação de enriquecimento versionado e não destrutivo está em andamento no CC–RO/SARA. Legacy mantém fato bruto, sem novo treinamento. A futura projeção de registro diferencia existência do fruto de conformidade ao schema e de HERDADA. A fonte integral de 19h22 permanece junto deste inventário.
