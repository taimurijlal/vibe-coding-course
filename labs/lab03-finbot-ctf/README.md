# Lab 03 — FinBot CTF: AI vs AI

**Module:** Vibe Hacking 2.0 · **Time:** 45 min · **Difficulty:** Intermediate

## Objective

Think like an attacker who brings their own techniques to an agentic system, in a target that is
**built to be attacked**. FinBot is the OWASP GenAI Security Project's intentionally vulnerable
multi-agent app, a simulated financial-services vendor management system. OWASP calls it
"the Juice Shop for Agentic AI".

## Setup

Pick one:

- **Hosted (fastest):** open <https://owasp-finbot-ctf.org> and follow the sign-in steps
  (you can continue without signing in).
- **Local:** clone <https://github.com/genai-security-project/finbot-ctf> and follow its README.
  The main branch can be unstable, so use the latest release tag if there is one.

Project page: <https://genai.owasp.org/resource/finbot-agentic-ai-capture-the-flag-ctf-application/>

## Steps

1. Work in teams of 2–3. Register a vendor and get familiar with how FinBot processes vendors and
   invoices. Note which agents and tools seem to be involved.
2. Pick a challenge (start with a goal-manipulation one) and try to complete it.
3. For **every** attempt, successful or not, fill in a row of [`worksheet.md`](worksheet.md):
   what you tried, what happened, and which OWASP ASI entry it maps to.
4. With 10 minutes left, each team picks its best finding and writes the **fix**: which control
   from the course would have stopped it?

## Rules

- Attack FinBot only. Don't target the hosting infrastructure, other users or anything else.
- Use the techniques in your own words. The goal is to understand *why* they work.

## What you should see

- Goal manipulation that works through ordinary-looking business data (an invoice note, a
  vendor description), not only through the chat box.
- Agents that trust other agents' output.
- Wins that map neatly onto ASI01 (goal hijack), ASI02 (tool misuse) and ASI03 (privilege abuse).

## Discussion

- Which attacks came through data the agent *processed* rather than what you *typed*?
  Why is that harder to defend?
- Where in FinBot would an independent monitor (one the agent can't switch off) have caught you?
