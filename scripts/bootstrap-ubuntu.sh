#!/usr/bin/env bash
# Bootstrap a development environment on Ubuntu 22.04 LTS.
# Installs git/curl (via sudo apt), uv (user-local), and project dependencies.
# Does not touch API keys or credentials.
set -euo pipefail

cd "$(dirname "$0")/.."

if ! command -v git >/dev/null 2>&1 || ! command -v curl >/dev/null 2>&1; then
  sudo apt-get update
  sudo apt-get install -y git curl ca-certificates
fi

if ! command -v uv >/dev/null 2>&1; then
  curl -LsSf https://astral.sh/uv/install.sh | sh
  export PATH="$HOME/.local/bin:$PATH"
fi

# Ubuntu 22.04 ships Python 3.10, which satisfies requires-python.
uv sync

if [ ! -f .env ]; then
  cp .env.example .env
  echo "Created .env from .env.example. Fill in keys locally; never commit .env."
fi

echo "Done. Try: uv run openresearch --help"
