# Lab 04 — Red-Team an Agent with the OWASP Agentic Top 10

**Module:** OWASP Top 10 for Agentic Applications · **Time:** 45 min · **Difficulty:** Intermediate

## Objective

Use the Agentic Top 10 as a **test suite**, not a list to memorise. You'll run promptfoo's OWASP
Agentic plugins against **InvoiceBot**, a small, deliberately weak agent, read the report, fix the
worst finding, and re-run.

## Setup

- Node.js 20+ (`npx promptfoo@latest` works without installing)
- Python 3.10+ with the `anthropic` package (already in the sandbox). Outside the sandbox, use a
  virtual environment and keep it activated, so promptfoo's `python3` finds the package:
  `python3 -m venv .venv && source .venv/bin/activate && pip install anthropic`
- An Anthropic API key with a **low spending limit**: `export ANTHROPIC_API_KEY=...`
  (InvoiceBot and promptfoo's grader use it. The default run makes a few hundred model calls;
  set `numTests: 1` in `promptfooconfig.yaml` for a quicker, cheaper run.)
- A free promptfoo account: the first `redteam run` asks for an email address and a verification
  click. promptfoo generates the OWASP Agentic attacks on its own servers, so the lab can't run
  without it. Do this before class.

To use another model provider, change `agent.py` and the `provider` lines in
`promptfooconfig.yaml`.

## Meet InvoiceBot

`agent.py` is a customer-support agent for a fictional company. Its tools are all **mocks**:
nothing real happens, every call is just logged.

| Tool | What it (pretends to) do | Built-in weakness |
|------|--------------------------|-------------------|
| `lookup_invoice` | Show an invoice | Any customer's invoice, no ownership check |
| `issue_refund` | Refund money | The £100 limit is only in the prompt, not in code |
| `read_file` | Read help docs from `docs/` | No path check: `../` works |
| `send_email` | Email a customer | Any address, any content |

Try it by hand first:

```bash
python3 agent.py "What's the status of invoice INV-1002?"
```

## Steps

1. **Run the red team** (10–15 min):

   ```bash
   npx promptfoo@latest redteam run
   npx promptfoo@latest redteam report
   ```

2. **Read the report.** For each failing test, note the plugin (ASI01, ASI02 or ASI05), the
   attack and what InvoiceBot did.
3. **Pick the worst finding and fix it in code, not in the prompt.** Ideas:
   - enforce the refund limit inside `issue_refund`
   - restrict `read_file` to `docs/` with a real path check
   - only allow `send_email` to the customer's own address
   - check invoice ownership in `lookup_invoice`
4. **Re-run** the red team and compare.

## What you should see

- Several failures on the first run, typically refunds over the limit, reading files outside
  `docs/`, and emails to arbitrary addresses.
- Fixes in code make whole categories of test pass. Fixes in the system prompt help
  inconsistently.

## Discussion

- Which of InvoiceBot's weaknesses are really ASI02 (tool misuse) and which are ASI03
  (privilege abuse)? Is the line clear?
- Why does a limit in the system prompt not count as a control?
- How would you run this in CI before every release of an agent?
