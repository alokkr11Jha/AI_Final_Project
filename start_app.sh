#!/bin/zsh

set -e

PROJECT_DIR="/Users/alokkumarjha/workspace/python/GenAI/ai-research-assistant"
PYTHON_BIN="/Users/alokkumarjha/workspace/python/gensim_env/bin/python"

cd "$PROJECT_DIR"
exec "$PYTHON_BIN" -m uvicorn app:app --app-dir "$PROJECT_DIR" --reload --host 0.0.0.0 --port 8000
