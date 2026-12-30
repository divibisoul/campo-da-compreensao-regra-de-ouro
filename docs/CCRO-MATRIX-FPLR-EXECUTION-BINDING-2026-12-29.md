# Vínculo operacional FPLR da matriz de 27 posições

Identidade técnica: MECH-MATRIX-FPLR-PREFLIGHT-20261229. Antecessor remoto: ada987537dde534d0584559ab9548fca320af04c (árvore bdaa03542a81b0bb48710772f33fa038140ee552). Origem: mandato do usuário de 29/12/2026 de que fundamentos, princípios, leis e regras residam no sistema e não sejam substituídos por sinalização, simulação, resumo ou simplificação.

## Objeto e erro
A implementação anterior conferia a estrutura da matriz e do grafo separadamente. Um grafo podia perder uma relação de derivação pertinente e a matriz ainda ser aceita isoladamente. A regra de genealogia precedendo a implementação requer uma dependência verificável, não apenas uma referência textual. Não se trata de adicionar um novo núcleo ou segundo motor.

## Duas cadeias requeridas
As cadeias são identidades **existentes** do grafo; conservam integralmente suas definições e estados. O sentido da verificação é regra → lei → princípio → fundamento, retorno à origem. As relações de derivação permanecem candidatas, não são promovidas a verdade canônica por esta implementação.

1. R_ro-3 (registrar fundamento gerado sem canonização automática) → L_ro-5 (genealogia precede implementação) → P_ro-4 (proveniência) → F_ro-4 (preservação integral).
2. CCRO-UE-R6 (investigar lacunas e falhas, transmutar, testar, reabrir) → CCRO-UE-L1 (operações recíprocas CC/RO) → CCRO-UE-P1 (aplicação recíproca) → CCRO-UE-F1 (unidade funcional e reciprocidade).

As cadeias não substituem as demais relações FPLR. A semântica se conserva por referência ao nó original, não por esta descrição.

## Manifestação real
O validador existente da matriz importa e resolve o grafo instalado, verifica a identidade técnica do mecanismo, os estados e a proveniência dos nós, a ordem e tipo de cada elemento, as arestas dirigidas DEPENDS_ON e DERIVES_FROM e se as arestas não estão bloqueadas. A ausência ou corrupção de um elo produz MATRIX_FPLR_CHAIN_INVALID; ausência do mecanismo produz MATRIX_FPLR_MECHANISM_MISSING. O retorno inclui fplr_binding e contagem de cadeias verificadas. Sem vínculo íntegro, não há STRUCTURALLY_VALIDATED. O preflight cumulativo já existe no motor e usa esse validador; quando opt-in, a falha bloqueia o ciclo antes de escrita. Nenhuma alteração no engine_v2.py ou nos pins do piloto histórico. A validação direta da matriz não depende de habilitar o preflight.

## Fruto e teste
Testes de regressão alimentam o código real com matriz íntegra e genealogias mutiladas, malformadas ou bloqueadas e verificam a rejeição. Um teste executa o motor em subprocesso sobre arquivos reais isolados, preservando a verificação de fontes do núcleo relacional, e confirma BLOCKED_CUMULATIVE_GOVERNANCE_PREFLIGHT e ausência de diretório de runtime. Teste de preservação confirma os prefixos de 404 nós, 1093 relações, 19 camadas e 25 referências do predecessor. Não se apresenta o ambiente de testes como execução federada ou produção.

## Limites, autoaplicação e reabertura
REAL: código e teste local de rejeição. PROJETADO: adoção do mecanismo em todos os portões, núcleos, Mesh, orquestrador, neocórtex e pré-frontal. NÃO DEMONSTRADO: aprendizagem semântica das 27 posições e persistência Supabase. O opt-in do motor continua preservado por compatibilidade e não constitui cobertura universal. Este controle verifica integridade estrutural e estados declarados, não autenticidade externa de cada documento, validade semântica de cada relação ou todas as nove perspectivas. As duas cadeias requeridas são decisões técnicas de compatibilidade; demais fundamentos e regras não se tornam opcionais. T1: criação do controle, preservação dos registros, transformação do critério de aceitação; T2: estados delimitados; T3: erro convertido em rejeição verificável. Em relação às 14 dimensões: identidade, semântica estrutural, proveniência, contexto, estrutura, função, interface, causalidade no teste, tempo/versão, evidência, incerteza, consequências, ética de escopo e metacompreensão do critério estão tratadas no limite desta alteração; validação substantiva de todas as dimensões permanece aberta. Reopen_trigger: mudança de origem, implementação, cadeia, contrato, resultado de teste, incompatibilidade ou novo requisito; retorno por novo registro aditivo. Rollback por reversão revisável, sem apagar o histórico.
