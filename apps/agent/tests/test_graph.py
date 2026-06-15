"""Smoke tests for the deep agent graph.

These tests verify the graph is constructed and wired correctly without making
any model or network calls, so they run anywhere (CI included) with no API keys.
"""

from deep_agent.graph import graph
from deep_agent.subagents import SUBAGENTS


def test_graph_is_importable_and_named() -> None:
    assert graph is not None
    assert graph.name == "deep_agent"


def test_graph_is_invokable_interface() -> None:
    # Compiled LangGraph graphs expose the standard Runnable interface.
    assert hasattr(graph, "invoke")
    assert hasattr(graph, "ainvoke")
    assert hasattr(graph, "stream")


def test_research_subagent_is_configured() -> None:
    names = {sa["name"] for sa in SUBAGENTS}
    assert "research-agent" in names
    research = next(sa for sa in SUBAGENTS if sa["name"] == "research-agent")
    assert research["description"]
    assert research["system_prompt"]
    assert research["tools"]
