"""Load tools from Model Context Protocol (MCP) servers.

Uses `langchain-mcp-adapters` to connect to one or more MCP servers and expose
their tools as LangChain tools that can be passed to `create_deep_agent`. Each
tool call opens a short-lived session to the server, so tools loaded once at
import time remain usable for the lifetime of the graph.

See https://github.com/langchain-ai/langchain-mcp-adapters.
"""

from __future__ import annotations

import asyncio
import logging
import sys

from langchain_core.tools import BaseTool

from deep_agent.config import ENABLE_MCP, MCP_MATH_SERVER

logger = logging.getLogger(__name__)


def _connections() -> dict[str, dict[str, object]]:
    """MCP server connections to load tools from.

    The example launches a local Python MCP server over stdio. To connect to a
    remote HTTP server instead, add an entry like::

        "my-remote": {"url": "https://example.com/mcp", "transport": "streamable_http"}
    """
    return {
        "math": {
            "command": sys.executable,
            "args": [str(MCP_MATH_SERVER)],
            "transport": "stdio",
        }
    }


def load_mcp_tools() -> list[BaseTool]:
    """Return tools from the configured MCP servers.

    Returns an empty list when MCP is disabled (``ENABLE_MCP=0``) or if loading
    fails for any reason, so the agent always remains importable and servable.
    """
    if not ENABLE_MCP:
        logger.info("MCP disabled (ENABLE_MCP=0); skipping MCP tool loading.")
        return []

    try:
        from langchain_mcp_adapters.client import MultiServerMCPClient

        client = MultiServerMCPClient(_connections())  # type: ignore[arg-type]
        tools = asyncio.run(client.get_tools())
        logger.info("Loaded %d MCP tool(s): %s", len(tools), [t.name for t in tools])
        return tools
    except Exception:  # noqa: BLE001 - never let MCP break graph construction
        logger.exception("Failed to load MCP tools; continuing without them.")
        return []
