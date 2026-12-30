# Matriz única de duas leituras e retorno genealógico — candidato 30/12/2026

## Identidade, fonte e preservação

A nova formulação de Diego Lopes (14:11 BRT, mensagem `Sentinel_6625812ea46081918e1e1c78a95988e5`) é preservada em `records/sources/USER-MATRIX-FUSION-20261230.md`, com notação matemática normalizada para Unicode e hash SHA-256 fixado pelo validador. O modelo recebido não é tratado como lei matemática, física, teologia universal ou constatação empírica. Os termos 3×∞+1 e 1+1=3 são simbólicos. A execução finita não refuta a hipótese de ampliação conceitual aberta.

Predecessor: PR #54, commit `9f6775604657e5329fc81d36d03f1149a9109a7f`, árvore `2c755f42f55cf55b6b73467daf8eb94c4b2e53ee`. Foi inspecionada a matriz operacional recuperada, o preflight cumulativo, o grafo F/P/L/R, a Escada append-only e o registro transversal da PR #1. A matriz original `CCRO-27-POSITION-UNIFIED-001` permanece byte a byte; não se cria nova autoridade matricial. O complemento `CCRO-MATRIX-27-DUAL-LENS-20261230` mantém todas as palavras recebidas por fonte, as versões de frutos primários e compostos, posições e leis anteriores e os nomes novos como variantes. Não se atribui equivalência semântica a uma coordenada A/B/C e uma posição I/II/III apenas por numeral. O crosswalk ponto a ponto permanece lacuna INDETERMINADO.

A/B/C representam 27 coordenadas da topologia, com dois papéis de identidade (incluindo relações reflexivas previstas por Diego), reciprocidade explícita em A e B e inversão de C como vista do mesmo par, sem inventar nona matriz ou outro transporte. A/B/C têm revisão e fruto particular pendentes; não se atribuem frutos de I/II/III automaticamente. I/II/III continuam as 27 posições operacionais existentes e ganham a formulação adicional recebida. Retornos 9→1, 18→10 e 27→1′ são referências da espiral conceitual; não se altera a sequência anterior nem se confunde retorno conceitual com dependência causal entre fatos registrados.

## Fundamento → princípio → lei → regra → mecanismo → fruto

O registro utiliza os IDs candidatos DF-F/P/L/R e as fontes primárias do grafo, sem declarar uma regra RG nova nem renumerar as leis existentes. Cada uma das oito leis recebe uma cadeia candidata de três relações tipadas (`DEPENDS_ON`) e uma relação de suporte potencial (`POTENTIAL_PARTIAL_SUPPORT`), bem como mecanismo sugerido e limite epistêmico. Esses são vínculos de correspondência funcional propostos, não promoção de aresta ancestral ou homologação científica das oito leis.

| Lei existente | F/P/L/R no grafo | Referência e aplicação técnica | Limite |
|---|---|---|---|
| Manifestação | DF-F05/P05/L08/R10 | IEEE Computer Society SWEBOK v4.0a: distinguir requisito, teste e observação; o validador recusa REAL sem verificação externa | guia de prática não é teorema ou prova de execução |
| Espelho | DF-F01/P13/L07/R13 | mesmo contrato e teste estrutural para o próprio validador/registro e entradas | teste estrutural não prova reciprocidade ética geral |
| Absorção | DF-F03/P14/L08/R11 | NIST SSDF SP800-218: registrar falha e corrigir causa; teste negativo repetível | recomendação não garante ausência de vulnerabilidade |
| Profundidade | DF-F05/P12/L10/R13 | ISO/IEC 25010: critérios de qualidade e medição; distinguir custo, tempo e profundidade relacional | índice de proporcionalidade real continua HIPÓTESE; sem equação inventada |
| Fruto | DF-F02/P05/L08/R10 | distinguir relação, efeito e verificação do proprietário; validar antes de promover | 1+1=3 não é igualdade aritmética |
| Retorno | DF-F04/P04/L06/R05 | W3C PROV-DM; preservar proveniência por versão, revisar pelos mecanismos existentes com limite finito | PROV modela afirmações, não comprova sua verdade |
| Valor invertido | DF-F03/P14/L14/R11 | Pearl, diagramas causais; investigar contraexemplos e causas explicitamente | precedência e associação não comprovam causa; dano não é necessário |
| Placa proibida | DF-F05/P05/L08/R16 | rastrear lacuna, dono, critério/reabertura e distinguir estados | incerteza não equivale a inexistência |

Fontes primárias no registro existente: [IEEE SWEBOK](https://ieeecs-media.computer.org/media/education/swebok/swebok-v4.pdf), [W3C PROV-DM](https://www.w3.org/TR/prov-dm/), [NIST SP 800-218](https://csrc.nist.gov/pubs/sp/800/218/final), [ISO/IEC 25010:2023](https://www.iso.org/standard/25010), [Pearl, 1995](https://doi.org/10.1093/biomet/82.4.669). A relação de suporte PROV→DF-P04 já era parcialmente validada no grafo; as demais associações continuam candidatas. Não reproduzimos texto normativo pago, nem afirmamos leitura integral recente dos documentos de fonte externa. A própria operação revisa identidades, evidências e erros no escopo do projeto, conforme as três perspectivas de criação, preservação e transformação.

## Início, meio, fim e nova perspectiva

**Início** — inspeção do HEAD, artefatos e vínculos. Requisitos: 27 coordenadas de cada vista, 8 leis, 4 relações CC/RO, três F/P/L/R de núcleos e todos os frutos em duas variantes quando divergentes; rejeitar coordenadas ou polos inválidos, falso crosswalk, corrupção do histórico e promoção falsa. Fonte e matriz prévia são vinculadas por SHA.

**Meio** — módulo `matrix_fusion.py` e extensão JSON empacotada, schema Draft 2020-12. A entrada pública `validate_27_position_matrix` preserva assinatura e validação anterior e acrescenta o resultado da extensão ao preflight já existente. Não se cria segundo motor nem segundo ledger. O primeiro ensaio de integração em engine_v2 alterou o hash ancestral e o preflight relacional bloqueou o ciclo (falha real). O diagnóstico identificou a causa no pin do código; a correção restaurou o engine byte a byte e conectou a extensão pelo ponto existente em matrix_27.py. Esse é exemplo concreto de não-repetição e conservação, sem desligar a proteção. O TDD começou com importação ausente e passou após implementar.

**Fim** — `review_plan` constrói 324 itens por lente (27×8 leis + 27×4 operadores), 648 itens de avaliação ao todo, **não 54 novas posições ou 648 frutos observados**. Custo linear no número finito de itens, memória linear; cada lote tem tamanho máximo fixado. `record_review` exige uma avaliação explícita, não duplicada, para cada item; aceita lacunas, não promove REAL de referência arbitrária, vincula plano e relatório a hashes. `revisit_ladder` exige relatório íntegro e razões para cada degrau existente; usa `register_rule_definition` e `retroactively_apply_rule` no objeto da Escada fornecido, retorna cópia e usa o validador de histórico anterior. A execução local desse mecanismo de registro não valida a verdade das avaliações semânticas nem executa automaticamente cada uma das 648 tarefas. O escopo permanece ASSESSMENT_RECORD_ONLY. Não se cria degrau futuro, não se reduz a fronteira. A repetição em ciclos posteriores exige novo ID e novo contexto; não se dispara recursão ilimitada. A execução futura de agentes permanece subordinada à rede e permissões do proprietário, sem provedor externo.

## Auditoria 14 dimensões e T1/T2/T3

1. Identidade: mesma matriz, três núcleos e seis polos, referências aos IDs legados.
2. Semântica: preservadas variantes; equivalência ponto-a-ponto não demonstrada.
3. Proveniência: source ID, prévia por commit e digest, paridade pacote/repositório e hash de relatórios.
4. Contexto: somente candidato CCRO, não teologia ou ontologia universal demonstrada.
5. Estrutura: dois sistemas de coordenadas com cardinalidade 27 e reciprocidade; não seis matrizes autônomas.
6. Função: I gera, II relaciona/verifica, III renova; CC–RO permeiam todos os itens. Avaliação semântica é pendente.
7. Interfaces: validador e Escada existentes; nenhum contrato Mesh alterado.
8. Causalidade: retorno simbólico separado de linhagem de registros; contraexemplos não inferem causalidade.
9. Tempo/escala: revisão retroativa, limites do lote e fronteira preservada. Expansão conceitual não processa infinitamente.
10. Evidência: testes locais e retornos tipados; nenhum runtime SOUL ou produção alegado.
11. Incerteza: cinco lacunas concretas com donos, estados, reabertura; índice, equivalência e frutos não mensurados.
12. Consequências: falha de contrato afeta o preflight cumulativo, sem operações externas; default anterior continua.
13. Ética: autoridade mínima, nenhum novo custo, autorização e prova de proprietário antes de ação real.
14. Metacompreensão: o erro do pin foi reavaliado à luz do fundamento de imutabilidade, corrigido sem burlar validação; novos testes negativos.

T1: criação aditiva da perspectiva; preservação ancestral; transmutação de incorreções com mecanismo mínimo. T2: PROJETADO para o modelo recebido; REAL só para testes locais observados com versão; NÃO DEMONSTRADO para frutos sem evidência; HIPÓTESE para métrica; BLOQUEADO para integração autoimune completa; INDETERMINADO para equivalência ponto a ponto. T3: desvio de hash do engine convertido em regressão de integração, retornando ao ponto existente em vez de reescrever fonte; a fase independente que altere o engine deverá reaplicar a proteção.

## Limites, ativação e reversão

O artefato não altera a matriz de origem, grafo ancestral, motor pinado, interfaces de aprendizagem ou rede. O preflight cumulativo existente propaga bloqueio de corrupção sem produzir efeito externo. A revisão é chamada explicitamente; o proprietário do motor decide quando e com que entradas rodá-la; o mecanismo não se autoexecuta nem escreve no armazenamento de produção. O retorno usa o proprietário da Escada em memória, sem persistência adicional. Para operar com agentes reais, é indispensável reconciliar o pacote com a versão da SARA, autorizar cada capacidade e executar testes entre participantes reais. A fonte do usuário está em repositório; a versão empacotada contém a referência/hash, não o texto de origem. Sem checkout do documento, o resultado declara PINNED_TRANSCRIPTION_REFERENCE_ONLY.

Reversão: abandonar a ramificação candidata ou reverter seu commit, preservando o ancestral e a fonte arquivada, sem merge, force push ou alterações da main. Não se renumera RG, não se substituem os mecanismos de aprendizagem e não se presumem relações científicas homologadas. Uma mudança futura da matriz prévia exige nova camada de reconciliação; a versão atualmente presa ao hash não aceita alteração silenciosa.
