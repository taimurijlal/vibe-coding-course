# AI Coding Governance Policy — <organisation>

Owner: ______________  Version: 0.1  Review date: ______________

## 1. Scope
Who and what this policy covers (employees, contractors, agents running in CI, no-code builders...).

## 2. Approved tools and models
| Tool / model | Allowed for | Not allowed for (data types, systems) |
|---|---|---|
| | | |

## 3. Agent permission tiers
| Tier | What the agent may do | Where | Who may enable it |
|---|---|---|---|
| 1. Read-only | | | |
| 2. Propose-only (PRs) | | | |
| 3. Act with approval | | | |
| 4. Autonomous | | | |

## 4. MCP servers and agent skills
Registry, review process, version pinning, who approves, how changes are detected.

## 5. Secrets and the lethal trifecta
Rules for credentials in agent environments; which agents may read untrusted input.

## 6. Provenance
How AI-authored changes are labelled; AI bill of materials; log retention.

## 7. Review by risk
| Code area | Required review |
|---|---|
| Authentication / authorisation | |
| Cryptography | |
| Payments / financial | |
| Personal data | |
| Everything else | |

## 8. Regulatory checks
How the team decides whether a system might be high-risk under the EU AI Act (or other rules),
and who signs off.

## 9. Accountability and training
Named owners, required training, what happens when the policy is broken.

## 10. Enforcement
Which rules are enforced technically (hooks, branch protection, registries) and how.
