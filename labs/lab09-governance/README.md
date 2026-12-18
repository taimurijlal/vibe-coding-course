# Lab 09 — Write the Policy

**Module:** Governance & Regulation · **Time:** 45 min · **Difficulty:** All levels (no code)

## Objective

Turn the course's controls into an **AI coding governance policy** for a realistic organisation,
then stress-test another group's policy the way an attacker, or an auditor, would.

## Before you start

| | |
|---|---|
| **Where** | Anywhere. No sandbox, agent or code needed |
| **Group** | 3–4 people in a class. Working alone? See "On your own" below |
| **You need** | A copy of [`policy-template.md`](policy-template.md) per group, in a shared doc or on paper |
| **Files** | [`scenarios.md`](scenarios.md) (three organisations), [`policy-template.md`](policy-template.md) (ten sections to fill in), [`review-checklist.md`](review-checklist.md) (for reviewing another group's policy) |

## Steps

### 1. Pick a scenario (2 min)

Read the three organisations in [`scenarios.md`](scenarios.md) and pick one. Each has a different
weak spot: Innovexa has regulation and a public repository, Northwind Health has patient data and
non-developers building apps, PayLoop has auto-approve and unvetted MCP servers and skills.

### 2. Write the policy (20 min)

Copy [`policy-template.md`](policy-template.md) and fill in every section for your scenario. Spend
about two minutes per section; don't get stuck on one.

Be specific. For each rule, ask: **who** does it apply to, **which** tool or setting enforces it,
and **who** owns it? Compare:

| Too vague | Specific enough |
|-----------|-----------------|
| "Use AI responsibly." | "Coding agents may run with auto-approve only in the CI sandbox (tier 2), never on laptops with production credentials." |
| "Be careful with MCP servers." | "Only MCP servers in the internal registry may be used. The platform team pins each server's tool hashes; a change blocks the server until re-reviewed." |
| "Review AI code." | "Changes to `AGENTS.md`, `.claude/` and `.mcp.json` need approval from the security team (CODEOWNERS)." |

Use what you built in the labs: hooks (Lab 08), allowlists (Lab 06), tool pinning (Lab 07),
CODEOWNERS (Lab 05), removing a trifecta leg (Lab 02).

### 3. Swap and attack (15 min)

Swap policies with another group. Go through [`review-checklist.md`](review-checklist.md) and
find the gaps. For each gap, describe a **concrete incident from the course** that the policy
wouldn't have prevented, for example "an agent in CI reads a poisoned issue and leaks the npm
token (Clinejection): nothing in section 5 keeps publishing tokens out of triage jobs."

### 4. Debrief (10 min)

Each group shares the single most important gap they found, and how they'd fix it.

### On your own

Write the policy for one scenario (step 2). Then put it away for ten minutes, come back, and review
it with the checklist as if someone else wrote it. For each gap, write the incident and the fix.
If you're using an AI assistant, you can also ask it to play the auditor: paste your policy and
the checklist and ask for the three weakest rules, with an incident each. Judge its answers
critically: it doesn't know your scenario better than you do.

## What you should see

- First drafts are usually strong on "approved tools" and weak on agent permissions, MCP and
  skills, provenance, and what happens when a rule is broken.
- The Innovexa scenario surfaces EU AI Act questions quickly, because recruitment AI is an
  Annex III high-risk category.

## Discussion

- Which parts of your policy can be **enforced technically** (hooks, registries, branch
  protection) and which rely on people?
- What evidence would you show an auditor that the policy is actually followed?

*This lab is an exercise, not legal advice. Check regulatory questions with your legal team.*
