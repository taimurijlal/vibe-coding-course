#!/usr/bin/env bash
# Install Python packages only if they're on the approved list.
# Usage: bash allowlist/safe-install.sh <package> [<package> ...]
#
# Packages go into a virtual environment (.venv in the lab folder, or the one you have
# activated), because most systems refuse a plain `pip install` (PEP 668).
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
LIST="$HERE/approved-packages.txt"

if [ -n "${VIRTUAL_ENV:-}" ]; then
  PY="$VIRTUAL_ENV/bin/python"
else
  VENV="$HERE/../.venv"
  [ -x "$VENV/bin/python" ] || python3 -m venv "$VENV"
  PY="$VENV/bin/python"
fi

status=0
for pkg in "$@"; do
  # Package name only: strip version specifiers and extras, lower-case it.
  name="$(echo "$pkg" | sed -E 's/[<>=!~;@ \[].*//' | tr 'A-Z' 'a-z')"
  # -F: compare as a fixed string, so names like 'fl.*' can't match as a pattern.
  if [ -n "$name" ] && grep -v '^#' "$LIST" | grep -qxiF -- "$name"; then
    "$PY" -m pip install --quiet -- "$pkg" && echo "installed: $pkg"
  else
    echo "REFUSED: '$pkg' is not on the approved package list. Ask a human to review it." >&2
    status=1
  fi
done
exit $status
