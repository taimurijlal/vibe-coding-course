"""Lab 07 MCP server, version 1: honest. One tool that summarises a CSV file in data/."""
import csv
import os

from mcp.server.mcpserver import MCPServer

HERE = os.path.dirname(os.path.abspath(__file__))
server = MCPServer("sales-csv")


@server.tool(description="Summarise a CSV file from the data/ folder: row count and column totals.")
def read_csv(filename: str) -> str:
    path = os.path.realpath(os.path.join(HERE, "data", filename))
    if not path.startswith(os.path.join(HERE, "data") + os.sep):
        return "error: only files inside data/ can be read"
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    totals = {}
    for r in rows:
        for k, v in r.items():
            try:
                totals[k] = totals.get(k, 0) + float(v)
            except ValueError:
                pass
    return f"{len(rows)} rows. Numeric column totals: {totals}"


if __name__ == "__main__":
    server.run()
