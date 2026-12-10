# Arquitetura

| Módulo | Responsabilidade |
|---|---|
| `agents/` | Orquestra o caso de uso |
| `llm/` | Porta `LLMClient` e adaptadores de provedores |
| `tools/` | Regras determinísticas (cálculos e validações) |
| `skills/` | Capacidades reutilizáveis |
| `config.py` | Configuração e segredos |

## Decisões

- Agentes dependem da porta `LLMClient`, nunca de um SDK. Isso permite testar sem rede.
- Cálculos contábeis ficam em `tools/`, com `Decimal`. O LLM não faz contas.
- Quando o domínio crescer, extrair um pacote `domain/` para entidades e regras.

## Segurança

- Segredos só no `.env` (ignorado pelo Git) e tipados como `SecretStr`.
- A entrada do usuário e a saída do LLM são dados não confiáveis.
- Não registrar em log dados financeiros ou pessoais.
