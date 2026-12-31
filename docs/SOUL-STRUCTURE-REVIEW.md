# SOUL | Da regra ao fruto e de volta à origem

A Matriz CCRO-27-POSITION-UNIFIED-001 permanece o núcleo constitucional. O índice liga o modelo de três ciclos ao catálogo de capacidades e lê os registros locais pela revisão causal existente. A Máquina de Aprendizado é o par funcional declarado. A origem histórica da Matriz e os coprodutores de cada núcleo continuam indeterminados.

Fonte da diretriz de 30/12/2026 — auditoria integral da Matriz enviada pelo proprietário, partes I, IV, V, VI e VII, SHA-256 37b6c259e6fdfeccbae99a85ceb98dbc8b253c1ebfcb074c1e2581a7c5743331. Código de referência da PR 69 em 47c216eb9163a29a0f115fe3e6efbeff558f8f78.

## O que se pode seguir

F1.E (Unidade na Dualidade) orienta P1.1 (Clareza Estruturante), que sustenta L1.1 (Lei da Concepção Relacional). R1.1 manda investigar antes de montar. O fruto previsto reúne um protocolo de abertura verificável e um registro genealógico inicial. R1.2 e R1.3 também contribuem. O índice recupera esses vínculos nas duas direções.

O fruto da camada R propõe F2.E e F2.M para a próxima leitura. A passagem seguinte alcança F3.E e F3.M. O retorno a F1.E e F1.M abre uma nova leitura sem reescrever a inicial. Cada consulta admite de 1 a 27 leituras em memória. Esse limite de processamento não limita o modelo.

## Como reproduzir

Na raiz do repositório, em Python 3.11 ou posterior, execute os comandos abaixo.

```sh
export PYTHONPATH=src
python -m ccro_cycle.soul_structure --heads docs/soul-reviewed-heads.json
python -m ccro_cycle.soul_structure --follow F1.E
python -m ccro_cycle.soul_structure --trace CYCLE-1-FRUIT-R
python -m ccro_cycle.soul_structure --heads docs/soul-reviewed-heads.json --trace n05-native
python -m pytest -q tests/test_soul_structure.py
```

Com um estado local existente, use --state caminho.json e --trace com o identificador completo do fruto. O estado pode conter dados privados. Mantenha a saída local. A consulta verifica o registro e recupera os polos, as fases, as fontes e o hash factual. Um resumo avulso não substitui os fatos. O digest detecta mudanças em relação à leitura registrada. Por si só, não autentica o autor.

## Cobertura e lacunas

- 33 elementos F/P/L/R, 183 relações e 12 frutos previstos. Os 18 caminhos completos até os frutos da camada R são encadeamentos do modelo. As 27 células estruturais e 27 posições operacionais são perspectivas separadas da Matriz.
- O recibo do piloto 1–9 usa fatos locais descartáveis derivados das fontes. Seus 33 vínculos contextuais não provam titularidade individual. O campo individual_fplr permanece em aberto até haver fontes próprias. Não há autorização de treino, persistência SARA ou execução integral das posições 10–27 nesta consulta.
- 16 capacidades em nove repositórios associados, além deste repositório da Matriz. A constituição F/P/L/R de cada capacidade é preservada. Não é atribuída automaticamente ao repositório inteiro. As conexões com o catálogo são de consulta e proveniência.
- O arquivo de versões reúne as 15 revisões de PR consultadas no GitHub em 30/12/2026, horário de São Paulo. N02 #75, N03 #58, N04 #59 e N05 #61 avançaram um commit cada em relação ao catálogo. Revalidar os efeitos nessas versões antes de transferir conclusões. Mesmo quando o SHA coincide, nenhum teste remoto é presumido. Sem arquivo de versões, a comparação fica em aberto.
- O proprietário técnico é o módulo ccro_cycle da Matriz. A consulta não escreve no ledger, não aciona núcleos e não altera autoridade. Referência estranha, fonte inválida ou recibo alterado interrompem a leitura. Para reverter, deixar de invocar o módulo. Não há migração de dados.
