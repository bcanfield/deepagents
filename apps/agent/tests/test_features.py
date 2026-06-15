"""Feature tests that run without any model API key.

Each test validates one deep-agent feature at the level it can be checked
deterministically offline: file loading, tool wiring, and interrupt schema. Live
model behavior (the agent actually deciding to call a tool) is exercised manually
through the chat UI — see the repo README.
"""

from __future__ import annotations

from langchain.agents.middleware.human_in_the_loop import HumanInTheLoopMiddleware

from deep_agent.config import WORKSPACE_DIR
from deep_agent.hil import INTERRUPT_ON
from deep_agent.mcp import load_mcp_tools


def _backend():
    from deepagents.backends.filesystem import FilesystemBackend

    return FilesystemBackend(root_dir=str(WORKSPACE_DIR), virtual_mode=True)


# --- Skills ---------------------------------------------------------------


def test_skill_is_discovered_from_disk() -> None:
    from deepagents.middleware.skills import _list_skills

    skills = _list_skills(_backend(), "skills")
    names = {s["name"] for s in skills}
    assert "web-research" in names


# --- Memory (AGENTS.md) ---------------------------------------------------


def test_memory_file_loads_from_disk() -> None:
    response = _backend().download_files(["AGENTS.md"])[0]
    assert response.error is None
    assert response.content  # non-empty


# --- Human-in-the-loop ----------------------------------------------------


def test_hitl_gates_file_writes() -> None:
    mw = HumanInTheLoopMiddleware(interrupt_on=INTERRUPT_ON)
    assert "write_file" in mw.interrupt_on
    assert "edit_file" in mw.interrupt_on
    assert mw.interrupt_on["write_file"]["allowed_decisions"] == [
        "approve",
        "edit",
        "reject",
    ]


def test_hitl_request_matches_ui_schema() -> None:
    """The interrupt payload must match what agent-chat-ui's inbox expects:
    action_requests[].{name,args} and review_configs[].{action_name,
    allowed_decisions}.
    """
    mw = HumanInTheLoopMiddleware(interrupt_on=INTERRUPT_ON)
    tool_call = {
        "name": "write_file",
        "args": {"file_path": "report.md", "content": "hello"},
        "id": "call_1",
        "type": "tool_call",
    }
    action, review = mw._create_action_and_config(
        tool_call, mw.interrupt_on["write_file"], {"messages": []}, runtime=None
    )
    assert action["name"] == "write_file"
    assert action["args"] == tool_call["args"]
    assert review["action_name"] == "write_file"
    assert set(review["allowed_decisions"]) <= {"approve", "edit", "reject"}


# --- MCP ------------------------------------------------------------------


def test_mcp_tools_load() -> None:
    tools = load_mcp_tools()
    names = {t.name for t in tools}
    assert {"add", "multiply"} <= names
