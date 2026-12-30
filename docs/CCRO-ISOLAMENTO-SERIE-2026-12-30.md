# Continuidade da Escada sob concorrência local

O mandato de Diego sobre a evolução recíproca e cumulativa (U1) incide sobre a continuidade documentada em CCRO-GENEALOGICAL-SUCCESSOR-CONTINUITY-2026-12-30.md (U2). No código-base 5b6df82, dois processos iniciados com a mesma fila, escada e série em diretório temporário chegaram a LEDGER_PERSISTED_RETURN_PENDING na mesma execução de teste (U3). Outro teste mostrou que uma série ocupada ainda admitia a passagem semântica. A corrida depende da ordem de escalonamento. O intervalo entre conferir o último evento e escrever o próximo permitia que os dois processos usassem o mesmo predecessor. Os testes usam a entrada semântica controlada de test_genealogical_review_return e os mecanismos reais de arquivo e de processos.

## Origem e critério operacional

F_ro-4 conserva o registro histórico. P_ro-4 exige a proveniência do predecessor. L_ro-5 exige rastrear a genealogia antes da implementação. R_ro-3 registra como candidata a condição nova de sustentação da Escada. Para dois participantes que disputam a mesma sucessão, a validade do predecessor depende também de quando se observa e grava o estado. O próximo escritor precisa rever o predecessor após obter acesso exclusivo. A perspectiva PERSPECTIVE-REVIEW-SERIES-ISOLATION-20261230 preserva essa dependência no grafo e exige as duas cadeias tipadas antes da operação.

CCRO-UE-F1 vincula investigação e transformação. CCRO-UE-P1 aplica a reciprocidade ao próprio verificador. CCRO-UE-L1 orienta quatro operações. CC×CC compara o instante de leitura ao de escrita. CC×RO identifica o intervalo que permitia a disputa. RO×CC repete a investigação sob exclusão. RO×RO testa a própria proteção, inclusive após exceção e disputa. CCRO-UE-R6 exige registrar a falha, testar a mudança e manter reabertura.

## Operação e recuperação

A relação dual liga escritor e leitor, ou dois escritores, pela mesma série. A criação do sucessor depende do reconhecimento do estado herdado. A sustentação mantém a série reservada durante execução, gravação e retorno. A transformação devolve a projeção ao grafo e libera o acesso para nova leitura. O vínculo entre os três momentos é a identidade da série e de seu predecessor, registrada no evento junto do escopo de isolamento. Cada revisão continua sujeita a todas as verificações semânticas e à recuperação da Escada anterior.

execute_genealogical_review_step usa flock exclusivo no diretório local da série. recover_genealogical_review_state usa bloqueio compartilhado. A cadeia de tentativas continua separada e sua leitura inclui a proteção da série confirmada. A espera usa relógio monotônico e limite de cinco segundos. Ao expirar, a chamada levanta TimeoutError sem iniciar a transformação. O chamador conserva a entrada e deve recuperar o estado atual antes de nova submissão. O descritor fecha inclusive após exceções. Séries distintas têm diretórios independentes.

O passado é a cadeia preservada. O presente é a revisão protegida. O futuro abre nova leitura da cabeça. Altura é a fronteira da Escada, comprimento é o inventário herdado e profundidade é a ligação de cada passagem ao seu predecessor. A verificação cobre leitura compartilhada, escrita exclusiva, tentativa incompleta e confirmação. Cobertura universal dos gêneros e graus continua sem demonstração.

## Limites e reabertura

O diretório precisa permanecer estável e o sistema de arquivos deve suportar flock local. A proteção é cooperativa. Chamadas diretas a persist_horizon_cycle e leitores de baixo nível, outros serviços, máquinas e processos que não respeitem o bloqueio ficam fora da garantia. Um encerramento abrupto durante a escrita pode deixar uma linha incompleta. A leitura mantém o bloqueio de integridade já existente para esse caso. A mudança preserva o arquivo horizon.py fixado pelo modelo relacional. Uma série histórica anterior à nova perspectiva exige reconciliação da versão do grafo antes de nova execução. A leitura isolada de registros anteriores permanece disponível. Não houve migração de dados.

Reabrir ao mudar o armazenamento, a versão da genealogia ou o protocolo de acesso, ao surgir escritor alternativo, timeout recorrente, perda de fonte, leitura parcial ou divergência de recibos. Verificar com python -m unittest discover -s tests -p test_review_series_lock.py -v e com a suíte integral. Reversão do código por Git mantém os registros históricos. O retorno federado exige testes com os participantes reais.
