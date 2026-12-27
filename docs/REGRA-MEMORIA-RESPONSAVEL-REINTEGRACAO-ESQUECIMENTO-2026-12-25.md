# Regra da Memória Responsável e da Reintegração do Esquecimento

**Data de formulação:** 2026-12-25  
**Origem:** nova regra formulada pelo usuário nesta conversa.  
**Estado:** FORMULADA; contrato executável e testes adicionados nesta branch; integração federada e eficácia em runtime NÃO_DEMONSTRADAS.  
**Natureza:** extensão aditiva do CC–RO; não substitui RGs, Tocha, horizonte, RO-CICLO-05 ou artefatos históricos.

## 1. Enunciado

Aquilo que foi esquecido não deixa necessariamente de existir; aquilo que não foi lembrado não está necessariamente resolvido; aquilo que foi recuperado ainda precisa ser compreendido, reintegrado e, quando necessário, reparado.

O esquecimento deve ser acolhido como manifestação a investigar, nunca tratado automaticamente como inexistência, irrelevância, cancelamento ou autorização para abandonar uma responsabilidade. Lacunas não podem ser preenchidas por lembranças inventadas ou inferências apresentadas como fatos.

## 2. Natureza triúna simultânea

Cada ocorrência é investigada pelas três perspectivas complementares, em simultaneidade e interdependência:

### Brahmā–Sarasvatī — origem, conhecimento e expressão
- Identificar o que foi esquecido e sua identidade.
- Recuperar formulação, origem, contexto, autoria, versão e proveniência.
- Separar fatos recuperados, reconstruções, hipóteses e desconhecidos.
- Preservar o registro original, inclusive quando contraditório ou incompleto.

### Viṣṇu–Lakṣmī — continuidade, sustentação e responsabilidade
- Identificar compromissos, dependências, vínculos e consequências ainda ativos.
- Preservar aquilo que precisava continuar disponível.
- Avaliar impacto e dano sem declarar resolução por ausência de lembrança.
- Manter responsabilidades abertas até reparação ou disposição justificada e verificada.

### Śiva–Śakti — recuperação, transformação e manifestação
- Recuperar o conteúdo quando houver fonte legítima.
- Reintegrar o entendimento ao objeto, ao observador e à relação.
- Corrigir o mecanismo que permitiu a omissão ou perda.
- Criar prevenção e capacidade de recuperação, verificando seu funcionamento.

Nenhuma perspectiva substitui as outras. A aplicação deve registrar o que foi efetivamente examinado em cada uma; enumerá-las não prova execução.

## 3. Objeto, observador e relação

A regra aplica-se recursivamente a:
1. **Objeto esquecido:** informação, decisão, compromisso, regra, tarefa, evidência, relação, capacidade ou resultado.
2. **Observador:** pessoa, agente ou componente que não lembrou, não percebeu, não registrou ou não recuperou.
3. **Relação:** comunicação, fluxo, dependência, contexto e sistema de registro/recuperação no qual a omissão ocorreu.

Também se aplica à própria regra, ao executor, ao armazenamento, ao índice, ao mecanismo de busca, ao roteador e ao validador.

## 4. Distinções que não podem ser colapsadas

- Esquecido ≠ inexistente.
- Não lembrado ≠ resolvido.
- Não encontrado ≠ nunca existiu.
- Recuperado ≠ compreendido.
- Compreendido ≠ reintegrado.
- Reintegrado ≠ reparado.
- Registrado ≠ persistido duravelmente.
- Persistido ≠ recuperável após reinício.
- Teste estrutural aprovado ≠ execução semântica global.
- Ausência de evidência ≠ evidência de ausência.

## 5. Registro mínimo

Cada ocorrência deve registrar:
- identificadores estáveis do registro, objeto, observador e relação;
- gatilho e momento de detecção;
- escopos de busca realmente consultados, com estado CHECKED, NOT_AVAILABLE ou NOT_IN_SCOPE;
- fatos conhecidos, lacunas e desconhecidos;
- referências de origem e evidências recuperadas;
- impacto e responsabilidades ainda ativas;
- próxima ação verificável;
- análise triúna: criação/conhecimento, continuidade/responsabilidade e transformação/manifestação;
- estado separado de recuperação, compreensão, reintegração, reparação e verificação.

Um escopo planejado não pode ser declarado consultado. Uma fonte indisponível não pode ser marcada como verificada. Uma lembrança inferida não pode ser registrada como recuperação literal.

## 6. Estados e critério de fechamento

O contrato executável usa flags independentes para:
- recovered;
- understood;
- reintegrated;
- repaired;
- verified.

Cada flag positiva exige referências de evidência próprias. Reparação pode ser dispensada somente quando houver justificativa explícita e registrada de que não é necessária. Uma ocorrência só pode ser marcada como verificada/fechada quando:
- a recuperação foi demonstrada ou a impossibilidade de recuperação foi documentada com escopos consultados, motivo e lacunas preservadas;
- a compreensão e a reintegração foram demonstradas;
- responsabilidades foram reparadas ou justificadamente encerradas;
- as três perspectivas foram revisadas;
- existe evidência de verificação;
- não restam responsabilidades abertas.

O módulo não recupera conversas, arquivos ou memória por conta própria. O runtime chamador precisa fornecer os escopos e referências realmente consultados. A validação do registro não substitui uma busca real nem uma execução federada.

## 7. Relação com a genealogia existente

Esta regra amplia, sem substituir:
- RO-CICLO-05 e o gate de auditoria pré-pergunta em src/ccro_cycle/question_preflight.py;
- a preservação cumulativa por degrau descrita em docs/ESCADA-JACO-EXPANSAO-CUMULATIVA-2026-12-25.md;
- a assimilação universal descrita em docs/CCRO-ABSORCAO-UNIVERSAL-2026-12-25.md;
- a proveniência C1, a assimilação C2 e as quatro operações recursivas;
- os registros e findings federados já existentes.

A regra de memória complementa o gate pré-pergunta: o preflight verifica se o contexto disponível foi auditado antes de perguntar; a regra de reintegração registra o que foi omitido, perdido, não recuperado e ainda exige responsabilidade. Não são módulos concorrentes.

## 8. Aplicação no SOUL

- **CC–RO:** autoridade normativa, genealogia, contrato e critérios de promoção.
- **N01:** preservar estado/eventos HortaCore e distinguir memória em processo de persistência após reinício.
- **N02:** preservar identidade, proveniência e estados de capacidades do catálogo; não converter registro ausente em capacidade inexistente.
- **N03:** recuperar alinhamento entre registry, handlers, providers e documentação; registrar divergências sem apagá-las.
- **N04:** preservar documentos, artefatos, versões e ações do usuário; registrar links e resultados verificáveis.
- **N05:** distinguir conteúdo recuperado, inferência, hipótese, fonte e ausência de resultado.
- **N06:** registrar incerteza, contexto e limites de recuperação sem declarar memória fenomenal.
- **N07:** manter correlation/trace, ownership, roteamento, retries e retorno; não encerrar tarefa por timeout ou ausência de resposta.
- **SARA:** validar persistência, recuperação após reinício, integridade, rollback e DecisionTrace no backend efetivamente configurado.
- **JEV:** permanece serviço externo/inventariado; não é promovido a núcleo ou peer.

A implementação deve ocorrer por adaptadores locais e contratos versionados, sem copiar o motor inteiro para cada núcleo e sem alterar contratos nativos sem análise de compatibilidade.

## 9. Autoaplicação e quatro operações

Cada ocorrência deve ser examinada por CC×RO, RO×CC, CC×CC e RO×RO. As quatro operações são distintas e não comutativas. Cada uma precisa de resultado e evidência próprios.

A regra também audita seu próprio esquecimento: o que ela deixou de registrar, quais escopos não consultou, quais responsabilidades não reconheceu e como seu próprio mecanismo será corrigido.

## 10. Estado desta entrega

- Regra recebida e formulada: SIM.
- Genealogia RO-CICLO-05, escada cumulativa e assimilação universal consultadas na branch: SIM.
- Contrato Python de validação adicionado: SIM.
- Testes unitários adicionados: SIM.
- Schema JSON versionado adicionado: SIM.
- CI do novo HEAD: PENDENTE DE EXECUÇÃO/READ-BACK.
- Integração com N01–N07 e SARA: NÃO DEMONSTRADA.
- Persistência e recuperação federadas: NÃO DEMONSTRADAS.
- Execução semântica global: NÃO DECLARADA.

Nenhuma regra anterior, Tocha, horizonte, branch ou PR foi removida, renumerada ou substituída.
