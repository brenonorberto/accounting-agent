# accounting-agent

Agente de IA para tarefas contábeis, desenvolvido como projeto de curso.

## Início rápido

Requer Python 3.11 ou superior.

```bash
python -m venv .venv
source .venv/bin/activate      # Windows (PowerShell): .venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
cp .env.example .env
pytest
```

## Qualidade

```bash
ruff check . && ruff format --check . && mypy && pytest
```

## Estrutura

```
src/accounting_agent/
├── llm/        # interface com o modelo
├── agents/     # orquestração
├── tools/      # regras determinísticas
├── skills/     # capacidades reutilizáveis
└── config.py   # configuração
tests/
docs/           # arquitetura e specs
```

Veja [a arquitetura](docs/architecture.md) e [as specs](docs/specs/).

## Fluxo de trabalho

Escreva a spec em `docs/specs/`, depois os testes e por fim o código.

## Licença

[MIT](LICENSE)
