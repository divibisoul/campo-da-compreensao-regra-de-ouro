# Reconciliação relacional versionada — #33 × #40 × #41 × #54
Data: 2026-12-30. Escopo: candidato cumulativo local em audit/transversal-20261230-local. Não canonizado.
## Causa, genealogia e origem
F4/F6/F13 → P2/P4/P7 → L1/L3/L5 → R3/R6/R7/R8/R16/R17: preservar as variantes, estudar diferença funcional, impedir promoção sem evidência e reabrir. U1: mandato de Diego preserva CC≡RO, distinções funcionais e genealogia cumulativa, sem recuperar automaticamente cada definição canônica. U2: quatro versões completas de data/relational-core.v1.json, fontes abaixo. U3: validação executável, testes locais e CI remoto histórico do SHA exato; não E2E nem ativação.
| PR | HEAD | Git blob da fonte relacional |
|---|---|---|
| 33 | 7bf0663103a01d9f846b884908fcd9f4b6f55af9 | 0606ff3474dff764cc22e864be4d1d8874990f44 |
| 40 | 28af71b547befc337cc818345a2009ba349e2314 | 0792a427ba39d5123b92c9e778bf989640a05f38 |
| 41 | 299bbcb2d245a3bb86ffafa93095d5e551356da4 | 716a6c297de2733196f262bcde6a9080506b9955 |
| 54 | 5b6df82f3fde4f1658972bf0fed42d60a44296a9 | 8da764836fce9fa5eac290f86ea21a8e803258f1 |

#33, #40 e #54 fontes Git locais exatas; #41 recuperada pelo conector GitHub no SHA exato, hash do blob reproduzido. As quatro fontes são mantidas em texto UTF-8 integral dentro do grafo existente e cada registro é vinculado por SHA-256 da representação JSON determinística. Não há merge Git nem substituição da genealogia. O Git blob confirma identidade do conteúdo, não identidade criptográfica do autor ou verdade semântica.
## Resultados
As seis coleções do domain_registry (fundamentos, princípios, leis, regras situadas, mecanismos e relações entre níveis) produzem 97 identidades: 28 idênticas nas quatro fontes; 60 exclusivas da #33; 6 exclusivas da #54; 3 CONFLICT. Comparação de conteúdo e dependências, não fusão ou equivalência funcional.
| ID | Campos diferentes, contexto |
|---|---|
| LAW-RELATIONAL-001 | definition e nucleus_refs. #33 amplia a relação como terceiro termo e multiplicidade de frutos; o outro conteúdo conserva a formulação e escopo anteriores. |
| MECH-CCRO-RECURSIVE-001 | inputs, operation, outputs, failure_modes, tests. #33 amplia as modalidades e cobertura; não prova execução. |
| MECH-FRUIT-001 | inputs, operation, outputs, failure_modes, tests. #33 amplia multiplicidade e verificações; não prova fruto. |

Cada conflito tem duas variantes distintas preservadas, duas arestas recíprocas CONFLICTS_WITH (relações propostas para investigação, não promoção). 56 identidades (3 conflitos + 53 dependentes) alcançam conflito por dependência explícita própria ou transitiva. Nenhum registro recebe autorização nova: registros existentes permanecem ativos conforme política anterior; candidatos e conflitos recebem REVIEW_REQUIRED_NO_ACTIVATION. A classificação é documental; dependência é união conservadora das referências tipadas foundation_ref, principle_ref, law_refs, mechanism_refs, from_ref/to_ref (não inferência semântica geral). Duas relações apontam para FRUIT-RELATIONAL-001, fora das seis coleções e preservado no contrato de fruto — a classificação externa não declara fruto ausente. CORE-01–13 continuam não resolvidos nas #40/#41/#54; #33 não possui o registro desses slots, não demonstra recuperação.
## Vacina recursiva
O defeito original: o validador genérico aceitava metadados desconhecidos de reconciliação sem confirmar fontes ou projeção. Um teste negativo reproduz o erro; o validador agora recompõe o resultado a partir das quatro fontes congeladas e rejeita alteração de fonte, pin, classificação, projeção, conflito omitido e deriva do registro ativo. Reusa append_genealogy_layer e inspect_cumulative_governance. Sem novo executor ou autoridade. A opção de preflight cumulativo existente recebe a verificação do registro de domínio ativo; a execução normal sem essa opção conserva o comportamento anterior. Uma comparação histórica é válida estruturalmente, mesmo que a promoção continue bloqueada. A ausência integral de uma comparação em versões históricas não equivale a validação; o preflight opt-in atual exige a comparação.
Durante a primeira execução integral com a alteração do motor, o preflight histórico acusou RELATIONAL_CORE_SOURCE_HASH_MISMATCH: a origem de engine_v2.py ainda apontava para seu hash anterior. A suíte falhou com 46 falhas e cinco erros. O pin anterior 43219bf1b33d8ab046efc2888189ef90bf20b5de permanece nos bytes congelados da #54; o pin atual e786f4be6a9c46349001ab9310c05ca32a932528 é registrado no recurso atual e espelho. O domain_registry não muda. Nenhuma verificação de hash foi desativada. Execução integral e logs do reparo evidenciam a recuperação.
## CI remoto e causa documentada
#33: nenhuma execução observada no HEAD, um pin de fonte divergente entre 27 (docs/GENEALOGIA-GERADORA-CCRO-2026-12-27.md).
#40: runs 52435180993 e 52435180987, 243 testes, 32 falhas/1 erro cada, exit 1; pin divergente entre 24 em docs/CCRO-FOUNDATION-GENEALOGY-2026-12-27.md.
#41: runs 52655627319 e 52655620658, 283 testes, 32 falhas/1 erro cada, exit 1; 2/27 pins divergentes: src/ccro_cycle/relational_core.py e tests/test_generative_genealogy.py. O log de cada run #40 e #41 contém RELATIONAL_CORE_SOURCE_HASH_MISMATCH. Esse é um fator causal demonstrado, não prova causa única de toda falha.
#54: run 52671915787 (push), 446 testes da suíte integral, CI verde no SHA original. Não certifica commits locais.
## Reopen triggers e limites
Revisão de fonte, SHA, alterações de registro ativo, nova evidência de significado, referências e testes, revisão periódica em 30 dias (parâmetro de engenharia já adotado, sem scheduler). A fonte U1 integral ainda não está disponível para promover os 60 registros históricos como canônicos. A guarda só examina as 6 coleções e slots CORE, não reconcilia as demais seções dos modelos nem comprova execução dos órgãos, dos portões, das 30 operações ou do MESH. Todas as fontes completas e os 97 resultados ficam disponíveis para a próxima investigação; nenhuma PR nova, push ou mudança em main.
