# `deep-agent` — LangGraph deep agent (Python)

A [deep agent](https://docs.langchain.com/oss/python/deepagents/overview) built
with the [`deepagents`](https://github.com/langchain-ai/deepagents) library and
served as a LangGraph graph. It demonstrates the core deep-agent features:

| Feature | How it's used here |
| --- | --- |
| **Planning** | Built-in `write_todos` tool (always on). |
| **Filesystem** | A real `FilesystemBackend` confined to `workspace/`. |
| **Skills** | `SKILL.md` workflows under `workspace/skills/` (`skills=[...]`). |
| **Memory** | Project context from `workspace/AGENTS.md` (`memory=[...]`). |
| **Human-in-the-loop** | File writes/edits require approval (`interrupt_on=...`). |
| **Subagents** | A web `research-agent` runs in its own context window. |
| **MCP** | Tools loaded from an MCP server over stdio (`mcp_servers/`). |
| **Checkpointing / threads** | Provided automatically by the runtime. |

## Layout

```
apps/agent/
├── langgraph.json            # tells `langgraph dev` which graph to serve (+ CORS)
├── pyproject.toml            # dependencies
├── .env.example              # copy to .env and fill in keys
├── mcp_servers/
│   └── math_server.py        # example MCP server (FastMCP, stdio)
├── workspace/                # the FilesystemBackend root (bounded)
│   ├── AGENTS.md             # memory, loaded into the prompt every run
│   └── skills/web-research/SKILL.md
├── src/deep_agent/
│   ├── graph.py              # builds & exports the compiled `graph`
│   ├── config.py             # paths, model, feature flags
│   ├── prompts.py            # system prompts
│   ├── tools.py              # custom tools (internet_search)
│   ├── subagents.py          # research subagent
│   ├── hil.py                # human-in-the-loop interrupt config
│   └── mcp.py                # MCP tool loading
└── tests/                    # offline tests (no API key required)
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

## How the features work

### Filesystem backend + human-in-the-loop
`graph.py` uses `FilesystemBackend(root_dir=workspace/, virtual_mode=True)` so the
agent's file tools (`ls`, `read_file`, `write_file`, `edit_file`, `glob`, `grep`)
operate on real files, confined to `workspace/`. Because a real filesystem is
sensitive, `interrupt_on` (see `hil.py`) gates `write_file`/`edit_file` behind
human approval — exactly the mitigation the deepagents docs recommend. The
agent-chat-ui renders an approve/edit/reject card for these interrupts.

### Skills
Each skill is a directory under `workspace/skills/` with a `SKILL.md`
(YAML frontmatter + Markdown). They're registered with `skills=["skills"]` and
surfaced to the model with progressive disclosure.

### Memory
`workspace/AGENTS.md` ([agents.md](https://agents.md/) format) is loaded into the
system prompt on every run via `memory=["AGENTS.md"]`.

### MCP
`mcp_servers/math_server.py` is a tiny [FastMCP](https://github.com/modelcontextprotocol)
server exposing `add`/`multiply` over stdio. `src/deep_agent/mcp.py` loads its
tools with `langchain-mcp-adapters` and passes them into the agent. Disable with
`ENABLE_MCP=0`. To add a remote HTTP MCP server, edit `_connections()` in
`mcp.py`.

### Checkpointing / threads
No `checkpointer`/`store` is configured in code: `langgraph dev` (and LangGraph
Platform) inject persistence automatically. The agent-chat-ui lists and resumes
threads via the LangGraph SDK with no extra setup.

## Testing & linting

```bash
pytest          # offline tests for every feature (no API keys needed)
ruff check .    # lint
mypy src        # type-check
```

The tests verify skill discovery, memory loading, the HITL interrupt schema
(matching the UI's expectations), and MCP tool loading — all without a model.

## Swapping the model

Set `DEEP_AGENT_MODEL` (or edit `MODEL` in `config.py`) to any `"provider:model"`
string you have installed, e.g. `openai:gpt-5.5` (add `langchain-openai`) or
`google_genai:gemini-3.5-flash`.
