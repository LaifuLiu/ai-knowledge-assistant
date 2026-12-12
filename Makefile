.PHONY: help install dev run test lint format clean

APP = ai_knowledge_assistant.main:app

help:  ## Show available commands
	@grep -E '^[a-zA-Z_-]+:.*?## ' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  %-10s %s\n", $$1, $$2}'

install:  ## Install dependencies from uv.lock
	uv sync

dev:  ## Run the server with auto-reload
	uv run uvicorn $(APP) --reload

run:  ## Run the server for production-style use (no reload)
	uv run uvicorn $(APP) --host 0.0.0.0 --port 8000

test:  ## Run tests
	uv run pytest

lint:  ## Check code with ruff
	uv run ruff check .

format:  ## Format code with ruff
	uv run ruff format .

clean:  ## Remove caches and bytecode
	find . -type d -name "__pycache__" -prune -exec rm -rf {} +
	rm -rf .pytest_cache .ruff_cache