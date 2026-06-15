"""Subagent definitions.

Subagents run in isolated context windows with their own prompt and tools. The
main agent delegates to them through the built-in `task` tool, choosing a
subagent based on its `description`. See:
https://docs.langchain.com/oss/python/deepagents/overview
"""

from __future__ import annotations

from deepagents import SubAgent

from deep_agent.prompts import RESEARCH_SUBAGENT_PROMPT
from deep_agent.tools import internet_search

# A dict-based ``SubAgent``. The main agent reads ``description`` to decide when
# to delegate, so it should be action-oriented.
research_subagent: SubAgent = {
    "name": "research-agent",
    "description": (
        "Delegate in-depth, open-ended research questions to this agent. It "
        "can search the web and returns a synthesized, source-backed answer."
    ),
    "system_prompt": RESEARCH_SUBAGENT_PROMPT,
    "tools": [internet_search],
}

SUBAGENTS = [research_subagent]
