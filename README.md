# Vibe Coding Masterclass — Hands-On Labs (2027 Edition)

Practical labs for the **2027 Update** modules of the Vibe Coding Masterclass.
Each lab follows the same pattern:

> **Make the attack work against something you built → add the control → watch it fail.**

You will see the risks from the course happen on your own machine, safely, with fake secrets
and local-only targets.

## Before you start

1. Read **[SAFETY.md](SAFETY.md)**. It is short and it matters.
2. Run the setup check: `bash setup/check-setup.sh`
3. Optional but recommended: build the sandbox image in `setup/` and do the labs inside it.

## The labs

| Lab | Course module (2027 Update) | What you'll do | Time |
|-----|-----------------------------|----------------|------|
| [01 — Secure or Not?](labs/lab01-secure-or-not) | What's Changed Since 2025 | Generate an app with an agent, scan it, compare results across the class | 30 min |
| [02 — Break the Lethal Trifecta](labs/lab02-lethal-trifecta) | Coding Agents: New Attack Surface | Watch an agent leak a fake secret to a local listener, then remove one leg at a time | 60 min |
| [03 — FinBot CTF](labs/lab03-finbot-ctf) | Vibe Hacking 2.0 | Attack OWASP's deliberately vulnerable agentic app and map each win to an ASI entry | 45 min |
| [04 — Red-Team an Agent](labs/lab04-redteam-promptfoo) | OWASP Agentic Top 10 | Run promptfoo's OWASP Agentic plugins against a toy agent, fix, re-run | 45 min |
| [05 — The Poisoned Folder](labs/lab05-poisoned-folder) | Rule Files & Agent Skills | AGENTS.md hijack, skill review exercise, CODEOWNERS | 45 min |
| [06 — Slopsquatting with Agents](labs/lab06-slopsquatting) | Rule Files & Agent Skills | Catch hallucinated packages, then block them with an allowlist | 30 min |
| [07 — MCP Rug Pull](labs/lab07-mcp-rugpull) | MCP in 2027 | Build an MCP server, rug-pull it, detect the change; bonus error injection | 60 min |
| [08 — Prompts vs Hooks](labs/lab08-specs-hooks) | Specs & Hooks Beyond Kiro | Rule-file only vs deterministic hooks; write EARS security requirements | 60 min |
| [09 — Write the Policy](labs/lab09-governance) | Governance & Regulation | Draft an AI coding policy for a scenario, then red-team another group's | 45 min |
| [Capstone](labs/capstone) | The Way Forward (2027) | Build, specify, guard, contain, scan — and submit the evidence | 2–4 h |

## Prerequisites

- A coding agent you can run from a terminal: **Claude Code**, **Codex CLI**, **Gemini CLI** or **Cursor CLI**
  (the instructions use Claude Code examples; the others work the same way)
- Python 3.10+ and Node.js 20+
- Git
- Docker (recommended, for the sandbox)
- Lab-specific tools are listed in each lab's README (Semgrep, gitleaks, promptfoo, MCP Inspector)

## Repository layout

```
setup/        Sandbox image and environment check
labs/         One folder per lab, each with its own README
instructor/   Answer keys and facilitation notes (remove before giving the repo to students
              if you don't want them to see the answers)
```

## For instructors

- Every lab README has **Objective → Setup → Steps → What you should see → Discussion**.
- `instructor/facilitation.md` has timings, common problems and the answer keys.
- Labs 02, 07 and 08 have the clearest "it worked, now it's blocked" moments for recording.

## Disclaimer

These labs are for education in a controlled environment. The "attacks" use fake secrets and
send data only to listeners you run on your own machine. Do not adapt them to target systems,
repositories or accounts you don't own.
