<!-- Preservação de fonte. Original: protocol.md; referência Biblioteca: turn21file14; linhas reportadas: 524; versão: 1. Extração textual; não alegar equivalência binária. -->

# NOU-RGO — PROTOCOLO OPERACIONAL RGO-00..RGO-12

**Rótulo:** PROPOSTA — documentação de engenharia  
**Arquivo:** `docs/protocol.md`  
**Versão proposta:** `protocol-1.0.0.md`  
**Estado:** PROPOSTA  
**Autor_role:** ENGENHEIRO  
**Evidência de execução:** `null`  
**Evidência de validação:** `null`  
**Data de emissão:** 2026-09-11  

> Este arquivo define a máquina de estados proposta para o protocolo operacional do NOU-RGO. Ele não declara implementação, execução, validação ou operação do protocolo. Tais estados somente podem ser atribuídos mediante as evidências exigidas por este próprio protocolo.

---

## 1. Escopo e posição arquitetural

O protocolo operacionaliza a Lei da Regra de Ouro como uma sequência formal de estados e transições verificáveis.

A Lei permanece a fonte geradora do sistema:

```text
F → N(F) → D(F) → C(D(F)) → I(C) → V → H
```

O protocolo define **quando** cada transformação pode ocorrer e quais condições devem ser satisfeitas para que o estado avance.

A arquitetura possui **dez módulos fixos M01–M10**. Não existe módulo M00 adicional. O ponto inicial de orquestração RGO-00 é executado pela responsabilidade ampliada de **M09 — ORQUESTRAR**.

```text
M01 DESCOBRIR
M02 REGISTRAR / INVENTARIAR
M03 TRANSFORMAR
M04 VALIDAR INTEGRIDADE
M05 MEDIR
M06 REGULAR
M07 META-AUDITAR
M08 ADAPTAR
M09 ORQUESTRAR  ← responsabilidade ampliada de RGO-00 e controle das transições
M10 PRESERVAR
```

M09 não “lembra” o protocolo por convenção humana. M09 executa uma máquina de estados formal cujo estado e cujas transições são dados verificáveis.

---

## 2. Invariantes normativas

### C1 — Preservação

Informação relevante, histórico, origem, decisão, evidência e proveniência não podem ser apagados pelo processo operacional. Uma versão posterior pode superar uma anterior, mas não pode substituí-la silenciosamente.

### C2 — Conversão acionável

Todo achado acionável deve produzir ação; a ação deve produzir capacidade; a capacidade deve ser incorporada e vinculada ao achado de origem.

### I-01 — Estado derivado de evidência

> **O estado do NOU-RGO é uma propriedade derivada de evidências, não uma propriedade declarada por um participante.**

Uma declaração pode solicitar ou propor uma transição. Ela não pode, isoladamente, produzir `EXECUTADO`, `VALIDADO` ou `OPERACIONAL`.

### I-02 — Hierarquia de evidência

```text
DECLARATION < EXECUTION_EVIDENCE < VALIDATION_EVIDENCE
```

Declarações possuem menor autoridade probatória do que evidência de execução; evidência de execução possui menor autoridade probatória do que evidência de validação.

### I-03 — Evidência contraditória

Uma evidência posterior que contradiga uma evidência anterior deve prevalecer para a determinação do estado atual, sem apagar a evidência anterior.

A detecção de contradição produz, obrigatoriamente:

```text
estado_atual → SUSPENSO
contradição → QUARENTENA_DE_ESTADO
ação obrigatória → REAUDITORIA
```

O estado anterior pode ser preservado como `ULTIMO_ESTADO_CONHECIDO`, mas não pode continuar sendo tratado como estado atual enquanto a contradição estiver aberta.

A reauditoria pode produzir:

```text
SUSPENSO → VALIDADO
SUSPENSO → CORRIGIDO
SUSPENSO → REJEITADO
```

A reversão para o último estado consistente somente é permitida quando a reauditoria produzir evidência suficiente que justifique formalmente essa reversão.

### I-04 — Fases não podem ser puladas

Uma transição cuja fase predecessora obrigatória não esteja em estado de fechamento válido deve ser rejeitada.

Exemplo:

```text
RGO-04 sem RGO-03 concluído → REJEITADO
RGO-07 sem RGO-06 concluído → REJEITADO
RGO-11 com achado pendente → REJEITADO
```

### I-05 — EXECUTADO exige evidência

Nenhum artefato pode assumir estado `EXECUTADO` se `evidencia_uri` estiver ausente, nulo, inválido ou não vinculável ao evento de execução correspondente.

### I-06 — VALIDADO exige evidência de validação

Nenhum artefato pode assumir estado `VALIDADO` se não houver evidência persistida de validação vinculada, com método, resultado e identidade do evento de validação.

### I-07 — OPERACIONAL exige validação suficiente

`OPERACIONAL` não é sinônimo de `EXECUTADO` nem de `VALIDADO`. A atribuição exige que os critérios de operação definidos para o artefato estejam satisfeitos e evidenciados.

### I-08 — Guarda não é evidência

**Guarda** é pré-condição booleana verificável antes da transição.  
**Evidência** é prova persistida de que a transição ocorreu com o resultado esperado.

Passar uma guarda não cria evidência retroativamente.

### I-09 — Falha sem dual abre lacuna

Se `D(F)` não puder ser derivado, o sistema não pode fechar o achado. Deve emitir `LACUNA_DE_DUALIDADE`, cujo próprio tratamento passa a ser objeto do protocolo.

### I-10 — Nenhum “nenhum erro” sem base suficiente

Ausência de findings não prova ausência de erro. Uma conclusão de ausência deve informar escopo, método, cobertura medida, controles positivos quando aplicáveis e limitações conhecidas.

---

## 3. Taxonomia mínima de estado

Os termos abaixo são estados do artefato/produto/processo e não rótulos narrativos:

| Estado | Significado normativo |
|---|---|
| `PROPOSTA` | Existe intenção, hipótese ou especificação ainda não demonstrada como implementação executada. |
| `CÓDIGO-FONTE` | Existe implementação em arquivo de código-fonte; isso não implica execução. |
| `EXECUTADO` | Existe evento de execução verificável e evidência bruta vinculada. |
| `VALIDADO` | Existe execução verificável + evidência de validação que satisfaz os critérios declarados. |
| `OPERACIONAL` | O artefato foi validado e atende aos critérios necessários para uso operacional no escopo declarado. |
| `SUSPENSO` | O estado atual perdeu autoridade por contradição, falha ou insuficiência material. |
| `REJEITADO` | A transição ou o artefato não satisfaz os critérios obrigatórios. |
| `QUARENTENA_DE_ESTADO` | Há conflito/contradição que impede assumir o estado anterior como atual. |

---

## 4. Contrato formal das transições RGO-00..RGO-12

### Semântica das colunas

- **GUARDA:** pré-condição booleana verificável antes da transição. Se falsa, a transição é bloqueada.
- **EVIDÊNCIA:** prova persistida que deve existir para considerar a transição concluída.
- **PRÓXIMOS ESTADOS:** estados legalmente alcançáveis depois da transição; nenhum salto implícito é permitido.

| ID | FASE | ENTRADA | SAÍDA | GUARDA | EVIDÊNCIA | PRÓXIMOS ESTADOS |
|---|---|---|---|---|---|---|
| `RGO-00` | RECEBER_ALVO | `objeto` | `alvo_validado` | `objeto != null` e `categoria` e `autor_role` válidos | registro de recebimento + `provenance_id` + identificação do alvo | `RGO-01` ou `REJEITADO` |
| `RGO-01` | AUDITORIA | `alvo_validado` | `findings[]` | método de auditoria disponível; escopo declarado; critérios de cobertura mensuráveis; controles positivos aplicados quando cabíveis; limitações declaradas | relatório de auditoria persistido + findings identificados + métricas com denominador/unidade/método | `RGO-02` ou `SUSPENSO`/`REJEITADO` |
| `RGO-02` | INVENTÁRIO | `findings[]` | `inventario` | todo finding possui ID/origem; ordem e cardinalidade preservadas | inventário persistido + vinculações de origem | `RGO-03` ou `REJEITADO` |
| `RGO-03` | CLASSIFICAÇÃO | `inventario` | `nature[]` | cada item possui natureza classificada ou é marcado explicitamente como `CLASSIFICACAO_PENDENTE` | registro de classificação por item + método/justificativa | `RGO-04` ou `REJEITADO` |
| `RGO-04` | DUAL | `nature[]` | `dual[]` | cada finding possui dual funcional identificável; se não houver, emitir `LACUNA_DE_DUALIDADE` e não fechar o finding | `dual_id` por finding ou registro formal da lacuna + seu tratamento | `RGO-05`, `LACUNA_DE_DUALIDADE` ou `REJEITADO` |
| `RGO-05` | CAPACIDADE | `dual[]` | `capability[]` | cada dual possui capacidade associada e critério de impossibilidade definido | contrato/schema da capacidade + `capability_id` + critério de impossibilidade | `RGO-06` ou `REJEITADO` |
| `RGO-06` | APLICAÇÃO | `capability[]` | `applied[]` | capacidade aplicável ao alvo; autorização presente; contrato de aplicação satisfeito | log de aplicação + resultado + evidência de execução | `RGO-07`, `SUSPENSO` ou `REJEITADO` |
| `RGO-07` | VALIDAÇÃO | `applied[]` | `validated[]` | critérios de validação definidos; independência suficiente para o caso; evidência de execução disponível | resultado de validação + método + identidade do validador/agente + evidência persistida | `RGO-08`, `SUSPENSO` ou `REJEITADO` |
| `RGO-08` | PERSISTÊNCIA | `validated[]` | `history` | estrutura append-only disponível; integridade do registro verificável | evento persistido + hash + vínculo de proveniência + verificação de integridade | `RGO-09` ou `REJEITADO` |
| `RGO-09` | REAUDITORIA | `history` | `audit2` | histórico íntegro; escopo de reauditoria definido | segunda auditoria persistida + findings residuais + comparação com estado anterior | `RGO-10`, `SUSPENSO` ou `REJEITADO` |
| `RGO-10` | AUTOAPLICAÇÃO | `audit2` | `meta` | protocolo e seus próprios artefatos entram no escopo; transições não podem ser justificadas apenas por autodeclaração | meta-auditoria + findings do próprio protocolo + tratamento | `RGO-11`, `SUSPENSO` ou `REJEITADO` |
| `RGO-11` | FECHAMENTO | `meta` | `closure` | nenhum finding aberto obrigatório; duals/capacidades registrados; evidências requeridas presentes; integridade preservada; nenhuma contradição aberta | certificado/registro de fechamento + lista de critérios satisfeitos + hash do estado fechado | `RGO-12` ou `REJEITADO` |
| `RGO-12` | NOVO_ALVO | `closure` | `target(n+1)` | fechamento válido e definição explícita do próximo alvo | registro do novo alvo + vínculo `closure → target(n+1)` | `RGO-00` |

---

## 5. Enforcement de artefatos

Todo artefato produzido ou registrado pelo NOU-RGO deve possuir, no mínimo:

```text
artifact {
  artifact_id: string,
  categoria: PROPOSTA | CÓDIGO-FONTE | EXECUTADO | VALIDADO,
  autor_role: OPERADOR | ENGENHEIRO | SISTEMA | REGISTRO,
  estado: PROPOSTA | EXECUTADO | VALIDADO | OPERACIONAL | SUSPENSO | REJEITADO,
  created_at_utc: timestamp,
  provenance_id: string,
  evidencia_uri: string | null,
  evidence_hash: string | null
}
```

### Regras obrigatórias

```text
categoria ausente          → REJEITADO
autor_role ausente         → REJEITADO
provenance_id ausente      → REJEITADO para artefato derivado
EXECUTADO + evidencia_uri=null → REJEITADO
VALIDADO + evidencia_uri=null  → REJEITADO
EXECUTADO + evidence_hash=null  → REJEITADO, salvo perfil formalmente isento
VALIDADO + validation_evidence ausente → REJEITADO
```

`evidencia_uri` deve apontar para uma evidência concreta e persistida; o campo não vale como prova apenas por estar preenchido.

---

## 6. Separação de papéis

Os papéis são entidades distintas:

```text
OPERADOR   ≠ ENGENHEIRO ≠ SISTEMA ≠ REGISTRO
```

### `OPERADOR`
Pessoa que fornece entrada, solicita ação ou exerce autoridade operacional dentro do escopo autorizado.

### `ENGENHEIRO`
Pessoa ou agente responsável por projeto, especificação, implementação ou alteração técnica.

### `SISTEMA`
Componente automatizado que executa operações dentro de seu contrato e autorização.

### `REGISTRO`
Representação persistida de evento/evidência; não é agente autorizador.

Toda ação de produção deve identificar o `autor_role`. A ausência desse campo bloqueia a aceitação do artefato.

A identidade do papel não concede autoridade por si só. A ação deve satisfazer a política de autorização vigente.

---

## 7. Promoção de prompt para requisito

Um prompt é preservado como **evidência histórica de origem**. Ele não é automaticamente requisito.

A promoção `PROMPT → REQUISITO` somente é permitida quando todas as seis condições forem verdadeiras:

1. **Origem identificada:** o prompt possui `prompt_id`, origem e timestamp.
2. **Sem conflito com C1:** não exige apagamento indevido de informação/histórico/proveniência.
3. **Sem conflito com C2:** não destrói a obrigação de converter achados acionáveis em capacidades.
4. **Natureza declarada:** intenção/natureza técnica do pedido foi classificada.
5. **Conflitos resolvidos e documentados:** conflitos com requisitos existentes possuem decisão registrada.
6. **Independência da autoridade do autor:** a promoção não ocorre somente porque o autor tem autoridade ou insistência; deve haver justificativa auditável de engenharia.

A promoção deve produzir uma cadeia rastreável:

```text
PROMPT
  → PROMPT_AUDIT
  → REQUISITO
  → CONTRATO
  → IMPLEMENTAÇÃO
  → TESTE
  → EVIDÊNCIA
```

Cada transição possui ID próprio e `provenance_id` compartilhável para reconstrução da genealogia.

Um prompt rejeitado **também recebe `provenance_id`**. A rejeição é parte do histórico e deve conter o motivo da rejeição.

---

## 8. EngineeringProvenanceRegistry — schema mínimo e cardinalidade

O registro de proveniência é obrigatório para reconstrução da genealogia entre origem, requisito, contrato, implementação, teste e evidência.

### Chave primária

```text
provenance_id — UUID/identificador único e imutável
```

### Schema mínimo

```text
EngineeringProvenanceRegistry {
  provenance_id: string PK,
  source_type: PROMPT | REQUIREMENT | CONTRACT | IMPLEMENTATION | TEST | EVIDENCE | DECISION,
  source_id: string,
  source_hash: string | null,
  parent_provenance_ids: string[],
  derived_requirement_ids: string[],
  derived_contract_ids: string[],
  implementation_ids: string[],
  test_ids: string[],
  evidence_ids: string[],
  author_role: OPERADOR | ENGENHEIRO | SISTEMA | REGISTRO,
  decision_status: ACCEPTED | REJECTED | SUPERSEDED | SUSPENDED,
  rejection_reason: string | null,
  conflict_resolution_id: string | null,
  created_at_utc: timestamp,
  supersedes_provenance_id: string | null
}
```

### Cardinalidade normativa

- **Prompt → requisito:** N:1 permitido. Vários prompts podem sustentar um requisito.
- **Requisito → contrato:** N:N permitido. Um requisito pode contribuir para vários contratos e um contrato pode consolidar vários requisitos.
- **Contrato → implementação:** 1:N permitido. Uma implementação pode ter versões/realizações distintas; cada uma precisa de identidade própria.
- **Implementação → teste:** N:N permitido. Um teste pode cobrir múltiplas implementações e uma implementação pode possuir múltiplos testes.
- **Teste → evidência:** N:N permitido. Uma evidência pode sustentar múltiplos testes; cada vínculo deve declarar a relação.
- **Prompt rejeitado:** mantém `provenance_id`, `decision_status=REJECTED` e `rejection_reason` obrigatório.

Nenhuma relação deve ser inferida apenas por proximidade textual. Cada vínculo deve ser explícito no registro.

---

## 9. Contradição de evidências e reconciliação de estado

Quando nova evidência contradizer a evidência que sustenta o estado atual:

```text
1. registrar a nova evidência;
2. preservar a evidência anterior;
3. marcar a relação como CONTRADICTORY;
4. suspender a autoridade do estado atual;
5. abrir QUARENTENA_DE_ESTADO;
6. iniciar REAUDITORIA;
7. produzir novo estado somente após critério de resolução satisfeito.
```

O sistema não deve simplesmente sobrescrever o estado anterior.

A sequência mínima é:

```text
ESTADO_ATUAL
    ↓
CONTRADIÇÃO DETECTADA
    ↓
SUSPENSO / QUARENTENA
    ↓
REAUDITORIA
    ↓
ESTADO RESOLVIDO
```

A reauditoria deve decidir explicitamente entre manutenção, correção, rejeição ou eventual retorno ao último estado consistente.

---

## 10. Métricas e evidências

Toda métrica usada para sustentar uma conclusão deve declarar, no mínimo:

```text
metric_id
value
unit
denominator
method
scope
source
timestamp_utc
```

Consequências:

- `coverage = 1.0` sem método, escopo e denominador não é prova suficiente de correção.
- percentuais sem população/denominador explícito são inválidos como evidência quantitativa.
- afirmações de independência devem declarar as dimensões usadas e possíveis dimensões compartilhadas.
- requisitos de desempenho não podem ser tratados como fatos medidos enquanto não houver benchmark correspondente.

---

## 11. Duales, capacidades e fechamento

Para cada finding:

```text
Finding
  → Natureza
  → Dual funcional
  → Capability
  → Critério de impossibilidade
  → Aplicação
  → Teste
  → Validação
  → Persistência
```

O **critério de impossibilidade** deve expressar a propriedade que, quando satisfeita, torna a classe de erro correspondente estruturalmente impossível ou significativamente bloqueada dentro do escopo declarado.

Exemplo abstrato:

```text
F: execução declarada sem evidência
D(F): vínculo obrigatório entre execução e evidência
C(D): ExecutionEvidenceBinding
ImpossibilityCriterion:
  estado EXECUTADO é estruturalmente rejeitado quando não existe evidência vinculada
```

Detectar uma falha sem aplicar seu dual não fecha o ciclo.

---

## 12. Critério de congelamento e versionamento

O protocolo utiliza **SemVer**.

Formato:

```text
protocol-MAJOR.MINOR.PATCH.md
```

### Congelamento de uma versão

Uma versão pode ser congelada somente quando:

1. todos os achados conhecidos da rodada anterior possuem tratamento;
2. cada achado tratado possui dual;
3. cada dual aplicável possui capacidade registrada;
4. contratos e guards da versão estão completos;
5. invariantes necessárias estão definidas;
6. artefatos obrigatórios possuem `categoria` e `autor_role`;
7. `EXECUTADO` e `VALIDADO` estão sujeitos a enforcement de evidência;
8. o próprio protocolo foi auditado;
9. a evidência dessa auditoria está registrada;
10. não há contradição aberta que impeça o fechamento da versão.

### Regras pós-congelamento

- **PATCH:** correção compatível que não altera semântica normativa.
- **MINOR:** extensão compatível que acrescenta capacidade/protocolo sem quebrar contratos existentes.
- **MAJOR:** alteração incompatível em estados, guards, contratos ou semântica normativa.

Uma nova versão **nunca altera silenciosamente** uma versão congelada.

Exemplo:

```text
protocol-1.0.0.md  ← congelada
protocol-1.0.1.md  ← refinamento posterior
```

A versão anterior permanece preservada conforme C1.

Importante: um achado novo não “reabre” silenciosamente uma versão já congelada. Ele é registrado como novo achado e tratado na versão sucessora correspondente.

---

## 13. Condições de fechamento do protocolo

### Fechamento local

O protocolo é localmente fechado quando, dentro do seu escopo:

```text
findings obrigatórios abertos = 0
AND
transições obrigatórias formalizadas = 1
AND
invariantes obrigatórias definidas = 1
AND
regras de enforcement definidas = 1
AND
critério de versionamento definido = 1
AND
proveniência definida = 1
```

### Fechamento canônico

O protocolo somente pode ser tratado como **CÓDIGO-FONTE canônico** após:

```text
PROPOSTA
→ revisão independente
→ implementação/adoção correspondente
→ execução
→ evidência bruta
→ validação
→ reauditoria
→ fechamento
```

Até lá, este arquivo continua `PROPOSTA`.

---

## 14. Proibições explícitas

É proibido:

```text
1. declarar EXECUTADO sem evidência bruta vinculada;
2. declarar VALIDADO usando apenas declaração de execução;
3. usar uma evidência antiga para encobrir evidência posterior contraditória;
4. tratar guard satisfeita como prova da transição;
5. promover prompt a requisito sem os critérios definidos;
6. inferir proveniência por proximidade textual sem vínculo registrado;
7. apagar uma versão congelada para substituí-la por versão nova;
8. atribuir estado operacional baseado somente em texto descritivo;
9. avançar para uma fase sem satisfazer a guarda da fase anterior;
10. tratar ausência de finding como prova absoluta de ausência de erro.
```

---

## 15. Registro de estado deste arquivo

```text
artifact_id: NOU-RGO-PROTOCOL-1.0.0-PROPOSAL
categoria: PROPOSTA
autor_role: ENGENHEIRO
estado: PROPOSTA
evidencia_uri: null
evidence_hash: null
provenance_id: PENDENTE_DE_REGISTRO_EXECUTÁVEL
execution_evidence: null
validation_evidence: null
canonical: false
```

**Nota de integridade:** este arquivo não declara que qualquer implementação do protocolo já tenha sido executada, validada ou colocada em operação.