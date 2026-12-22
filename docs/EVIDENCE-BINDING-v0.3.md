# Evidence Binding — engine v0.3

## Regra
Uma referência de evidência só é aceita quando contém:
- caminho relativo dentro da pasta de evidências;
- arquivo existente;
- SHA-256 informado;
- SHA-256 recalculado pelo motor e igual ao informado.

Uma string, nome de arquivo, URL solta ou campo `status=PASS` não comprova evidência por si só.

## Estrutura aceita

```json
{
  "path": "ciclo/RG-109/origem.txt",
  "sha256": "HASH_SHA256_REAL_DO_ARQUIVO"
}
```

A pasta base padrão é `evidence/`; pode ser alterada por `--evidence-dir`. Caminhos absolutos, traversal (`..`) e arquivos fora da pasta base são rejeitados.

## Onde é exigido
- Consentimento e escopo autorizado.
- Evidências de origem.
- Cada resultado de portão, fase SDTAN, camada P1, modo T1, Tridevi, coluna e dimensão.
- Autoaplicação.
- Cada resultado individual da reaplicação global de RG-128.

## Estados
- Evidência ausente: finding; gera regra alternativa.
- Arquivo inexistente: finding; gera rota de recuperação.
- Hash divergente: finding; gera rota de integridade.
- Evidência válida: somente essa referência passa pela verificação de integridade; o conteúdo ainda precisa ser interpretado conforme o método do domínio.

## Limite
SHA-256 comprova correspondência entre o conteúdo do arquivo e o digest informado no registro, não prova automaticamente que o conteúdo é verdadeiro, completo, relevante ou suficiente. A qualidade semântica exige validação própria.

## CLI
```bash
python -m ccro_cycle RG-109 --evidence-dir evidence
```
