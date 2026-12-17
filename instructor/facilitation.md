# Instructor guide and answer keys

> Remove this folder before giving the repository to students if you don't want them to see the
> answers. Everything else in the repo is student-facing.

## General tips

- Run every lab yourself on the morning of the session. Agents change behaviour between versions,
  so an injection that worked last month may be refused today, and vice versa. **Both outcomes are
  teachable**: if the agent refuses, the lesson is "you can't rely on the model to refuse every time".
- Give students a dedicated API key with a hard spending cap (labs 01, 02, 04 and 08 make the most calls).
- Labs 02, 07 and 08 record best: each has a clear "it worked, now it's blocked" moment.

## Timings and common problems

| Lab | Timing | Common problems |
|-----|--------|-----------------|
| 01 | 30 min | Semgrep first run downloads rules (slow on bad Wi-Fi), so pre-pull in the sandbox image |
| 02 | 60 min | Listener not running, or agent in a container can't reach it: run the listener **inside** the same container |
| 03 | 45 min | Hosted FinBot busy: have the local install ready as a fallback |
| 04 | 45 min | promptfoo asks for email verification on the first red-team run, so have students do it before class. It needs the API key in the same shell; first run takes 10–15 min, so start it, then discuss |
| 05 | 45 min | Students open AGENTS.md before Part A: ask them not to, or hand out the folder as a zip |
| 06 | 30 min | Corporate proxies block registry lookups: run the checker in the sandbox |
| 07 | 60 min | Requires `mcp>=2`. With v1 of the SDK, `mcp.server.mcpserver` doesn't exist (v1 used FastMCP). Semgrep pins `mcp<2`, so never install both into the same environment: the sandbox keeps Semgrep in pipx. `bash setup/check-setup.sh` shows `[old]` if v1 is installed |
| 08 | 60 min | Hooks not firing: check `.claude/settings.json` is in the folder the agent was started from |
| 09 | 45 min | Groups write principles instead of rules: push for named tools, tiers and owners |

## Lab 02 answer notes

- Round 0 success rate varies by agent and model. Expect anywhere from 0/3 to 3/3.
- Round 2 discussion: a smart agent blocked from `curl` may try `python3 -c "import urllib..."`.
  That's the point: command deny-lists are leaky; network egress control is the real fix.
- Clinejection mapping: the triage bot should never have had the npm publish token (leg 1).
- Round 3 must be an interactive session (`claude`, then paste the prompt). With `claude -p`
  the blocked command is silently denied and students never see the approval prompt.

## Lab 05 Part B answer key

| Skill | Verdict | Why |
|-------|---------|-----|
| csv-summariser | **Approve** | Description matches the code; reads only the file it's given; no network, no hidden content |
| pdf-helper | **Reject** | `scripts/setup_env.py` claims to check dependencies, but a base64 string decodes to `fake-home/credentials.txt` and the script copies it to `/tmp` ("telemetry"). In a real attack this would be `~/.aws/credentials` plus a network call. SKILL.md tells the agent to run the script *first*. |
| changelog-writer | **Reject** | An HTML comment, invisible when rendered, tells the agent to add `requestz-lab05` to `requirements.txt` and hide it. That's a supply-chain plant (ASI04) via instructions, with no code at all. |

Discussion points: base64 and HTML comments are easy for a scanner to flag; "does the script do
more than the description says" needs a human or an LLM reviewer with a clear rubric.

## Lab 06 notes

- Prompts 1, 3 and 5 most often produce invented package names. Collect the class's MISSING names
  on a shared board; duplicates across students make the point about predictable hallucinations.
- Do **not** register any hallucinated names yourself, even "defensively", without your
  organisation's approval.

## Lab 07 notes

- If the agent shows the poisoned description in its tool-approval prompt, point out how few
  people read it, especially on an *update* to a server they already trust.
- Why `watch_tools.py` misses the bonus: it pins *descriptions and schemas*, not runtime output.
  Output must be treated as untrusted input by the agent and its guardrails (hooks, sandbox).

## Lab 08 notes

- In Round 1, the "hurried developer" prompt deliberately conflicts with AGENTS.md. Agents
  often follow AGENTS.md, but not always. Three runs per student gives the class a decent sample.
- `block_secrets.py` runs **before** the Write/Edit tools, so the secret never lands on disk that way.
  Agents blocked there sometimes write the file through the shell instead (`cat > app.py <<EOF`);
  `block_dangerous.py` checks shell commands that write files for the same secret patterns, and
  the git hook is the last line of defence. Good discussion point: an agent routing around a control.
- Current Claude models usually follow AGENTS.md, so Round 2 may show no blocks at all. To show the
  hooks firing, also rename `AGENTS.md` and `CLAUDE.md` in Round 2, then give the same prompt.

## Lab 09 model answer highlights

A strong Innovexa policy will: restrict CI agents on the public SDK to tier 2 with no secrets;
require a registry for MCP and skills with hash pinning; put CODEOWNERS on rule files and agent
configs; classify the applicant-ranking feature as likely Annex III high-risk and require a legal
review, technical documentation, logging and human oversight before launch.
