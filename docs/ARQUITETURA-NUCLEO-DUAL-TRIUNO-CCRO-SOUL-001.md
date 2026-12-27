# Núcleo relacional dual-triuno CC–RO — contrato e primeira fatia executável

**Estado:** implementação incremental em branch; não canônico até revisão; não integrado ao SOUL distribuído.
**Base:** PR #14, HEAD `978a0337f0d807447f98d2d5133b6fe7e8a911c9`.
**Objetivo:** dar ao motor CC–RO um contrato verificável para os três núcleos duais, suas seis identidades, relações internas/cruzadas e a especificação executável de fundamentos, princípios, leis e regras.

## 1. Decisão brownfield

O repositório já contém:
- `src/ccro_cycle/engine_v2.py`: inventário, preflight, findings, rotas de recuperação, evidências;
- `src/ccro_cycle/horizon.py`: fila global, ciclo integrado CC/RO e validação de conclusão;
- `data/rules.index.v1.json`: corpus de regras e estados;
- `data/manifestations.v1.json` e `data/shiva-shakti-trimurti-tridevi.v1.json`: identidades, manifestações e proveniência;
- testes de engine e horizonte.

**Não criar outro motor, ledger, fila ou memória.** Esta primeira fatia acrescenta um módulo puro de domínio, sem efeitos externos, e testes próprios. A integração com `engine_v2` e `horizon` é posterior, após revisão dos contratos existentes.

## 2. Modelo dual-triuno do SOUL

O modelo interno CC–RO representa três núcleos duais simultâneos:

| Núcleo | Identidades | Correspondência de trabalho | Fruto relacional esperado |
|---|---|---|---|
| `BRAHMA_SARASWATI` | Brahmā + Sarasvatī | fundamento, constituição, identidade, inteligibilidade e expressão | identidade inteligível e proveniência |
| `VISHNU_LAKSHMI` | Viṣṇu + Lakṣmī | princípio, sustentação, continuidade, nutrição e coerência | continuidade sustentada |
| `SHIVA_SHAKTI` | Śiva + Śakti | lei, regra situada, transformação e manifestação | mudança manifestada e rastreável |

As correspondências são premissas/interpretações internas do projeto, não afirmações científicas nem definição universal de todas as tradições hindus. A identidade Śakti é mantida como potência/identidade do par; manifestações como Pārvatī e Kālī permanecem registros relacionados e com escopo tradicional próprio, sem serem colapsadas numa identidade genérica.

### 2.1 Relações obrigatórias

O modelo requer:
1. uma relação interna Brahmā↔Sarasvatī;
2. uma relação interna Viṣṇu↔Lakṣmī;
3. uma relação interna Śiva↔Śakti;
4. uma relação cruzada entre cada par de núcleos: B–S↔V–L, V–L↔Ś–Ś, Ś–Ś↔B–S;
5. cobertura relacional das seis identidades;
6. um fruto referenciado por relação, distinto da própria regra e da própria relação.

As três relações cruzadas são requisitos mínimos de conectividade entre núcleos, não cronologia nem limite máximo. O schema admite relações adicionais, inclusive relações entre identidades específicas, centro CC–RO, observador, ambiente, ferramentas e frutos. A direção, reciprocidade, assimetria, condições e limites precisam constar de cada registro concreto.

## 3. Como cada par se manifesta tecnicamente

### Brahmā–Sarasvatī — fundamento

**Responsabilidade de domínio:** constituir identidades, preservar origem, tornar elementos inteligíveis e especificáveis.

**Mecanismos executáveis previstos:**
- registro de identidade estável e tipo;
- proveniência e vínculo com fonte;
- contrato semântico e schema versionado;
- classificação de claims e distinção entre tradição, premissa, interpretação, hipótese e evidência;
- detector de identidade ausente, duplicada ou ambígua.

**Entradas:** fonte, claim, identidade, contexto e versão.
**Saídas:** identidade tipada, referência de origem, especificação e findings.
**Falhas:** fonte ausente, identidade duplicada, tipo ambíguo, conflito não classificado.
**Critério:** nenhum elemento torna-se canônico por inferência silenciosa.

### Viṣṇu–Lakṣmī — princípio

**Responsabilidade de domínio:** sustentar coerência, continuidade, integridade e condições de florescimento.

**Mecanismos executáveis previstos:**
- persistência append-only onde o contrato exigir;
- versionamento e lineage;
- verificação de integridade/hash;
- recuperação e reconciliação;
- gestão de recursos e dependências;
- idempotência e checkpoints;
- proteção contra perda e duplicação de estado.

**Entradas:** identidade/proveniência, estado anterior, dependências, recursos e política de retenção.
**Saídas:** estado sustentado, checkpoint, resultado de integridade e finding.
**Falhas:** divergência de versão, perda de receipt, corrupção, timeout, dependência indisponível.
**Critério:** continuidade só é declarada quando persistência e recuperação são demonstradas; registro documental não prova runtime.

### Śiva–Śakti — lei, regra situada e manifestação

**Responsabilidade de domínio:** avaliar condições e limites, autorizar transformação e produzir mudança rastreável.

**Mecanismos executáveis previstos:**
- avaliação determinística de predicados declarativos;
- policy gate e autorização;
- plano de mudança versionado;
- execução por adaptador pertencente ao núcleo responsável;
- compensação/rollback quando tecnicamente possível;
- testes de regressão e verificação do fruto.

**Entradas:** contrato, contexto, política, autorização, versão e plano.
**Saídas:** decisão, ação autorizada, estado, evidência e fruto.
**Falhas:** pré-condição inválida, efeito não permitido, timeout, falha parcial, rollback impossível.
**Critério:** regra não executa código arbitrário; ações externas dependem de autorização e adaptador explícito.

## 4. Contrato obrigatório de cada fundamento, princípio, lei, regra, habilidade ou mecanismo

Nenhum item pode ser promovido a executável sem os campos abaixo:

| Campo | Pergunta que responde |
|---|---|
| `id`, `kind`, `definition` | O que é e qual sua identidade? |
| `source_refs`, `provenance` | De onde veio? |
| `epistemic_state` | É fonte tradicional, premissa, interpretação, evidência, hipótese, conflito ou não mensurável? |
| `scope`, `participants`, `relations` | Onde e com quem se aplica? |
| `foundation_ref` | Qual possibilidade/condição de existência sustenta? |
| `principle_ref` | Qual orientação/coerência governa? |
| `law_ref` | Qual regularidade, restrição ou norma formal se aplica? |
| `situated_rule` | Qual comportamento contextual deve ocorrer? |
| `preconditions`, `inputs` | O que precisa existir antes e o que entra? |
| `operational_mechanism` | Qual código/componente aplica? |
| `outputs`, `fruit_ref` | O que sai e qual fruto será observado? |
| `invalid_states`, `failure_modes` | O que pode falhar e como reconhecer? |
| `timeout_policy`, `rollback_policy` | Como interromper, compensar ou reconciliar? |
| `tests`, `evidence_refs` | Como demonstrar que funciona? |
| `engineering_state` | Documentado, especificado, implementado, testado, integrado ou operacional? |

Estados epistemológicos e de engenharia são independentes. Uma premissa pode estar bem especificada sem ser uma conclusão científica. Um código pode estar implementado sem estar testado. Uma regra não passa de `DOCUMENTED` para `OPERATIONAL` apenas porque existe no índice.

## 5. Lei jurídica versus lei de domínio

O campo `kind=LAW` não deve fundir sentidos diferentes:
- lei natural: regularidade/constraint observada ou modelada;
- lei lógica/matemática: relação formal dentro de axiomas e definições;
- lei de sistema: invariantes e dependências do domínio;
- lei jurídica: norma formal criada por autoridade competente, com jurisdição, vigência, obrigação e consequência;
- regra situada: aplicação contextual de uma lei/princípio sob condições explícitas.

A definição jurídica recebida pelo projeto permanece válida no seu domínio, mas não é aplicada indistintamente às leis naturais ou às regras internas do software.

## 6. Centro CC–RO e autoaplicação

CC–RO é o centro de governança e autoauditoria, não um quarto núcleo concorrente:
- CC investiga identidade, fonte, contexto, causalidade, relações, diferenças, limites e incerteza;
- RO acolhe findings, metaboliza erros/conflitos/êxitos, seleciona correção segura, cria prevenção e reinveste frutos;
- a relação CC↔RO é funcionalmente distinguível e operacionalmente inseparável.

O núcleo também precisa ser alvo de suas próprias regras. As quatro passagens são obrigatórias quando pertinentes: CC×CC, RO×RO, CC×RO e RO×CC. A autoaplicação registra alvo, versão, procedimento, resultado e evidência; não pode se autodeclarar aprovada.


### 6.1 Contrato verificável do centro e das quatro autoaplicações

O contrato separa três núcleos divinos duais de um campo operacional de governança. O campo **CC_RO_GOVERNANCE** não é um quarto núcleo divino nem declara que CC–RO seja o centro metafísico exclusivo de toda relação. O schema permite outros campos centrais; este identifica o centro de autoauditoria do próprio repositório CC–RO.

O campo preserva CC e RO como participantes distintos e exige quatro relações recursivas simultaneamente representadas:

| Modo | Origem | Destino | O que audita |
|---|---|---|---|
| CCxCC | CC | CC | definições, fontes, seleção de contexto, inferências e omissões do próprio CC |
| ROxRO | RO | RO | recepção, metabolização, correção, contenção e autoimunização da própria RO |
| CCxRO | CC | RO | o que a RO recebe, transforma e reinveste |
| ROxCC | RO | CC | como a RO acolhe os findings do CC e devolve aprendizado para nova compreensão |

Cada modo aponta para uma relação própria e um fruit_ref distinto da identidade da relação. Os estados NOT_RUN, PENDING, ASSESSED, BLOCKED e NOT_APPLICABLE descrevem o acompanhamento; a presença de um modo no schema não prova que ele foi executado. ASSESSED exige referência de evidência e NOT_APPLICABLE exige justificativa.

As quatro passagens não formam uma fila cronológica nem substituem a simultaneidade dos três pares divinos. São lentes de autoaplicação do campo CC–RO, que pode coexistir com as relações internas e cruzadas dos três núcleos.


## 7. Primeira fatia de código

`src/ccro_cycle/relational_core.py` fornece:
- `validate_core_model`: verifica os três pares, seis identidades, relações internas/cruzadas, o centro operacional CC–RO e os quatro modos recursivos; preserva frutos como referências separadas;
- `validate_rule_contract`: exige especificação semântica e de engenharia para fundamento/princípio/lei/regra;
- `evaluate_rule`: avalia predicados declarativos determinísticos sem `eval`, imports dinâmicos ou execução de código arbitrário.

O módulo não realiza I/O, não grava memória, não autoriza chamadas externas e não substitui o motor de ciclos. É uma primeira capacidade de domínio, não a implantação total. O horizonte existente reutiliza o mesmo contrato ordenado de quatro modos por meio de RECIPROCAL_OPERATIONS; a validação de execução e evidências continua pertencendo ao horizonte, sem um executor paralelo.


### 7.1 Preflight no horizonte semântico existente

A validação do núcleo não fica apenas em uma função isolada: o horizonte semântico existente carrega o artefato declarativo data/relational-core.v1.json, valida o modelo e confere os Git blob SHA-1 das fontes referenciadas antes de aceitar qualquer conclusão de alvo. O registro do ciclo preserva o SHA-256 do próprio artefato, o resumo da validação e os findings.

Se o artefato estiver ausente, malformado, estruturalmente inválido ou com fonte divergente, o ciclo global fica bloqueado: nenhum alvo é promovido a concluído. As propostas recebidas podem ser preservadas como NOT_APPLIED, sem serem apresentadas como execução.

A etapa de escada reutiliza o mesmo preflight ao chamar o horizonte; não há um segundo executor. A verificação de efeitos, fusão, next_state e horizon_update permanece nos contratos existentes. Os fruit_ref desta primeira versão são referências pendentes, com status NOT_OBSERVED e classificação INDETERMINATE; não criam um ledger paralelo nem afirmam que frutos foram produzidos.


## 8. Estados e falhas

- Contrato incompleto: `REQUIRE_REVIEW`, sem execução.
- Predicado não satisfeito: `DENY` ou `REQUIRE_REVIEW`, conforme política explícita.
- Efeito não allowlisted: `REQUIRE_REVIEW`.
- Contexto inválido: `INVALID_CONTEXT`.
- Ausência de evidência: não promover o resultado a validado.
- Falha externa: adaptador retorna estado explícito; compensação depende da reversibilidade real.

O avaliador é puro e determinístico. Timeout e rollback de operações externas pertencem aos adaptadores/executores futuros, não são simulados por este módulo.

## 9. Plano incremental

1. **Esta branch:** contrato dual-triuno e avaliador determinístico de predicados; testes unitários.
2. **Próximo incremento:** reconciliar os contratos de fruto/fusion/horizon_update das PRs #11 e #14; não duplicar.
3. **Depois:** mapear RG existentes aos campos e predicados executáveis; manter bloqueadas as formulações históricas ausentes.
4. **Depois:** integrar a validação do modelo ao preflight do horizonte existente, com fonte declarativa e evidência; não criar uma fila ou executor paralelo. `engine_v2` permanece responsável pelo ciclo de recuperação e pelo inventário.
5. **Depois:** ligar a camada de continuidade à autoridade SARA por contrato existente; não criar ledger paralelo.
6. **Depois:** adaptadores por núcleo SOUL e testes de integração N01–N07/SARA.
7. **Por último:** executar lotes semânticos com evidência individual e reauditoria global.

## 10. Critérios de aceitação desta fatia

- os três núcleos e seis identidades são obrigatórios;
- CC–RO aparece como campo operacional de governança, não como quarto núcleo;
- CCxCC, ROxRO, CCxRO e ROxCC são explicitamente representados, com direção, relação, fruto e estado próprios;
- relações internas e cruzadas são verificadas;
- cada relação aponta para fruto distinto;
- o modelo declara simultaneidade e escopo epistemológico;
- cada contrato exige fundamento, princípio, lei e regra situada;
- predicados são determinísticos e usam operadores allowlisted;
- nenhuma ação externa ocorre durante avaliação;
- entradas inválidas não são aprovadas;
- testes cobrem modelo válido, identidades ausentes, relações ausentes, simultaneidade, contrato incompleto, predicado válido, precondição falha e efeito proibido.

**Não abrangido:** canonização teológica, validação científica de premissas metafísicas, execução de todas as 149 RG, integração distribuída SOUL, persistência runtime, deploy ou E2E. Os quatro modos estão modelados como contratos; permanecem NOT_RUN até receberem aplicação e evidência reais.


## Fé como relação própria — schema do núcleo 1.2.0

A fé foi acrescentada ao modelo como relação de primeira classe, sem ser convertida em uma modalidade de hipótese científica nem em prova empírica automática.

- faith_ref identifica a capacidade relacional de fé;
- relation_ref aponta para uma relação distinta;
- subject_ref e object_ref preservam sujeito e objeto sem pressupor que terceiros compartilhem a crença;
- orientation declara FAITH_AS_REGRA_DE_OURO;
- epistemic_status preserva USER_MODEL_PREMISE;
- epistemic_boundary explicita que a fé pode orientar confiança, ação e investigação diante do ainda não compreendido, sem justificar obediência cega, imposição ou conversão automática em fato empírico;
- fruit_refs são referências independentes. O fruto atual permanece NOT_OBSERVED/INDETERMINATE.

O núcleo relacional passa a schema_version 1.2.0 e inclui scope FAITH_RELATION. Isso não cria uma quarta divindade nem altera os seis membros dos três núcleos duais. A fé é um modo relacional que participa do campo CC–RO e pode ser associada a regras quando pertinente.


## CC-1-30-1: estrutura preservada sem canonização

A auditoria do inventário de órgãos confirmou 19 definições recebidas, mas não semanticamente revisadas, com as cinco camadas pendentes. O horizonte adiciona os 19 órgãos, três portões e oito estados de claim ao grupo CC-1-30-1; mantém T01–T14 separados de CTC-14 e seis classes sem nome como slots BLOCKED_SOURCE.

A referência declarada data/manifestations.v6.json (SHA 0675e2190b39096b55ff97fc115ccaaca299bad1) não foi encontrada. O engine marca source_provenance_state=MISSING e cria uma rota de recuperação; não infere a fonte nem promove as definições a canônicas. A expansão estrutural adiciona 39 alvos; a rota de recuperação pode elevar a fila a 404 alvos, todos ainda não executados.
