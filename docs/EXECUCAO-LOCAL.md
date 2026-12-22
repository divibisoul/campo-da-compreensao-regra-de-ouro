# Execução local do motor

Requisito: Python 3.11 ou superior; sem dependências externas.

A partir da raiz do repositório:

```bash
python -m pip install -e .
python -m ccro_cycle RG-109 --input data/rg109-demo.received.json --runtime runtime
python -m unittest discover -s tests -v
```

A primeira tentativa com os dados recebidos deve retornar `BLOQUEADO`, e não `EXECUTADO`, porque os critérios dos três portões, as nove fases SDTAN e as 14 dimensões ainda não foram recuperados, além de a demonstração narrativa não conter referências de evidência operacional. O comando grava um evento em `runtime/events.jsonl` e um registro de ciclo em `runtime/cycles/`.

Para autorizar futuramente uma execução completa, um arquivo de entrada de ciclo deve conter autorização/escopo, referências a evidências, três resultados de portão, nove resultados SDTAN, cinco camadas P1, três modos T1, três resultados Tridevi, duas colunas, 14 dimensões, finding/transmutação persistida, autoaplicação, nivelamento, retorno e fechamento. O motor validará cardinalidade, estados e evidências; ele não inventará análise semântica.

**Importante:** `EXECUTADO` significa que o contrato de orquestração e persistência passou para aquele ciclo e artefatos fornecidos. Não é validação científica de premissas espirituais nem prova de eficácia universal.
