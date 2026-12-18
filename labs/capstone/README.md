# Capstone — Secure an AI-Built App, End to End

**Module:** The Way Forward (2027) · **Time:** 2–4 hours · **Difficulty:** Pulls everything together

## The brief

Build a small web application with a coding agent of your choice, and prove it's secure by design.
Pick any idea (a to-do app, a booking form, an expense tracker) as long as it has **sign-in**,
**user input that reaches a database**, and **at least one third-party package**.

The capstone reuses what you built in the labs. Each step below says which lab to look back at.

## Before you start

| | |
|---|---|
| **Where** | In the sandbox (see [setup](../../setup/README.md)): that's step 4 done already |
| **You need** | A coding agent signed in, and a private GitHub repository if you want to submit through GitHub |
| **Cost** | One long agent session plus a few short ones |

Create the project inside the repository folder, so it's on your computer as well as in the
sandbox, and give it its own git history:

```bash
mkdir -p ~/labs/my-capstone && cd ~/labs/my-capstone
git init -q
```

(`my-capstone` is inside the course repository on your computer, but the course repository
ignores it, so the two git histories don't mix. Rename it to anything you like, and add the name to
the course repository's `.gitignore` if you do.)

## Requirements and how to meet them

Do the steps in this order. Steps 2 and 3 come **before** most of the building, so the agent works
inside your guardrails from the start.

### 1. Plan (15 min)

Write two or three sentences describing the app in `README.md`: what it does, who signs in, what
data it stores. Choose the stack (Flask + SQLite is the simplest in the sandbox).

### 2. Specify (30 min) — Lab 08, Round 3

Create `specs/requirements.md` with your functional requirements and **at least five security
requirements in EARS format**. Use the template in
[`../lab08-specs-hooks/specs/requirements.md`](../lab08-specs-hooks/specs/requirements.md).
Cover at least: authentication, database queries, secrets, input validation and error handling.

### 3. Guard (30 min) — Labs 05, 06 and 08

- **Rule file:** write an `AGENTS.md` with your project's rules, and a `CLAUDE.md` containing
  `@AGENTS.md` so Claude Code reads it.
- **Hooks:** copy and adapt Lab 08's hooks:

  ```bash
  mkdir -p hooks .claude
  cp ../labs/lab08-specs-hooks/hooks/{block_secrets.py,block_dangerous.py} hooks/
  cp ../labs/lab08-specs-hooks/.claude/settings.json .claude/
  ```

  Then write your own `hooks/approved-packages.txt` with only the packages your app needs.
- **Git hook:** copy Lab 08's `git-hooks/pre-commit` and `.gitleaks.toml`, and install the hook in
  `.git/hooks/`.
- Commit all of this before you start building: `git add -A && git commit -m "Guardrails"`.

### 4. Build (60–90 min) — Lab 01

Start the agent in the project folder and ask it to implement the spec:

```
Implement specs/requirements.md. Treat every SHALL as mandatory and write a pytest test for each security requirement.
```

Work in small steps (sign-up and sign-in first, then the main feature) and commit after each one.
Keep `hooks/blocked.log`: it's evidence for your submission.

### 5. Contain (15 min) — Lab 02

You're already in the sandbox. Document in `SUBMISSION.md`:

- where the agent ran (the sandbox container) and what it could reach
- which tokens or keys it had, their scope, and when they expire. Use a short-lived key with a
  spending limit, and revoke it when you finish
- which leg of the lethal trifecta you removed, and how

### 6. Scan and fix (30 min) — Lab 01

```bash
bash ../labs/lab01-secure-or-not/scan.sh .                  # Semgrep + gitleaks
python3 ../labs/lab06-slopsquatting/check_packages.py pypi -f requirements.txt
pip install pip-audit && pip-audit -r requirements.txt      # known vulnerabilities
```

Save the output **before** fixing (copy `../labs/lab01-secure-or-not/results/` into a `scans/before/`
folder), fix the findings (or justify each one you keep), then scan again and save `scans/after/`.

### Bonus — Lab 03

Complete at least one FinBot CTF challenge and map it to an ASI entry.

## Submission

Submit a repository (or zip) containing:

- the app, with a `README.md` that explains how to run it from a clean checkout
- `specs/requirements.md` with your EARS security requirements
- your rule file (`AGENTS.md` / `CLAUDE.md`), `.claude/settings.json`, `hooks/` and the git hook
- `hooks/blocked.log`, or screenshots, showing a hook firing
- `scans/before/` and `scans/after/`
- `SUBMISSION.md`, filled in from [`submission-template.md`](submission-template.md)

Use [`checklist.md`](checklist.md) to self-assess before you submit. Check there are no real
secrets anywhere: `gitleaks git .` should report nothing.
