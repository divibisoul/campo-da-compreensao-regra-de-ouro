# CORREÇÃO — BLOQUEIO É SINAL, NÃO ESTADO TERMINAL

**Data de recebimento:** 2026-12-22  
**Origem:** material recebido nesta conversa.  
**Estado:** fonte recebida e transmutada em especificação do engine v1; não é prova de que todas as reaplicações foram executadas.

## O conflito identificado
A versão anterior do pseudocódigo encerrava o ciclo ao detectar ausência de evidência/origem (`status = BLOQUEADO; gravar; return`). Isso transformava o bloqueio em fim, em vez de tratá-lo como finding que exige transmutação.

## Novas regras recebidas

### RG-127 — Bloqueio é Sinal de Transmutação
Bloqueio não é estado terminal: é sinal de falha que gera finding, regra/rota alternativa e novo ciclo, seguindo RG-00 → RG-01 → T3 → P8.

### RG-128 — Reaplicação Total após Novo Ciclo
Após nova regra gerada por erro/bloqueio, enfileirar reaplicação integral sobre todos os elementos do escopo global: instâncias, manifestações, regras, núcleo, P1–P16, cinco camadas, três modos, 14 dimensões e oito estados.

### RG-129 — Nenhum Item Permanece Congelado
Nenhum item pode permanecer congelado como resultado final. BLOQUEADO descreve apenas a detecção momentânea e deve avançar para rota alternativa, reaplicação ou espera por evidência/consentimento válido.

## Correção de execução
O motor v1:
1. registra cada finding;
2. gera rota alternativa determinística;
3. persiste a rota alternativa;
4. aplica a rota ao registro do finding;
5. cria Tocha sucessora;
6. enfileira todos os alvos conhecidos para reaplicação global;
7. mantém `cycle_executed=false` até que os resultados individualizados estejam evidenciados.

O estado de continuidade usado é `TRANSMUTADO_REAPLICACAO_INTEGRAL_PENDENTE`. Não existe resultado final `BLOQUEADO` no engine v1.

## Rotas alternativas para as seis lacunas históricas
- RG-31 e RG-32: reconstruir apenas aspectos sustentados por contexto e fontes recuperadas; declarar perda histórica; não inventar nem atribuir texto canônico.
- RG-99 a RG-102: derivar apenas aspectos verificáveis de referenciais relacionados, como RG-98/RG-103 quando pertinentes; preservar o restante como lacuna; criar caminho funcional em namespace derivado, sem afirmar que a fonte original foi recuperada.
- Divergências de contagem: recalcular a partir dos IDs presentes, preservar o valor declarado como dado de origem e criar finding de reconciliação incremental.

## Limite que permanece
A rota alternativa pode manter o trabalho em movimento, mas não transforma informação ausente em conhecimento. O texto histórico original das seis RG continua não recuperado. Uma reconstrução contextual recebe identidade e proveniência próprias.

## Contagem
RG-00 até RG-129, inclusivamente, correspondem a **130 identificadores**. O material declara “129 ativas (0–128)” e, no mesmo bloco, lista RG-129. O corpus mantém todos os IDs listados e registra essa diferença como conflito COUNT-003. O cálculo de 121 candidatos anteriores referia-se ao conjunto anterior de 127 IDs menos seis fontes ausentes; não se atualiza automaticamente para a nova faixa.

## Distinção de estados
- Rota alternativa persistida: evidência de persistência daquela rota.
- Reaplicação global enfileirada: evidência da criação da fila.
- Alvo global aplicado: exige registro individual de execução.
- Ciclo completo executado: exige todas as etapas e a cobertura integral de RG-128.
