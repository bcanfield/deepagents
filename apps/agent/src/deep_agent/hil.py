"""Human-in-the-loop (HITL) configuration.

`interrupt_on` maps tool names to an approval policy. Before the agent runs a
listed tool, execution pauses (a LangGraph ``interrupt``) and the client must
submit a decision. The agent-chat-ui renders an approval card for this and
resumes the run automatically.

Because the agent uses a real ``FilesystemBackend``, gating the file-mutating
tools behind human approval is exactly the mitigation the deepagents docs
recommend for filesystem access.

Decision types supported by the UI: ``approve`` / ``edit`` / ``reject``.
(The library also supports ``respond``, which the bundled UI does not render.)
"""

from __future__ import annotations

from langchain.agents.middleware.human_in_the_loop import InterruptOnConfig

# Require approval before the agent writes to or edits files on disk.
INTERRUPT_ON: dict[str, bool | InterruptOnConfig] = {
    "write_file": {
        "allowed_decisions": ["approve", "edit", "reject"],
        "description": "The agent wants to write a file. Review the path and contents.",
    },
    "edit_file": {
        "allowed_decisions": ["approve", "edit", "reject"],
        "description": "The agent wants to edit a file. Review the change.",
    },
}
