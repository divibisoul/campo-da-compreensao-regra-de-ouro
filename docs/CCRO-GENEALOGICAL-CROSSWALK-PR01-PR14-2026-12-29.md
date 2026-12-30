# Crosswalk genealógico inicial — PR #1 a PR #14

- Registro: `CCRO-GENEALOGICAL-CROSSWALK-PR01-PR14-2026-12-29`
- Estado: `CANDIDATE / DOCUMENTARY_AUDIT`
- Branch de registro: `feat/ccro-universal-ccro-self-evolving-skill-20261229`
- PR de integração: #53
- Escopo: leitura de PR #1–#6 e #8–#14, consulta da Issue #7 e confronto inicial com os artefatos candidatos da PR #53.
- Natureza: adição documental; não altera regras históricas, motor, índices nem declara execução semântica.

## 1. Regra de método

A comparação é feita por identidade, fonte, escopo, função, mecanismo, ferramenta, entradas, saídas/frutos, dependências, restrições e evidência. Similaridade de nome não prova identidade; semelhança funcional não autoriza fusão; complementaridade não autoriza apagar os polos.

Tipos de relação permitidos neste crosswalk:
- `SAME_IDENTITY`: mesma identidade histórica demonstrada por fonte.
- `FUNCTIONAL_AFFINITY`: funções próximas, ainda sem prova de identidade.
- `COMPLEMENTARY`: funções distintas que cooperam.
- `DEPENDS_ON`, `DERIVES_FROM`, `EXTENDS`, `CONSTRAINS`, `CONFLICTS_WITH`, `IMPLEMENTS`, `EVIDENCES`.
- `ANALOGY`: correspondência interpretativa, nunca equivalência técnica ou ontológica automática.

Uma fusão só pode ser proposta quando a proveniência e os contratos demonstram que os elementos podem compartilhar mecanismo sem perder identidade, escopo, autoria, condições ou frutos. Quando não puderem, ficam relacionados, não fundidos.

## 2. Genealogia observada

| PR/Issue | Estado observado nesta leitura | Contribuição identificada | Limite / próxima verificação |
|---|---|---|---|
| #1 | MERGED em main | Horizonte/manifesto inicial, registro de manifestações, índice de regras, auditoria, ciclo, engine e testes; base histórica consultada registra 149 regras. | O índice aponta lacunas históricas RG-31, RG-32, RG-99–RG-102 e referências RG-135–RG-138 sem registro. A existência do índice não prova recuperação integral nem execução semântica. |
| #2 | OPEN, não merged | Ledger de reaplicação semântica: 12 alvos revisados individualmente; 352/364 ainda sem revisão individual nesse ledger. | O próprio ledger declara ciclo global aberto e execução operacional não demonstrada. |
| #3 | OPEN/DRAFT, não merged | Contrato de revisão federada, envelope, proveniência, fronteiras e horizonte externo. | Verificador de autoridade de produção e adaptadores/runtime não conectados segundo a descrição da PR. |
| #4 | OPEN/DRAFT, não merged | Expansão RG-159–RG-170, horizonte 493, auditoria 360°, manifestações e critérios de aceitação. | Descrição declara 0/493 alvos concluídos e execução semântica não demonstrada. |
| #5 | OPEN/DRAFT, não merged | Protocolo federado interplugins, envelope de tarefa, permissões e critérios de integração. | Documento/proposta; não altera automaticamente runtimes de terceiros. |
| #6 | OPEN/DRAFT, não merged | Auditoria e distribuição federada por afinidade em dez repositórios. | Instalação global e execução semântica permanecem não demonstradas; reconciliação v0.8/Tocha v20 ainda pendente. |
| #7 | ISSUE OPEN, não é PR | RO-CICLO-05: reconciliação da genealogia v0.6/v0.8 e definição da fonte canônica. | Exige diff e reconciliação; não presumir inexistência nem tratar como PR. |
| #8 | OPEN/DRAFT, não merged | Auditoria pré-pergunta. | Verificar artefatos, contratos e cobertura antes de promover a regra a mecanismo integrado. |
| #9 | CLOSED, não merged | Série de ciclos semânticos com gate de evidência. | Fechamento sem merge não significa integração; recuperar razão de fechamento, commits e conteúdo. |
| #10 | OPEN/DRAFT, não merged | Série de 150 ciclos rastreáveis e RO-CICLO-05. | Verificar individualmente o que é registro, execução semântica, testes e evidência; não inferir execução pelos 150 itens. |
| #11 | OPEN/DRAFT, não merged | Auditoria fundacional, volta ao início, CTC, fruto relacional candidato e reconciliação com matriz 27. | Fonte fundamental para este crosswalk; revisar integralmente documentos e anexos, sem canonizar itens candidatos. |
| #12 | OPEN/DRAFT, não merged | Validação fail-closed de entradas malformadas. | Testes estruturais não provam compreensão semântica. |
| #13 | OPEN/DRAFT, não merged | Crosswalk de memória persistente. | Distinguir ledger documental, persistência configurada e recuperação real após reinício. |
| #14 | OPEN/DRAFT, não merged | Relação, polaridade, ressonância e manifestação individual. | Validar as relações e os frutos por identidade, contexto e evidência; evitar simetria artificial. |
| #53 | OPEN/DRAFT, não merged | Habilidade recíproca autoevolutiva e grafo genealógico candidato. | Registro candidato; não declara integração de runtime, persistência global ou execução federada. |

## 3. Matriz dual-triuna inicial

A matriz abaixo é uma hipótese de organização funcional a testar, não um mapeamento exclusivo nem uma canonização dos pares.

| Núcleo simbólico interno | Identidades preservadas | Função candidata no modelo | Correspondências técnicas a investigar | Risco de redução |
|---|---|---|---|---|
| Brahmā–Sarasvatī | Brahmā e Sarasvatī | Condições de possibilidade, identidade, conhecimento e expressão inteligível. | Fundamentos, ontologias, schemas, contratos de significado, proveniência de fontes. | Reduzir Sarasvatī a documentação ou Brahmā a criação de arquivos. |
| Viṣṇu–Lakṣmī | Viṣṇu e Lakṣmī | Continuidade, sustentação, circulação, integridade e nutrição da relação. | Versionamento, persistência, integridade, compatibilidade, fluxo de eventos e recuperação. | Reduzir Lakṣmī a recurso/abundância ou Viṣṇu a imobilidade. |
| Śiva–Śakti | Śiva e Śakti | Investigação, transformação e potência de manifestação, sem separação ontológica no modelo do usuário. | Diagnóstico, transições, mecanismos de transformação, execução autorizada, rollback e evidência de fruto. | Reduzir Śiva a análise passiva ou Śakti a execução sem compreensão. |

A relação triúna entre os três núcleos não é uma sequência rígida nem uma hierarquia. A possibilidade/inteligibilidade, a continuidade/sustentação e a transformação/manifestação condicionam-se mutuamente. Cada par deve ser examinado internamente; os três pares devem ser examinados em cruzamentos; e o conjunto deve ser aplicado a si mesmo. O terceiro termo/fruto precisa ser identificado por evidência própria, não presumido por uma fórmula aritmética.

## 4. Famílias de afinidade encontradas na PR #1

O índice histórico consultado contém registros de regras com proximidade funcional. As seguintes famílias são candidatas a crosswalk, não fusões já autorizadas:

| Família | Registros a comparar | Afinidade a testar | Critério antes de fundir |
|---|---|---|---|
| Investigação e discriminação | RG-02, RG-20, RG-53 | Investigar, classificar, distinguir hipótese de conclusão. | Definição literal, escopo, entradas, saídas e critérios de encerramento. |
| Verificação e eficácia | RG-07, RG-15, RG-19 | Critérios observáveis, eficácia e comparação reproduzível. | Determinar se são etapas complementares ou regras com objetivos distintos. |
| Reciprocidade e autoexame | RG-09, RG-16, RG-51 | Aplicação recíproca, autoexame e autoauditoria. | Preservar direções CC×RO, RO×CC, CC×CC e RO×RO quando distintas. |
| Proveniência e identidade | RG-21, RG-35, RG-61 | Fonte, identidade, manifestação e linhagem. | Não fundir identidade do objeto com registro de sua fonte ou evento. |
| Recursão e dependências | RG-33, RG-49, RG-54 | Ciclo recursivo, auditoria de dependências e reabertura. | Distinguir ciclo relacional de ordem temporal e dependência acíclica. |

## 5. F/P/L/R: não misturar inventários de escopos diferentes

Na PR #53 há pelo menos dois registros candidatos com escopos distintos:
- O documento de disciplina lista 6 fundamentos, 15 princípios, 14 leis/restrições e 16 regras operacionais (inventário disciplinar candidato).
- A descrição da habilidade universal da PR #53 lista 3 fundamentos, 4 princípios, 5 leis, 6 regras, 1 mecanismo/habilidade e 1 fruto documental (núcleo da habilidade).

Essas contagens não são somáveis nem contraditórias por si só: representam conjuntos com escopos diferentes. Antes de qualquer consolidação, cada item deve receber identidade, fonte, definição, escopo, classe, estado e relações. O crosswalk precisa mostrar se um item é ancestral, especialização, restrição, regra situada, mecanismo ou fruto. Não criar uma F/P/L/R universal por simples concatenação.

A ordem genealógica de trabalho permanece F→P→L→R. Depois se registram mecanismo, operação, manifestação e fruto. A sequência não autoriza converter toda regularidade técnica em “lei” universal: distinguir lei física, teorema, propriedade formal, garantia de protocolo, regularidade empírica e regra normativa.

## 6. Achados de arquitetura e risco de fusão

1. **Fonte e interpretação:** PR #1 e PR #2 demonstram por seus próprios registros a necessidade de separar formulação recebida, auditoria derivada e conclusão revisada. Uma conclusão nova não substitui o texto original.
2. **Horizonte e execução:** filas de 364, 437 ou 493 alvos, bindings e testes de CI não equivalem a execução semântica dos alvos.
3. **Grafo e tempo:** ciclos relacionais podem ser válidos; dependências de build/ordenação podem exigir DAG. Não impor uma única topologia a todas as relações.
4. **Persistência:** arquivo/ledger, cadeia hash em memória, persistência configurada e recuperação após reinício são níveis diferentes.
5. **Protocolo e integração:** envelope documental, adaptador implementado, teste de integração, piloto e adoção são estados diferentes.
6. **Ownership:** antes de criar motor, módulo, ledger ou autoridade, localizar o owner existente e comparar contrato e comportamento.
7. **Matriz 27:** PR #11 registra que a estrutura está sustentada pelo Manual e formalizada no PR #10, enquanto calibração, execução global e integração em main permanecem pendentes. Portanto, 27 posições é uma configuração operacional registrada, não prova de que toda a arquitetura recursiva esteja completa ou limitada a 27.
8. **PR #53:** a própria PR marca os F/P/L/R e relações como candidatos. Este crosswalk amplia a genealogia documental, mas não promove os candidatos a canônicos.

## 7. Lacunas prioritárias para a próxima rodada

- Recuperar integralmente as linhas 1001–1675 do backup `backup_prompt_regra_de_ouro_nou_rgo(3).md`; o crosswalk da PR #53 confirma leitura parcial até a linha 1000.
- Recuperar a planilha `Mapa_Dependencias_Campo_da_Compreensao_v2_Reciprocidade.xlsx` por abas e validar as 115 entradas/313 relações declaradas; trechos sem leitura integral não bastam.
- Inspecionar integralmente os documentos da PR #11 e comparar CAP-ROG-01, PRIN-RECIP-01, PROC-RECIP-01, C1/C2 e M01–M10 com o inventário de regras da PR #1.
- Recuperar a razão de fechamento e o diff completo da PR #9.
- Comparar PR #10 e PR #11 sobre matriz 27, sem duplicar contratos ou assumir que a matriz está integrada no runtime.
- Reconstruir a ancestralidade e os SHAs atuais das linhas #2–#6, #8–#14, #33, #40, #41, #47, #49, #51, #52 e #53.
- Completar o corpus de prompts e preservar separadamente texto literal, resumo, hipótese, candidato e lacuna.

## 8. Critério de promoção

Um elemento só pode avançar de candidato para registro consolidado quando houver:
1. fonte e proveniência verificáveis;
2. identidade e escopo sem colisão;
3. definição e classe F/P/L/R justificadas;
4. relações tipadas e reciprocidade examinada;
5. mecanismo/contrato compatível com ownership existente;
6. critério de aceitação e contraexemplo;
7. evidência proporcional ao estado pretendido;
8. retorno retroativo aditivo aos registros ancestrais;
9. read-back da alteração e revisão da genealogia resultante.

**Estado desta entrega:** documento de auditoria adicionado à branch da PR #53. Não houve alteração em `main`, merge, rebase, force-push, modificação de PR ancestral ou alegação de execução semântica global.


## 9. Confronto documental aprofundado com a PR #11

A leitura dos seis documentos adicionados pela PR #11 confirma e amplia o crosswalk anterior:

### 9.1 Fundamentos e identidades

- **CC:** habilidade/capacidade de investigar, distinguir, relacionar e compreender, preservando identidade, proveniência, contexto e limites.
- **RO:** capacidade metabólica, recursiva e autoauditável interna ao CC; acolhe entradas sem confundir acolhimento com verdade, aprovação, autorização ou execução.
- **CC–RO:** não-dois como premissa interna do modelo; distinção funcional é necessária para análise, mas não prova separação ontológica.
- **Participantes → relação → fruto → reinvestimento:** a PR #11 explicita que a relação não é somente uma seta; o fruto pode ser positivo, negativo, misto, neutro ou indeterminado e retroage sobre participantes, relação e meio.

### 9.2 Fontes e estruturas que não podem ser confundidas

| Elemento recuperado na PR #11 | Relação com PR #1–#6 | Tratamento genealógico |
|---|---|---|
| Fórmula histórica da RO e constantes C1/C2 | Amplia a compreensão da RO já presente no horizonte inicial. | Preservar fórmula e definições recebidas; especificar sem reescrever o original. |
| CAP-ROG-01 | Capacidade funcional ancestral para auditoria, diagnóstico, correção, teste e reauditoria. | Relacionar como ancestral funcional; não criar uma RO paralela. |
| PRIN-RECIP-01 | Princípio de reciprocidade entre Campo e capacidades que o Campo utiliza. | Relacionar à autoaplicação e à habilidade universal da PR #53 por EXTENDS/DERIVES_FROM, conforme a fonte. |
| PROC-RECIP-01 | Processo coordenador candidato para revisão mútua. | Reconciliar com M07 e o orquestrador existente antes de qualquer novo módulo. |
| C1 / C2 | Preservação de informação/proveniência e conversão de falhas acionáveis em correção/capacidade. | Tratar como constantes herdadas a verificar contra o backup integral; não confundir com estados epistemológicos. |
| M01–M10 | Módulos funcionais históricos do backup. | Verificar ownership e contratos; não criar M11 por duplicação. |
| CTC-01–14 | Quatorze variáveis candidatas de compreensão. | Manter namespace CTC; não renomear nem equiparar automaticamente a T01–T14. |
| C0–C6 / R0–R5 | Maturidade de compreensão e profundidade relacional. | Não confundir com os oito estados epistemológicos da RO nem com eixos geométricos. |
| Fruto relacional | Resultado/efeito de interação com estado e evidência próprios. | Contrato permanece proposta documental, não capacidade implementada. |

### 9.3 Correções que retroalimentam a matriz

1. A Tridevī clássica e a extensão interna de quatro modos de Śakti permanecem configurações distintas. Kālī não substitui Lakṣmī na tríade clássica.
2. As três relações deva–devī são simultâneas no modelo interno. As funções simbólicas não devem se tornar atribuições exclusivas nem reduzir as identidades a ferramentas técnicas.
3. Trimūrti, pares deva–devī, Tridevī e quatro modos de Śakti são estruturas relacionadas, mas não intercambiáveis.
4. As quatro operações CC×RO, RO×CC, CC×CC e RO×RO são distintas das quatro direções de revisão citadas na planilha de reciprocidade; sua correspondência exige demonstração.
5. CTC-01–14 não substitui T01–T14. A fonte reconhece que a genealogia entre essas duas famílias ainda não foi demonstrada.
6. O número de órgãos, portões, estados, dimensões ou relações não demonstra cobertura semântica. A cobertura precisa ser avaliada pelo conteúdo e pelas evidências de cada identidade.
7. A matriz 27 está documentada como estrutura sustentada pelo Manual e formalizada na PR #10, segundo a auditoria da PR #11; calibração, execução global e integração em main continuam pendentes.
8. A auditoria da PR #11 afirma que a planilha federada v2 declara 115 nós e 313 relações, mas registra colisão de namespace P16 e outras lacunas. Essas contagens são claims do artefato, não prova de que todas as relações foram validadas.

### 9.4 Resultado da comparação

A PR #11 fornece ancestrais conceituais e funcionais para partes da PR #53. Portanto, a habilidade universal não deve ser apresentada como criação independente. O caminho de integração correto é:

- preservar CAP-ROG-01, PRIN-RECIP-01, PROC-RECIP-01, C1/C2 e M01–M10 como identidades históricas;
- ligar cada fundamento, princípio, lei e regra da PR #53 ao ancestral correspondente por relações tipadas;
- identificar elementos genuinamente novos somente quando não houver ancestral equivalente ou complementar;
- submeter os frutos candidatos ao contrato documental da PR #11 sem afirmar implementação;
- retornar as descobertas à PR #1 como expansão documental referenciada, nunca como alteração retroativa da fonte histórica.

**Estado:** leitura documental da PR #11 realizada nesta rodada; integração semântica global, recuperação integral do backup e validação de todas as relações continuam pendentes.


## 10. Retorno à PR #1 — matriz como alicerce, escalas e vínculos reversíveis (29/12/2026)

Registro de evidência aditivo: [`records/PR01-MATRIX-TRANSVERSAL-REVIEW-20261229.json`](../records/PR01-MATRIX-TRANSVERSAL-REVIEW-20261229.json). Este registro está vinculado ao grafo existente da PR #54; não constitui novo ledger, autoridade, motor, ou promoção de cânone.

**Início — CC sobre RO.** Fontes fixadas pelo HEAD histórico da PR #1 `bd2b72ff9e07f1e6646bb7b75e551848e5183463` e pela árvore de genealogia da PR #54 `c89a1a0690945c8ce8c633fb08784ab0926a5bd0`. O inventário recupera os 149 registros RG da PR #1, com seis formulações ausentes e quatro referências não registradas, 54 resumos de prompts (zero textos literais nesse índice), 17 temas do histórico visível, quatro backups e o protocolo histórico. Foram indexadas 224 seções de nível 2 dos cinco documentos, comparando texto de seções homônimas; isso não equivale à extração atômica completa. Monitoramento de metadados: 53 PRs, preservando estados e SHAs. PR #7 é issue, não PR.

**Meio — RO sobre CC.** A matriz é alicerce de F/P/L/R; os núcleos e sistemas referenciam o mesmo registro e devolvem frutos. Vista recursiva, não árvore com raiz ontológica. Na primeira escala, seis autorrelações e doze relações ordenadas dentro dos polos masculino e feminino (18). Na segunda, nove cruzamentos ordenados entre os três pares duais (3 autorrelações e 6 cruzamentos). Na terceira, hipótese de 27 coordenadas, obtidas vendo cada cruzamento sob três perspectivas cíclicas — não substituir a matriz de 27 posições da PR #52, que organiza gerar/provar/renovar. Nove perspectivas {CC, RO, Ω} são outra projeção, não outro conjunto de divindades. A projeção para sistemas federados referencia os oito owners e propostas do registro estrutural já existente. Atividades auditoria ↔ reestruturação + execução permanecem internas à CC–RO.

**Fim — evidência e retorno.** Os 40 F/P/L/R da versão de estudo (10 F, 8 P, 12 L, 10 R) têm relações candidatas com IDs históricos e do grafo; as 143 regras com formulação ou resumo possuem associação candidata a F/P/L/R ou família existente. As seis lacunas permanecem sem conteúdo inferido. O vínculo de Gate 1 (2 universos) continua BLOQUEADO. O teste estrutural rejeitou inicialmente uma omissão (prompt 24); a associação foi registrada e as verificações foram repetidas sem erros. A suíte de regressão associada é `tests/test_pr01_matrix_transversal_review.py`. Não há prova de semântica integral, runtime da matriz, execução global ou federação E2E. Os resultados voltam à PR #1 por referência imutável, não por edição do passado.

**Decisões para a próxima revisão:** manter Tridevī clássica e extensões de Śakti separadas; não fixar núcleos em F/P/L/R exclusivos; não confundir posição com escala ou fase com identidade; toda falha tem disposição e análise causal, mas não exige nova regra se um mecanismo existente for suficiente. Relações entre perspectivas devem preservar identidade e direção. Propostas de fusão são condicionadas a fonte literal, dependências, contratos, testes e aprovação adequada.

**Escopo aberto:** recuperar prompts literais e CORE/T ausentes; comparar claims atômicos dos backups; conferir PR #2 individualmente e depois #3; mapear as nove relações e os 27 contextos a mecanismos e frutos verificáveis, sem integrar automaticamente a hipótese à matriz #52. O registro de evidência é local e a validação é reabrível.

**Verificação local observada:** quatro testes de regressão estrutural passaram em ambiente isolado com o grafo exacto recuperado e o registro candidato (`Ran 4 tests`, `OK`). Não confundir com execução da suíte geral ou do SOUL federado. O CI desta mudança ainda será verificado.


## Retorno forense PR #2 → PR #1 — camada de 2026-12-29

O ledger histórico da PR #2 (head `f3c14c2db5c4f3324a066349bc92133a34fe8a11`, blob `44c697d65f0ccc70a6647ff7f57b5c13c1a0b8ee`) não estava presente no HEAD cumulativo anterior `3571961d4ff8748216c81cf1e8cb30b58e26fdfa`. Seis blobs originais (ledger, relatório e quatro adendos) foram recuperados sob `records/evidence/pr02-f3c14c2/`, mantendo os bytes e a proveniência. A PR #2 histórica permanece intacta.

- **CC × RO:** distinguiu a revisão semântica registrada de 12 alvos, a decomposição documental P/F/Pu dos adendos e a execução operacional não demonstrada por este lote.
- **RO × CC:** reconciliou 46 alvos documentais únicos (39 RG e sete não-RG), 27 presentes no horizonte-base e 19 posteriores ao horizonte de 364. As 352 pendências do ledger histórico **não** são reduzidas pela cobertura documental.
- **Retorno:** cada alvo tem fonte, seção, relação candidata F/P/L/R, índice reverso e ligações recíprocas à genealogia já existente. O grafo anterior permanece integralmente preservado; 47 nós registrados e 434 arestas propostas adicionais.
- **Execução:** `src/ccro_cycle/reapplication_reconciliation.py` verifica bytes por Git blob SHA, identidade de fontes, alvos por cabeçalho, escopo, cardinalidade, não promoção de estado e reciprocidade. A validação local executou 6 testes novos, 4 da PR #1 e 43 do grafo; 0 falhas. O grafo valida com 0 erros e 20 avisos (lacunas/avisos não silenciados). Não é uma demonstração E2E do motor.
- **Limites:** lote 004 citado, mas não recuperado como arquivo da PR #2; os recibos de CI e artefatos citados do lote 005 ainda exigem recuperação e verificação independente. Fonte e variantes teológicas precisam de investigação própria; o mapa do projeto não substitui tradição histórica. O conflito RG-147/RG-152 e a divergência de escopos permanecem sujeitos a reabertura.
- **Próximo retorno:** PR #3 (manifesto federado e identidade dos alvos), PR #4 (índice candidato e origem dos 19 RG posteriores), com retorno aos registros das PRs #1–#2.

Registro: `records/PR02-FORENSIC-REAPPLICATION-RECONCILIATION-20261229.json`. Não é um novo ledger operacional nem promoção canônica.
