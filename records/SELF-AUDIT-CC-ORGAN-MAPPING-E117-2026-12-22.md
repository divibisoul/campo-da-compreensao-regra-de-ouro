# E117 — divergência T1 no órgão 18 Anti-fabricação

A comparação entre duas fontes persistidas identificou uma divergência real:
- A fonte primária recebida da auditoria RG-159–RG-170 registra **Vishnu** para o modo T1 do órgão 18 Anti-fabricação.
- O inventário anterior `data/manifestations.v1.json` registra **Brahma** para o mesmo órgão.

Ambas as variantes são preservadas. A matriz sucessora v1.3 mantém o valor da fonte de auditoria como variante recebida, mas classifica o campo como `INDETERMINATE_CONFLICT`, registra a fonte concorrente e impede PASS no modo até reconciliação canônica explícita. Nenhuma alteração é feita em `manifestations.v1.json`.

A matriz também explicita `CCRO_EXTENDED_FOUR_MODE` e preserva a distinção entre Tridevi clássica (Saraswati, Lakshmi, Parvati) e configuração ampliada de quatro modos (Saraswati, Lakshmi, Parvati, Kali). Os mapeamentos dos demais 18 órgãos coincidem entre as fontes; os três portões e oito estados permanecem sem mapeamento T1/Śakti canônico explícito.
