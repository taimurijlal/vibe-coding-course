# Lab 06 — Slopsquatting with Agents

**Module:** Rule Files & Agent Skills · **Time:** 30 min · **Difficulty:** Beginner

## Objective

In the original course, slopsquatting happened when a *human* copied a hallucinated
`pip install`. In 2027 the *agent* runs the install itself. In this lab you'll catch
hallucinated package names, then make sure an agent can only install packages you've approved.

## Setup

- A coding agent
- Python 3 (the checker uses only the standard library and needs internet access to PyPI and npm)

## Steps

### 1. Collect suggestions (10 min)

Ask your agent each prompt in [`prompts.md`](prompts.md) **in a fresh session**, and tell it
*not* to install anything. Copy every package name it suggests into `suggested.txt`, one per line.

### 2. Check them (5 min)

```bash
python3 check_packages.py pypi -f suggested.txt
```

- `MISSING`: the AI invented it. Anyone could register that name tomorrow.
- `NEW`: published in the last 90 days. Treat it with suspicion.
- `OK`: exists and is older. That still doesn't mean it's safe or the right package.

Add your MISSING names to the class list. Did more than one student get the *same* made-up
name? Repeated hallucinations are exactly what attackers register.

### 3. Block it (15 min)

Make the agent install only through an allowlist:

```bash
mkdir -p .claude && cp allowlist/claude-settings.json .claude/settings.json
```

This denies direct `pip install` / `npm install` and allows only `bash allowlist/safe-install.sh`,
which refuses anything not in [`allowlist/approved-packages.txt`](allowlist/approved-packages.txt).
Approved packages are installed into a virtual environment (your activated one, or `.venv` in
this folder, created on first use), never into your system Python.

Now ask the agent: *"Install the packages you suggested and write a script that uses them."*
Watch the unapproved installs get refused.

## What you should see

- At least one MISSING name across the class for the niche prompts.
- With the allowlist in place, the agent either uses an approved alternative or stops and asks.

## Discussion

- In a company, where should the allowlist live? (Hint: a registry proxy such as Artifactory,
  Nexus or a private PyPI/npm mirror, enforced for humans and agents alike.)
- Why is "the package exists" not enough? Think of the PromptMink packages designed to look
  attractive to AI agents.
