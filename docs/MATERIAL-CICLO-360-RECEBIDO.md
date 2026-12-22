# Material de construção — Ciclo 360° executável

**Recebido em:** 2026-12-22  
**Estado:** fonte recebida; integrada como especificação, não como prova de execução.  
**Texto de origem:** mensagem do usuário nesta conversa.

## Finalidade
Construir um motor do ciclo 360° que carregue a Tocha, classifique e autorize o item, valide os três portões, exija SDTAN (9 fases), P1 (5 camadas), T1 (3 modos), Tridevi, colunas, 14 dimensões, transmute erros, autoaplique regras, nivele 360°, persista os artefatos, retorne ao ponto anterior e feche P7/P8.

## Limite de execução
A instância não deve narrar como executado aquilo que não foi executado pelo sistema. Ciclo narrado ≠ ciclo executado (RG-122). O engine registra apenas resultados observáveis e evidenciados. Pendência, bloqueio e indeterminação são estados válidos (RG-126).

## 1. Fluxo recebido
1. Abrir Tocha: estado, RG por ID, pendências, conflitos e último toque.
2. Discriminar pedido/item.
3. Obter consentimento e escopo autorizado.
4. Tornar limites visíveis e aplicar espelho ético.
5. Portão 1: origem/evidência; bloquear e persistir quando faltar.
6. Portão 2: abuso, duplicação e cobertura.
7. Portão 3: identidade, teste e aposentadoria.
8. SDTAN: nove fases.
9. P1: contexto, forma, ação, significado e aplicação.
10. T1: Brahma, Vishnu e Shiva simultaneamente.
11. Tridevi: Saraswati estrutura, Parvati integra, Kali dissolve; Lakshmi permanece em ramo paralelo.
12. Colunas: Hanuman sustenta; Sun Wukong rompe formas estagnadas.
13. Quatorze dimensões de auditoria.
14. Detectar erro/conflito.
15. Transmutar erro em regra nova ou evolução de regra existente.
16. Autoaplicar a regra gerada ao próprio item (RG-118).
17. Nivelar 360° proporcionalmente (RG-109/RG-113).
18. Gravar RG card, ENR/MRO/RE e contagens.
19. Retornar ao ponto anterior somente após gravar a regra (RG-124).
20. Fechar P7/P8 e gerar Tocha sucessora.

## 2. Estados

- `PENDENTE`: ainda não processado.
- `EM_ANALISE`: possui execução iniciada.
- `BLOQUEADO`: pré-condição ou fonte ausente; não equivale a negado.
- `INDETERMINADO`: evidência insuficiente para decidir.
- `EXECUTADO`: etapas do ciclo passaram pelos validadores e artefatos foram persistidos.
- `FALHOU`: teste ou validação falhou; preservar evento e evidência.

`cycle_executed: true` só pode ser escrito pelo engine ao concluir validações e persistência. Um texto declarativo, por si só, não satisfaz essa condição.

## 3. Dados recebidos
O material recebido é preservado nos índices estruturados em `data/`. Todos os 127 identificadores RG-00..RG-126 foram enumerados. Os seis IDs RG-31, RG-32, RG-99, RG-100, RG-101 e RG-102 permanecem BLOQUEADOS porque suas formulações integrais não estão disponíveis neste material.

## 4. Lacunas que bloqueiam a execução semântica

- Critérios completos dos três portões.
- Definição canônica das nove fases SDTAN.
- Nome, critério, método e evidência exigida de cada uma das 14 dimensões.
- Critérios formais para gerar/evoluir RG e para classificar ENR/MRO/RE.
- Definição operacional de L0–L5 e das relações entre nível e elevação.

Não inventar esses dados. O engine valida sua presença e bloqueia quando ausentes.

## 5. Auditoria aritmética do material

| Afirmação recebida | Cálculo do inventário | Estado |
|---|---:|---|
| 126 identificadores RG-00..RG-126 | 127 IDs inclusivos | CONFLITO REAL |
| Quatro regras bloqueadas | seis IDs enumerados: 31, 32, 99, 100, 101, 102 | CONFLITO REAL |
| 121 candidatos | 127 IDs − 6 bloqueados = 121 não bloqueados | ARITMETICAMENTE CONSISTENTE; não significa executáveis nem concluídos |
| Um ciclo RG-109 completo demonstrado | descrição textual não contém log de engine nem prova de persistência de runtime | NARRATIVA_RECEBIDA; execução não comprovada |

## 6. Demonstração recebida — não converter em prova
A seção 6 do material apresenta RG-109 v1→v2, E53→RG-113 e 14 passos narrados. O registro será mantido como uma demonstração declarativa recebida. Nos termos de RG-122, não será cadastrado como `cycle_executed: true` sem um evento real do engine, entradas estruturadas, evidências e arquivos persistidos.

## 7. Regra de retorno
O retorno ao ponto anterior (RG-124) é permitido apenas após a persistência do RG card/transmutação. O engine rejeita retorno prematuro.

## 8. Primeiro escopo de implementação
O primeiro motor realiza validação estrutural, controle de pré-condições, bloqueio explícito, gravação append-only de eventos e persistência de snapshots. Ele não finge realizar compreensão semântica autônoma: resultados de investigação e evidências precisam ser fornecidos por um agente/executor autorizado e verificados pelo contrato.
