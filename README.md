# deepagents monorepo

An example monorepo pairing a **LangGraph deep agent** (Python, built with
[`deepagents`](https://github.com/langchain-ai/deepagents)) with the
**[agent-chat-ui](https://github.com/langchain-ai/agent-chat-ui)** (Next.js) — a
clean, doc-aligned reference for building and running deep agents end to end.

```
deepagents/
├── apps/
│   ├── agent/   # Python LangGraph deep agent (deepagents) — served by `langgraph dev`
│   └── web/     # agent-chat-ui (Next.js), vendored — chats with the agent
├── Makefile     # one-liners for common tasks
├── package.json + pnpm-workspace.yaml   # JS workspace (apps/web)
└── .github/workflows/ci.yml             # CI for both apps
```

## Features demonstrated

The deep agent (`apps/agent`) showcases the headline deepagents capabilities, and
the UI (`apps/web`) renders them out of the box:

- **Planning** — the built-in `write_todos` tool.
- **Filesystem** — a real, sandboxed `FilesystemBackend`.
- **Skills** — reusable `SKILL.md` workflows.
- **Memory** — project context from `AGENTS.md`.
- **Human-in-the-loop** — file writes require approve/edit/reject in the UI.
- **Subagents** — a web research agent with its own context window.
- **MCP** — tools loaded from a Model Context Protocol server.
- **Checkpointing / threads** — automatic persistence + thread history.

See [`apps/agent/README.md`](apps/agent/README.md) for how each is wired.

## Prerequisites

- **Python ≥ 3.11** and [`uv`](https://docs.astral.sh/uv/) (or `pip`)
- **Node ≥ 20** and [`pnpm`](https://pnpm.io/)
- An **`ANTHROPIC_API_KEY`** (the default model is Anthropic). Optional:
  `TAVILY_API_KEY` for live web search.

## Quick start

```bash
# 1. Install both apps
make install            # = uv venv + install agent, then pnpm install

# 2. Configure secrets
cp apps/agent/.env.example apps/agent/.env   # add ANTHROPIC_API_KEY
cp apps/web/.env.example   apps/web/.env     # defaults already point at the agent

# 3. Run them in two terminals
make agent              # LangGraph server  -> http://localhost:2024
make web                # agent-chat-ui     -> http://localhost:3000
```

Open <http://localhost:3000> and start chatting. The UI is pre-configured to talk
to the local agent (`NEXT_PUBLIC_API_URL=http://localhost:2024`,
`NEXT_PUBLIC_ASSISTANT_ID=deep_agent`).

### Try the features in the UI

- **Planning / research:** ask *"Research X and write me a short report."* Watch
  the todo list, the `research-agent` delegation, and tool calls render.
- **Human-in-the-loop:** when the agent tries to write a file, an approval card
  appears — approve, edit the args, or reject it.
- **Skills / memory:** these load automatically and shape the agent's behavior
  (see `apps/agent/workspace/`).
- **Threads:** previous conversations appear in the sidebar and resume on click.

## Common tasks

```bash
make help        # list all targets
make test        # run the agent's offline test suite
make lint        # ruff (agent) + next lint (web)
make agent       # run the LangGraph dev server
make web         # run the chat UI
make clean       # remove venvs, node_modules, build artifacts
```

## How it fits together

```
┌────────────────────┐         HTTP (LangGraph SDK)        ┌──────────────────────┐
│  apps/web           │  ───────────────────────────────▶  │  apps/agent          │
│  agent-chat-ui      │   localhost:3000  →  localhost:2024 │  langgraph dev        │
│  (Next.js)          │  ◀───────────────────────────────  │  graph id: deep_agent │
└────────────────────┘        streaming responses          └──────────────────────┘
```

- `apps/agent/langgraph.json` declares the graph (`deep_agent`) and CORS for the
  UI; `langgraph dev` serves it with hot reload and in-memory persistence.
- `apps/web` is LangChain's `agent-chat-ui`, vendored unmodified except for
  monorepo wiring (see [`apps/web/VENDORED.md`](apps/web/VENDORED.md)). Thread
  history and human-in-the-loop interrupts are built in.

## Validation & CI

CI (`.github/workflows/ci.yml`) runs on every push/PR:

- **Agent:** `ruff`, `mypy`, `pytest` (offline, no API key), and a graph-load check.
- **Web:** `pnpm lint` and `pnpm build`.

The agent test suite validates each feature without a model API key (skill/memory
loading, the HITL interrupt schema, MCP tool loading). Full live behavior — the
model actually choosing to call a tool — is exercised by chatting in the UI with
your own `ANTHROPIC_API_KEY`.

## Deploying

- **Agent:** deploy to [LangGraph Platform](https://docs.langchain.com/langgraph-platform)
  (`langgraph build` / `langgraph up`, or the hosted platform). Persistence is
  provided by the platform.
- **Web:** deploy the Next.js app (e.g. Vercel) and use the API passthrough proxy
  so your `LANGSMITH_API_KEY` stays server-side — see `apps/web/.env.example` and
  [`apps/web/README.md`](apps/web/README.md).

## License

MIT — see [`LICENSE`](LICENSE). `apps/web` vendors `agent-chat-ui` under its own
MIT license.
