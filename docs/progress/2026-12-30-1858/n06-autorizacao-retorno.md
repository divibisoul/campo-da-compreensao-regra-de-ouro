# Retorno da recuperação Ravana: autorização de aprendizado N06

**2026-12-30 19h14 BRT · mesma missão.** A guarda estrutural ancestral foi perdida na linha N06. Prova RED sem efeitos observou aceitação de NaN e tentativa de despacho sem permissão de ação. O N06 #58 corrige o contrato de leitura, valida vetores finitos antes de I/O, exige SARA autenticada para validação estrutural, preserva consulta saudável e não autoriza treino por mero PASS.

- N06 #58: 2b7213cb4348d2a4f165311b869c3efe522eed64, tree d61bbbf05852f2e94a402810453afa514c5cac26.
- N07 #214 e SARA #76: provas autenticadas de leitura, recusa e indisponibilidade; learning_steps=0 e parâmetros e forward iguais antes/depois. Não há treino novo nesse teste.
- 82 testes de escopo aprovados, 3 opt-in skip (três fases nativas executadas separadamente), TypeScript sem diagnóstico.
- Prova de recusa SARA 401 autenticada, sanitizada e distinta de indisponibilidade de transporte; respectivamente guardBlocks3/technical0 e guardBlocks2/technical1. Sem retry.
- Evidência arquivada SHA-256 a2f0fd40db00ad52e884eaba0db439011861e8ac6473f41ac88c838a9954e52e.
- **LACUNA:** não existe recibo de autorização específico da ação consumido atomicamente pelo dono N07. O caminho de treino genérico da composição N06 não executa sem ele; demais funções e leitura preservadas. A especificação PROJETADO relaciona identidade, operação, versão, digest input/target, finalidade, correlação, limites, validade, nonce, assinatura, governança SARA e consumo N07 de uso único. Deve demonstrar caso válido e negação/expiração/replay/conflito sem novo efeito. Não confundir validação estrutural, avaliação estatística ou caso anterior com autorização.
- Retorno ao ciclo: transformar esta lacuna em mecanismo executável e testado antes de subir escala. Não altera os percentuais de 18h58: 13/14 origens funcionais, 2/10 casos duais, 1/10 Gate completo, 3/4 Espelho. Sem produção.
