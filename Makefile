.DEFAULT_GOAL := help
SHELL := /bin/bash

AGENT_DIR := apps/agent
VENV := $(AGENT_DIR)/.venv
PY := $(VENV)/bin

.PHONY: help install install-agent install-web agent web dev test lint format clean

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
		| sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-16s\033[0m %s\n", $$1, $$2}'

install: install-agent install-web ## Install both apps

install-agent: ## Create the Python venv and install the agent (editable, with dev extras)
	cd $(AGENT_DIR) && uv venv && uv pip install -e ".[dev]"

install-web: ## Install web dependencies (pnpm workspace)
	pnpm install

agent: ## Run the LangGraph dev server (http://localhost:2024)
	cd $(AGENT_DIR) && $(abspath $(PY))/langgraph dev

web: ## Run the agent-chat-ui dev server (http://localhost:3000)
	pnpm --filter @deepagents/web dev

dev: ## Print how to run both apps together
	@echo "Run the agent and the web UI in two terminals:"
	@echo "  Terminal 1:  make agent"
	@echo "  Terminal 2:  make web"

test: ## Run the agent's tests
	cd $(AGENT_DIR) && $(abspath $(PY))/pytest -q

lint: ## Lint the agent (ruff) and the web app (next lint)
	cd $(AGENT_DIR) && $(abspath $(PY))/ruff check .
	pnpm --filter @deepagents/web lint

format: ## Format the web app (prettier)
	pnpm --filter @deepagents/web format

clean: ## Remove build artifacts, caches, and installed deps
	rm -rf $(VENV) $(AGENT_DIR)/src/*.egg-info
	rm -rf node_modules apps/web/node_modules apps/web/.next
	find . -type d -name __pycache__ -prune -exec rm -rf {} + 2>/dev/null || true
