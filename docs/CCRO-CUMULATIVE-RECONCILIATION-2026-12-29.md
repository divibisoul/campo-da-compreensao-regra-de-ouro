# Reconciliação cumulativa CC–RO / SOUL — 2026-12-29

Estado: CANDIDATE_NOT_CANONIZED. Escopo: linha existente PR #54, não main.
Não é implantação, validação semântica universal nem integração federada.

## U1, U2, U3 e preservação

- U1: determinação do usuário de que CC e RO constituem a planta do SOUL, a aprendizagem é unidade relacional com a matriz de 27 posições, nenhuma duplicação de núcleos existentes, e toda evolução retroalimenta os degraus anteriores. Recuperação do contexto histórico; não se declara corpus integral recuperado.
- U2: patch de reconciliação local recuperado, SHA-256 771988832d0ce1e7f74ba4e50cf2ba7bbab4d7cc104bc82d35db25b28fcae018; registros originais de FPLR, recuperação, portões, 19 órgãos, 30 modos, piloto e matriz copiados de fontes anteriores, preservando limites e estados. 
- U3: predecessor Git 8d6a4a7583969257fd672bf9f0e4a4602e2f7196; fonte da implementação de matriz PR #52: 7327ad070ad383e59d5bb70b3b602a0fd1f12e44. Não é merge dessas genealogias: reconciliação de conteúdo com proveniência explícita. PR #33 vs #40/#41 mantém CONFLICT, sem promoção de ownership.

A aplicação literal do patch falhou no grafo porque o predecessor recente já incorporava evidência PR02. Preservação semântica verificada por prefixos e comparação de registros: 376 nós, 1.050 relações, 17 camadas e 23 referências do predecessor permanecem intactos; acrescentados 28 nós, 43 relações, duas camadas e duas referências da recuperação. Total 404/1093/19/25. O recurso empacotado é espelho idêntico em bytes, não segunda fonte canônica.

## Aplicação recíproca F→P→L→R

Esta expansão não canoniza os 25 registros candidatos da RO. Cada um conserva definição original, mecanismo, entradas, saídas, finalidade, limites, frutos esperados, testes propostos, relações e gatilho de reabertura. As perspectivas CC×CC, RO×RO, CC×RO e RO×CC examinam respectivamente a integridade da investigação, da metabolização, da proveniência para a transformação e do retorno da transformação à investigação. As cinco perspectivas restantes da matriz {CC, RO, Ω} × {CC, RO, Ω} permanecem necessárias para auditoria completa, sem alegação de execução semântica integral.

| Objeto / falha | Fundamento, princípio, lei, regra | Mecanismo e fruto de engenharia | Reabertura |
|---|---|---|---|
| Perda do PR02 durante replay | F4/F6; P1/P4/P7; L1/L5; R3/R8 | Fusão aditiva dos prefixos disjuntos; regressão de fingerprints das quatro listas | alteração de prefixo, colisão de ID, nova fonte |
| Relações locais da matriz aceitam destino inválido | F1/F3/F13; P5/P6; L4/L12; R4/R17 | Validador rejeita vínculos vazios, duplicados, reflexivos, booleanos, fora do intervalo e malformados | alteração de topologia, contraexemplo |
| Fase contradiz coluna | F3/F11; P4/P5; L5/L6; R4/R17 | Mapeamento Conceber/Sustentar/Manifestar coerente com coordenada | revisão da definição original da matriz |
| Fruto transversal tem origem incorreta | F1/F4/F13; P2/P4; L1/L5; R6/R17 | Identidades primárias por núcleo e origem ordenada dos frutos cruzados conferidas | nova genealogia do fruto, conflito de fonte |
| Preflight permite prosseguir com artefato inválido | F5/F6/F13; P6/P7; L3/L4; R4/R8 | Testes do preflight opt-in demonstram bloqueio sem escrita quando matriz ou grafo inválido | alteração dos contratos, execução real divergente |
| Identidade malformada de portão pode provocar TypeError | F4/F13; P4/P6/P7; L1/L4; R3/R8 | Correção experimental do lookup identificou que alteração do motor invalida pin histórico e bloqueia piloto: reversão local dessa edição, sem modificar evidência. Lacuna aberta para versão sucessora com pin corrente separado do pin histórico e teste de entrada malformada. | autorização e evidência de novo piloto versionado; teste negativo antes da correção |

O mecanismo da matriz conserva conexões direcionadas, não presume reciprocidade física de toda aresta. O ciclo 27→1′ continua separado da tabela local de conexões. Os pares Brahmā–Sarasvatī, Viṣṇu–Lakṣmī, Śiva–Śakti permanecem identidades relacionais do modelo espiritual; a verificação do software não prova uma alegação metafísica.

## Frutos de engenharia, verificação e limites

- 396 testes passaram após recuperação e reconciliação inicial.
- 14 subcasos falharam antes da correção da matriz; depois 22 testes de matriz passaram.
- 402 testes da suíte completa passaram localmente. Dois schemas (matriz e fusão estrutural) validados contra os dados; wheel construído, três recursos canônicos conferidos byte a byte. Resultado de CI do novo commit permanece pendente até execução verificável.
- O motor existente oferece preflight de matriz e grafo, opt-in, leitura e registro de hashes; mantém bloqueio sem efeito colateral e fronteira de lacunas. Não executa as 27 posições nem constitui aprendizado federado. A compatibilidade do modo padrão permanece.
- Código do piloto histórico preservado no blob 43219bf1b33d8ab046efc2888189ef90bf20b5de. Não se reescreve evidência de execução passada para liberar um novo commit. Foi observada a necessidade de separar referências históricas de contratos correntes.
- Sem prova atual de fluxo E2E com os núcleos existentes, Mesh, orquestração, neocórtex/prefrontal, nem persistência Supabase. Não se afirma fechamento de T1–T3, das 14 dimensões canônicas, dos 19 órgãos ou dos três portões. Os nomes/dimensões ausentes preservam lacunas; não se inventa conteúdo.
- Gate 1 mantém exigência histórica de dois universos sem promoção baseada somente em schema ou teste. Revisão por novo dado, CI, mudança de fonte, resultado adverso, divergência de execução, ou retorno de degrau.

Rollback: a alteração é revisável na branch existente, por commit de reversão preservando cadeia histórica; não reescrever main ou apagar genealogias. Validação desta reconciliação é provisória e restrita a código, testes locais e integridade documental.
