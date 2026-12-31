# Fundamento da reparação genealógica (CC–RO)

Estado: método operacional situado, não regra RG canônica nem Sandhi herdado. A operação é um ciclo CC↔RO, com rastreio e reversão, e não supressão dos sinais de erro.

| Camada | Constituição computacional |
|---|---|
| Fundamento | Identidade do artefato por hash, proveniência e dependência; distinção entre fato e interpretação. |
| Princípio | Integridade, rastreabilidade, preservação de contratos e proporção do escopo; reciprocidade por teste de ida e volta. |
| Lei | Uma prova só cobre a revisão e o ambiente efetivamente executados; ausência de prova não é aprovação; mudança concorrente exige reabertura; estrutura válida não concede autorização de ação. |
| Regra | Reproduzir falha, identificar menor causa, comparar genealogia, criar teste de regressão que falha, corrigir, provar caso positivo e negativo, testar head e merge candidate, publicar cumulativamente por fast-forward com lease; observar resultado e reabrir deriva. |
| Mecanismo | Validação diferencial, testes de regressão, controle de versão Git, integridade SHA-256 (e HMAC quando há troca autenticada), CI com checkout registrado, validação de schema e limites, separação de autoridade e efeito. |

CC×CC audita a origem do diagnóstico, RO×RO avalia a vacina por regressão/contraexemplo, CC×RO traduz a compreensão em contrato e RO×CC devolve os resultados reais ao exame. Em #41, a primeira correção do head não bastou: o merge candidate revelou terceiro arquivo ancestral alterado; a revisão adicionou só sua extensão preservada e os hashes devidos. Push e PR final passaram 286 testes e dois schemas. Em N07, entrada vazia/nil que alegava urgência foi contida; em N04, a cadeia de workflows e teste nativo foram restaurados sem alterar runtime.

Fruto preventivo: detectar drift de fontes, falso sucesso e execução sem prova. Fruto generativo: capacidade de corrigir revisões acumuladas e comparar efeitos por origem, preservar todo histórico. Esta prova ainda não demonstra que todo Sandhi foi registrado ou herdado em todos os núcleos: LACUNA. E3–E5 não são promovidos por aprovação de CI.

A correção não pode tornar a fila verde artificialmente por remoção de testes. Jobs não executados permanecem NÃO EXECUTADO. Não há merge, alteração de main, produção ou custo novo autorizado.
