# Histórico de engines — versões preservadas

- `src/ccro_cycle/engine.py`: protótipo v0.1; mantido para histórico. Tratava bloqueio como interrupção terminal e não deve ser usado como CLI atual.
- `src/ccro_cycle/engine_v1.py`: v0.2; introduz finding, rotas alternativas, cartões RGA, Tocha sucessora e reaplicação global. Ainda aceitava referências declarativas de evidência.
- `src/ccro_cycle/engine_v2.py`: v0.3; versão padrão atual. Mantém semântica não terminal e valida evidência por arquivo existente + SHA-256.

A CLI do pacote `python -m ccro_cycle` aponta para `engine_v2.main`. As versões anteriores permanecem no Git como histórico e não são a entrada padrão.
