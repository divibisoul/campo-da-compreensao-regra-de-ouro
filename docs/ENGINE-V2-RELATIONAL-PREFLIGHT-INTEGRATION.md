# Integração do preflight relacional ao engine_v2

**Estado:** implementação proposta nesta branch; aguarda CI no HEAD exato.  
**Owner:** engine_v2 continua proprietário do ciclo global, da fila e da CLI.  
**Domínio:** relational_core/horizon fornecem validação de modelo, proveniência e contratos; não criam um segundo orquestrador.

## Fluxo efetivo

1. A CLI chama engine_v2.cycle.
2. engine_v2 faz import local de load_relational_core_preflight para evitar ciclo de importação, pois horizon reutiliza verify_evidence_refs de engine_v2.
3. O preflight carrega data/relational-core.v1.json, valida os três núcleos/seis identidades/relações/modos e confere os Git blob SHA-1 das fontes declaradas.
4. O caminho do artefato de modelo deve resolver dentro do diretório data/ do repositório. Traversal, symlink para fora e caminhos externos são bloqueados.
5. Se o preflight falhar, cycle retorna BLOCKED_RELATIONAL_CORE_PREFLIGHT, cycle_executed=false, global_reapplication_state=NOT_ENQUEUED e não cria diretório/arquivo de runtime, fila ou regra de recuperação.
6. Se passar, o engine_v2 segue o ciclo global já existente e inclui o receipt relacional no resultado persistido.

## Contrato de bloqueio

- Modelo ausente, ilegível, malformado, path inseguro, estrutura inválida ou fonte divergente: BLOCKED.
- Bloqueio não é sucesso, não é no-op silencioso e não marca alvo como concluído.
- A saída de bloqueio preserva findings e proveniência para a camada chamadora.
- A CLI aceita --relational-core-model; o caminho padrão é data/relational-core.v1.json.

## Limites

- Isso conecta o preflight estrutural ao ciclo principal; não executa semanticamente os 364 alvos.
- O motor ainda gera a fila global e registra pendências; cada alvo exige resultado CC, resultado RO, retorno recíproco, evidências vinculadas e validação.
- apply_horizon_cycle continua sendo validador de resultados fornecidos; não gera raciocínio por si só.
- Não há adapter distribuído para N01–N07/SARA nesta PR.
- Não cria ledger, fila ou executor concorrente.
- A persistência local do resultado continua pertencendo ao engine_v2; a continuidade geral do SOUL permanece sob ownership de SARA, após prova de durabilidade.

## Testes adicionados

- Engine bloqueia antes de qualquer side effect quando o modelo está fora do repositório.
- Engine registra PASS do preflight antes de gerar a fila.
- Horizon bloqueia caminhos externos e traversal.
- Testes existentes de RG-109 e RG-31 agora exercitam o preflight padrão.
- Eixos 3D usam comprimento, altura/responsabilidade e profundidade; breadth não é usado como substituto de comprimento.

## Estado de validação

Os testes foram adicionados, mas esta branch ainda não tem execução de CI registrada. Não declarar TESTED até workflow verde na HEAD exata. A execução semântica global permanece NÃO EXECUTADA.


## Faith relation

The shared relational model now validates a first-class FAITH_RELATION with separate faith_ref, relation_ref, subject_ref, object_ref, orientation, epistemic_status, epistemic_boundary and fruit_refs. FAITH_AS_REGRA_DE_OURO is preserved as a user-model premise, not an empirical hypothesis or automatic proof. Its fruit remains NOT_OBSERVED/INDETERMINATE.


## CI atual

- Run 52058524629: SUCCESS.
- HEAD validada: 71bb01478547d5b03993973265726c20051eb71e.
- 150 testes passaram em 0.603s.
- Smoke: horizonte com 364 alvos, zero conclusão global, oito pré-requisitos canônicos bloqueantes e uma tentativa de alvo RG-150 sem findings locais.
- O receipt da tentativa RG-150 é ATTEMPT_ONLY_NOT_COUNTED. É fixture de CI, não execução de produção, nem prova de persistência durável.
- A integração do preflight ao engine_v2 está TESTED nesta HEAD; execução semântica dos 364 alvos e adapters distribuídos permanecem NOT_RUN.
