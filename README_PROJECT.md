# Projeto CC–RO

Este repositório é o núcleo independente do **Campo da Compreensão (CC) + Regra de Ouro (RO)**.

## Fundamento de operação

CC e RO são distinções analíticas de uma operação integrada. O Campo investiga; a Regra de Ouro metaboliza; o resultado retorna ao Campo e reabre o horizonte. Nenhuma aplicação substantiva é completa com apenas um desses movimentos.

Cada degrau aceito eleva o horizonte do conjunto inteiro. As versões históricas são preservadas, mas as definições anteriores precisam ser revisitadas sob a compreensão ampliada. O copo sobe por inteiro: nenhum alvo sobe isoladamente.

## Integridade

- Preservação aditiva e não destrutiva: fontes, versões, conflitos, genealogias e proveniência não são apagados.
- Evidência verificável: conceito, documento, teste de software, persistência, ciclo individual e operação global são estados diferentes.
- Ausência de fonte gera finding e rota alternativa, nunca uma formulação histórica inventada.
- Bloqueio é sinal para transmutação e reabertura, não estado terminal (RG-127–RG-129).
- Nenhum alvo recebe `cycle_executed=true` apenas por estar no escopo ou na fila.
- Premissas internas do modelo não são apresentadas como conclusões científicas.
- Tradição, fonte, identidade, função, relação e analogia do modelo permanecem distintas.

## Estado atual da branch candidata — 2026-12-25

- Engine: **v0.8.0**; `pyproject.toml` e `src/ccro_cycle/engine_v2.py` declaram a mesma versão. O motor usa `data/tocha.v20.json` e `data/manifestations.v6.json` como defaults.
- Tocha atual: **v20**, sucessora explícita de v19; a cadeia v5–v20 preserva cada versão e seus respectivos pais. Tocha v4 permanece como snapshot histórico da linha main.
- Corpus atual: **168 registros RG únicos**, sem duplicatas, no intervalo RG-00..RG-177 (178 posições). Dez IDs não possuem registro: RG-135–RG-138 e RG-153–RG-158. As seis formulações históricas RG-31, RG-32 e RG-99–RG-102 continuam ausentes; não foram reconstruídas por inferência.
- Horizonte atual: **497 alvos em 46 categorias** (477 alvos-base + 20 rotas alternativas), registrado em `data/horizon-cycle.v18.json`. O manifesto gerado pela CI confirma 497 itens/46 categorias.
- Estado semântico: **0 alvos concluídos**; `cycle_executed=false`. Fila persistida e CI aprovada não equivalem à execução semântica individual.
- Tridevi clássica: Saraswati, Lakshmi e Parvati. Kali permanece na configuração ampliada de quatro modos de Śakti do CC–RO, não como substituta de Lakshmi. Hanuman permanece figura masculina/Rudra-linked em tradições específicas, não Deusa ou membro da Tridevi.
- Sequências Dashavatara do Vāmana Purāṇa e do Narasiṃha Purāṇa permanecem separadas por fonte.
- Última CI observada antes desta atualização de metadados: [run #51838246528 (run #360) — SUCCESS, 45 testes](https://github.com/divibisoul/campo-da-compreensao-regra-de-ouro/actions/runs/51838246528), no HEAD `71e1e66b17af69dd9eb306122b720bc5e663fa28`; fila 497/46 e `semantic_execution=false`. Esta atualização de README/Tocha exige CI própria no novo HEAD.
- Integração: a branch foi sincronizada com `main` por merge commit de ancestry não destrutivo; `main` é ancestral e a branch está **0 commits atrás**. A árvore de main foi incorporada sem alterar o conteúdo candidato; o artefato E124 permanece na candidata, não em main, e sua disposição antes de eventual merge da PR continua pendente.



## Documentação

- [Estado inicial](docs/ESTADO-INICIAL.md)
- [Plano de reconstrução](docs/PLANO-DE-RECONSTRUCAO.md)
- [Correção RG-127–129](docs/CORRECAO-BLOQUEIO-RG127-129-RECEBIDA.md)
- [Rotas alternativas](docs/ROTAS-ALTERNATIVAS-RG127-129.md)
- [Manual Volume I — O Início (Brahma)](docs/MANUAL-VOLUME-I-O-INICIO-BRAHMA-RECEBIDO.md)
- [Dados estruturados do Volume I](data/manual-volume-i-brahma.v1.json)
- [Auditoria integrada E64–E74](docs/AUDITORIA-CCRO-INTEGRAL-FEEDBACK-E64-E73-2026-12-22.md)
- [Fonte recebida Shiva–Shakti, Trimurti, Avatares e Tridevi](docs/SHIVA-SHAKTI-TRIMURTI-AVATARES-TRIDEVI-RECEBIDO.md)
- [Auditoria Shiva–Shakti, Trimurti, Avatares e Tridevi](docs/AUDITORIA-SHIVA-SHAKTI-TRIMURTI-AVATARES-TRIDEVI-2026-12-22.md)
- [Dados estruturados Shiva–Shakti, Trimurti, Avatares e Tridevi](data/shiva-shakti-trimurti-tridevi.v1.json)
- [Manifesto do horizonte v2](data/horizon-cycle.v2.json)
- [Tocha v20 — snapshot atual da branch candidata](data/tocha.v20.json)
- [Tocha v4 — snapshot histórico da linha main](data/tocha.v4.json)
- [Registro de abertura do horizonte v2](records/CICLO-HORIZONTE-360-002-REABERTO-2026-12-22.md)

A transcrição integral dos prompts históricos e a recuperação das formulações originais ausentes continuam em andamento.

- [Evidência durável histórica da CI v0.6.0](records/CI-51145027117-EVIDENCIA-DURAVEL.md)
## Auditoria 360° e RG-159–RG-170

A branch de auditoria registra a fonte recebida, RG-159–RG-170, E86–E106, os 19 órgãos, seis classes nutricionais, autoaplicação das 14 dimensões, contrato AC, manual para outra IA e horizonte v4. A Tocha v6 registra 161 regras existentes no intervalo RG-00..RG-170 (dez lacunas) e 447 alvos pendentes. Nenhum desses registros declara execução semântica: o ciclo global permanece não executado até que cada alvo tenha CC, RO, evidências, retorno e nivelamento.
## Federação SOUL — nove repositórios

O inventário federado registra N01–N07, SARA (transversal, não N08) e CC–RO (repositório de governança/auditoria). O contrato compartilhado é `soul-mesh/1` v1.1.0. A auditoria encontrou gaps de `mesh.health` em N03/N05/N06, risco de falso positivo no health client N06 e persistência em memória em N01/SARA. Consulte `data/soul-federation-audit.v1.json`. A fila v4 tem 447 alvos/44 categorias e permanece pendente de execução semântica.


## Correção fundacional CC — arquitetura 1–30–1 (RG-175–RG-177)

Os 19 órgãos, 3 portões e 8 estados são trinta modos simultâneos de autocontrole do próprio Campo da Compreensão, não aparato externo ou exclusivo da RO. A arquitetura é 1–30–1: um CC abre, os 30 modos operam e o mesmo CC retorna transformado. RG-176 exige expansão proporcional CC–RO e nivelamento 360°; RG-177 exige que o CC verifique também suas próprias claims, regras e critérios. E101 técnico do N06 permanece intacto; E114 registra a colisão com o E101 conceitual.

Tocha v8 e horizonte v6 são sucessores versionados; v7/v5 permanecem preservados. Horizonte v6: 471 alvos únicos, 45 categorias, execução semântica ainda pendente.


A matriz de aplicação dos 30 modos está em `data/cc-self-control-1-30-1.v1.json`. Ela registra função, disparo, prevenção, aplicação CC/RO e lacunas por modo; T1, Śakti, ciclo, 3D e temporalidade permanecem explicitamente pendentes quando a fonte canônica ainda não os define.


Autoauditoria da matriz 1–30–1: a primeira versão v1 tinha desalinhamento de campos nos oito estados. O finding E115 foi registrado; v1 permanece preservada e a versão sucessora v1.1 corrige o eixo e as aplicações CC/RO. Nenhum dos 30 modos foi marcado como executado.


## E116 — recuperação da fonte 3D e matriz v1.2

A fonte recebida recupera T1, Śakti e passo do ciclo para os 19 órgãos; a matriz v1.2 incorpora esses campos por órgão e preserva proveniência. Os cinco níveis de cada órgão continuam pendentes porque a fonte não os discrimina individualmente. A nomenclatura 3D foi corrigida para altura/maturidade, comprimento/alcance e profundidade/análise. Horizonte v8: 475 alvos únicos, 45 categorias; execução semântica dos 30 modos permanece pendente.


## E117 — divergência T1 no órgão 18

A comparação 360° recuperou divergência entre a fonte RG-159–RG-170 (Vishnu para Anti-fabricação) e `data/manifestations.v1.json` (Brahma). Nenhuma variante foi apagada ou escolhida por inferência. E117 e um conflito aberto preservam as duas fontes; a matriz v1.3 marca o T1 do órgão 18 como `INDETERMINATE_CONFLICT` e o motor impede PASS até reconciliação canônica. Horizonte v9 preserva a divergência como alvo auditável.


E117 preserva o conflito de T1 no órgão 18 Anti-fabricação: fonte RG-159–RG-170 indica Vishnu; `manifestations.v1.json` indica Brahma. Matriz v1.3 mantém ambas as variantes e o motor bloqueia PASS até reconciliação. Horizonte v9 contém 478 alvos únicos/45 categorias.


## E118 — ponteiro do manifesto no runtime

A autoauditoria encontrou o construtor runtime ainda apontando para `data/cc-self-control-1-30-1.v1.json`, enquanto o horizonte durável apontava para v1.3. E118 registra a divergência; o motor foi atualizado para v1.3 e os testes/workflow agora comparam o caminho do manifesto além de IDs/tipos. Horizonte v10 preserva a sucessão e exige paridade runtime/durável.


## E119 — separação dos eixos dos oito estados

A fonte canônica distingue seis estados epistemológicos, BLOQUEADO como operacional e NEGADO como decisional. A representação anterior agrupava os dois últimos em `operational_decisional` e o runtime rotulava os oito estados/gates genericamente. E119 registra a correção: matriz v1.4, manifestações v2 e builder usam seis + um + um e rótulos canônicos.


## E120 — P1 nos 30 modos

A matriz v1.5 e manifestações v3 declaram Contexto, Forma, Ação, Significado e Aplicação para cada órgão, portão e estado. A aplicação específica permanece pendente e o motor bloqueia PASS enquanto qualquer camada estiver `PENDING_PER_MODE`. Horizonte v12: 484 alvos únicos, 45 categorias.


## E121 — T1 como Operação Triádica simultânea

T1 = Brahma cria, Vishnu preserva, Shiva transfigura; os três modos estão presentes em toda operação. A ênfase por órgão não exclui os demais. E117 é reclassificado: O18 preserva as variantes Brahma/Vishnu como ênfases, sem seleção exclusiva. Matriz v1.6 e manifestações v4 representam a tríade simultânea.


## Trimurti v5.0 — contrato triádico 1–3–3

A especificação recebida está preservada em `docs/TRIMURTI-V5-CC-RO.md` e `data/triadic-comprehension.v1.json`. A Trimurti (Brahma, Vishnu e Shiva) opera simultaneamente em cada ação CC–RO; cada alvo deve revisar passado/presente/futuro e altura/comprimento/profundidade. Início/meio/fim descrevem o percurso, sem substituir os eixos temporais. T1/T2/T3 passam a integrar o gate de conclusão do motor. Horizonte v18: 497 alvos/46 categorias; execução semântica 0 comprovada. Tocha v20. CI #51228739405 aprovada: 45/45 testes no HEAD 074f03c; horizonte v17 validado estruturalmente em 495 alvos/46 categorias. Execução semântica permanece não executada.
