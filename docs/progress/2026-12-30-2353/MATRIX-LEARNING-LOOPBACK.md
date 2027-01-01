# Prova real de comunicação Matriz ↔ Máquina · 23h53 BRT

N07 #217 head49379cc17d7c9a6eb94b285b8e2ae57af0be22af, tree7797f39cf3d29f0a883fc9a7f8ed4b0dfca66ba2. [GitHub Actions 52889406966/job163737473489](https://github.com/divibisoul/Orquestrador-/actions/runs/52889406966/job/163737473489) sucesso. O JSON anexo é a linha de prova efetivamente emitida, com referências exatas dos quatro checkouts. Não inclui chaves ou MAC bruto. O cliente lógico existente verificou assinaturas da resposta e o teste comparou o conteúdo retornado, não uma simulação de peer.

- Matriz #69 head92f3cf... produziu contexto SHA21382a7c..., plano f5358932..., primeiro Sandhi local e2a30b10..., sem autorização de treino.
- N01 real head0adc333fc... gateway lógico, HMAC Mesh s/ N07.
- N07 real binário `cmd/nexus`, Machine registrada; retorno assinado com recibo interno SHA e7f310b93f97fa03369e5e4a5c052d5622af2fed7fd9cc09f3a301169b6add7d e event/corr exatos. Hash antes/depois da Machine 81e83717a4288df28912b6d5a9b5cc0c25e39dc0a6b10c426e0f1dcc1504906f, learning_steps 0→0. Repetição e par inválido rejeitados. O cliente da SARA foi reutilizado como arquivo de transporte apenas; SARA serviço e ledger não iniciados.
- Escopo: ACTUAL_LOOPBACK_CCRO_N01_N07_CONTEXT_REVIEW_NO_TRAINING; o review do owner é uma atestação autenticada de contexto e observação local, não comprovação independente de FPLR, autorização ou aprendizado.
- Tentativa anterior headab0fd2d... run52889146300/job163736616516 falhou na asserção negativa: N01 explicitamente converte rejeição não padronizada do owner em 502 preservando código MATRIX_CONTEXT_PAIR_INVALID. Corrigida a expectativa de status mediado, não o guard; prova integral agora passou. Testes focais N07 anteriores continuam verdes.
- Próximo: incorporar o recibo autenticado à revisão da Matriz em sidecar versionado, sem duplicar ledger nem promover fruto conjunto, e provar efetivo consumo/retorno. A manifestação autêntica do par e a herança continuam abertas. 
