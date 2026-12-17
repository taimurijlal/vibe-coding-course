#!/usr/bin/env bash
# Checks that the tools used in the labs are installed. Nothing is changed.
ok=0; missing=0
check() {
  if command -v "$1" >/dev/null 2>&1; then
    printf "  [ok]      %-10s %s\n" "$1" "$2"; ok=$((ok+1))
  else
    printf "  [missing] %-10s %s\n" "$1" "$2"; missing=$((missing+1))
  fi
}
echo "Core tools"
check git     "all labs"
check python3 "all labs"
check node    "labs 04, 07"
check npx     "labs 04, 07"
check docker  "recommended sandbox"
echo "Coding agent (at least one)"
check claude  "Claude Code"
check codex   "Codex CLI"
check gemini  "Gemini CLI"
echo "Lab tools"
check semgrep  "lab 01, capstone"
check gitleaks "labs 01, 08, capstone"
echo
echo "$ok found, $missing missing. Missing agent CLIs are fine as long as you have one."
# Lab 07 needs v2 of the MCP Python SDK. v1 also imports as `mcp`, so check for a v2-only module.
if python3 -c "import mcp.server.mcpserver" 2>/dev/null; then
  echo "  [ok]      python mcp SDK v2 (lab 07)"
elif python3 -c "import mcp" 2>/dev/null; then
  echo "  [old]     python mcp SDK is v1; lab 07 needs v2:  pip install \"mcp>=2\"  (in a venv, see lab 07)"
else
  echo "  [missing] python mcp SDK v2 (lab 07):  pip install \"mcp>=2\"  (in a venv, see lab 07)"
fi
