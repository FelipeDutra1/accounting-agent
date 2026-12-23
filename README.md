# accounting-agent

Agente contábil em Python que usa um LLM para interpretar despesas e propor a classificação contábil.

## O que é

Projeto do curso **Engenharia de Agentes em Produção (I2A2)**. Hoje ele faz a primeira chamada ao Gemini e classifica uma despesa (Aula 1). As ferramentas e o agente entram nas próximas aulas.

## Estrutura

- `src/`: pacote do agente
- `notebooks/`: notebooks das aulas, feitos no Google Colab
- `docs/`: documentação e resultados dos experimentos
- `tests/`: testes
- `pyproject.toml` e `.env.example`: configuração

## Como rodar (Windows)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e .
Copy-Item .env.example .env
```

Coloque a sua `GOOGLE_API_KEY` no arquivo `.env` (nunca envie esse arquivo para o GitHub) e rode:

```powershell
python -m accounting_agent.llm.primeira_chamada
```

## Licença

MIT