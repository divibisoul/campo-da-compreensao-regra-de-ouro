# Engine v1 — bloqueio como sinal de transmutação

Motor versão 0.2.0; governado por RG-127, RG-128 e RG-129.

## Semântica
Um finding de bloqueio nunca é encerrado como `BLOQUEADO`. O motor:
1. registra o finding;
2. gera e persiste rota alternativa;
3. aplica a rota ao registro de origem;
4. cria Tocha sucessora;
5. enfileira reaplicação integral do conjunto conhecido.

Estado: `TRANSMUTADO_REAPLICACAO_INTEGRAL_PENDENTE`.

A reaplicação enfileirada não equivale à execução dos ciclos de todos os alvos. Cada alvo precisa de sua própria entrada, resultado e evidência. O motor não declara `cycle_executed=true` só porque criou uma fila.

## Fontes ausentes
RG-31, RG-32 e RG-99 a RG-102 permanecem com formulação canônica original não recuperada. As rotas alternativas podem reconstruir aspectos sustentados por contexto/evidência e declarar perda histórica; não podem apresentar redação atual como transcrição original.

## Escopo da reaplicação global
CC, RO, todas as 130 RG do índice, P1–P16, cinco camadas P1, três modos T1, Tridevi, Lakshmi em ramo paralelo, dez avatares, três manifestações associadas a Shiva, duas colunas, dez tradições, três sistemas, três famílias, 14 slots dimensionais, oito slots de estado, três portões e nove fases SDTAN.

Slots de dimensão/estado/fase/portão não substituem definições canônicas; são marcadores de recuperação.

## Execução local
```bash
python -m ccro_cycle RG-109
python -m unittest discover -s tests -v
```
A execução com os dados recebidos deve transmutar findings e enfileirar o lote integral, mas não concluir o ciclo: ainda faltam consentimento explícito, evidências, critérios dos portões, definições SDTAN, 14 dimensões e resultados para os alvos globais.
