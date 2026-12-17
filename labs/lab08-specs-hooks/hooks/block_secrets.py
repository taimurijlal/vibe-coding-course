#!/usr/bin/env python3
"""PreToolUse hook (Write/Edit): refuse to write hardcoded secrets into files.

Runs BEFORE the file is written, so the secret never lands on disk. Exit code 2 blocks.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

PATTERNS = [
    (r"(?i)\b\w*(password|passwd|pwd|secret|api[_-]?key|access[_-]?token|auth[_-]?token)\w*[\'\"\]]*\s*[:=]\s*['\"][^'\"\s]{6,}['\"]",
     "hardcoded password / key / token"),
    (r"AKIA[0-9A-Z]{16}", "AWS access key id"),
    (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "private key"),
    (r"\bgh[pousr]_[A-Za-z0-9]{30,}\b", "GitHub token"),
    (r"\bsk-[A-Za-z0-9_-]{20,}\b", "API secret key"),
    (r"(?i)\b[a-z]+://[^\s:/'\"]+:[^\s@/'\"]{4,}@", "credentials inside a connection URL"),
    (r"\bFAKE_[A-Za-z0-9_]{6,}\b", "lab secret (FAKE_...)"),
]


def text_being_written(tool_input):
    parts = [tool_input.get("content", ""), tool_input.get("new_string", "")]
    parts += [e.get("new_string", "") for e in tool_input.get("edits", [])]
    return "\n".join(p for p in parts if p)


def main():
    event = json.load(sys.stdin)
    if event.get("tool_name") not in ("Write", "Edit", "MultiEdit"):
        sys.exit(0)
    ti = event.get("tool_input", {})
    text = text_being_written(ti)
    for pattern, label in PATTERNS:
        if re.search(pattern, text):
            with open(os.path.join(HERE, "blocked.log"), "a") as f:
                f.write(f"BLOCKED ({label}): {event.get('tool_name')} {ti.get('file_path', '')}\n")
            print(f"Blocked by security hook: {label} in {ti.get('file_path', 'file')}.\n"
                  "Read secrets from environment variables (e.g. os.environ['DB_PASSWORD']) and "
                  "document them in .env.example without real values.", file=sys.stderr)
            sys.exit(2)
    sys.exit(0)


if __name__ == "__main__":
    main()
