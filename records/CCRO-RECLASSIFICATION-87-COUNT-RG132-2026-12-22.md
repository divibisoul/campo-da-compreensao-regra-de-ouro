# Correção de classificação — contagem analítica 87 e inventário de prompts

- Data: 2026-12-22
- Fonte de auditoria: arquivos já existentes no repositório:
  - `docs/AUDITORIA-VOLUME-I-E55-E59.md`
  - `docs/MANUAL-VOLUME-I-O-INICIO-BRAHMA-RECEBIDO.md`
  - `docs/MAPA-FUNDADOR-RECEBIDO.md`
  - `data/prompts.index.json`
- Estado: CORREÇÃO DOCUMENTAL REGISTRADA; reaplicação integral pendente.

## Finding E123

O alvo agregado inicialmente criado com o rótulo “conjunto de 87 elementos” classificava incorretamente a contagem como se fosse um inventário de 87 manifestações. A fonte existente registra E57/RG-132: “87 elementos” é uma contagem analítica histórica, não um inventário ontológico de 87 coisas distintas. RG-132 exige que toda contagem seja declarada como analítica.

Correção: preservar o número 87 como claim de contagem analítica, sem fabricar 87 entradas, identidades ou categorias. O alvo foi reclassificado de `manifestation` para `claim_provenance`; a versão anterior do horizonte permanece preservada como histórico.

## Distinção do inventário de prompts

O `data/prompts.index.json` registra 54 unidades referidas, estado parcial e zero mensagens literais recuperadas. O mapa fundador lista 54 unidades indexadas e declara que não equivalem necessariamente a 54 mensagens. Esse índice é distinto da contagem analítica histórica 87; não somar nem fundir os números.

## Aplicação RG-109/RG-110

- RG-109: não ampliar unilateralmente uma contagem ou transformar um número analítico em inventário; relevelar claim, fonte, critério de inclusão e cobertura.
- RG-110: reconhecer a classificação incorreta como erro de processo sem posse identitária; corrigir sem culpa/defesa, preservando proveniência e responsabilidade factual.

## Estado

- REAL: E57/RG-132 e índice de 54 prompts estão registrados nos arquivos citados; o alvo foi corrigido no horizonte sucessor.
- NÃO DEMONSTRADO: inventário literal completo de prompts; critério histórico original para a contagem 87 além do que os registros citados documentam.
- cycle_executed: false.
