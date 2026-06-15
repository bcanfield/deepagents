"""Construct and export the compiled deep agent graph.

``langgraph.json`` points at the module-level ``graph`` variable below
(``./src/deep_agent/graph.py:graph``). Because ``create_deep_agent`` returns a
compiled LangGraph ``StateGraph``, no extra wrapping is required.

We intentionally do *not* pass a ``checkpointer`` or ``store`` here: when served
by ``langgraph dev`` or LangGraph Platform, persistence is injected by the
runtime. Add them only for custom standalone serving.
"""

from __future__ import annotations

from deepagents import create_deep_agent

from deep_agent.prompts import MAIN_SYSTEM_PROMPT
from deep_agent.subagents import SUBAGENTS

# Model is specified as a "provider:model" string. Swap this for any provider
# supported by your installed integration packages, e.g.
# "openai:gpt-5.5" or "google_genai:gemini-3.5-flash".
MODEL = "anthropic:claude-sonnet-4-6"

graph = create_deep_agent(
    model=MODEL,
    system_prompt=MAIN_SYSTEM_PROMPT,
    subagents=SUBAGENTS,
)
graph.name = "deep_agent"
