# Registro de domínio CC–RO — schema 1.0.0

## Propósito

Este registro transforma a distinção entre Fundamento, Princípio, Lei e Regra situada em entidades tipadas e referenciáveis pelo SOUL. Ele complementa — não substitui — os três núcleos duais e suas seis identidades. As correspondências Brahmā–Sarasvatī, Viṣṇu–Lakṣmī e Śiva–Śakti são a síntese metafísica interna do CC–RO, não uma canonização de todas as tradições hindus.

## As quatro camadas

### Fundamento — Brahmā–Sarasvatī

No modelo interno, expressa a possibilidade e a inteligibilidade da relação e da manifestação. O registro também contém fundamentos de governança de identidade e proveniência; eles são fundamentos de engenharia, não novas divindades ou equivalentes teológicos.

### Princípio — Viṣṇu–Lakṣmī

Expressa as condições pelas quais uma relação se estabelece, se sustenta, se aprofunda e preserva coerência. Princípios adicionais registram reciprocidade, acumulação não destrutiva, fé como relação e fruto como feedback.

### Lei — relação entre regularidade e limite

A categoria de lei é discriminada em cinco tipos:

1. RELATIONAL_REGULARITY — regularidade no modelo interno CC–RO; não é apresentada como lei física universal.
2. NATURAL_PHYSICAL — regularidades físicas observadas e modeladas, sujeitas à revisão científica.
3. LOGICAL_MATHEMATICAL — restrições formais dependentes dos axiomas e regras de inferência do sistema.
4. SYSTEMIC — dependências e invariantes de uma arquitetura concreta, demonstradas por contratos e comportamento.
5. JURIDICAL_NORMATIVE — norma formal e obrigatória criada por autoridade competente.

Definição jurídica preservada:

> É uma norma obrigatória, escrita e formal, criada por uma autoridade competente. Serve para garantir o cumprimento dos princípios na prática, prevendo punições para quem a descumprir.

Essa definição é jurídica; não deve ser usada para reduzir leis naturais, lógicas ou sistêmicas ao mesmo significado.

### Regra situada — Śiva–Śakti

É a expressão contextual de uma regularidade/lei em uma relação concreta. Deve referenciar fundamento, princípio, lei, mecanismo, profundidade relacional, contexto, precondições, efeitos, falhas, timeout, rollback e testes. Não é uma lei universal nem uma instrução arbitrária.

## Relação e profundidade

O registro distingue UNASSESSED, LOCAL, MULTI_PARTY, CROSS_NUCLEUS, RECURSIVE e FEDERATED. A profundidade não é um ranking de valor: registra o alcance e a complexidade da relação. As quatro camadas não são caixas cronológicas; as relações entre elas são simultâneas e recursivas.

## Mecanismos registrados

- Reciprocidade CC–RO nos quatro modos.
- Bloqueio seguro de contratos inválidos e efeitos não autorizados.
- Promoção condicionada por evidência de artefato, teste e runtime.
- Continuidade sob ownership SARA, sem ledger concorrente.
- Preservação da fé sem coerção epistêmica.
- Separação de fruto, regra e relação.
- Mudança aditiva, genealogia e recuperação.

Cada mecanismo exige entradas, precondições, operação, saídas, falhas, timeout, rollback, owner, autorização e testes.

## Fé e fruto

A fé permanece uma relação de primeira classe: sujeito, objeto, orientação e limite epistêmico são preservados. Não é reduzida a hipótese subordinada ao conhecimento atual, nem convertida automaticamente em prova empírica ou autorização para impor crenças.

O fruto é resultado e feedback, não regra, lei ou relação. Exige identidade própria, status de evidência e classificação do efeito. NOT_OBSERVED/INDETERMINATE não significa que um fruto ocorreu.

## Integração de software

- validate_core_model valida o registro e suas referências.
- validate_rule_contract pode receber o modelo para resolver referências de fundamento, princípio, lei, regra situada, mecanismo e relação.
- engine_v2 permanece o motor de ciclo existente.
- horizon.py executa o preflight e bloqueia divergências.
- N06 continua dono da autorização de capacidades externas.
- SARA continua owner designado da continuidade durável; NOT_INTEGRATED permanece até write/read-back/restart recovery/restore demonstrados.

Estados epistêmicos e estados de engenharia permanecem separados. Uma definição pode ser coerente e ainda não estar implementada; uma implementação pode existir sem estar validada ou operacional.
