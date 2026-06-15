"""A tiny example MCP server, exposed over stdio.

This demonstrates wiring a Model Context Protocol server into the deep agent via
`langchain-mcp-adapters`. The deep agent launches this script as a subprocess and
imports its tools (see `deep_agent.mcp`).

Run it directly to sanity-check it speaks MCP over stdio:

    python mcp_servers/math_server.py
"""

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("math")


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


@mcp.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b


if __name__ == "__main__":
    mcp.run(transport="stdio")
