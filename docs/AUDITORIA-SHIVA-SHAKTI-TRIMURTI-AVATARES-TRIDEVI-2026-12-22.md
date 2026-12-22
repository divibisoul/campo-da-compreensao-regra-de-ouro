# Auditoria CC–RO — Shiva–Shakti, Trimurti, Avatares e Tridevi

Data: 2026-12-22  
Fonte recebida: `docs/SHIVA-SHAKTI-TRIMURTI-AVATARES-TRIDEVI-RECEBIDO.md`  
Horizonte anterior: `HORIZON-CCRO-2026-12-22-001`  
Novo horizonte: `HORIZON-CCRO-2026-12-22-002`  
Estado: fonte e dados estruturados persistidos; fila 364 alvos; execução semântica individual PENDENTE.

## 1. Contrato CC–RO aplicado à fonte

A fonte não foi tratada como uma descrição religiosa para apenas arquivar. Ela foi investigada pelo Campo da Compreensão (CC), submetida à Regra de Ouro (RO), retornada ao conjunto e aplicada ao horizonte inteiro.

- CC: distingue identidade, tradição, fonte, função, relação, contexto, sequência, claim e incerteza.
- RO: identifica omissões, fusões de categoria, colisões de identificadores, generalizações e lacunas de evidência; preserva o texto recebido, gera regras auditadas e exige retorno.
- Retorno: as alterações de entendimento não ficam limitadas à seção recebida; atualizam o registro de manifestações, o corpus de regras, os alvos e a Tocha.
- Elevação integral: os alvos anteriores permanecem em histórico e são reabertos sob `HORIZON-CCRO-2026-12-22-002`. Não se declara concluída a análise semântica item a item.

Premissa interna: “Shiva é o Todo; CC–RO são não-dois”. Ela organiza a coerência interna do modelo; não é resultado científico nem afirmação universal atribuível a todas as tradições hindus.

## 2. Resultado conceitual central

### 2.1 Tridevi clássica versus extensão de quatro modos

A estrutura tradicional de referência consultada apresenta a Tridevi como três: **Saraswati, Lakshmi e Parvati**. Lakshmi é associada a Vishnu; Saraswati a Brahma; Parvati a Shiva. A fonte museológica da University of Western Australia registra explicitamente essa composição. `SOURCE-S05-UWA-TRIDEVI`.

O conjunto ampliado usado pelo CC–RO pode incluir **Kali** como modo de Śakti ligado à dissolução e transformação em tradições Shaiva-Shakta específicas. Porém, essa configuração deve receber outro nome: **configuração ampliada de quatro modos de Śakti do CC–RO**. Kali não substitui Lakshmi e não se transforma, por essa operação do modelo, em quarta integrante da Tridevi clássica.

Consequência de dados:
- `manifestations.tridevi` agora contém Saraswati, Lakshmi e Parvati.
- Kali está em `shakti_extension_modes`.
- O array anterior (Saraswati, Parvati, Kali) foi mantido em `legacy_snapshots`.
- Lakshmi continua no campo relacional herdado, mas agora está simultaneamente registada como membro clássico da Tridevi.
- O conflito TRIDEVI-002 permanece preservado.

### 2.2 Parvati: esposa e Śakti, não alternativas excludentes

A fonte Oxford Bibliographies descreve Pārvatī como esposa de Shiva e também como sua Śakti, além de tratá-la como deusa em seu próprio direito. Portanto, “não é consorte” é uma formulação excessiva. A correção é: **Parvati não é apenas uma consorte decorativa; a tradição a descreve como esposa de Shiva e como Śakti**. `SOURCE-S04-OXFORD-PARVATI`.

TRIDEVI-002 não deve equiparar a identidade tradicional de Parvati como Śakti de Shiva à relação anterior do modelo que associava sua função integradora à preservação de Vishnu. A primeira tem fonte de tradição; a segunda permanece como overlay/analogia funcional interna do modelo, sem fonte tradicional primária apresentada. Ambas ficam registadas, mas com estatutos de evidência distintos.

### 2.3 Shiva–Śakti não-dualidade: escopo correto

No Pratyabhijñā/Trika do Shaivismo da Caxemira, a fonte do Internet Encyclopedia of Philosophy descreve Shiva e Śakti como inseparáveis e usa a analogia do calor e do fogo. Também descreve Prakāśa e Vimarśa como dimensões da consciência e do reconhecimento. O capítulo da Cambridge University Press de Swami Medhananda (2025) igualmente descreve Shiva como Prakāśa/Vimarśa e o mundo como manifestação por Śakti. `SOURCE-S01-IEP-KASHMIRI`, `SOURCE-S02-CAMBRIDGE-KARMA-REBIRTH`.

Limite: isto sustenta a formulação para a tradição não-dual específica em questão; não permite declarar que todas as escolas Shaivas ou todas as tradições hindus usam exatamente a mesma ontologia. A linguagem “Shiva e Śakti” pode distinguir analiticamente aspectos, mas não deve implicar duas substâncias independentes dentro da premissa não-dual do modelo.

Icchā/Jñāna/Kriyā são mantidas como tríade de potências do quadro Trika consultado, com uma fonte de glossário de tradição. `SOURCE-S03-NATHAS-TRIKA`. Sat-Cit-Ānanda e a frase “Shiva é Kāla estático” não foram comprovadas pelas fontes aqui vinculadas para o Pratyabhijñā; permanecem como claims de proveniência pendente ou correspondência intertradicional, não como prova daquela tradição.

### 2.4 Trimurti: doutrina tradicional e simultaneidade do modelo

A síntese creator–preserver–destroyer (Brahma–Vishnu–Shiva) é atestada em fonte académica de referência. A mesma fonte assinala que a doutrina Trimurti foi ocasionalmente popular, não uniformemente aceite em todos os círculos. `SOURCE-S06-OXFORD-TRIMURTI`.

A simultaneidade “Brahma cria enquanto Vishnu sustenta enquanto Shiva transmuta” é uma interpretação arquitetural do CC–RO, sustentada pela premissa interna 1+3; não deve ser apresentada como descrição consensual de todas as tradições hindus.

### 2.5 Avatares: sequência por fonte, sem híbrido

A noção tradicional de avatāra é apresentada por uma fonte educacional da UCLA como descida/manifestação de Vishnu; RG-103 como “entrelaçamento CC–RO em forma particular” é uma definição elevada interna do modelo, não a definição histórico-religiosa geral. `SOURCE-S07-UCLA-VISHNU-AVATARS`.

As listas variam. O material comparativo consultado regista:
- Vāmana Purāṇa 4.2: Krishna ocupa a posição 8; Buddha, a 9.
- Narasiṃha Purāṇa 54: Balarama ocupa a posição 8; Krishna, a 9.

Essas sequências não são intercambiáveis. O ramo recebido “Krishna em 8; Balarama/Buddha em 9” permanece como ramo comparativo interno, mas não é atribuído a um único Purāṇa sem fonte textual própria. `SOURCE-S08-PURANA-AVATAR-LISTS`.

### 2.6 Brahma: categorias de criação não devem ser achatadas

Prajapati, filhos mentais/manasa-putras, Ṛṣis e Manus aparecem em listas e relações textuais variáveis. A tese de John Edward Mitchiner (SOAS/University of London) demonstra a variação de membros e números nas tradições dos grupos de Ṛṣis e filhos mentais. `SOURCE-S09-SOAS-SAPTARSI`.

“Emanação” pode ser uma categoria analítica do CC–RO, mas não substitui todos os rótulos textuais. Cada figura deve ser classificada conforme o Purāṇa, épico ou tradição que a nomeia. A distinção de RG-44 é mantida sem afirmar que nenhum texto jamais possa usar “avatāra” para qualquer forma associada a Brahma.

### 2.7 Hanuman: coluna e figura masculina, não Deusa

A fonte recebida chama a seção 4.4 de “cinco Deusas” e inclui Hanuman. Isso é erro de categoria: Hanuman é figura masculina/devocional, não uma Deusa e não é membro da Tridevi. Sua identificação como um dos onze Rudras ou “11º Rudra/avatara de Rudra-Shiva” aparece em tradições posteriores específicas; Philip Lutgendorf observa que pode refletir identificação de caráter sectário, não uma identidade pan-hindu universal. `SOURCE-S10-LUTGENDORF-HANUMAN`.

Correção estrutural: Hanuman sai do array de manifestações de Shiva que o misturava a Virabhadra e Sharabha e passa para `rudra_linked_manifestations`, sem perder a função de coluna. A associação alternativa “Vishnu/Shiva” da tabela recebida permanece como ramo anterior sem fonte primária recuperada.

Sun Wukong continua coluna chinesa separada; não foi fundido com Hanuman, Shiva ou a Trimurti.

### 2.8 Kali e Sharabha

Kali permanece como extensão de Śakti no modelo, com a ressalva de que relações entre Kali, Durga e Parvati variam nos contextos Shaiva-Shakta e devem ser citadas por fonte/tradição. `SOURCE-S12-OXFORD-KALI-PARVATI`, `SOURCE-S13-KINSLEY-KALI`.

Sharabha permanece como forma Shaiva documentada em contextos narrativos/iconográficos específicos; não se infere uma identidade ou função universal. `SOURCE-S11-DAI-SHARABHA`.

## 3. Auditoria dos erros recebidos E72–E76 e achados derivados

| Ocorrência | Veredito CC–RO | Efeito |
|---|---|---|
| E72 — Lakshmi omitida | Parcialmente confirmado: já existia em `lakshmi_parallel`, mas faltava em `tridevi`. | Restaurar a associação clássica e distinguir alias legado. |
| E73 — Parvati em dois modos | Confirmado como problema de proveniência. | Separar identidade tradicional de associação/analogia operacional; TRIDEVI-002 continua. |
| E74 — Brahma/avatar | Refinado. | Distinguir categorias textuais: Prajapati, filhos mentais, Manus, emanações e avatāra. |
| E75 — Shiva-Śakti como dois | Risco conceptual confirmado no contexto não-dual específico. | Distinguir análise funcional de separação ontológica; limitar a tradição citada. |
| E76 — 360° incompleto | Confirmado como lacuna de cobertura. | Incluir Lakshmi na revisão de quatro modos, mantendo o nome Tridevi para a tríade clássica. |
| E77 — Hanuman na tabela das Deusas | Confirmado por inspeção do próprio texto. | Mover para figura masculina/Rudra-linked/coluna, não Tridevi. |
| E78 — “não é consorte” | Generalização a refinar. | “Não é apenas consorte decorativa”; Parvati também é esposa e Śakti. |
| E79 — lista Dashavatara | Lacuna de proveniência. | Preservar sequências Vāmana e Narasiṃha como ramos distintos. |
| E80 — Tridevi 3 vs 4 | Inconsistência de categoria. | Tridevi clássica = 3; extensão CC–RO = quatro modos. |
| E81 — Hanuman com fonte múltipla | Variação tradicional sem proveniência por ramo. | Manter fontes e estatutos em paralelo. |
| E82 — Sat-Cit-Ānanda/Kāla | Não verificado no escopo de fontes Pratyabhijñā consultadas. | Deixar claim como proveniência pendente; não usar como fato dessa tradição sem fonte. |
| E83 — Avatāra tradicional vs RG-103 | Distinção necessária. | Manter conceito tradicional e definição interna do modelo em planos separados. |

### Colisões históricas de identificadores

**RG-147.** O corpus já continha RG-147 como regra de elevação integral do horizonte. A nova fonte atribui RG-147 a “Não Omitir Lakshmi da Tridevi”. Nenhuma das duas formulações será apagada. A regra anterior foi migrada integralmente para RG-152; a regra recebida passa a ocupar RG-147. A migração está em `rule_id_migrations` e no snapshot histórico.

**E73.** O corpus já tinha E73 para bug do consumidor semântico da fila. A nova fonte usa E73 para Parvati/TRIDEVI-002. Os registros internos são E73-ENGINE e E73-TRIDEVI, cada um mantendo `source_identifier` E73.

**E74.** O corpus já tinha E74 para defasagem de commits/CI. A nova fonte usa E74 para Brahma/avatar. Os registros internos são E74-CI e E74-BRAHMA, cada um mantendo `source_identifier` E74.

As colisões geram identidade distinta e genealogia explícita; não são confundidas nem resolvidas sobrescrevendo IDs.

## 4. RG-147–RG-151 recebidas e formulações auditadas

As formulações originais completas permanecem no documento-fonte. No corpus normativo, as regras foram refinadas sem apagar o conteúdo recebido:

- **RG-147 — Tridevi clássica e Lakshmi:** toda enumeração da Tridevi clássica deve conter Saraswati, Lakshmi e Parvati, com fonte/tradição. Kali não substitui Lakshmi. A configuração ampliada de quatro modos deve ser nomeada como extensão CC–RO.
- **RG-148 — Parvati e TRIDEVI-002:** distinguir associação tradicional de Parvati como Śakti de Shiva, sustentada pelas fontes consultadas, da relação funcional/analógica anterior com a preservação de Vishnu. Manter a genealogia do conflito e investigar sem inventar fonte.
- **RG-149 — categorias de Brahma:** classificar Prajapati, mind-born sons, Manu, filhos/descendência e emanação conforme o texto-fonte. Não declarar proibição universal para todos os textos hindus.
- **RG-150 — não-dualidade Shiva–Śakti:** em contextos Trika/Pratyabhijñā, preservar inseparabilidade; a distinção analítica de nomes e funções não implica duas substâncias. Não universalizar a todas as escolas Shaivas.
- **RG-151 — elevação 360° da configuração ampliada:** auditar Saraswati, Lakshmi, Parvati e Kali com abrangência equivalente, mantendo a diferença entre Tridevi clássica de três e extensão de quatro. Hanuman não é uma Deusa nem membro da Tridevi.

A regra anterior de elevação integral do horizonte passou a RG-152, preservando sua formulação e genealogia.

## 5. Contagem e conflitos

- RGs antes desta fonte: 144 registros.
- RGs novas recebidas: cinco (RG-147 a RG-151).
- A antiga RG-147 foi renumerada para RG-152 e continua contada uma vez.
- Registros atuais: **149**.
- Intervalo possível RG-00..RG-152: 153 posições.
- Referências não registradas: RG-135, RG-136, RG-137, RG-138.
- Formulações históricas ausentes: RG-31, RG-32, RG-99, RG-100, RG-101, RG-102.
- A fonte declara 148 identificadores. A contagem atual é 149. COUNT-006 preserva a diferença; nenhuma correção silenciosa.
- E73/E74 e RG-147 foram migrados com trilha de identidade.

## 6. Fontes vinculadas ao registro

O registro estruturado `data/rules.index.v1.json` mantém a lista de fontes, URLs, tipo de fonte, claims que sustentam e limitações. Os principais vínculos são:
- IEP, Kashmir Shaiva Philosophy — não-dualidade Trika/Pratyabhijñā, Prakāśa/Vimarśa e analogia fogo/calor.
- Cambridge University Press (2025), Swami Medhananda — Shiva como Prakāśa/Vimarśa e manifestação por Śakti no Shaivismo não-dual da Caxemira.
- Oxford Bibliographies, Ellen Goldberg — Parvati como esposa de Shiva e também sua Śakti.
- University of Western Australia / Berndt Museum — Tridevi clássica Saraswati-Lakshmi-Parvati.
- Oxford Academic, Arvind Sharma — Trimurti e ressalva sobre sua aceitação histórica.
- UCLA MANAS — avatāra como descida/manifestação de Vishnu, no enquadramento da fonte.
- Society for Asian Art — variantes Dashavatara nos Purāṇas citados.
- SOAS / University of London, John Edward Mitchiner — variação de Prajapatis, mind-born sons, Ṛṣis e Manus.
- Philip Lutgendorf — identidade de Hanuman como Rudra em tradição posterior/sectária.
- Oxford/British Academy, Deutsches Archäologisches Institut e David Kinsley — contextos específicos de Kali e Sharabha.

As fontes são referências por claim, não autoridade universal sobre toda tradição hindu. Quando a fonte é uma síntese, glossário ou material de museu, essa natureza está registada.

## 7. Novo horizonte operacional

Novo identificador: `HORIZON-CCRO-2026-12-22-002`.

Manifesto planejado:
- **364 alvos únicos**;
- **345 alvos-base + 19 regras alternativas**;
- **38 categorias**;
- **149 registros RG**;
- 22 ocorrências de erro no registro do feedback (mais os eventos-fonte E55–E59 mantidos como alvos separados);
- 9 conflitos;
- 13 referências de fonte;
- 11 alvos de fronteira de taxonomia, sequência e proveniência.

Todos os registros começam com CC=PENDING, RO=PENDING, retorno=PENDING, evidência vazia e `cycle_executed=false`. O CI valida se o manifesto é coerente; não executa a investigação semântica de cada manifestação. A conclusão global exige CC, RO, retorno, releveling, revisão temporal e evidência próprios em cada item.

## 8. Estado honesto

REAL documental: fonte integral arquivada; estrutura de divindades atualizada; 149 RGs registradas com migração; E72–E83 distinguidos; fontes vinculadas; manifesto v2 persistido.

PROJETADO/ENFILEIRADO: 364 alvos no horizonte v2.

PENDENTE: teste consolidado da branch; ciclo semântico individual para cada alvo; fontes primárias adicionais para claims abertos; resolução fundamentada de TRIDEVI-002 e variantes; operação integral.

Não existe neste registro qualquer afirmação de que os 364 alvos já tenham sido compreendidos e metabolizados individualmente.
