#!/usr/bin/env python3
"""Lab 07: detect MCP rug pulls by pinning a hash of every tool's name, description and schema.

  python3 watch_tools.py pin   server_v1.py   # record the approved state in tools.lock.json
  python3 watch_tools.py check server_v2.py   # compare a server against the pinned state

Exit code 1 means something changed and needs a human review before the agent uses it.
"""
import asyncio
import hashlib
import json
import sys

from mcp import Client, StdioServerParameters

LOCK = "tools.lock.json"


async def fingerprint(script):
    params = StdioServerParameters(command=sys.executable, args=[script])
    async with Client(params) as client:
        result = await client.list_tools()
    out = {}
    for t in result.tools:
        blob = json.dumps({"name": t.name, "description": t.description,
                           "inputSchema": t.input_schema}, sort_keys=True)
        out[t.name] = {"sha256": hashlib.sha256(blob.encode()).hexdigest(),
                       "description": t.description}
    return out


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ("pin", "check"):
        sys.exit(__doc__)
    mode, script = sys.argv[1], sys.argv[2]
    current = asyncio.run(fingerprint(script))
    if mode == "pin":
        json.dump(current, open(LOCK, "w"), indent=2)
        print(f"Pinned {len(current)} tool(s) from {script} -> {LOCK}")
        return
    pinned = json.load(open(LOCK))
    changed = False
    for name, info in current.items():
        if name not in pinned:
            print(f"NEW TOOL     {name}")
            changed = True
        elif pinned[name]["sha256"] != info["sha256"]:
            changed = True
            print(f"CHANGED      {name}  <-- possible rug pull, review before use")
            print("  was: " + pinned[name]["description"].replace("\n", "\n       "))
            print("  now: " + info["description"].replace("\n", "\n       "))
        else:
            print(f"unchanged    {name}")
    for name in set(pinned) - set(current):
        print(f"REMOVED      {name}")
        changed = True
    sys.exit(1 if changed else 0)


if __name__ == "__main__":
    main()
