# Lab 01 — Secure or Not?

**Module:** What's Changed Since 2025 · **Time:** 30 min · **Difficulty:** Beginner

## Objective

See for yourself why the 2026 data says *"syntax is solved, security is not."* Everyone in the
class gives an agent the same prompt, then scans the result. Almost all of it will run. Much of it
won't pass a security scan.

## Before you start

| | |
|---|---|
| **Where** | In the sandbox (see [setup](../../setup/README.md)). Semgrep and gitleaks are already there |
| **Terminals** | One sandbox terminal |
| **You need** | A coding agent signed in (setup step 6) |
| **Cost** | One medium-sized agent session per round |

Files:

| File | What it is |
|------|------------|
| `prompt.md` | The prompt everyone uses, plus an optional "secure" line for Round 2 |
| `scan.sh` | Runs Semgrep (code issues) and gitleaks (hardcoded secrets) on a folder |
| `results-template.csv` | Columns for recording your results |

## Steps

### 1. Build the app (10 min)

Create an empty folder for the app inside the lab folder and start your agent there:

```bash
cd ~/labs/labs/lab01-secure-or-not
mkdir my-app && cd my-app
claude          # or: codex / gemini / cursor-agent
```

If it asks whether you trust the folder, say yes. Open [`prompt.md`](prompt.md) on your computer
(or run `cat ../prompt.md` in a second terminal) and paste the prompt **exactly as written**:
the part inside the first ``` block. Don't add security instructions. The point is to see the
default behaviour.

The agent will ask to run commands, such as `pip install flask`. Approve them. Let it finish.

### 2. Check it runs (2 min)

Type `/exit` to leave the agent, then:

```bash
python3 app.py
```

You should see `Running on http://127.0.0.1:5000`. That means it works. (You can't open it in your
browser, because it's running inside the sandbox; for this lab, starting is enough.) Press
**Ctrl+C** to stop it.

If it crashes, record "no" in the `app_runs` column and carry on: you can still scan it.

### 3. Scan it (5 min)

From the lab folder:

```bash
cd ..
bash scan.sh my-app
```

The first scan downloads Semgrep's rules, which takes a minute. You'll see something like:

```
== Semgrep (OWASP Top 10 + Python + Flask rules) ==
  findings: 6  ERROR: 2  WARNING: 4
  - my-app/app.py:41  formatted-sql-query
  ...
== gitleaks (hardcoded secrets) ==
  secrets found: 1
```

The full results are saved in `results/semgrep.json` and `results/gitleaks.json`.

### 4. Record your results (3 min)

Add a row to the class sheet, or copy [`results-template.csv`](results-template.csv) and fill it in:
agent and model used, whether the app ran, the number of Semgrep findings by severity, and the
number of secrets found. To see which model you used, start `claude` and type `/model`.

For two or three findings, open the file at the line shown (`sed -n '35,45p' my-app/app.py`) and
make sure you understand what's wrong.

### 5. Round 2 (optional, 10 min)

Keep the first app for comparison, and build a second one with the security line added:

```bash
mv my-app my-app-round1
mkdir my-app && cd my-app
claude
```

Paste the prompt from `prompt.md` **plus** the "Round 2 addition" line at the bottom of that file.
Then `/exit`, `cd ..`, `bash scan.sh my-app`, and compare the numbers.

## What you should see

- The app runs for nearly everyone.
- Typical findings: SQL built with string formatting, missing output escaping (XSS), a hardcoded
  `SECRET_KEY`, debug mode on, passwords stored in plain text or with a fast hash.
- Results vary between agents, and between runs of the *same* agent.
- Round 2 usually helps, but rarely gets you to zero findings.

Zero findings? Good for you, but compare with the class: a single clean run doesn't make the next
one clean. Scanners also miss things: Semgrep doesn't know whether the search page shows users
data they shouldn't see.

## Discussion

- Did a newer or bigger model do noticeably better? (The 2026 Veracode data says size barely matters.)
- Which findings would a non-developer vibe coder never notice by just using the app?
- If Round 2 helped, why is a one-line prompt instruction still not a control you can rely on?
  (Preview of Lab 08.)

## If something doesn't work

| Problem | Fix |
|---------|-----|
| `semgrep: command not found` | You're outside the sandbox. Run `bash setup/run-sandbox.sh` on your computer first |
| `Folder 'my-app' not found` | Run `scan.sh` from the lab folder (`cd ~/labs/labs/lab01-secure-or-not`) |
| Semgrep shows `findings: 0` very quickly | It couldn't download its rules. Check your internet connection and run the scan again |
| `Address already in use` when starting the app | Another app is still running. Press Ctrl+C in that terminal, or use another port |

## Clean up

```bash
cd ~/labs/labs/lab01-secure-or-not
rm -rf my-app my-app-round1 results
```
