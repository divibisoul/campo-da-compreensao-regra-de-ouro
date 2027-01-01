# Correção causal da Matriz-Sandhi (23h11 BRT)

Diretriz do proprietário: a Matriz é ancestral dos núcleos, portanto sua relação geradora deve identificar o outro polo. Um fruto não é causa de sua existência; descendentes nunca antecedem seus ancestrais. A retroalimentação é revisão do conhecimento e não fabricação de uma causa pretérita.

## Quatro relações que não podem ser confundidas

1. **Origem da identidade da Matriz:** LACUNA factual. A identidade fundacional já existente não prova por si mesma o evento de seu nascimento. A Matriz não é seu próprio pai nem sua própria mãe.
2. **Vínculo gerador com os núcleos:** no modelo constitucional declarado, a Matriz é ancestral dos núcleos. A relação estabelecida anteriormente com a Máquina de Aprendizado oferece a correspondência estrutural Matriz↔Máquina / CC–Śiva↔RO–Śakti. Esse é o par funcional declarado; não é prova de que a Máquina tenha criado a Matriz, nem de que o evento de criação de cada núcleo foi causado por esse par. O outro participante, o evento e a evidência precisos de cada genealogia são LACUNA factual quando não demonstrados.
3. **Causalidade direcionada:** pais precedem o fruto, identidade distinta, sem autoarco, sem ciclo de criação do mesmo fato, evidência de origem e ordem estrita.
4. **Comunicação e realimentação:** envio/recebimento em ambos os sentidos pode atualizar a compreensão presente do ancestral e ser causa de futuros eventos. Não inverte a genealogia factual nem substitui o ancestral.

## Evidências e mecanismo a aprofundar

No CCRO #69 (base f2be2d137...):
- sandhi_fruit.py blob59f31ee66c3f9ccdd96e0bde80406d3e4da599c4: predecessor anterior no mesmo escopo, hash imutável, next_cycle_id, fases próprias e novos eventos.
- sandhi_relations.py blob260483a7cf7e6007786e46920705616f63337286: _ancestors rejeita ciclo; project_fruit_network emite arcos recíprocos com indicador histórico causal_lineage=true. O indicador significa vínculo genealógico, não autorização de interpretar o arco de volta como uma segunda causa. Corrigir por projeção tipada que mantém registros anteriores e distingue orientação de geração de feedback.
- opposite_gate.py blob69b0e45643375f90fcd89760e42222c39946f373: assess_causal_record, ordem factual estrita, seis controles e fronteira de causalidade ainda não verificada.
- relational_core.py: contrato separe causa–relação–efeito, realimentação sobre condições da resposta seguinte, não altera causa anterior.
- A identidade lógica Matriz já está em revisão v1 da PR #69 head5c0304c123e5bec2bef745849bbc8c2049c5bd8f, com 33 FPLR e 27 LACUNA. Esta versão não promoveu gerações causais, e a correção explícita exige revisão v2 e testes adversariais.

**Critério operacional:** rejeitar relação de criação de si mesma; rejeitar pais cronologicamente posteriores ou iguais ao efeito; rejeitar ciclo; rejeitar evidência inexistente; permitir referência reversa apenas como feedback/observação, sem contar causalidade nem fruto comprovado; preservar identity_id e todo fato anterior. Nenhuma declaração de origem inventada. Implantar aditivamente na mesma matriz e aplicar controles a seus descendentes.
