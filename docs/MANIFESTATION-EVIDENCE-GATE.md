# Gate de manifestação — contrato v1.2.0

## Finalidade

Converter fundamentos, princípios, leis, regras, habilidades e mecanismos em capacidades verificáveis sem confundir formulação, compreensão, projeto, manifestação, verificação e operação. Este módulo valida contratos e evidências; não executa ações externas nem possui persistência durável.

## Estados separados

| Estado | Condição |
|---|---|
| FORMULADA | Existe formulação tipada; ainda não há compreensão completa. |
| COMPREENDIDA | Significado, limites e relações estão explícitos. |
| PROJETADA | Compreensão e contrato de mecanismo estão completos. |
| MANIFESTADA | Artefato e comportamento observado têm evidência vinculada. |
| VERIFICADA | Testes aprovados, sem falhas, vinculados ao artefato/commit e log. |
| OPERANTE_EM_TESTE | Observação de runtime em escopo TEST. |
| OPERANTE_EM_STAGING | Observação de runtime em escopo STAGING. |
| OPERANTE_LOCAL | Observação em escopo LOCAL. |
| OPERANTE_EM_OBSERVACAO_NAO_ATTESTADA | Escopo PRODUCTION declarado, mas ainda sem atestação confiável. |
| BLOQUEADA | Histórico, identidade, contrato ou proveniência inválidos. |

O estado OPERANTE e a permissão runtime_operating_claim_allowed permanecem indisponíveis até integração de uma atestação confiável de runtime. Hash local de um JSON não autentica quem produziu o evento.

## Evidência vinculada

- Artefato: artifact_id, repository, path, SHA-256, Git blob SHA-1, source_commit e kind.
- Manifestação: evidence JSON com artifact_id, capability_id, repository, source_commit, captured_at, hash do artefato e hash do comportamento observado.
- Testes: test_run_id, commit_sha igual ao commit declarado do artefato, suite, passed_count > 0, failed_count = 0, runner, log_ref e log_sha256, além de evidence JSON correspondente.
- Runtime: process_id, environment, trace_id, peer_ref, result_ref, result_sha256, scope, observed_at e evidence JSON correspondente.
- Todos os caminhos e hashes são verificados dentro do evidence_dir; rótulos textuais sem arquivo não são evidência.

O módulo verifica conteúdo local e Git blob SHA-1, mas source_commit_verification permanece NOT_CHECKED: não consulta o GitHub para provar que o commit contém aquele blob. O estado de proveniência explicita essa fronteira.

## Histórico e continuidade

- Eventos usam sequência, event_id, previous_hash e event_hash SHA-256.
- append_manifestation_event exige expected_previous_hash como token compare-and-swap.
- Histórico malformado ou adulterado bloqueia promoção; nunca é silenciosamente substituído por lista vazia.
- A cadeia de hash oferece detecção de alteração relativa a um head confiável; sozinha, não impede que alguém reescreva toda a cadeia.
- SARA é o proprietário designado da continuidade durável. O módulo informa durability_state=NOT_INTEGRATED e não cria ledger concorrente.
- Durabilidade só poderá ser promovida após prova SARA de escrita, read-back, restart recovery, restore e integridade, vinculada ao escopo e snapshot.

## CC–RO e Regra de Ouro

Todas as classes de entrada permanecem acolhidas: erro, falha, sucesso, informação neutra, descoberta, nova perspectiva, relação, pergunta, contexto, experiência e não classificada. Acolhimento não equivale a verdade, aprovação, autorização ou execução.

Cada capacidade tipa os elementos governados e mantém a distinção entre fundamento, princípio, lei, regra, relação e fruto. O fruto não é a regra. O módulo não transforma fé em hipótese empírica: o modelo relacional 1.2.0 mantém FAITH_RELATION e FAITH_AS_REGRA_DE_OURO com USER_MODEL_PREMISE.

## Segurança e limites

- Contratos incompletos permanecem projetados ou bloqueados.
- Falhas de teste não promovem verificação.
- Observação TEST/STAGING/LOCAL não autoriza alegação de operação em produção.
- Escopo PRODUCTION sem atestação confiável não produz estado OPERANTE.
- Nenhuma autorização externa é concedida pelo módulo; N06 permanece owner do gate de capacidades.
- Nenhum efeito externo é executado por assess_manifestation.


## Autoauditoria do próprio núcleo

O artefato relacional v1.2.0 mantém 16 sourceRefs verificados antes do ciclo: os três arquivos de modelo/documentação fundadores, engine_v2, horizon, relational_core, manifestation, quatro suítes de testes e esta especificação. O preflight confere os Git blob SHA-1 exatos e bloqueia o ciclo quando qualquer fonte diverge.

Isso é uma verificação de integridade/proveniência do código e dos contratos declarados; não demonstra que o código executou semanticamente todos os alvos, nem prova que o source_commit remoto contém o blob. Essa verificação remota continua NOT_CHECKED.


## Expansão do horizonte CC-1-30-1

O horizonte agora preserva os 19 órgãos, três portões e oito slots de estado como 30 componentes estruturais do CC-1-30-1. Também mantém separados T01–T14 (14 slots originais) e seis slots de classes sem nome. A expansão adiciona 39 alvos à base anterior.

A fonte declarada para os 19 órgãos continua sendo data/manifestations.v6.json, SHA 0675e2190b39096b55ff97fc115ccaaca299bad1, mas o arquivo não foi encontrado na branch consultada. Os 19 registros permanecem RECEIVED_NOT_SEMANTICALLY_REVIEWED, cinco camadas pendentes e ciclo não executado. Cada alvo registra source_provenance_state=MISSING e canonicality=BLOCKED_SOURCE. O engine cria rota de recuperação para a fonte ausente; não reconstrói nem canoniza o conteúdo.


## Registro de domínio v1.3.0

O modelo agora contém registro tipado de Fundamentos, Princípios, Leis, Regras situadas e Mecanismos. A validação resolve referências entre as camadas, exige profundidade relacional e preserva a definição jurídica de Lei separada das categorias natural, lógica, sistêmica e relacional. A fé permanece uma relação de primeira classe; o fruto continua distinto da regra e da relação.
