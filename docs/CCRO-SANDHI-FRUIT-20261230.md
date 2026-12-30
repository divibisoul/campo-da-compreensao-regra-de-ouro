# Sandhi: fruto e novo início, candidato cumulativo
Base PR #57 exata: commit 46b5dcf8e64b6a5bc1203b35d51d6e3e18e81837 / tree 9af337714ee3a0131f0a443385a3d304b3da3ede.
Fonte: records/sources/USER-SANDHI-FRUIT-20261230.md.
O registro diferencia o fruto após início, meio e fim do protocolo de pausa da PR #56; capture_pause é o alias compatível de capture_sandhi. Nada é renomeado ou substituído.

Fundamento computacional: sequência de fatos brutos identificados por conteúdo e instância de grafo preexistente.
Princípio: integridade referencial, proveniência e reciprocidade entre origem e fruto.
Lei operacional (invariante): três fases distintas, ordenadas, com evidência anterior de hash íntegro; seis fundamentos e 33 referências F/P/L/R herdados das três fases; dois polos distintos. Um sucessor conhecido herda a referência do fruto predecessor. Não se trata de uma lei científica universal, mas um contrato com prova finita.
Regra: validar o grafo e estado; examinar evidência, marcar PARTIAL ou FAILED se incompleto; somente cadeia completa pode gerar fruto como novo fato bruto, via make_fact. Repetição idêntica é idempotente; divergência não sobrescreve. Novo ciclo retém origem e retorno à fundação, sem afirmar promoção canônica.
Mecanismo: assess_sandhi_fruit e record_sandhi_fruit (copy-on-write, armazenamento único existente, sem banco paralelo); a ligação inversa é explicitada em foundation_return. Evidência de cada fase é registro fornecido pelo chamador, validado por identidade/hash/ordem, não execução externa observada pelo motor. O recibo não declara runtime, persistência, epistemologia ou efeito físico universal.
Medida: cadeia 3 fases, 6 F, 33 FPLR, 2 polos, predecessor/next id, prefixo de fatos invariável e prova de idempotência. Limites herdados do estado #56 e grafo #57.
Lacunas: transação durável, autenticação de origem dos fatos, integração com ledger proprietário em runtime, agentes e execução real permanecem não demonstradas. Um registro forjado por uma autoridade de escrita do armazenamento não é prevenido por hash isolado.
Referência externa (relato do responsável, não verificada neste módulo): N07 #203 dd62af3a5e24ff569cf3f7c3b7dd8a879ecc4350, guard de repetição em máquina de aprendizado local. A persistência/restart continuam lacunas. Não foi usada como evidência bruta da fixture.
