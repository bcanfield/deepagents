---
name: web-research
description: A structured approach for conducting thorough, well-sourced web research and turning it into a written report.
license: MIT
---

# Web Research Skill

A repeatable workflow for answering research questions with confidence.

## When to use

- The user asks you to research a topic, compare options, or gather current
  information.
- A question depends on facts that may have changed recently.

## Workflow

1. **Clarify the goal.** Restate the question and note the deliverable (a short
   answer, a comparison table, a report).
2. **Plan.** Use `write_todos` to outline the searches and sections you need.
3. **Gather.** Delegate to the `research-agent` subagent (via the `task` tool)
   for each sub-question. Ask focused, self-contained questions.
4. **Synthesize.** Combine findings into your own words. Resolve contradictions
   between sources and note remaining uncertainty.
5. **Cite.** Include the source URLs you relied on.
6. **Deliver.** Save the result to a file (e.g. `report.md`) and present a clear
   summary to the user.

## Quality bar

- Every non-obvious claim is traceable to a source.
- The answer is organized with headings/lists and leads with the conclusion.
- Uncertainty is stated explicitly rather than hidden.
