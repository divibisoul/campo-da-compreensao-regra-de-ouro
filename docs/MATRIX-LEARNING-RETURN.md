# Matriz ↔ Máquina de Aprendizado | Retorno de revisão

O CC–RO investiga a coerência do plano. N07.learning.Machine é o polo de manifestação no recorte de leitura. No retorno o N07 fornece os atributos observados e a Matriz examina a própria previsão à luz deles. A regra da identidade e registro da PR 65 continua valendo. O identificador PAIR-REVIEW identifica uma observação do par ligada ao Sandhi anterior. Não cria outro fruto nativo nem substitui a identidade do predecessor.

## Contrato e responsabilidades

1. Início. O chamador de prepare_review fornece o estado bruto, os insumos da revisão existente, chave privada do par e nonce aleatório novo com 16 bytes em hexadecimal minúsculo. A revisão da PR 69 reabre o fruto 1–9, testa 10–12 e vincula o plano ao estado. Os quatro atributos escolhidos para cada lado devem permanecer iguais nas duas direções e três fases deste plano. Uma alteração de atributos requer revisão nova.
2. Meio. A Matriz devolve um pacote V3 limitado ao evento de observação. O dono N07 confere a origem, lê duas vezes a Máquina e devolve recibo autenticado. O componente não faz envio automático. No teste de integração o tráfego passa por N01. O recibo atesta a leitura do dono e não equivale a autorização para treinar.
3. Transmutação. register_return refaz a revisão a partir das fontes, verifica HMAC, evento, identidade, contexto, passo e assinatura do estado antes e depois. Anexa a resposta e o registro descritivo em uma cópia do estado. O fato anterior permanece intacto. O dono precisa persistir a cópia atomicamente por versão para garantir exclusão de duplicatas entre processos. Não há promoção de herança automática nem gravação em SARA.

O registro aponta para as arestas do predecessor da PR 59. Contemporâneos exigem coorte documentada. Um plano de leitura não prova parentesco. A consulta de genealogia do par permanece LACUNA. As três fases do recibo são as do plano. Não demonstram que os três reparos externos ocorreram.

## Verificação e recuperação

Execute python -m pytest tests/test_matrix_learning_return.py -q. Os vetores públicos usam somente a chave descartável do teste Go. É proibido usar essa chave como credencial operacional. A prova local usa o receptor da PR N07 217, a Máquina e a rede neural locais. O teste em disco usa diretório temporário. Para registrar a versão no armazenamento do dono ainda é necessária a integração desse tipo de fato com a política do ledger. A função reopen valida os dois últimos fatos contra o prefixo original. withdraw acrescenta uma retirada lógica na ponta e impede reabertura como recibo atual. Não apaga evidência. Nenhum efeito de treino precisa ser desfeito. Um evento antigo requer o recorte da versão correspondente.

Fruto preventivo medido por rejeição de incoerência e repetição. Fruto generativo medido por reconstrução do registro. Uma observação futura deve usar seu próprio estado, dimensão, autorização, prova e ligação explícita. A igualdade dos passos não prova estabilidade durante todo o intervalo.

## Atributos na dimensão manifestada

A projeção versionada reabre o retorno autenticado e associa os três atributos observados às identidades, F/P/L/R, três fases e duas direções planejadas. Não executa as ações planejadas, não aumenta o número de atributos canônicos, não promove F/P/L/R individuais nem cria outro Sandhi. Registra os predecessores de atributos; as lacunas ancestral, contemporâneo e descendente continuam distintas. Retirada impede reutilização da projeção. O fato original e a autoridade #68 permanecem intactos. A leitura não equivale a aprendizado ou persistência SARA.
