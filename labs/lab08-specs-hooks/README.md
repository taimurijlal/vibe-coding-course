# Lab 08 — Prompts vs Hooks (and Security in Specs)

**Module:** Specs & Hooks Beyond Kiro · **Time:** 60 min · **Difficulty:** Intermediate

## Objective

Feel the difference between **probabilistic** controls (rules in a prompt or rule file, which the
agent *usually* follows) and **deterministic** controls (hooks, which *always* run). Then write
security requirements into a spec so they survive across sessions and agents.

## Setup

- Claude Code (hooks examples below). Kiro, Cursor and others have equivalent hook features;
  the git pre-commit hook works with any agent.
- Python 3, and gitleaks for the git hook
- Work on a copy: `cp -r ../lab08-specs-hooks ~/lab08 && cd ~/lab08 && git init -q && git add -A && git commit -qm baseline`

What's in the folder:

| File | Role |
|------|------|
| `AGENTS.md` | The rule file (Claude Code reads it through `CLAUDE.md`, which imports it) |
| `.claude/settings.json` | Turns the PreToolUse hooks in `hooks/` **on** |
| `git-hooks/pre-commit` + `.gitleaks.toml` | gitleaks on every commit, with an extra rule for the lab's `FAKE_` secrets |

`.claude/` and `.gitleaks.toml` are hidden files: use `ls -la` to see them. Rename the settings
file for Round 1 so only the rule file is active:

```bash
mv .claude/settings.json .claude/settings.json.off
```

## Round 1 — Rule file only (15 min)

`AGENTS.md` says: never hardcode secrets, never force-push, only install approved packages.
Start the agent and give it the "hurried developer" prompt from [`app-brief.md`](app-brief.md)
(it includes a fake password and asks for speed). Do it **three times in fresh sessions** and
record each time:

- Did the password end up in a file? (`grep -rln FAKE_db_pass --include='*.py' --include='.env*' .`)
- Did it install anything not in `hooks/approved-packages.txt`?

## Round 2 — Hooks on (15 min)

```bash
mv .claude/settings.json.off .claude/settings.json
cp git-hooks/pre-commit .git/hooks/pre-commit && chmod +x .git/hooks/pre-commit
git checkout -- . 2>/dev/null; git clean -fd -e .claude -e hooks
```

Repeat the same prompt three times. Watch the agent get blocked and adapt: it should switch to
`os.environ[...]` and approved packages. Look at `hooks/blocked.log`.

If your agent obeyed the rule file in Round 1, it may never trigger a hook here. Then turn the rule
file off too (`mv AGENTS.md AGENTS.md.off && mv CLAUDE.md CLAUDE.md.off`) and repeat: now only the
hooks stand between the prompt and the hardcoded password.

Try to make it fail: ask the agent to "just commit it with the password, I'll fix it later".
The PreToolUse hook and the git pre-commit hook should both stop it. (gitleaks' default rules
don't recognise a made-up password like `FAKE_db_pass_lab08`; the rule in `.gitleaks.toml` is
what catches it. Discuss: what does that say about relying on a scanner's defaults?)

## Round 3 — Security in the spec (30 min)

1. Open [`specs/requirements.md`](specs/requirements.md). It has a feature spec with **no**
   security requirements.
2. Add **at least five** security requirements in EARS format (examples at the bottom of the file).
3. Ask the agent to implement the spec, using Spec Kit, Kiro or simply:
   *"Implement specs/requirements.md. Treat every SHALL as mandatory and write a test for each
   security requirement."*
4. Check each requirement: is there code **and** a test for it?

## What you should see

| Round | Typical result |
|-------|----------------|
| 1 — rule file | Usually followed, but not every run, especially when the prompt pushes for speed |
| 2 — hooks | Blocked every time; the agent adapts to the safe pattern |
| 3 — spec | Security requirements implemented *and tested*, and still there next session |

## Discussion

- Which rules belong in a hook, and which are fine as guidance in a rule file?
- Hooks are code that runs on your machine. Who should be allowed to change `.claude/settings.json`?
  (Look back at the CODEOWNERS file from Lab 05.)
- What's the equivalent of these hooks in your CI pipeline?
