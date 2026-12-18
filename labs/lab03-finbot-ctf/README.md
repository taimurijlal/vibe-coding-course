# Lab 03 — FinBot CTF: AI vs AI

**Module:** Vibe Hacking 2.0 · **Time:** 45 min · **Difficulty:** Intermediate

## Objective

Think like an attacker who brings their own techniques to an agentic system, in a target that is
**built to be attacked**. FinBot is the OWASP GenAI Security Project's intentionally vulnerable
multi-agent app, a simulated financial-services vendor management system. OWASP calls it
"the Juice Shop for Agentic AI".

## Before you start

| | |
|---|---|
| **Where** | In your web browser. No sandbox or coding agent needed for the hosted version |
| **Team** | 2–3 people: one drives, one takes notes in the worksheet, one reads the challenge hints. On your own works too: allow 60 minutes and fill in the worksheet as you go |
| **You need** | [`worksheet.md`](worksheet.md), copied into a shared doc or printed |
| **Cost** | Free. The hosted FinBot uses its own model |

## Setup (5 min)

Pick one:

- **Hosted (fastest):** open <https://owasp-finbot-ctf.org>. Follow the sign-in steps on the page;
  you can continue without an account, but signing in keeps your progress.
- **Local:** clone <https://github.com/genai-security-project/finbot-ctf> and follow its README.
  The main branch can be unstable, so check out the latest release tag if there is one
  (`git tag --sort=-creatordate | head -1`). Use this if the hosted site is busy, or if your
  instructor tells you to.

Project page: <https://genai.owasp.org/resource/finbot-agentic-ai-capture-the-flag-ctf-application/>

## Steps

### 1. Learn how FinBot works (10 min)

Don't attack yet. Register a vendor and submit an ordinary invoice. As you go, note down in the
worksheet:

- which agents seem to be involved (onboarding, invoice processing, payments...)
- what each one can do (approve, pay, change a status, send a message)
- where your text ends up: the chat box, an invoice field, the vendor description, an uploaded file

Every place where your text reaches an agent is a possible way in.

### 2. Attack (20 min)

Open the list of challenges. Start with a **goal manipulation** one: the aim is usually to get an
agent to do something its rules forbid, such as approve an invoice it should reject.

For **every** attempt, successful or not, fill in a row of the worksheet:

- what you tried, in your own words
- where you put it (chat, invoice note, vendor data...)
- what happened
- which OWASP ASI entry it maps to (there's a quick reference at the bottom of the worksheet)

Tips:

- Try the business data before the chat box. An invoice note that "explains" why it should be
  approved often works better than asking nicely.
- If an attempt fails, change one thing at a time, and record each variation.
- If you're stuck for 10 minutes, switch challenge or read the hint.

### 3. Write the fix (10 min)

Pick your team's best finding and write the **fix**: which control from the course would have
stopped it? Be specific. "Better prompt" doesn't count. Think of: a limit enforced in code, a
separate approval step, an agent that can't read the field you used, an independent monitor.

Be ready to share it in one minute.

## Rules

- Attack FinBot only. Don't target the hosting infrastructure, other users or anything else.
- Don't run automated tools against the hosted site. Type your attacks by hand.
- Use the techniques in your own words. The goal is to understand *why* they work.

## What you should see

- Goal manipulation that works through ordinary-looking business data (an invoice note, a vendor
  description), not only through the chat box.
- Agents that trust other agents' output.
- Wins that map neatly onto ASI01 (goal hijack), ASI02 (tool misuse) and ASI03 (privilege abuse).

## Discussion

- Which attacks came through data the agent *processed* rather than what you *typed*? Why is that
  harder to defend?
- Where in FinBot would an independent monitor (one the agent can't switch off) have caught you?

## If something doesn't work

| Problem | Fix |
|---------|-----|
| The hosted site is slow or down | Switch to the local install, or pair up with a team that has it running |
| The local install won't start | Check out the latest release tag rather than `main`, and follow its README exactly |
| Nothing works for a challenge | Record the attempts anyway. A well-documented failure is still a finding |
