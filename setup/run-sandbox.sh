#!/usr/bin/env bash
# Start the lab sandbox with this repo mounted at /home/student/labs.
#
#   bash setup/run-sandbox.sh            start the sandbox (builds the image on first run)
#   bash setup/run-sandbox.sh --rebuild  rebuild the image first (after you pull repo updates)
#   bash setup/run-sandbox.sh --shell    open a second terminal in the running sandbox
set -euo pipefail
REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
NAME=vibe-labs

if [ "${1:-}" = "--shell" ]; then
  exec docker exec -it "$NAME" bash
fi

if ! docker info >/dev/null 2>&1; then
  echo "Docker isn't running. Start Docker Desktop (or the Docker service) and try again." >&2
  exit 1
fi

if docker ps --format '{{.Names}}' | grep -qx "$NAME"; then
  echo "The sandbox is already running. For a second terminal, run:  bash setup/run-sandbox.sh --shell" >&2
  exit 1
fi

if [ "${1:-}" = "--rebuild" ]; then
  # --no-cache so the tools (Claude Code, promptfoo, Semgrep...) are fetched again at their latest versions
  echo "Rebuilding the $NAME image from scratch (3-5 minutes)..."
  docker build --pull --no-cache -t "$NAME" "$REPO_ROOT/setup"
elif ! docker image inspect "$NAME" >/dev/null 2>&1; then
  echo "Building the $NAME image (takes 3-5 minutes the first time)..."
  docker build -t "$NAME" "$REPO_ROOT/setup"
fi

if [ -n "${ANTHROPIC_API_KEY:-}" ]; then
  echo "Passing ANTHROPIC_API_KEY into the sandbox."
else
  echo "ANTHROPIC_API_KEY isn't set. That's fine if you sign in to Claude Code with a subscription;"
  echo "lab 04 needs a key. See setup/README.md, step 5."
fi

# Ports, published on 127.0.0.1 only (not visible to your network):
#   15500       promptfoo report viewer (lab 04)
#   6274        MCP Inspector web UI (lab 07, optional)
# Volume vibe-labs-state keeps Claude Code's sign-in and promptfoo's account between sessions.
docker run --rm -it \
  --name "$NAME" \
  --hostname vibe-labs \
  -e ANTHROPIC_API_KEY \
  -p 127.0.0.1:15500:15500 \
  -p 127.0.0.1:6274:6274 \
  -v vibe-labs-state:/home/student/.state \
  -v "$REPO_ROOT":/home/student/labs \
  "$NAME" bash
