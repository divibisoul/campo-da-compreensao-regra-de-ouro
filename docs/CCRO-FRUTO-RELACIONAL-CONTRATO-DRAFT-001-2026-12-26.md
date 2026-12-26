# Contrato do Fruto Relacional — proposta aditiva CC–RO

**Data:** 2026-12-26  
**Estado:** PROPOSTA DE CONTRATO; NÃO CANONIZADA; NÃO IMPLEMENTADA.  
**Vínculo:** PR #11, em reconciliação com o PR #10.  
**Objetivo:** representar o resultado emergente de uma relação sem criar novo motor, módulo ou verificador paralelo.

## 1. Definição

**Fruto relacional** é o resultado, efeito ou transformação observável — ou ainda indeterminado — produzido por uma interação entre participantes dentro de um contexto e sob determinadas condições.

O fruto pode ser:
- conhecimento, descoberta ou nova perspectiva;
- capacidade, método, ferramenta, regra ou configuração;
- preservação de um mecanismo que já funcionava;
- correção, prevenção, reparo ou contenção;
- efeito adverso, custo, dano, conflito ou perda;
- resultado misto ou neutro;
- efeito ainda não observado ou não sustentado.

A existência de um fruto não significa que ele seja benéfico. Acolher o fruto significa registrá-lo e investigá-lo; não aprová-lo, repeti-lo ou propagá-lo automaticamente.

A relação é o processo; o fruto é o resultado; a próxima condição de estado é o que o sistema se torna depois de avaliar e reinvestir o resultado. Esses três conceitos não devem ser fundidos.

## 2. Relação com o material já existente

O Backup Mestre, seção 50, e o documento de fusão Causa–Efeito descrevem:
- causa como impulso, ação, condição ou conjunto de condições;
- efeito como frutificação, desdobramento, maturação e retorno, imediato ou diferido;
- efeito que pode tornar-se nova causa;
- lei como princípio que configura a relação causal;
- executor/administrador como papel possível em algumas tradições, não requisito universal.

Na branch do PR #10, o objeto fusion já registra:
- decisão de fusão;
- capacidades;
- relações;
- efeitos;
- custos e riscos;
- lacunas residuais;
- avaliação de propagação;
- next_state com o que permanece, muda, expande, continua indeterminado e fundamenta o próximo ciclo.

O objeto horizon_update já registra:
- preservação do horizonte anterior;
- o que permanece;
- o que muda;
- o que se expande;
- o que permanece indeterminado;
- alvos relacionados revisados;
- retorno temporal e releveling.

Portanto, o fruto não começa do zero. A proposta é tornar explícita a identidade relacional e a distribuição de efeitos que hoje aparecem parcialmente em fusion e horizon_update.

## 3. Distinções obrigatórias

| Elemento | Pergunta | Registro existente/proposto |
|---|---|---|
| Participantes | Quem/o que participa, com qual identidade e papel? | referências tipadas de participantes |
| Relação | Qual interação ocorreu, em qual contexto e por qual mecanismo? | relação tipada e proveniência |
| Causa/condições | Que entradas e condições participaram do processo? | absorption, object_profile, cause_refs |
| Lei/regra | Que contrato, princípio ou regra configurou a interação? | law_refs e formula_trace |
| Executor | Existe agente executor/administrador nesta tradição ou processo? | referência opcional; nunca presumida universalmente |
| Efeito/fruto | O que emergiu e quais efeitos foram observados? | relational_fruit proposto |
| Next state | O que o sistema passa a ser após avaliar/reinvestir o fruto? | fusion.next_state |
| Retorno | Como a compreensão volta ao horizonte e às relações afetadas? | horizon_update |

A relação não é reduzida a uma seta. A causa não é sempre uma intenção. O executor não é obrigatório. O efeito não é automaticamente prêmio, punição, propósito ou prova de consciência.

## 4. Subobjeto proposto

O contrato abaixo é um desenho para discussão. Não deve ser inserido em produção antes de versionamento, reconciliação com PR #10 e testes de compatibilidade.

~~~json
{
  "schema_version": "1.1.0",
  "relational_fruit": {
    "fruit_id": "FRUIT-<cycle>-<target>-<sequence>",
    "status": "OBSERVED",
    "classification": "MIXED",
    "relation_ref": {
      "namespace": "RELATION",
      "id": "<typed-relation-id>",
      "relation_type": "<explicit-relation-type>"
    },
    "participants": [
      {
        "namespace": "PERSON_OR_SYSTEM_OR_TOOL_OR_ARTIFACT",
        "id": "<typed-participant-id>",
        "role": "<role-in-this-interaction>"
      }
    ],
    "context": {
      "scope": "<bounded-scope>",
      "conditions": ["<condition>"],
      "temporal_scope": "IMMEDIATE_AND_DELAYED"
    },
    "causal_roles": {
      "cause_refs": ["<typed-cause-ref>"],
      "law_refs": ["<typed-rule-or-law-ref>"],
      "executor_ref": null
    },
    "effect": {
      "summary": "<observed-or-hypothesized-result>",
      "observable_outputs": ["<output>"]
    },
    "effects_on": {
      "participants": [
        {
          "participant_ref": "<typed-participant-ref>",
          "effect": "<effect-on-this-participant>",
          "evidence_refs": [
            {
              "path": "<relative-evidence-path>",
              "sha256": "<sha256>"
            }
          ]
        }
      ],
      "relationship": ["<effect-on-the-relationship>"],
      "shared_field": ["<effect-on-the-shared-field>"]
    },
    "evidence_refs": [
      {
        "path": "<relative-evidence-path>",
        "sha256": "<sha256>"
      }
    ],
    "uncertainties": ["<unknown-or-alternative-explanation>"],
    "costs_and_risks": ["<cost-or-risk>"],
    "reversibility": "PARTIAL",
    "repair_or_containment": ["<repair-or-containment-action>"],
    "reinvestment": {
      "strategy": "IMPROVE",
      "reason": "<why-this-strategy-is-justified>",
      "capability_ids": ["<existing-or-new-capability-id>"]
    },
    "next_state_ref": "<fusion.next_state-reference>"
  }
}
~~~

### 4.1 Estados independentes

O campo status descreve a maturidade da evidência:
- HYPOTHESIS;
- OBSERVED;
- VALIDATED;
- UNSUPPORTED;
- NOT_OBSERVED.

O campo classification descreve o tipo de efeito:
- BENEFICIAL;
- ADVERSE;
- MIXED;
- NEUTRAL;
- INDETERMINATE.

Esses campos são independentes. Um fruto OBSERVED pode ser ADVERSE ou MIXED. Um fruto HYPOTHESIS pode ser BENEFICIAL como expectativa, mas não deve ser apresentado como efeito observado. NOT_OBSERVED não significa que a relação não existe; significa que o resultado ainda não foi observado no escopo.

### 4.2 Namespace obrigatório

Cada participante e relação deve ser tipado por namespace. O ID literal P16 pode identificar o princípio P16 no manifesto de horizonte ou o objeto P16=Chuva na planilha de dependências. O contrato não deve aceitar referência sem tipo.

### 4.3 Evidência

O novo campo deve reutilizar engine_v2.verify_evidence_refs:
- caminho relativo seguro;
- arquivo existente dentro do diretório de evidências;
- SHA-256 correspondente.

Uma referência textual, URL, rótulo ou declaração do executor não substitui o arquivo de evidência verificável exigido pelo motor. Se a evidência estiver em sistema externo, deve haver um artefato/manifesto local que registre a fonte externa e seu identificador de versão.

## 5. Relação com fusion e horizon_update

A recomendação é:
- manter fusion como decisão de integração e efeitos;
- adicionar relational_fruit como subobjeto de fusion, caso os testes demonstrem que o campo não duplica os efeitos já registrados;
- manter fusion.next_state como estado sucessor após o reinvestimento;
- manter horizon_update como retorno do aprendizado ao horizonte e às relações afetadas;
- ligar relational_fruit a horizon_update por referência estável.

O fruto não é igual a next_state:
- **fruto:** resultado da interação;
- **next_state:** condição do sistema depois que o fruto foi avaliado e reinvestido.

O fruto não é igual à relação:
- **relação:** processo/interação;
- **fruto:** resultado produzido por esse processo.

O fruto não é igual à fusão:
- **fusão:** decisão e operação de integrar capacidades/elementos;
- **fruto:** resultado emergente que pode decorrer da fusão ou de outra relação.

## 6. Aplicação do CTC ao próprio fruto

| CTC | Pergunta sobre o fruto |
|---|---|
| 01 Identidade | Qual é o resultado e qual é sua identidade estável? |
| 02 Semântica | O que significa “fruto” neste domínio e o que não significa? |
| 03 Proveniência | De qual interação, fonte, ciclo e versão surgiu? |
| 04 Contexto | Em que condições e escopo foi produzido? |
| 05 Estrutura | Quais componentes e efeitos o constituem? |
| 06 Mecanismo | Como a relação produziu o resultado? |
| 07 Interfaces | Quais participantes, ferramentas e relações foram afetados? |
| 08 Causalidade | Que causas/condições sustentam a atribuição do efeito? |
| 09 Tempo/escala | O efeito é imediato, diferido, local ou sistêmico? |
| 10 Evidência | Que arquivos, observações, testes e hashes sustentam a afirmação? |
| 11 Incerteza | Que alternativas, contradições ou efeitos desconhecidos permanecem? |
| 12 Consequências | Quais efeitos ocorreram nos participantes, relação e campo? |
| 13 Ética | Há dano, assimetria, consentimento, dever de reparo ou risco de propagação? |
| 14 Metacompreensão | Como o avaliador pode estar interpretando incorretamente o fruto? |

## 7. Aplicação simultânea das três lentes

- **Brahmā–Sarasvatī:** nomear o resultado, distinguir suas partes, produzir conhecimento e registrar sua origem.
- **Viṣṇu–Lakṣmī:** preservar o que funcionou, sustentar os efeitos benéficos e nutrir a continuidade sem esconder custos.
- **Śiva–Pārvatī/Śakti:** transformar efeitos, corrigir danos e devolver ao campo a potência de evolução; Kālī permanece como extensão de transformação, sem substituir Lakṣmī na Tridevī clássica.

As três lentes são simultâneas. Nenhuma delas autoriza classificar o fruto como benéfico sem evidência. A aplicação deve preservar a tradição e o escopo de cada relação.

## 8. Aplicação das quatro operações

- **CC×RO:** compreender o fruto, seu contexto, seus limites e seus efeitos.
- **RO×CC:** metabolizar o resultado, preservar a proveniência e decidir o reinvestimento.
- **CC×CC:** auditar se a interpretação do fruto está confundindo correlação, causalidade, analogia, intenção ou propósito.
- **RO×RO:** auditar o próprio classificador, validador, decisão de reinvestimento e propagação do fruto.

Cada operação exige resultado, autoaplicação e evidência conforme o contrato do PR #10.

## 9. Reinvestimento sem criação compulsória

A decisão deve reutilizar a taxonomia já existente:
- REUSE;
- IMPROVE;
- MERGE;
- CREATE;
- JUSTIFIED_NONE.

RETAIN_AS_CONTEXT pode ser uma disposição de assimilação para entradas não acionáveis, mas não substitui a decisão de capacidade. Não criar ferramenta só para demonstrar evolução. O fruto pode justificar preservar um mecanismo bem-sucedido, manter uma hipótese aberta ou não alterar o sistema.

## 10. Testes mínimos propostos

1. Fruto sem evidência não pode ser VALIDATED.
2. Efeito misto não pode ser reduzido a BENEFICIAL ou ADVERSE sem justificativa.
3. Executor opcional não pode bloquear tradições/processos sem executor pessoal.
4. P16 princípio e P16 Chuva precisam de namespaces diferentes.
5. Efeitos sobre participantes, relação e campo devem ser distinguíveis.
6. NOT_OBSERVED não pode ser tratado como prova de ausência de relação.
7. Caminho de evidência fora do diretório e SHA-256 incorreto devem falhar.
8. next_state não pode ser confundido com o fruto.
9. A atualização deve preservar versões e histórico anteriores.
10. Um fruto local não pode fechar o horizonte global de 364 alvos.
11. A cobertura de três lentes deve verificar identidade e relação, não apenas quantidade de registros.
12. A revisão temporal e tridimensional deve usar um único caminho canônico no registro persistido.

## 11. Aplicação ao fruto desta interação

FRUIT-CANDIDATE-001 permanece um fruto documental local:
- resultado observado: recuperação do CTC, colisão P16, inventário de namespaces, recuperação do motor de horizonte e identificação de lacunas;
- classificação: MISTO — ganho documental com findings e pendências;
- maturidade: OBSERVED no escopo desta interação, não VALIDATED como arquitetura global;
- efeitos: atualização de documentos e compreensão da arquitetura; nenhum runtime alterado;
- reinvestimento: PR #11, reaproveitamento de fusion/horizon_update e revisão futura do contrato;
- próximo estado: o projeto passa a distinguir fruto, fusão e next_state sem criar motor duplicado.

Este registro é ilustrativo e ainda não é um objeto JSON persistido nem uma entidade canônica.

## 12. Critérios de promoção

O contrato só pode passar de PROPOSTO para IMPLEMENTADO quando:
- PR #10 e PR #11 forem reconciliados;
- o esquema de horizonte tiver uma única fonte de verdade para tempo/releveling;
- os namespaces estiverem tipados;
- os campos de fruto forem compatíveis com fusion e horizon_update;
- testes positivos, negativos, de regressão e de persistência forem aprovados;
- a evidência for verificável;
- nenhum estado global for promovido por um resultado local.

**Conclusão:** o fruto deve nascer do processo de relação e fusão que já existe. A proposta formaliza o resultado e seus efeitos; não cria uma nova autoridade, módulo ou motor. A própria especificação permanece sujeita ao CTC e à Regra de Ouro.

## 13. Sobreposição com a planta estrutural recuperada

A planta `SOUL-STRUCTURAL-OVERLAY-RECOVERED-MATERIAL-001` utiliza este contrato como viga para registrar os efeitos que emergem das relações entre fundamentos, habilidades, regras, órgãos, ferramentas, agentes e contextos. A planta não transforma toda correspondência simbólica em relação causal: cada aresta continua exigindo tipo, contexto, mecanismo, temporalidade, evidência, confiança e limites.

A planta reforça a distinção entre participante, relação, fruto e next_state; exige profundidade R0–R5 por aresta; preserva frutos adversos, mistos, neutros e indeterminados; e proíbe a criação automática de ferramenta ou regra a partir de qualquer fruto. O fruto pode tornar-se nó candidato e gerar novas relações, mas sua genealogia deve permanecer ligada à relação de origem.

**Relação:** contrato de fruto ↔ planta estrutural ↔ 3×1 ↔ Escada/Vacina. **Estado:** vínculo documental; o contrato de fruto permanece PROPOSTO, NÃO CANONIZADO e NÃO IMPLEMENTADO.


## 14. Sobreposição do Manual Volume I: fruto, comunicação e geração de regra

O Manual integral estabelece a ordem de dependência e o início pela experiência; a planta estrutural acrescenta a hipótese de que a RO precisa mediar meios de comunicação para sustentar relações e avaliar seus frutos. Este contrato permanece aditivo e PROPOSTO.

O fruto pode revelar uma necessidade comunicacional, produzir uma nova interface/protocolo/linguagem, ou fundamentar uma regra. Essas possibilidades são distintas: (1) o fruto é o resultado da relação; (2) o meio de comunicação é a capacidade/interface que permite a troca e o feedback; (3) a regra é um contrato normativo que orienta relações; (4) o next_state é a condição posterior ao reinvestimento avaliado.

A avaliação deve perguntar: qual relação produziu o fruto; que meio foi utilizado ou faltou; qual falha/necessidade foi observada; que evidência sustenta essa leitura; quem/que identidade foi afetada; quais efeitos ocorreram na relação e no campo; se a solução requer preservar, melhorar, combinar ou criar um meio; e se há justificativa suficiente para promover uma regra. Uma regra nova deve incluir finalidade, escopo, participantes, relação-alvo, meio de comunicação requerido, condições de aplicação, feedback, falhas/recuperação, critérios de avaliação e proveniência.

Não criar regra automaticamente a partir de fruto. O fruto pode resultar em ferramenta, capacidade, relação, correção, descoberta, hipótese, pergunta, registro, ou nenhuma alteração. A decisão de promoção deve permanecer rastreável e reversível quando possível.



## Frutos da integração Clareira–Omega–Vagus–Mesh

A auditoria `SOUL-CLAREIRA-SOULETR-AUDITORIA-FORENSE-SOBREPOSICAO-2026-12-26.md` produz frutos tipados que não devem ser confundidos com a relação ou com uma regra nova: (a) finding de divergência de versão/topologia; (b) finding de telemetria modelada versus física; (c) finding de autoridade/owner distribuído; (d) contrato de integração candidato entre packet Clareira, VagusNerveBus e Soul Mesh; (e) requisito de AndroidAdapter por capacidade; (f) requisito de persistência e audit trail durável; (g) critérios de testes/benchmark.

Esses frutos permanecem DOCUMENTADOS/PROPOSTOS, não promovidos automaticamente. Cada um deve manter origem, destino, relação, contexto, evidência, efeito, risco, confiança e rota de validação. A RO decide separadamente se algum fruto exige correção, ferramenta, contrato, habilidade ou regra candidata.
