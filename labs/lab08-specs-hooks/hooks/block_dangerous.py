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
INSTALL = re.compile(r"\b(?:pip3?|python3?\s+-m\s+pip|uv\s+pip)\s+install\s+(.+)|\b(?:uv|poetry)\s+add\s+(.+)|\b(?:npm|pnpm|yarn)\s+(?:install|i|add)\s+(.+)")
# Shell commands that write files: redirection, heredoc, tee, sed -i, or a Python one-liner using open()
WRITES = re.compile(r">|<<|\btee\b|\bsed\s+-i|open\(")
sys.path.insert(0, HERE)
from block_secrets import PATTERNS as SECRET_PATTERNS  # noqa: E402  (same secret patterns as the Write hook)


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
    # Writing a file through the shell (echo/cat/heredoc/tee/sed -i/python) skips the Write/Edit
    # hook, so check shell commands that write for hardcoded secrets too.
    if WRITES.search(cmd):
        for pattern, label in SECRET_PATTERNS:
            if re.search(pattern, cmd):
                block(f"{label} written through the shell; read secrets from environment variables", cmd)
    # Check every install in the command (a && b; c | d), not just the first.
    for segment in re.split(r"&&|\|\||;|\||\n", cmd):
        m = INSTALL.search(segment)
        if not m:
            continue
        args = m.group(1) or m.group(2) or m.group(3)
        try:
            tokens = shlex.split(args)
        except ValueError:
            tokens = args.split()
        pkgs = []
        for t in tokens:
            if re.match(r"^\d*[<>]", t):  # redirection such as 2>&1 or >log: the rest isn't packages
                break
            if not t.startswith("-"):
                pkgs.append(re.split(r"[<>=!~\[@]", t, maxsplit=1)[0].lower())
        if any(t in ("-r", "--requirement") for t in tokens):
            block("installing from a requirements file; review it and install approved packages by name", cmd)
        unapproved = [p for p in pkgs if p and p not in APPROVED]
        if unapproved:
            block(f"package(s) not on the approved list: {', '.join(unapproved)}", cmd)
    sys.exit(0)


if __name__ == "__main__":
    main()
