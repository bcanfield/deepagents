# `deep-agent` — LangGraph deep agent (Python)

A [deep agent](https://docs.langchain.com/oss/python/deepagents/overview) built
with the [`deepagents`](https://github.com/langchain-ai/deepagents) library and
served as a LangGraph graph. It comes with built-in **planning** and a virtual
**filesystem**, plus a **research subagent** that can search the web.

## Layout

```
apps/agent/
├── langgraph.json            # tells `langgraph dev` which graph to serve
├── pyproject.toml            # dependencies (deepagents, tavily, dev tools)
├── .env.example              # copy to .env and fill in keys
├── src/deep_agent/
│   ├── graph.py              # builds & exports the compiled `graph`
│   ├── prompts.py            # system prompts
│   ├── tools.py              # custom tools (internet_search)
│   └── subagents.py          # research subagent definition
└── tests/test_graph.py       # offline smoke tests
```

## Quick start

From this directory (`apps/agent`):

```bash
# 1. Create a virtual environment and install (uses uv; pip works too)
uv venv
source .venv/bin/activate
uv pip install -e ".[dev]"

# 2. Configure secrets
cp .env.example .env   # then add ANTHROPIC_API_KEY (and optionally TAVILY_API_KEY)

# 3. Run the LangGraph dev server (hot-reloading, in-memory, no Docker)
langgraph dev
```

This serves the API at <http://localhost:2024> and prints a
[LangGraph Studio](https://docs.langchain.com/langsmith/local-dev-testing) link.
The graph id is **`deep_agent`** — use it as the assistant id in the web UI.

## How it works

`src/deep_agent/graph.py` calls `create_deep_agent(...)`, which returns a compiled
LangGraph `StateGraph`. `langgraph.json` points at that `graph` variable:

```json
"graphs": { "deep_agent": "./src/deep_agent/graph.py:graph" }
```

The agent automatically gets the built-in `write_todos` planning tool, a virtual
filesystem (`ls`, `read_file`, `write_file`, `edit_file`, `glob`, `grep`), and a
`task` tool for delegating to the `research-agent` subagent.

> Persistence (checkpointer/store) is injected by the runtime when served, so the
> graph deliberately does not configure it.

## Testing & linting

```bash
pytest          # offline smoke tests (no API keys needed)
ruff check .    # lint
mypy src        # type-check
```

## Swapping the model

Edit `MODEL` in `src/deep_agent/graph.py`. Use any `"provider:model"` string for
which you have the integration installed, e.g. `openai:gpt-5.5` (add
`langchain-openai`) or `google_genai:gemini-3.5-flash`.
