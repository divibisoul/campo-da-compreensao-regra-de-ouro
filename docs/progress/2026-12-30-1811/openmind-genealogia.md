# Descida retrospectiva: OpenMind-Conductor

**Estado da fonte: REAL (identidade, origem e licença verificadas). Estado da capacidade: PROJETADO / NÃO EXECUTADO.** Registro aditivo da lacuna histórica, sem alterar a evidência anterior do inventário, nem a barra 11/14 do painel de 18h11.

## Genealogia recuperada
- Repositório original: https://github.com/SuperInstance/openmind-conductor, pin 18c5498a4175ed0b20bff03bc3cf2ed3233be014.
- Caminho N07: integrations/external/grf/openmind-conductor, gitlink modo 160000; inventário histórico SHA-256 641e8d510aa2ffd4b993a699ee3f3236971edc1a5bbc0108b797969cf53c8ac9.
- Branch feat/grf-grce-upgrade-wave-2026-10-06, head fa45752c58086f0f8b9bf2bd8890d6a51c5a5287, tree 10d29a081be2c1b7d8afd1c5ab62edc6fcc2e67a; .gitmodules bb586e2bbbc5e37b5f2c6ebc60f530b78530c651.
- Branch feat/grce-complements-soul28-2026-10-06, head ff063556ec935e11d666c93c1d62e478a82f4547, tree 5e20afc8c2e1493ea74c13ca13b46c9c41ff6a59; .gitmodules b983a8ec1b5be3e8be4f8c8c7d379cf13518c271.
- Registro histórico integrations/grf-upstreams.json blob 47ff4f3dda4d000a4a6895d81226c3cbccba69d7, Orbitador (agent-conduction/orchestration), STRUCTURAL_ONLY. Documento de upgrade blob d725855224170fb3373084ebf617c0aff58fe11b; workflow blob 62e7504801d7ce1d2506563d8b00960bc50b8ed7. Nunca presumir LIVE.
- LICENÇA original dual MIT OR Apache-2.0, blob fde6acb2c56af11defabf2f8f1b816349e716515. Cargo.toml 7edd7e40148e857b4ee9e03d652601b4e7a10a5e; Cargo.lock 1039064162b2a0e2a6b8730e76ad24ac143f6a12.

## Anatomia e limite funcional
- src/harmony.rs beb10a00ef6a8ff8966c90ed9c7da55ec96ff159 e src/trit.rs 1936d95765cef2f8428ee777ab1554ff1769d50f: votação ternária. Consensus: vazio ou voto -1 => -1; todos +1 => +1; demais => 0. A lista dissenters indica votos diferentes do resultado, inclusive possíveis abstenções, não necessariamente oposição. Majority é assimétrica; Weighted usa pesos padrão e soma em float. Não ativar ambas automaticamente.
- src/ensemble.rs f3f33c94299ac4ad1937c58336272351a08ed129: Parallel sequencial, agent ausente retorna 0, Fermata ignorada. Não equivale à execução federada.
- score a9aebf388d9b3937c81d59ec532af88993f318f0, measure dbb2a79a31fd408e801bc586d6022ce059d6027b: condições Average/Count reduzem-se ao último valor, UntilCount incondicional, duração não limitada. baton eef156ecc35e2d41cf939b28c900caf2b5bb8c73: comunicação local, registro duplicado substitui; MockBaton não é produção. memory d1bd0aeb7eb01f88b5b61ba077114c2cef2f8116: mapa em memória, não aprendizado durável.
- A integração completa duplicaria autoridade ou comprometeria semântica existente em Mesh, N07, SARA, Octacore e Máquina de Aprendizado. A fonte pode ser preservada como genealogia, sem efetuar essa duplicação.

## Proposta de F/P/L/R (não manifestada)
**F:** dissenso explícito preserva identidades e permite investigar a relação entre avaliações. **P:** testemunho diagnóstico complementar não decide, não autoriza, não promove nem modifica o S4. **L:** só comparar votos reais, autenticados, independentes, de identidades habilitadas para o mesmo objetivo. Uma contagem ternária não demonstra validade normativa. **R:** avaliar exclusivamente Consensus, fonte e licença fixadas; máximo 32 votos, conjunto exato sem duplicatas, valores -1/0/+1, objetivo e versão válidos. Instância efêmera; ordem de IDs determinística; registrar independência, evidência e ausência de votos. Não usar resposta de agente determinístico como voto independente; teste de unidade de aritmética não confere manifestação federada. Não acionar Commit nem autorizar efeitos.
**Fruto esperado:** diagnóstico preventivo de divergência/ausência de consenso e generativo de oportunidade de investigação, ambos mediante prova real. O N07 prefrontal/Orbitador (orbital_ops.go 65b74c3ed0ea8b750b23229261093b15a387bb89) e SARA/CCRO preservam autoridade. 
**LACUNA:** não há contrato de votos independentes autenticados demonstrado nem prova nativa. Os seis trabalhadores determinísticos N07 não constituem painel de seis votantes. SARA #75 tem um DENY real e 11 lacunas, não um painel. Nenhum ciclo foi executado nessa investigação. Não elevar percentual de recuperação funcional por localização de fonte.
**Retorno:** anexar nova evidência à genealogia quando existir contrato real; não apagar o estado anterior nem implementar outro orquestrador. Sem custo, merge ou deploy.
