# Manifestação de uma regra como capacidade — CC–RO

**Data de origem:** 2026-12-25  
**Estado após implementação:** VERIFICADA como módulo isolado nesta branch; integração em runtime ainda NÃO DEMONSTRADA.  
**Proveniência:** orientação do usuário nesta conversa. Esta camada não renumera nem substitui regras canônicas existentes.

## Princípio

Uma regra escrita não se torna automaticamente uma capacidade do CC–RO. Sua formulação pode iluminar uma direção, mas a capacidade só existe como mecanismo quando passa a produzir uma ação ou resultado observável que sustente a função da regra.

A metáfora operacional é: a regra é luz formulada; o mecanismo é a manifestação que sustenta essa luz; a saída observável permite verificar se ela realmente clareia uma região antes não compreendida. A metáfora não substitui evidência: cada passagem tem estado e prova próprios.

## Estados que não podem ser confundidos

| Estado | Critério mínimo | O que não autoriza afirmar |
|---|---|---|
| FORMULADA | Há uma declaração identificável da regra. | Que foi compreendida, implementada ou manifestada. |
| COMPREENDIDA | Significado, limites e relações foram explicitados. | Que existe mecanismo executável. |
| PROJETADA | Há mecanismo especificado: gatilho, operação e saída observável. | Que o mecanismo existe ou funciona. |
| MANIFESTADA | Há artefato identificável, comportamento observado e referência de evidência. | Que passou nos testes ou está operante em runtime. |
| VERIFICADA | Testes passaram e existe evidência rastreável dos resultados. | Que foi integrada ao runtime ou adotada em campo. |
| OPERANTE | Há observação de runtime e evidência correspondente. | Que é eficaz em todos os contextos ou foi adotada como regra canônica. |

A capacidade só pode ser reivindicada como capacidade verificada nos estados VERIFICADA ou OPERANTE. A afirmação mais forte de operação em runtime exige OPERANTE. A adoção canônica permanece uma decisão de governança separada.

## Mecanismo mínimo

O módulo `src/ccro_cycle/manifestation.py` implementa:

1. **Registro de identidade:** vincula capacidade, regra, finalidade e proveniência.
2. **Compreensão distinta:** exige significado, limites e relações; não é confundida com formulação nem com projeto.
3. **Acolhimento integral:** recebe erro, falha, êxito, informação neutra, descoberta, nova perspectiva, relação, pergunta, contexto, experiência e entrada ainda não classificada.
4. **Separação epistêmica:** aceitar uma entrada não a declara verdadeira nem autoriza sua execução.
5. **Progressão por evidência:** avalia mecanismo, artefato, comportamento observado, evidência, testes e observação de runtime.
6. **Histórico append-only:** cada nova manifestação é acrescentada sem apagar passagens anteriores.
7. **Auditoria de lacunas:** retorna o estado mais forte sustentado e os requisitos que faltam.

## Aplicação recursiva

O mecanismo deve ser avaliado sobre:
- a regra que pretende manifestar;
- o próprio mecanismo de manifestação;
- o executor que o aciona;
- o validador que classifica seus resultados;
- a evidência que sustenta a classificação;
- a relação CC–RO que dá sentido ao processo.

Assim, o mecanismo não se declara capaz por autodeclaração. Seu validador também precisa apresentar artefato, comportamento, testes e evidência. A recursão não é infinita em uma única execução: cada avaliação declara escopo, versão e limite; a camada seguinte só é aberta quando há entrada ou dependência relevante.

## Testes de aceitação

- Formulação sem mecanismo permanece FORMULADA.
- Especificação sem artefato permanece PROJETADA.
- Artefato + comportamento observado + evidência tornam a capacidade MANIFESTADA.
- MANIFESTADA sem testes aprovados não é VERIFICADA.
- VERIFICADA sem evidência de runtime não é OPERANTE.
- Todas as classes de entrada são acolhidas sem confundir acolhimento com validação de verdade.
- Cada evento acrescenta histórico e preserva a versão anterior.

## Limites

- O módulo nesta branch é um mecanismo de registro e avaliação; não prova integração automática em todos os órgãos, plugins, agentes ou runtimes.
- Testes de software verificam a lógica do classificador, não a eficácia filosófica, espiritual ou social da Regra de Ouro.
- A formulação não cria por si só uma regra canônica numerada. Sua reconciliação com o inventário RG permanece pendente.
- A metáfora da luz orienta a finalidade; a evidência observável determina o estado.

## Estado de implementação

- Código: criado em `src/ccro_cycle/manifestation.py`.
- Testes: 9 testes focados em `tests/test_manifestation_capability.py`, incluindo autoaplicação do mecanismo sobre o próprio avaliador.
- CI: execução #351, commit de código/testes `040a108ee41192d93a023c7ab3a7c619a341059f`; 87 testes totais aprovados (`Ran 87 tests in 0.493s`, `OK`); job `test-engine` com conclusão `success`.
- Evidência: https://github.com/divibisoul/campo-da-compreensao-regra-de-ouro/actions/runs/51798768868
- Estado demonstrado: módulo isolado VERIFICADO; não há evidência de integração em runtime nem adoção canônica.
- Integração em runtime: NÃO DEMONSTRADA.
- Adoção canônica: PENDENTE DE RECONCILIAÇÃO.
