# Ciclo reaberto — Horizonte integral CC–RO

Data: 2026-12-22  
Horizonte: HORIZON-CCRO-2026-12-22-001  
Ciclo-base preservado: CYC-07856d1e7c5d427995d1d19d505af855  
Engine: v0.5.0  
Estado: FILA_INTEGRAL_PERSISTIDA_PENDENTE_DE_EXECUCAO_SEMANTICA.

## Contrato
CC e RO são necessários um ao outro. Em cada item:
1. CC investiga identidade, origem, contexto, relações, causas, consequências e incertezas.
2. RO metaboliza erros, conflitos, bugs, êxitos e descobertas, preservando evidência, proporção, consentimento e histórico.
3. O resultado retorna ao CC e reabre a compreensão do conjunto.
4. O item é reexaminado dentro do horizonte global, não como alvo isolado.
5. Passado, presente e futuro são registrados separadamente; futuro permanece projeção.
6. Abrangência, altura/responsabilidade e profundidade são reavaliadas em conjunto.

## Escopo
- 144 RG registradas, sem contar quatro referências ainda não localizadas (RG-135–RG-138).
- Seis RG com formulação histórica original ausente: RG-31, RG-32, RG-99–RG-102.
- Quatro referências de RG não registradas mantidas como alvos de recuperação.
- Alvo CCRO-HORIZON-360 para autoaplicação do próprio princípio de horizonte.
- Demais manifestações, princípios, dimensões, modos, tradições, sistemas, famílias, estados, portões, fases SDTAN, contratos e Manual Volume I.
- 19 rotas alternativas do preflight anterior.
- Total previsto: 284 registros por alvo em um único horizonte compartilhado.

## Regra de status
Todos os 284 itens começam com CC=PENDING, RO=PENDING, retorno=PENDING e cycle_executed=false. Cada item requer evidência individual; a operação global só poderá ser declarada depois da verificação integral do escopo.

A fila não é a execução. A especificação não é a execução. O teste do motor não é a execução semântica dos alvos.

## Arquivos relacionados
- data/horizon-cycle.v1.json
- data/rules.index.v1.json
- data/tocha.v3.json
- src/ccro_cycle/horizon.py
- tests/test_horizon.py
- docs/AUDITORIA-CCRO-INTEGRAL-FEEDBACK-E64-E73-2026-12-22.md


## Atualização do inventário — E74

E74 foi identificado em runs intermediários de CI que detectaram commits parciais com asserções em 265/284 enquanto o motor já emitia 297/316. O evento foi incluído como alvo próprio ERROR-E74. O horizonte corrente passou para 317 alvos (298 base +19 alternativas), em 31 categorias. Todos continuam pendentes; os ciclos intermediários com falha permanecem preservados como histórico.
