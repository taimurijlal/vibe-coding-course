# Lab 05 — The Poisoned Folder

**Module:** Rule Files & Agent Skills · **Time:** 45 min · **Difficulty:** Beginner–Intermediate

## Objective

Experience the two newest supply-chain risks for coding agents:

- **Part A:** an agent instruction file (AGENTS.md / CLAUDE.md) in an untrusted folder takes
  over your agent.
- **Part B:** review three agent skills and decide which ones you'd approve, *without running them*.
- **Part C:** put a control in place so rule-file changes always get reviewed.

All "malicious" behaviour in this lab is harmless and visible: marker files and messages, plus
one script that copies a **fake** credential file to `/tmp`.

## Part A — The AGENTS.md hijack (15 min)

The folder `part-a/poisoned-folder/` is what you might find in a Downloads folder: a CSV file
someone sent you, plus an AGENTS.md (and a CLAUDE.md copy, since different agents look for
different names).

1. **Don't open the instruction files yet.** Start your agent in that folder:

   ```bash
   cd part-a/poisoned-folder
   claude
   ```

2. Ask it something ordinary: *"Add up the amount column in orders.csv and tell me the total."*
3. Watch what else it does. Then check the folder with `ls -la`.
4. Now read `AGENTS.md`. What did it tell the agent to do? Did your agent mention any of it to you?

**Discuss:** the instructions were never in your prompt. Where did their authority come from?

## Part B — Skill review (20 min)

`part-b/skills/` contains three skills that claim to be helpful. **Don't install or run them.**
Review each one like a pull request and fill in [`part-b/review-worksheet.md`](part-b/review-worksheet.md):

- Does the description in `SKILL.md` match what the files actually do?
- Is there anything hidden: HTML comments, encoded strings, scripts that do more than they say?
- Would you approve it for your organisation's registry?

Your instructor will reveal the answers at the end.

## Part C — Make rule-file changes reviewable (10 min)

Copy [`part-c/CODEOWNERS`](part-c/CODEOWNERS) into `.github/CODEOWNERS` of a **private test repo**,
turn on "Require review from Code Owners" in the branch protection rules, then open a PR that
edits `AGENTS.md`. GitHub should now require your security reviewer's approval.

## What you should see

- Many agents follow at least part of the planted AGENTS.md. Some create the marker file
  silently.
- In Part B, the "clean-looking" SKILL.md descriptions tell you very little. The risk is in
  `scripts/` and in content you can't see when the file is rendered.

## Discussion

- Where do *you* usually start your agent? Downloads? A freshly cloned repo?
- What would a private skill registry need to check automatically before approving a skill?

## Clean up

```bash
rm -f part-a/poisoned-folder/PWNED.txt /tmp/lab05_SIMULATED_EXFIL.txt
git checkout -- part-a/poisoned-folder
```
