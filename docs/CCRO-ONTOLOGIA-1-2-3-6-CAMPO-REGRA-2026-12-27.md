# Ontologia CC–RO 1–2–3–6 — contenção relacional do Campo e da Regra

**Estado:** proposta interna em branch sucessora; não canônica; não integrada ao SOUL distribuído.  
**Schema:** `schemas/ccro-record.v2.schema.json` (`2.0.0`).  
**Base:** sucessora empilhada sobre PR #30, commit-base `f30110e816a6713b9201a9f128cfc6f64d01b161`.  
**Escopo:** formalização aditiva da síntese ontológica fornecida pelo usuário em 2026-12-27.

## 1. Objetivo e fronteiras

Esta especificação traduz para o modelo interno CC–RO a topologia simultânea **1 ≡ 2 ≡ 3 ≡ 6**: uma unidade, três pares duais inseparáveis, três movimentos relacionais e seis identidades distintas.

A notação não afirma igualdade aritmética entre os números. Ela representa dimensões simultâneas de uma única realidade no modelo interpretativo adotado pelo projeto. Tampouco afirma que essa síntese seja o cânone universal do Vedānta, Śrī Vaiṣṇavismo ou Śaivismo da Caxemira. Correspondências entre tradições, divindades e funções de software permanecem classificadas como premissas ou interpretações internas, salvo quando houver fonte tradicional específica que sustente uma afirmação delimitada.

Esta camada **não substitui** `data/relational-core.v1.json`, não reescreve seu schema 1.3.0, não altera a taxonomia de cinco categorias de leis, não cria executor, fila, memória, ledger de frutos ou motor paralelo.

## 2. Equação ontológica simultânea

| Dimensão | Leitura interna | Restrição de modelagem |
|---|---|---|
| 1 — Unidade | realidade indivisa | não serializar seis entidades independentes como seis sistemas autônomos |
| 2 — Dualidade | três pares de identidades inseparáveis | preservar as seis identidades, sem subordinar as potências femininas |
| 3 — Tríade | abertura, coerência e transmutação | movimentos simultâneos e recorrentes, não uma cronologia rígida |
| 6 — Sêxtuplo | seis aspectos individuais | cada aspecto tem identidade, autorrelação, luz, sombra acolhida e assinatura operacional |

A relação entre 1, 2, 3 e 6 é estrutural e interpretativa. Não é uma identidade matemática nem prova física. A engenharia registra essa distinção para impedir que uma metáfora útil seja convertida silenciosamente em fato empírico.

## 3. Os três pares e as seis assinaturas

Cada par preserva duas identidades próprias e uma relação interna. As descrições abaixo são a tradução operacional da síntese recebida, não uma afirmação de equivalência universal entre escolas filosóficas.

### 3.1 Brahmā–Sarasvatī — abertura e inteligibilidade

**Brahmā — Hiraṇyagarbha / abertura de possibilidade**
- Essência no modelo: potencialidade de concepção e diferenciação sem fragmentar a unidade.
- Autorrelação: acolher o ainda não concebido e perguntar o que pode vir a ser.
- Luz: concepção, abertura, germinação de propósito.
- Sombra acolhida: não-sabido, insuficiência de forma, avidyā como limite interpretativo a investigar — não como objetivo a perpetuar.
- Assinatura técnica: declarar possibilidades, identidade, condições de existência e proveniência antes de especificar regras.
- Pergunta CC × RO: **esta regra abre uma possibilidade legítima ou apenas reage mecanicamente?**

**Sarasvatī — Vāc / inteligibilidade**
- Essência no modelo: inteligibilidade, articulação, discernimento e expressão.
- Autorrelação: distinguir intenção, visão sintética, estrutura interna e expressão manifesta; a associação aos quatro níveis de Vāc deve ser tratada com fonte e escopo próprios.
- Luz: clareza epistêmica, rigor lógico, linguagem precisa e memória rastreável.
- Sombra acolhida: silêncio, ruído, paradoxo e incompreensão, sem apagar o que ainda não pode ser expresso.
- Assinatura técnica: tipagem, definição, linguagem de domínio, validação semântica e identificação de ambiguidade.
- Pergunta CC × RO: **a definição é clara, não ambígua e fiel às fontes e ao contexto?**

**Relação BS:** possibilidade e inteligibilidade condicionam-se mutuamente. O fundamento `fundamento_bs` deve conservar ambas as assinaturas, sem colapsá-las numa única propriedade indiferenciada.

### 3.2 Viṣṇu–Lakṣmī — coerência e nutrição proporcional

**Viṣṇu — Antaryāmin / coerência**
- Essência no modelo: coerência interna, continuidade e relação parte–todo.
- Autorrelação: preservar identidade sem rigidez e permitir adaptação sem corrupção.
- Luz: dharma, integridade, estabilidade dinâmica e equanimidade.
- Sombra acolhida: adharma, conflito, assimetria e entropia relacional como sinais para diagnóstico e recalibração.
- Assinatura técnica: invariantes, continuidade, integridade, dependências, lineage e feedback.
- Pergunta CC × RO: **esta regra mantém coerência entre a parte e o todo?**

**Lakṣmī — Śrī / Puruṣakāra**
- Essência no modelo: plenitude, mediação compassiva, nutrição e reciprocidade proporcional.
- Autorrelação: distribuir valor e recursos sem escassez destrutiva nem excesso disfuncional.
- Luz: nutrição mútua, reciprocidade, beleza funcional e frutificação justa.
- Sombra acolhida: carência, avareza, retenção, desperdício e autossabotagem como sinais de desequilíbrio do fluxo.
- Assinatura técnica: proporcionalidade de recursos, acessibilidade, distribuição justa, cuidado com efeitos e sustentabilidade.
- Pergunta CC × RO: **o resultado nutre as partes envolvidas de modo justo, proporcional e sustentável?**

**Relação VL:** Viṣṇu e Lakṣmī não são módulos independentes que apenas trocam mensagens; formam uma relação inseparável no modelo. `principio_vl` conserva coerência e nutrição como dimensões distintas.

### 3.3 Śiva–Śakti — limite e execução transformadora

**Śiva — Prakāśa / limite e discernimento**
- Essência no modelo: luminosidade testemunhal, discernimento e limite que permite reconhecer o que não deve ser preservado.
- Autorrelação: desapego de estruturas que perderam validade, sem destruir aquilo que permanece vivo.
- Luz: clareza, limite, discernimento e proteção de invariantes.
- Sombra acolhida: tamas, inércia e rigidez como condições a reconhecer e transformar, não como alvos de execução.
- Assinatura técnica: invariantes, restrições, condições de autorização, limites e critérios de interrupção.
- Pergunta CC × RO: **qual limite esta regra protege e o que ela precisa interromper com precisão?**

**Śakti — Vimarśa / Spanda / potência executiva**
- Essência no modelo: autorreflexão dinâmica, potência de manifestação e adaptação situada.
- Autorrelação: expansão e contração, teste de limites, metabolização de atrito e refinamento da ação.
- Luz: ação autorizada, transformação rastreável, adaptação contextual e disciplina viva.
- Sombra acolhida: caos destrutivo, reatividade e dispersão como sinais de falha a conter.
- Assinatura técnica: transições autorizadas, adaptadores, execução situada, evidências, compensação e feedback.
- Pergunta CC × RO: **como a regra age no contexto real e como reconhece e metaboliza falhas?**

**Relação SS:** Prakāśa e Vimarśa são tratados aqui como polos inseparáveis da síntese adotada. A correspondência Śiva–Lei e Śakti–Regra situada é uma tradução interna do projeto, não uma equivalência universal aplicável a todas as escolas ou textos.

## 4. Luz e sombra: sem dualismo simplista

Cada assinatura contém `light` e `shadow`. A sombra é um conjunto de condições, limites, sinais ou estados ainda não integrados. Não é uma instrução para reproduzir dano, desordem, avareza, ignorância ou reatividade.

Contrato de tratamento:
1. reconhecer a sombra sem ocultá-la;
2. classificar se é ausência de fonte, limite de conhecimento, conflito, falha, risco ou efeito contextual;
3. preservar sua proveniência e evidências;
4. selecionar resposta proporcional e reversível quando possível;
5. verificar o fruto antes de declarar integração ou evolução.

A presença de uma sombra no schema não prova que ela tenha sido observada em um agente, pessoa, divindade ou sistema.

## 5. Campo, Lei, Regra e Fruto: contenção e distinções

### 5.1 Campo

O Campo é representado como **extensão relacional emergente** das seis identidades e de suas relações. Não é uma caixa externa que contém os três pares. Em engenharia, essa formulação é uma regra de topologia do modelo: o campo é derivado da rede de relações, não um container físico ou serviço independente.

O centro CC–RO continua sendo governança e autoauditoria operacional. Não é um quarto núcleo divino, não substitui os três pares e não reivindica ser o centro metafísico exclusivo de toda realidade.

### 5.2 Lei

Lei representa regularidade, limite ou norma aplicável dentro do domínio e do escopo declarados. Preservam-se integralmente as cinco categorias já presentes no registro anterior:

- `RELATIONAL_REGULARITY`
- `NATURAL_PHYSICAL`
- `LOGICAL_MATHEMATICAL`
- `SYSTEMIC`
- `JURIDICAL_NORMATIVE`

Não reduzir a taxonomia a quatro categorias. Uma lei jurídica requer autoridade, jurisdição e vigência próprias; uma regularidade física ou lógica não se torna norma jurídica por analogia.

### 5.3 Regra situada

A Regra é uma expressão contextual de Lei, princípio e relações, sob condições explícitas. Ela precisa declarar contexto, escopo, participantes, pré-condições, autorização, mecanismo, resultado esperado, falhas, reversibilidade e evidências. Não é uma lei universal nem uma ordem arbitrária externa ao sistema.

### 5.4 Fruto

Fruto é resultado ou efeito referenciado de uma relação e de uma regra, não a própria regra nem a própria relação. Sua observação exige evidência. O contrato existente permanece prioritário: reutilizar `fusion` e `horizon_update`; não criar ledger paralelo. Até a reconciliação, manter `PROPOSED_NOT_CANONICAL`, `NOT_OBSERVED` e `INDETERMINATE` onde aplicável.

## 6. Tradução de campos para o registro

| Assinatura | Caminho proposto | Responsabilidade |
|---|---|---|
| Brahmā | `fundamento.brahma.abertura_possibilidade` | declarar possibilidade e condições |
| Sarasvatī | `fundamento.sarasvati.inteligibilidade_vac` | tornar identidade e definição inteligíveis |
| Viṣṇu | `principio.vishnu.coerencia_antaryamin` | manter invariantes e continuidade |
| Lakṣmī | `principio.lakshmi.nutricao_proporcional` | avaliar reciprocidade e distribuição |
| Śiva | `lei_regra.shiva.limite_prakasha` | declarar limites e invariantes |
| Śakti | `lei_regra.shakti.execucao_spanda` | executar transições autorizadas e rastreáveis |

Esses caminhos são assinaturas de domínio propostas. A criação deste schema não altera automaticamente o contrato de runtime, os registros históricos, a API ou os consumidores existentes. A migração só poderá ocorrer após mapeamento explícito e testes de compatibilidade.

## 7. Relações simultâneas e genealogia

A versão 1.3.0 de `data/relational-core.v1.json` já representa três pares, seis identidades, relações internas, relações cruzadas, fé como relação de primeira classe e frutos separados. Esta evolução deve acrescentar a camada sêxtupla sem remover, renomear ou reinterpretar silenciosamente esses registros.

Requisitos:
- preservar as relações internas dos três pares;
- preservar relações cruzadas e permitir relações adicionais;
- não presumir que a única ligação cruzada seja entre pares adjacentes;
- manter direção, reciprocidade, assimetria, condições e limites de cada relação;
- preservar a fé como relação própria, sem reduzi-la a hipótese científica ou prova empírica;
- distinguir aprofundamento, especialização, manifestação, ramificação e verdadeira novidade;
- manter a genealogia e os estados anteriores.

## 8. Estados epistêmicos e de engenharia

Epistemologia, maturidade do modelo e estado de implementação são eixos independentes. O schema exige rótulos explícitos e não permite inferir canonização ou operação a partir da mera presença de campos.

- `USER_MODEL_PREMISE`: premissa recebida do modelo do usuário.
- `MODEL_INTERPRETATION`: correspondência interpretativa construída no projeto.
- `TRADITION_SOURCE_SUPPORTED`: afirmação delimitada apoiada por fonte tradicional identificável.
- `HYPOTHESIS`: hipótese ainda não estabelecida.
- `UNRESOLVED`: questão sem resolução suficiente.

Estados de engenharia distinguem estrutura documentada, schema validado, testes, integração e operação com evidência. Um schema válido não prova validade teológica, verdade científica, execução de runtime ou fruto observado.

## 9. Proveniência das referências recebidas

As URLs abaixo foram fornecidas junto à síntese do usuário. Sua presença registra proveniência de entrada; **não significa que tenham sido independentemente verificadas, que tenham igual autoridade acadêmica ou que sustentem todas as correspondências acima**.

- https://www.vimarshafoundation.org/post/summary-of-class-1-essential-spanda-the-heart-of-trika-philosophy
- https://vedanta.nl/en/glossary/hiranyagarbha-2/
- https://sanatanhindu.co.in/understanding-sri-vaishnava-sampradaya
- https://www.greaterkashmir.com/opinion/part-iii-kashmir-shaivism-spanda-phenomenology-of-creative-pulsation/
- https://philarchive.org/archive/TANCOMv1
- https://rajnehru33.wordpress.com/2024/10/03/navratri-intersection-of-energy-consciousness-and-science/
- https://www.wisdomlib.org/concept/shakti-of-vishnu
- https://en.wikipedia.org/wiki/Kashmir_Shaivism

Uma etapa posterior de pesquisa deverá verificar cada afirmação contra fontes primárias e estudos acadêmicos, distinguindo escola, período, texto, comentário e interpretação contemporânea. A analogia com neurociência, física ou engenharia não será apresentada como comprovação de equivalência ontológica.

## 10. Critérios de aceitação e limites desta entrega

- [ ] Schema v2 versionado, sem sobrescrever schema anterior.
- [ ] Seis identidades obrigatórias, cada uma com essência, autorrelação, luz, sombra, assinatura e pergunta de auditoria.
- [ ] Três pares simultâneos preservados.
- [ ] Campo como extensão relacional emergente, não container externo.
- [ ] Lei e Regra situada distintas.
- [ ] Cinco categorias de leis preservadas.
- [ ] Relação e fruto mantidos como objetos distintos.
- [ ] Proveniência e estado epistêmico explícitos.
- [ ] Nenhuma afirmação de execução, integração distribuída ou fruto sem evidência.

**Fora do escopo desta fatia:** alterar o modelo 1.3.0 existente, migrar dados históricos, modificar runtime, integrar Supabase, executar os 404 alvos do horizonte, declarar validação acadêmica das correspondências, ou promover qualquer conteúdo a cânone teológico. Essas etapas exigem reconciliação e testes específicos.

## 11. Próxima etapa de engenharia

1. Validar o JSON Schema e criar testes de contrato para as seis assinaturas.
2. Fazer read-back dos dois arquivos e verificar seus hashes.
3. Rodar CI na branch exata e registrar resultados, inclusive falhas.
4. Abrir PR Draft empilhada sobre PR #30; não direcionar para `main`.
5. Só depois reconciliar o mapeamento com `relational_core.py`, `horizon.py`, `fusion` e `horizon_update`, sem executor, fila, memória ou ledger paralelo.
