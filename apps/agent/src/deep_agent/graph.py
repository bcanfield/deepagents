"""Construct and export the compiled deep agent graph.

``langgraph.json`` points at the module-level ``graph`` variable below
(``./src/deep_agent/graph.py:graph``). Because ``create_deep_agent`` returns a
compiled LangGraph ``StateGraph``, no extra wrapping is required.

Features demonstrated here:

- **Filesystem backend** — a real, bounded ``FilesystemBackend`` rooted at
  ``workspace/`` powers the built-in file tools and loads skills/memory from disk.
- **Skills** — reusable ``SKILL.md`` workflows discovered under ``workspace/skills/``.
- **Memory** — project context loaded from ``workspace/AGENTS.md`` on every run.
- **Human-in-the-loop** — file writes/edits require approval (see ``hil.py``).
- **Subagents** — a web ``research-agent`` (see ``subagents.py``).
- **MCP** — extra tools loaded from an MCP server (see ``mcp.py``).
- **Checkpointing/threads** — provided by the runtime (``langgraph dev`` /
  LangGraph Platform), so no checkpointer/store is configured here.
"""

from __future__ import annotations

from deepagents import create_deep_agent
from deepagents.backends.filesystem import FilesystemBackend

from deep_agent.config import MODEL, WORKSPACE_DIR
from deep_agent.hil import INTERRUPT_ON
from deep_agent.mcp import load_mcp_tools
from deep_agent.prompts import MAIN_SYSTEM_PROMPT
from deep_agent.subagents import SUBAGENTS
from deep_agent.tools import internet_search

# Make sure the bounded workspace exists before the backend reads from it.
WORKSPACE_DIR.mkdir(parents=True, exist_ok=True)

# A real filesystem, confined to the workspace directory (virtual_mode=True keeps
# paths inside root_dir). Skills and memory are read from here, and the agent's
# file tools operate here too — gated by human approval (see hil.py).
backend = FilesystemBackend(root_dir=str(WORKSPACE_DIR), virtual_mode=True)

graph = create_deep_agent(
    model=MODEL,
    system_prompt=MAIN_SYSTEM_PROMPT,
    tools=[internet_search, *load_mcp_tools()],
    subagents=SUBAGENTS,
    backend=backend,
    skills=["skills"],          # workspace/skills/<name>/SKILL.md
    memory=["AGENTS.md"],       # workspace/AGENTS.md
    interrupt_on=INTERRUPT_ON,  # HITL approval for file writes/edits
)
graph.name = "deep_agent"
