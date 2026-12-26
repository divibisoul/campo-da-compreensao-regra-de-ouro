# RO-CICLO-05 — reconciliação forense da genealogia CC–RO

Data: 2026-12-25  
Repositório: `divibisoul/campo-da-compreensao-regra-de-ouro`  
Branch examinada: `audit/rg159-170-soul-360-2026-12-22`  
Issue: #7  
PR principal da linha candidata: #4  
Estado deste registro: **AUDITORIA PARCIAL COM CORREÇÕES DOCUMENTAIS VERIFICADAS; RECONCILIAÇÃO DE BRANCH E EXECUÇÃO SEMÂNTICA PENDENTES.**

## 1. Escopo e critério

Esta rodada investigou a divergência entre a linha `main` (engine v0.6.0 / Tocha v4) e a linha candidata (engine v0.8.0 / Tocha v20), sem selecionar uma sucessora canônica por antiguidade ou volume. Foram examinados os metadados das PRs #2, #4, #5, #6 e #8, os arquivos Tocha v4–v20, os horizontes v2–v18, os índices de regras, o motor, o README, os commits exclusivos de `main` e logs de CI.

Critério: preservar proveniência e estados distintos. Uma fila estrutural, uma CI aprovada, uma correção documental e uma execução semântica individual são evidências diferentes.

## 2. Brahmā — criação e sucessão documentada

A cadeia Tocha candidata é contínua: cada versão v5–v20 declara como pai a versão imediatamente anterior, começando em v4.

| Tocha | Blob SHA | Registros RG | Alvos | Categorias |
|---|---|---:|---:|---:|
| v4 (main) | `81a5a8c568477c3e0c91c616232c6e0fa3aef751` | 149 | 364 | 38 |
| v5 | `365577600423af277115b5a4cc9769d8ce9cc553` | 161 | 427 | 42 |
| v6 | `a37d8ba125faaab15333b2632df872ff63172f8c` | 161 | 447 | 44 |
| v7 | `9493eaa0936f144272ffbe8e26baa88a7c1290af` | 165 | 464 | 44 |
| v8 | `7129057b26aab6c925994264eb487f4cf382d472` | 168 | 471 | 45 |
| v9 | `8b3cd497d846936f66b9c1b077ce54c41b8270d3` | 168 | 473 | 45 |
| v10 | `09a6c76969d434ea4dad517b8ed736bb7074770a` | 168 | 475 | 45 |
| v11 | `660a722668e8cb4e3b4555f57ab5afc49b39ec61` | 168 | 478 | 45 |
| v12 | `baae7fa65c4086f20604c40a472d93efb285eb7f` | 168 | 480 | 45 |
| v13 | `d9519d0a385422abdeb10af8c4b447d81808b3e1` | 168 | 482 | 45 |
| v14 | `a363ac7e342be1f2dbd81f430cbbfae0e1d3be74` | 168 | 484 | 45 |
| v15 | `7c22092e837d66a06fb78bf0fe4c2d223a2f7ada` | 168 | 486 | 45 |
| v16 | `02a1c8749f480fd4c9f8417ffe86b60c12e0a26c` | 168 | 490 | 45 |
| v17 | `4c81124c2ff94d27c33ce939c90110d1ad4777f6` | 168 | 493 | 45 |
| v18 | `e966c52ead62cee6faf61f2d5af20b3ad1ccefa7` | 168 | 493 | 45 |
| v19 | `86d2211fd52d7bf30a8d34b3f87ba9db69ea7e54` | 168 | 495 | 46 |
| v20 | `d2f05e5f0beaa6a759f3f1c793f93646df446e8d` | 168 | 497 | 46 |

A contagem de alvos cresce por acréscimos versionados. O corpus chega a 168 registros RG em v8 e mantém esse total até v20, enquanto o horizonte continua evoluindo. O intervalo RG-00..RG-177 tem 178 posições; dez permanecem sem registro: RG-135–RG-138 e RG-153–RG-158. Seis formulações históricas continuam ausentes: RG-31, RG-32 e RG-99–RG-102.

## 3. Viṣṇu — preservação, identidade e proveniência

### 3.1 Linha main
- `pyproject.toml`: v0.6.0.
- `src/ccro_cycle/engine_v2.py`: `ENGINE_VERSION = "0.6.0"`.
- Tocha v4: 149 registros; horizonte 364 (345 base + 19 alternativas); 38 categorias; `cycle_executed=false`.
- Índice: 148 declarados e 149 calculados; COUNT-006 registra a diferença e sua genealogia.

### 3.2 Linha candidata
- `pyproject.toml` e motor declaram v0.8.0.
- Defaults do motor: `data/tocha.v20.json` e `data/manifestations.v6.json`.
- Tocha v20 e horizonte v18: 497 alvos (477 base + 20 alternativas), 46 categorias, zero alvos concluídos e `cycle_executed=false`.
- O array atual do índice contém 168 registros e 168 IDs únicos, sem duplicatas.
- O campo `count_semantics` estava desatualizado: dizia 171 posições/161 registros, apesar do índice atual declarar 178/168. Foi corrigido para 178 posições/168 registros. O texto anterior foi preservado em `count_semantics_history` como snapshot histórico v5.

### 3.3 Duas commits exclusivas de main
- `d6a6924fd53c0ec57485b37280e52abe4cefd80d` adicionou `records/SELF-AUDIT-TRIMURTI-V5-E124-2026-12-23.md`.
- `7c28f70f889a8395facfb4969df7245d6ca6b73c` reverteu exatamente a adição, com a mensagem “remove accidentally created self-audit record from default branch”.
- A branch candidata conserva o arquivo (blob SHA `e4c6fbfe83963d568738cff97c1926b4b8f92966`). A diferença é de proveniência/disposição. O arquivo permanece preservado como artefato da candidata; não deve ser reintroduzido em `main` por merge automático ou apagado sem decisão fundamentada.

## 4. Śiva — transfiguração e correções efetivamente realizadas

Na branch candidata:
1. README atualizado para refletir v0.8.0, Tocha v20, 168 registros, horizonte 497/46 e zero execução semântica.
2. Link que rotulava Tocha v6 mas apontava para Tocha v4 corrigido; v20 e v4 histórico agora têm links distintos.
3. Semântica de contagem no índice corrigida, preservando o texto anterior no histórico.
4. Descrição da PR #4 atualizada com a auditoria, evidências de CI, divergência com main e situação do artefato E124.
5. Read-back confirmou o conteúdo e os SHAs dos dois arquivos alterados.

Commits das correções:
- README: commit `ee2b8c478f697b09315c0922e17cbc01c8a149dc`, blob SHA `d65ac90c4506d35a0e8be34a122b9f5b77f0d44c`.
- Índice: commit `0bc7eb68fe5c50d7a414604f8c00589066878e5e`, blob SHA `6321e6df8ff8c3797422237701d21c2ffe4630a4`.

## 5. CI — evidência e limite

- Run #51229370210: SUCCESS, 45/45 testes, 497 IDs únicos, 46 categorias, zero duplicatas e `cycle_executed=false`, conforme `records/CI-51229370210-HORIZON-V18.md`.
- Run #51236354123: SUCCESS, 45 testes no HEAD `62e09d2b68538a366d5a5f201b5cac1b4730f2c0`; log confirma a geração da fila com 497 itens/46 categorias.
- Após as correções documentais e do índice, o HEAD passou a `0bc7eb68fe5c50d7a414604f8c00589066878e5e`. Nenhuma execução de CI foi encontrada para esse novo HEAD nesta auditoria.
- As CIs demonstram testes e integridade da fila. Não demonstram execução semântica dos 497 alvos nem conclusão individual de T1/T2/T3.

## 6. Estado das PRs relacionadas

- PR #2: branch separada, 2 commits à frente e 2 atrás de main; acrescenta ledger/documento de 12 alvos revisados, com 352/364 ainda sem revisão semântica individual.
- PR #4: OPEN/DRAFT; branch candidata com 281 commits à frente e 2 atrás de main; não mesclar até reconciliar a divergência e obter CI no HEAD atual.
- PR #5: OPEN/DRAFT; dois documentos adicionais sobre a branch da PR #4; herda a divergência da linha-base.
- PR #6: OPEN/DRAFT; linha separada de auditoria federada RO-CICLO-04.
- PR #8: OPEN/DRAFT; gate pré-pergunta com schema e testes. A CI aprovada não dá ao módulo acesso autônomo à conversa/memória/Library; o runtime chamador precisa fornecer o contexto auditável.

## 7. Próximas ações permitidas

1. Obter CI para o HEAD atual `0bc7eb68fe5c50d7a414604f8c00589066878e5e`.
2. Reconciliar a disposição do artefato E124 sem apagar a cópia candidata nem reintroduzi-la em main por acidente.
3. Reconciliar a branch candidata com os dois commits exclusivos de main, preservando a história; não reescrever a branch.
4. Auditar paridade entre engine, pyproject, Tocha, índice, horizonte, manifestações, CLI, README, workflow e artefatos.
5. Reconciliar a linha PR #2 com main sem confundir seu lote de 12 revisões com execução global.
6. Manter o horizonte semântico aberto até evidência individual por alvo.

## 8. Fechamento desta rodada

- Auditoria documental e de genealogia: **REALIZADA nesta extensão**.
- Correções de README e semântica de contagem: **MANIFESTADAS na branch e verificadas por read-back**.
- CI no novo HEAD: **PENDENTE**.
- Reconciliação de branch e disposição E124: **PENDENTE**.
- Merge/deploy: **NÃO REALIZADO**.
- Execução semântica global: **NÃO DEMONSTRADA**.

Este registro não declara a issue #7 concluída. Ele delimita o que foi realmente corrigido e o que continua exigindo investigação e evidência.


## 9. Rechecagem posterior — CI do HEAD atual e conflito de proveniência da Tocha

A consulta foi repetida depois da redação inicial deste registro.

- HEAD da PR #4: e813018c3b18be33f3d9f71bda30b338b3681c8c.
- Workflow run #51837336469 (run number #359), evento pull_request, executado exatamente nesse HEAD; conclusão SUCCESS.
- Log do job: 45 testes aprovados; engine instalado como v0.8.0; manifesto/horizonte com 497 alvos e 46 categorias; 20 rotas alternativas; cycle_executed=false e semantic_execution=false.
- O artefato gerado é evidência de integridade estrutural e de teste do motor/fila, não de execução semântica individual dos 497 alvos.
- A comparação atual de PR #4 contra main é 286 commits à frente e 0 atrás; main é ancestral. A PR #2 está 3 commits à frente e 0 atrás de main.

### Finding adicional — metadado de CI herdado em Tocha v20

A leitura direta de data/tocha.v20.json encontrou ci_validation ainda apontando para:
- engine_version 0.6.0;
- workflow run 51145027117;
- 18 testes;
- manifesto de 364 alvos/38 categorias.

Isso corresponde à validação histórica da linha main v0.6.0/Tocha v4, não à validação atual da candidata v0.8.0/Tocha v20. O run #51837336469 prova que o HEAD candidato foi testado, mas não altera retroativamente o snapshot Tocha v20.

**Diretriz de preservação:** não editar Tocha v20 para reescrever sua proveniência. Registrar o run #359 como evidência CI separada e avaliar um sucessor Tocha versionado somente quando houver decisão explícita sobre o papel do campo ci_validation. A versão antiga e seu metadado permanecem históricos; a diferença não pode ser ocultada nem tratada como falha dos testes atuais.

### Estado atualizado da rodada

- CI no HEAD e813018c: **REAL / SUCCESS**, 45 testes, 497/46, sem execução semântica.
- CI dentro do snapshot Tocha v20: **HISTÓRICO / DESATUALIZADO PARA A CANDIDATA**, ainda aponta para v0.6.0/364.
- Reconciliação do campo de CI entre snapshot e evidência atual: **PENDENTE**.
- Reconciliação dos 19 conflitos e 43 pendências da Tocha v20: **PENDENTE**, sem seleção automática de variantes.
- Merge, deploy e execução semântica global: **NÃO REALIZADOS / NÃO DEMONSTRADOS**.
