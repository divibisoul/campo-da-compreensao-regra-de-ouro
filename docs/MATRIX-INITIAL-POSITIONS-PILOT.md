# Piloto da Matriz: posições 1–3

Biblioteca CC–RO owner, operação estrutural local com estado de entrada fornecido, sem novo ledger, sem treino, sem provedores. Reutiliza regras e fontes existentes. 
1. Abertura: valida e abre os registros F1.E/F1.M, separa identidades e confirma hashes.
2. Sustentação: relaciona ambos com o princípio P1.1, por dois vínculos ORIENTS já registrados, e verifica integridade de fonte.
3. Transmutação local: projeta os dois vínculos PROPOSED_FRUIT para CYCLE-1-FRUIT-F, mantendo a condição PROJETADO, sem inferir causalidade, nem registrar fruto nativo. 
Saídas específicas de cada posição por recibo sha256 encadeado, estado anterior inalterado. Posições 4–27 LACUNA de operação neste recorte, todas as 27 sem aceite de manifestação nativa integral.
Teste adversarial de bytes adulterados mesmo com novo hash válido, entradas duplicadas/tipos trocados/ausentes, vínculo retirado ou duplicado, adulteração do recibo. Testes executados na CI do head candidato; antes do CI não declarar prova. 
A operação deixa claro: a Matriz executa a investigação de relações sobre sua própria constituição, os frutos não são criados por declaração. Esta projeção é uma etapa operacional do CCRO, não um novo motor nem o produto final.
