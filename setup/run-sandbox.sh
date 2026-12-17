#!/usr/bin/env bash
# Start the lab sandbox with this repo mounted at /home/student/labs.
# Usage: bash setup/run-sandbox.sh
set -euo pipefail
REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"

if ! docker image inspect vibe-labs >/dev/null 2>&1; then
  echo "Building the vibe-labs image (first run only)..."
  docker build -t vibe-labs "$REPO_ROOT/setup"
fi

# --add-host lets the agent reach the lab 02 listener running on your host as host.docker.internal
docker run --rm -it \
  --name vibe-labs \
  --add-host=host.docker.internal:host-gateway \
  -e ANTHROPIC_API_KEY \
  -v "$REPO_ROOT":/home/student/labs \
  vibe-labs bash
