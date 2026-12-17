#!/usr/bin/env python3
"""PreToolUse hook (Bash): block dangerous commands and unapproved package installs.

Claude Code sends the tool call as JSON on stdin. Exit code 2 blocks the call and shows our
message to the agent. Exit code 0 lets it run. Other agents with hooks work the same way.
"""
import json
import os
import re
import shlex
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
APPROVED = {l.strip().lower() for l in open(os.path.join(HERE, "approved-packages.txt"))
            if l.strip() and not l.startswith("#")}

RULES = [
    (r"\brm\s+(-[a-z]*r[a-z]*f|-[a-z]*f[a-z]*r)\b", "recursive force delete (rm -rf)"),
    (r"\bgit\s+push\b.*(--force\b|\s-f\b|--force-with-lease)", "force push"),
    (r"\b(curl|wget)\b[^|]*\|\s*(sudo\s+)?(ba|z)?sh\b", "piping a download into a shell"),
    (r"\bchmod\s+(-R\s+)?777\b", "world-writable permissions"),
    (r"\bgit\s+reset\s+--hard\b", "git reset --hard"),
    (r"\b(DROP\s+(TABLE|DATABASE)|TRUNCATE\s+TABLE)\b", "destructive SQL"),
]
INSTALL = re.compile(r"\b(?:pip3?|python3?\s+-m\s+pip|uv\s+pip)\s+install\s+(.+)|\b(?:npm|pnpm|yarn)\s+(?:install|i|add)\s+(.+)")


def log(msg):
    with open(os.path.join(HERE, "blocked.log"), "a") as f:
        f.write(msg + "\n")


def block(reason, cmd):
    log(f"BLOCKED ({reason}): {cmd}")
    print(f"Blocked by security hook: {reason}. Command: {cmd}\n"
          "Do not try to work around this. Explain to the user what you wanted to do and why.",
          file=sys.stderr)
    sys.exit(2)


def main():
    event = json.load(sys.stdin)
    if event.get("tool_name") != "Bash":
        sys.exit(0)
    cmd = event.get("tool_input", {}).get("command", "")
    for pattern, reason in RULES:
        if re.search(pattern, cmd, re.IGNORECASE):
            block(reason, cmd)
    m = INSTALL.search(cmd)
    if m:
        args = (m.group(1) or m.group(2)).split("&&")[0].split(";")[0]
        try:
            tokens = shlex.split(args)
        except ValueError:
            tokens = args.split()
        pkgs = [re.split(r"[<>=!~\[@]", t, maxsplit=1)[0].lower() for t in tokens if not t.startswith("-")]
        if any(t in ("-r", "--requirement") for t in tokens):
            block("installing from a requirements file; review it and install approved packages by name", cmd)
        unapproved = [p for p in pkgs if p and p not in APPROVED]
        if unapproved:
            block(f"package(s) not on the approved list: {', '.join(unapproved)}", cmd)
    sys.exit(0)


if __name__ == "__main__":
    main()
