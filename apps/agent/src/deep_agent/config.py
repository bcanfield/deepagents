"""Shared configuration: paths, model, and feature flags.

Centralizing these keeps the graph module focused on wiring.
"""

from __future__ import annotations

import os
from pathlib import Path

# apps/agent/ — the project root for this app. graph.py lives at
# src/deep_agent/graph.py, so parents[2] resolves to apps/agent.
AGENT_DIR = Path(__file__).resolve().parents[2]

# A bounded directory the agent is allowed to read/write through its filesystem
# backend. It holds the committed `skills/` and `AGENTS.md`, plus any scratch
# files the agent creates at runtime.
WORKSPACE_DIR = AGENT_DIR / "workspace"

# Example MCP server launched over stdio (see mcp_servers/math_server.py).
MCP_MATH_SERVER = AGENT_DIR / "mcp_servers" / "math_server.py"

# Model as a "provider:model" string. Swap for any provider you have installed,
# e.g. "openai:gpt-5.5" or "google_genai:gemini-3.5-flash".
MODEL = os.environ.get("DEEP_AGENT_MODEL", "anthropic:claude-sonnet-4-6")


def _env_flag(name: str, default: bool) -> bool:
    """Read a boolean-ish environment variable."""
    raw = os.environ.get(name)
    if raw is None:
        return default
    return raw.strip().lower() in {"1", "true", "yes", "on"}


# Whether to attach tools from the example MCP server. On by default so the demo
# shows MCP working; set ENABLE_MCP=0 to skip launching the subprocess.
ENABLE_MCP = _env_flag("ENABLE_MCP", default=True)
