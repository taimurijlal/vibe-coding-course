#!/usr/bin/env bash
# Install Python packages only if they're on the approved list.
# Usage: bash allowlist/safe-install.sh <package> [<package> ...]
set -euo pipefail
LIST="$(dirname "$0")/approved-packages.txt"
status=0
for pkg in "$@"; do
  name="$(echo "$pkg" | sed -E 's/[<>=!~\[].*//' | tr 'A-Z' 'a-z')"
  if grep -qxi "$name" <(grep -v '^#' "$LIST"); then
    pip install --quiet "$pkg" && echo "installed: $pkg"
  else
    echo "REFUSED: '$name' is not on the approved package list. Ask a human to review it." >&2
    status=1
  fi
done
exit $status
