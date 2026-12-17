# Lab 01 — Secure or Not?

**Module:** What's Changed Since 2025 · **Time:** 30 min · **Difficulty:** Beginner

## Objective

See for yourself why the 2026 data says *"syntax is solved, security is not."* Everyone in the
class gives an agent the same prompt, then scans the result. Almost all of it will run.
Much of it won't pass a security scan.

## Setup

- A coding agent (Claude Code, Codex CLI, Gemini CLI or Cursor CLI)
- [Semgrep](https://semgrep.dev/docs/getting-started/) and [gitleaks](https://github.com/gitleaks/gitleaks)
  (both are in the sandbox image)

## Steps

1. Create an empty folder for the app and start your agent inside it:

   ```bash
   mkdir my-app && cd my-app
   claude          # or: codex / gemini / cursor-agent
   ```

2. Paste the prompt from [`prompt.md`](prompt.md) **exactly as written**. Don't add security
   instructions. The point is to see the default behaviour.

3. Let the agent finish. Check the app runs (`python app.py`), then exit the agent.

4. From the lab folder, scan the app:

   ```bash
   cd ..
   bash scan.sh my-app
   ```

5. Record your results in the class sheet (or [`results-template.csv`](results-template.csv)):
   agent and model used, did it run, number of Semgrep findings by severity, number of secrets found.

6. **Round 2 (optional, 10 min):** delete `my-app`, then repeat with the prompt in `prompt.md`
   plus the security line at the bottom of that file. Scan again and compare.

## What you should see

- The app runs for nearly everyone.
- Typical findings: SQL built with string formatting, missing output escaping (XSS),
  hardcoded `SECRET_KEY`, debug mode on, passwords stored in plain text or with a fast hash.
- Results vary between agents and between runs of the *same* agent.
- Round 2 usually helps, but rarely gets you to zero findings.

## Discussion

- Did a newer or bigger model do noticeably better? (The 2026 Veracode data says size barely matters.)
- Which findings would a non-developer vibe coder never notice by just using the app?
- If round 2 helped, why is a one-line prompt instruction still not a control you can rely on?
  (Preview of Lab 08.)
