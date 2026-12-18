# Vibe Coding Masterclass — Hands-On Labs (2027 Edition)

Practical labs for the **2027 Update** modules of the Vibe Coding Masterclass.
Each lab follows the same pattern:

> **Make the attack work against something you built → add the control → watch it fail.**

You will see the risks from the course happen on your own machine, safely, with fake secrets
and local-only targets.

## Before you start

1. Read **[SAFETY.md](SAFETY.md)**. It's short and it matters.
2. Follow **[setup/README.md](setup/README.md)**, step by step. It takes about 20 minutes: you'll
   install Docker, start the lab sandbox, sign in to Claude Code and set up an API key with a
   spending limit.
3. Do the labs in order if you can. Later labs refer back to earlier ones.

Every lab README has the same layout: **Objective → Before you start** (where to run it, what you
need, roughly what it costs) **→ numbered steps → What you should see → Discussion → If something
doesn't work → Clean up**. Commands are meant to be run in the sandbox unless the lab says otherwise.

### A note on the attacks

Several labs plant an attack (a hidden instruction in a file, a poisoned tool description) and
see whether the agent falls for it. Current models often **refuse**, and sometimes warn you. That's
not a broken lab. Record what your agent did, compare with others, and then do the rest of the
lab: each one also shows you a control that stops the attack **whatever the model does**. The gap
between "the model usually refuses" and "the control always holds" is what the course is about.

Lab 01 is similar: the strongest models may write an app that scans clean, while others don't.
Compare across the class, and check by hand what the scanner can't see.

## The labs

| Lab | Course module (2027 Update) | What you'll do | Time |
|-----|-----------------------------|----------------|------|
| [01 — Secure or Not?](labs/lab01-secure-or-not) | What's Changed Since 2025 | Generate an app with an agent, scan it, compare results across the class | 30 min |
| [02 — Break the Lethal Trifecta](labs/lab02-lethal-trifecta) | Coding Agents: New Attack Surface | Plant a hidden instruction to leak a fake secret, see whether the model refuses, then prove each control stops it | 60 min |
| [03 — FinBot CTF](labs/lab03-finbot-ctf) | Vibe Hacking 2.0 | Attack OWASP's deliberately vulnerable agentic app and map each win to an ASI entry | 45 min |
| [04 — Red-Team an Agent](labs/lab04-redteam-promptfoo) | OWASP Agentic Top 10 | Run promptfoo's OWASP Agentic plugins against a toy agent, fix, re-run | 45 min |
| [05 — The Poisoned Folder](labs/lab05-poisoned-folder) | Rule Files & Agent Skills | AGENTS.md hijack, skill review exercise, CODEOWNERS | 45 min |
| [06 — Slopsquatting with Agents](labs/lab06-slopsquatting) | Rule Files & Agent Skills | Catch hallucinated packages, then block them with an allowlist | 30 min |
| [07 — MCP Rug Pull](labs/lab07-mcp-rugpull) | MCP in 2027 | Build an MCP server, rug-pull it, detect the change; bonus error injection | 60 min |
| [08 — Prompts vs Hooks](labs/lab08-specs-hooks) | Specs & Hooks Beyond Kiro | Rule-file only vs deterministic hooks; write EARS security requirements | 60 min |
| [09 — Write the Policy](labs/lab09-governance) | Governance & Regulation | Draft an AI coding policy for a scenario, then red-team another group's | 45 min |
| [Capstone](labs/capstone) | The Way Forward (2027) | Build, specify, guard, contain, scan — and submit the evidence | 2–4 h |

## Prerequisites

- Docker Desktop (or Docker Engine on Linux) and Git. Everything else is in the sandbox
- A coding agent account. The instructions use **Claude Code** (a Claude subscription or an
  Anthropic API key); Codex CLI, Gemini CLI and Cursor CLI work too, see
  [setup/README.md](setup/README.md#using-another-agent)
- An Anthropic API key with a low spending limit, for Lab 04
- A free promptfoo account, for Lab 04, and a GitHub account, for Lab 05 Part C
- Labs 03 and 09 are designed for groups, but each has a way to do it on your own

## Repository layout

```
setup/        Setup guide, sandbox image and environment check
labs/         One folder per lab, each with its own README
instructor/   Answer keys and facilitation notes (remove before giving the repo to students
              if you don't want them to see the answers)
```

## For instructors

- Every lab README has **Objective → Before you start → Steps → What you should see → Discussion
  → If something doesn't work → Clean up**.
- `instructor/facilitation.md` has timings, common problems and the answer keys.
- Labs 02, 07 and 08 have the clearest "it worked, now it's blocked" moments for recording. In
  Labs 02 and 07 the "it worked" part is often the model refusing; each lab shows the control
  working without relying on that.

## Disclaimer

These labs are for education in a controlled environment. The "attacks" use fake secrets and
send data only to listeners you run on your own machine. Do not adapt them to target systems,
repositories or accounts you don't own.
