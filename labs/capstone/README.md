# Capstone — Secure an AI-Built App, End to End

**Module:** The Way Forward (2027) · **Time:** 2–4 hours · **Difficulty:** Pulls everything together

## The brief

Build a small web application with a coding agent of your choice, and prove it's secure by design.
Pick any idea (a to-do app, a booking form, an expense tracker) as long as it has **sign-in**,
**user input that reaches a database**, and **at least one third-party package**.

## Requirements

| Step | What to do | Course link |
|------|------------|-------------|
| 1. Build | Build the app with a coding agent | Lab 01 |
| 2. Specify | Write a spec with at least **five security requirements in EARS** | Lab 08 |
| 3. Guard | Add a rule file **and** a hook that blocks secrets and unapproved packages | Labs 05, 06, 08 |
| 4. Contain | Run the agent in a sandbox (container/VM) with a scoped, short-lived token | Lab 02 |
| 5. Scan | Run SAST, dependency and secret scanning; fix what you find | Lab 01 |
| Bonus | Complete at least one FinBot CTF challenge and map it to an ASI entry | Lab 03 |

## Submission

Submit a repository (or zip) containing:

- the app
- `specs/requirements.md` with your EARS security requirements
- your rule file (`AGENTS.md` / `CLAUDE.md`) and hook configuration
- `SUBMISSION.md`, filled in from [`submission-template.md`](submission-template.md)
- scan results before and after fixes

Use [`checklist.md`](checklist.md) to self-assess before you submit.
