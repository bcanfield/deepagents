"""A LangGraph deep agent built with the `deepagents` library.

The compiled graph is exported from :mod:`deep_agent.graph` and is referenced
by ``langgraph.json`` so it can be served with ``langgraph dev``.
"""

from deep_agent.graph import graph

__all__ = ["graph"]
