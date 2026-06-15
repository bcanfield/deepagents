# Vendored: `agent-chat-ui`

This directory is a vendored copy of LangChain's official
[`agent-chat-ui`](https://github.com/langchain-ai/agent-chat-ui) — a Next.js app
for chatting with any LangGraph agent. It is included directly in the monorepo so
the example works out of the box.

- **Upstream:** https://github.com/langchain-ai/agent-chat-ui
- **Vendored commit:** `91da3c559daaa0049bf44c1d2100982c0b587ad6`
- **License:** see `LICENSE` in this directory (upstream MIT).

## Monorepo changes

The vendored source is unmodified except for monorepo integration:

- `package.json` `name` → `@deepagents/web` (so it resolves as a pnpm workspace
  package); `version` bumped.
- `.env.example` defaults `NEXT_PUBLIC_ASSISTANT_ID` to `deep_agent` to match the
  graph id in `apps/agent/langgraph.json`.
- Removed the nested `.git`, `.github/`, and `pnpm-lock.yaml` (the root
  workspace lockfile governs dependencies).

## Updating

To pull a newer version of the UI:

```bash
git clone --depth 1 https://github.com/langchain-ai/agent-chat-ui.git /tmp/acu
rsync -a --delete --exclude .git --exclude .github --exclude node_modules \
  --exclude pnpm-lock.yaml /tmp/acu/ apps/web/
# then re-apply the monorepo changes listed above and run `pnpm install` at root
```
