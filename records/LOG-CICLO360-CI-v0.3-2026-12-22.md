# Evidência CI — Engine v0.3 com Evidence Binding

**Data:** 2026-12-22  
**Engine:** 0.3.0 (`src/ccro_cycle/engine_v2.py`)  
**Commit:** `4cd67d19d49f01e175dd9206bff9064356033260`  
**Workflow:** [#51133177584 — success](https://github.com/divibisoul/campo-da-compreensao-regra-de-ouro/actions/runs/51133177584)

## Resultado
- Instalação do pacote: SUCCESS.
- Testes automatizados: **12 passaram**.
- Teste de SHA-256 real, arquivo ausente, hash incorreto e path traversal: PASS.
- Teste de recuperação contextual RG-31 sem alegar recuperação da fonte original: PASS.
- Teste de criação de cartões RGA e inclusão de cada RGA na reaplicação global: PASS.
- Execução do preflight/recovery RG-109: SUCCESS.
- Persistência de registros e upload do artefato: SUCCESS.

## Registro do ciclo RG-109
- Cycle ID: `CYC-690b2062defb46a0865e7ad2494cf24c`
- Estado: `TRANSMUTADO_REAPLICACAO_INTEGRAL_PENDENTE`
- Findings detectados: 19.
- Rotas alternativas persistidas: 19.
- Cartões RGA persistidos: 19.
- Alvos globais enfileirados: 254.
- Cartões RGA incluídos como alvos globais: 19.
- `terminal_blocked=false`.
- `cycle_executed=false`.

## Evidência externa
- Artefato GitHub Actions: `ccro-cycle-runtime-evidence`.
- Artifact ID: `17577378344`.
- SHA-256 do ZIP: `ad169ff8cdaac6db38839cd62df536549913a43f62c3ffaf5a2c99ea0f0e2647`.
- Tamanho: 41.183 bytes.
- Expiração: 2027-03-22.
- Arquivos verificados: 42; 1 registro de ciclo, 1 reaplicação, eventos JSONL, 19 rotas, 19 cartões RGA e Tocha sucessora.
- Verificação extraída: 254 alvos no JSON de reaplicação; 19 deles são os cartões RGA recém-gerados.

## Falhas de desenvolvimento preservadas
- Houve tentativas de CI com falha durante a integração de v0.3: erro de quebra de linha no CLI e um padrão de arquivo incorreto em um teste.
- Ambos foram corrigidos em commits posteriores.
- Este registro aponta para a execução final aprovada; não apaga nem reclassifica as execuções anteriores.

## Limite
A CI comprova a execução do caminho de recuperação, gravação e enfileiramento. Não comprova a execução semântica individual dos 254 alvos nem o fechamento integral do ciclo RG-109. A fila permanece ativa aguardando entradas, consentimento, definições canônicas e evidências verificáveis.
