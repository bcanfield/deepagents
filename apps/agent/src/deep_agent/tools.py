"""Custom tools exposed to the deep agent.

These are ordinary LangChain tools. Deep agents already ship with built-in
filesystem and planning tools, so here we only add domain tools — in this case a
web search tool used by the research subagent.
"""

from __future__ import annotations

import os
from typing import Any

from langchain_core.tools import tool


@tool
def internet_search(
    query: str,
    max_results: int = 5,
    topic: str = "general",
) -> dict[str, Any]:
    """Search the web and return relevant results.

    Args:
        query: The search query.
        max_results: Maximum number of results to return (1-10).
        topic: Search topic, either "general" or "news".

    Returns:
        A dict of search results, or a helpful message if search is not
        configured.
    """
    api_key = os.environ.get("TAVILY_API_KEY")
    if not api_key:
        return {
            "error": (
                "Web search is not configured. Set the TAVILY_API_KEY "
                "environment variable to enable the internet_search tool. "
                "Get a free key at https://tavily.com."
            )
        }

    # Imported lazily so the graph can be imported (and the agent served) even
    # when the optional `tavily-python` dependency or API key is absent.
    from tavily import TavilyClient

    client = TavilyClient(api_key=api_key)
    return client.search(
        query=query,
        max_results=max(1, min(max_results, 10)),
        topic=topic,
    )
