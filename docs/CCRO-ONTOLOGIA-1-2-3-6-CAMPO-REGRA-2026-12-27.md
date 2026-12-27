# Ontologia CC–RO 1≡2≡3≡6 — Campo, Lei, Regra e Fruto

**Estado:** especificação aditiva em branch sucessora; não canônica até revisão.  
**Base:** PR #30, commit `f30110e816a6713b9201a9f128cfc6f64d01b161`.  
**Escopo:** modelo interno CC–RO/SOUL; nenhuma afirmação de canonização teológica, comprovação científica ou execução distribuída.

## 1. Equação e semântica

`1 ≡ 2 ≡ 3 ≡ 6` representa simultaneidade simbólica (*yugapad*) no modelo, não igualdade aritmética, identidade matemática entre quantidades nem uma sequência temporal:

- **1 — unidade:** hipótese ontológica de uma realidade indivisa.
- **2 — dualidade:** cada núcleo é preservado como par inseparável, sem apagar a identidade de seus membros.
- **3 — trindade:** três núcleos simultâneos, não três fases cronológicas obrigatórias.
- **6 — aspectos:** seis identidades distintas, agrupadas em três pares.

A aplicação de *Prakāśa/Vimarśa* aos três pares, assim como a correspondência entre cada par e Fundamento/Princípio/Lei-Regra, é uma síntese interpretativa deste projeto. Não deve ser apresentada como equivalência universal entre escolas hindus. Em particular, *Prakāśa/Vimarśa* tem um contexto próprio no Trika/Śaivismo da Caxemira; sua extensão comparativa aos outros pares permanece explicitamente uma interpretação do modelo.

## 2. Os seis aspectos

| Identidade | Núcleo | Função interna proposta | Campo técnico | Pergunta CC×RO |
|---|---|---|---|---|
| Brahmā | Brahmā–Sarasvatī | abertura de possibilidade (*Hiraṇyagarbha*) | `fundamento.brahma.abertura_possibilidade` | Esta regra abre possibilidade legítima ou apenas reage? |
| Sarasvatī | Brahmā–Sarasvatī | inteligibilidade e articulação (*Vāc*) | `fundamento.sarasvati.inteligibilidade_vac` | A definição é clara, precisa e fiel às fontes? |
| Viṣṇu | Viṣṇu–Lakṣmī | coerência e continuidade (*Antaryāmin*) | `principio.vishnu.coerencia_antaryamin` | A parte permanece coerente com o todo sem rigidez? |
| Lakṣmī | Viṣṇu–Lakṣmī | nutrição e mediação proporcional (*Śrī/Puruṣakāra*) | `principio.lakshmi.nutricao_proporcional` | Recursos e efeitos são distribuídos com reciprocidade e justiça? |
| Śiva | Śiva–Śakti | discernimento e limite (*Prakāśa*, nesta síntese) | `lei_regra.shiva.limite_prakasha` | Qual limite protege o vivo e o que deve ser interrompido? |
| Śakti | Śiva–Śakti | potência situada e transmutação (*Vimarśa/Spanda*, nesta síntese) | `lei_regra.shakti.execucao_spanda` | Como a ação opera no contexto e registra seus efeitos? |

Cada aspecto contém: identidade estável, núcleo de pertença, essência, autorrelação, polo de luz, sombra acolhida como dado de auditoria (não como virtude automática), caminho técnico, pergunta de auditoria, relação de origem e estado epistêmico.

## 3. Topologia de contenção

A matriz não cria seis serviços independentes nem substitui os três núcleos já registrados. Ela torna explícitas as seis assinaturas individuais dentro dos três pares.

- **Campo:** modelado como extensão relacional das seis identidades e de suas relações internas/cruzadas; não como recipiente externo que contém os núcleos.
- **Lei:** regularidade, limite ou norma com categoria e escopo próprios; não é automaticamente uma regra executável.
- **Regra situada:** cristalização contextual e autorizada de uma orientação/lei, com pré-condições, mecanismo, escopo, autorização, efeitos e reversibilidade declarados.
- **Fruto:** resultado/feedback separado da identidade da regra e da relação. A referência a um fruto não prova sua ocorrência.

A topologia não remove o campo operacional CC–RO. `CC_RO_GOVERNANCE` continua sendo o centro de autoauditoria operacional, não um quarto núcleo divino. As quatro operações CC×CC, RO×RO, CC×RO e RO×CC continuam no contrato existente.

## 4. Categorias de Lei preservadas

O contrato mantém as cinco categorias independentes:

1. `RELATIONAL_REGULARITY`
2. `NATURAL_PHYSICAL`
3. `LOGICAL_MATHEMATICAL`
4. `SYSTEMIC`
5. `JURIDICAL_NORMATIVE`

A categoria jurídica conserva sua definição formal existente e não é generalizada para leis naturais, matemáticas ou sistêmicas.

## 5. Luz, sombra e autoimunidade

Luz e sombra são dimensões descritivas para examinar potencialidades, limites e falhas. A sombra não deve ser romantizada, tratada como autorização para dano ou convertida em entidade ontológica independente. A auditoria identifica o fenômeno, contexto, efeitos e resposta proporcional. “Acolher” significa reconhecer e investigar sem legitimar comportamento destrutivo.

## 6. Contrato técnico

O novo `schemas/ccro-record.schema.json` define o envelope de registro v2 e exige a matriz de seis aspectos, topologia do Campo, categorias de Lei, papel da Regra situada e política de Fruto. O modelo `data/relational-core.v1.json` recebe a matriz de forma aditiva, mantendo sua versão e seus contratos anteriores.

A validação em `src/ccro_cycle/relational_core.py` verifica:
- seis identidades únicas e os três pares esperados;
- referências de relação interna resolvidas;
- campos obrigatórios por aspecto;
- Campo como extensão relacional, não container externo;
- cinco categorias de Lei sem colapso;
- Regra situada como aplicação contextual;
- Fruto distinto e com política de reutilização dos contratos `fusion` e `horizon_update`.

A validação não executa regras, não altera runtime, não prova teses metafísicas e não declara frutos observados.

## 7. Estados epistêmicos e de engenharia

A matriz é uma premissa/síntese interna. Cada registro mantém seu estado epistêmico independente do estado de engenharia. Documentado, validado estruturalmente, testado, integrado e operacional são estados distintos. Ausência de fonte permanece bloqueio; nenhum slot ou tradição é completado por inferência silenciosa.

## 8. Preservação e limites

- Nenhum arquivo histórico é removido ou sobrescrito.
- `main` permanece intocada.
- A branch é empilhada sobre o HEAD verificado da PR #30.
- Não se cria motor, ledger de frutos, fila ou memória paralela.
- A integração distribuída N01–N07/SARA, execução semântica e canonização permanecem fora desta entrega.
- A PR sucessora deve permanecer Draft até CI no HEAD exato e revisão dos contratos.
