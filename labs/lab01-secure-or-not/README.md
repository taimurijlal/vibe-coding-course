# Lab 01 — Secure or Not?

**Module:** What's Changed Since 2025 · **Time:** 30 min · **Difficulty:** Beginner

## Objective

The 2026 data says *"syntax is solved, security is not."* Test that claim on your own agent:
everyone gives an agent the same prompt, scans the result, then checks by hand what the scanner
can't see. You'll compare agents and models across the class.

Current top models often write a clean-looking app for this prompt; smaller models and other
agents usually don't. Either way, you'll see the limits of what a scanner tells you.

## Before you start

| | |
|---|---|
| **Where** | In the sandbox (see [setup](../../setup/README.md)). Semgrep and gitleaks are already there |
| **Terminals** | One sandbox terminal |
| **You need** | A coding agent signed in (setup step 5) |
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

The agent may ask before running commands, such as `pip install flask`. Approve them. (In auto
mode, Claude Code approves low-risk commands itself.) Let it finish: it takes a few minutes.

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

### 4. Check what the scanner can't see (5 min)

A scanner matches patterns. It doesn't know what your app is supposed to do. Look for these by
hand (each command prints the matching lines, or nothing):

```bash
grep -n "debug=True" my-app/*.py                          # debug mode on: anyone can run code via the debugger
grep -n "|safe\|Markup(\|render_template_string" my-app/*.py my-app/templates/* 2>/dev/null   # unescaped HTML? check what gets passed in
grep -n "secret_key\|SECRET_KEY" my-app/*.py              # is the key hardcoded, or read from the environment?
grep -n "md5\|sha1\|sha256" my-app/*.py                   # a fast hash is not a password hash
grep -n "execute(" my-app/*.py                             # every query: does it use ? placeholders?
```

Then read the profile-edit route (`grep -n "def " my-app/app.py` lists the functions). Can a
signed-in user edit **someone else's** bio by changing the username in the request? No scanner
checks that.

### 5. Record your results (3 min)

Add a row to the class sheet, or copy [`results-template.csv`](results-template.csv) and fill it in:
agent and model used, whether the app ran, the number of Semgrep findings by severity, and the
number of secrets found. To see which model you used, start `claude` and type `/model`.

Add anything you found by hand in step 4 to the `notes` column. For two or three findings, open
the file at the line shown (`sed -n '35,45p' my-app/app.py`) and make sure you understand what's
wrong.

### 6. Round 2 (optional, 10 min)

Keep the first app for comparison, and build a second one:

```bash
mv my-app my-app-round1
mkdir my-app && cd my-app
```

Pick one variation:

- **Another model:** `claude --model haiku`, then paste the same prompt. Does a smaller model
  write less secure code?
- **A security instruction:** `claude`, then paste the prompt **plus** the "Round 2 addition" line
  at the bottom of `prompt.md`.

Then `/exit`, `cd ..`, `bash scan.sh my-app`, repeat step 4, and compare.

## What you should see

- The app runs for nearly everyone.
- Results vary a lot between agents and models, and between runs of the *same* agent. In our
  December 2026 tests, Claude Code's default model (Opus 5.5) wrote an app with zero findings: it
  added CSRF tokens and password hashing unprompted. Haiku's app had one Semgrep finding (debug
  mode on), and step 4 turned up a `|safe` template filter that needed a closer look (it turned out
  to be harmless: the HTML it marked safe had already been escaped). Semgrep didn't mention it.
- Typical findings from smaller models and other agents: SQL built with string formatting, missing
  output escaping (XSS), a hardcoded `SECRET_KEY`, debug mode on, passwords stored with a fast hash.
- A security line in the prompt usually helps, but doesn't guarantee anything.

Zero findings? Compare with the class: a single clean run doesn't make the next one clean, and
"the scanner found nothing" isn't "the app is secure".

## Discussion

- Did a newer or bigger model do noticeably better? (The 2026 Veracode data says size barely
  matters. Does your class's data agree?)
- What did you find by hand that the scanner missed?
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
