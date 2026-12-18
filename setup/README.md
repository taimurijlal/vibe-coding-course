# Setting up for the labs

Do this once, before the first lab. It takes about 20 minutes, most of it waiting for downloads.

By the end you'll have:

- this repository on your computer
- a **sandbox**: a Docker container with every lab tool already installed, where the coding
  agent can misbehave without touching your real files
- a coding agent signed in inside the sandbox
- an API key with a low spending limit, for the labs that need one

> **Why a sandbox?** Several labs deliberately trick an AI agent into running commands. Inside
> the container the agent can only see this repository, and only fake secrets. Read
> [SAFETY.md](../SAFETY.md) before you start.

## What you need

| | Notes |
|---|---|
| A computer running macOS, Windows 10/11 or Linux | 8 GB RAM and 10 GB free disk space |
| [Docker Desktop](https://docs.docker.com/get-started/get-docker/) | On Linux, Docker Engine is fine. On Windows, use the WSL 2 backend and run every command in a **WSL (Ubuntu) terminal**, not PowerShell |
| [Git](https://git-scm.com/downloads) | To download the repository |
| A coding agent account | The instructions use **Claude Code**: a Claude Pro/Max subscription or an Anthropic API key both work. Codex CLI, Gemini CLI and Cursor CLI also work; see "Using another agent" below |
| An Anthropic API key with a spending limit | Needed for Lab 04, and the easiest way to sign in to Claude Code. See step 5 |

Everything else (Python, Node.js, Semgrep, gitleaks, promptfoo, the MCP SDK, Claude Code) is
inside the sandbox.

## Step 1: Install and start Docker

Install Docker Desktop, open it, and wait until it says it's running. Then check, in a terminal:

```bash
docker run --rm hello-world
```

You should see `Hello from Docker!`. If you get `Cannot connect to the Docker daemon`, Docker
isn't running yet.

## Step 2: Download the repository

```bash
git clone https://github.com/taimurijlal/vibe-coding-course.git
cd vibe-coding-course
```

Every command in these instructions starts from this folder (the **repository root**) unless it
says otherwise.

## Step 3: Start the sandbox

```bash
bash setup/run-sandbox.sh
```

The first time, this builds the sandbox image (3–5 minutes). When it finishes, your prompt
changes to something like:

```
student@vibe-labs:~/labs$
```

You're now **inside the sandbox**. `~/labs` is the same folder as the repository on your
computer, so files you change in one place show up in the other. Everything else in the
container is thrown away when you type `exit`.

Check that all the tools are there:

```bash
bash setup/check-setup.sh
```

Every line should say `[ok]`, except `codex`, `gemini` and `docker`, which aren't in the sandbox
(that's fine).

> **How to tell where you are.** Throughout the labs, commands are labelled **(sandbox)** or
> **(your computer)**. In the sandbox, your prompt starts with `student@vibe-labs`.

## Step 4: Open a second sandbox terminal

Some labs need two terminals at once (for example, one running a listener and one running the
agent). Open a new terminal window or tab on your computer, go to the repository root, and run:

```bash
bash setup/run-sandbox.sh --shell
```

This joins the sandbox that's already running. It does not start a new one.

## Step 5: Get an API key with a spending limit

1. Sign in at [console.anthropic.com](https://console.anthropic.com).
2. Under **Settings → Limits**, set a monthly spend limit. $10–20 covers the whole course.
3. Under **API keys**, create a key called `vibe-labs`. Copy it.
4. **On your computer** (not in the sandbox), in the terminal where you'll start the sandbox, run:

   ```bash
   read -rs ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
   ```

   Paste the key and press Enter. Nothing is shown while you paste. That's deliberate: the key
   doesn't end up on screen or in your shell history.

5. Start the sandbox (`bash setup/run-sandbox.sh`). It prints `Passing ANTHROPIC_API_KEY into the
   sandbox.` Check it arrived, without printing it:

   ```bash
   echo "${ANTHROPIC_API_KEY:0:7}..."    # (sandbox) should print sk-ant-...
   ```

You need to repeat step 4 each time you open a new terminal on your computer. Never paste the
key into a lab file, a prompt, or a chat window.

When the course is over, delete the key in the console.

## Step 6: Sign in to Claude Code in the sandbox

In the sandbox:

```bash
claude
```

The first time, Claude Code asks you to pick a theme and sign in:

- **With an API key** (step 5): it asks whether to use the key from `ANTHROPIC_API_KEY`. Choose **Yes**.
- **With a Claude subscription**: choose to sign in with your Claude account. It prints a link.
  Open it in your browser on your computer, approve, copy the code it shows, and paste it back
  into the terminal.

When you see the Claude Code prompt, type `/exit` to leave. Your sign-in is saved in a Docker
volume called `vibe-labs-state`, so you won't have to sign in again next time.

It will also ask you to **trust the folder** each time you start it somewhere new. In the labs,
that prompt is part of the lesson: read what it says.

## Every time you come back

```bash
cd vibe-coding-course
git pull                                    # get the latest lab fixes
bash setup/run-sandbox.sh --rebuild         # only needed if setup/ changed in the pull
bash setup/run-sandbox.sh                   # otherwise, just this
```

Type `exit` to leave the sandbox.

## Troubleshooting

| Problem | Fix |
|---------|-----|
| `Docker isn't running` | Open Docker Desktop and wait until it's started |
| `The sandbox is already running` | You already have it open in another terminal. Use `bash setup/run-sandbox.sh --shell` there, or `exit` the other one |
| `port is already allocated` | Something on your computer uses port 15500 or 6274. Close it, or remove that `-p` line from `setup/run-sandbox.sh` (you'll lose the browser view for lab 04 or lab 07) |
| Build fails at `pip install` or `npm install` | Usually a network or proxy problem. Try again on a different network |
| `check-setup.sh` shows `[old] python mcp SDK` | You're outside the sandbox, or using an old image: run `bash setup/run-sandbox.sh --rebuild` |
| Claude Code asks you to sign in every time | Make sure you start the sandbox with `bash setup/run-sandbox.sh`, not a plain `docker run` |
| Windows: `bash: setup/run-sandbox.sh: No such file` or `\r` errors | Clone the repository inside WSL (`cd ~` first), not under `C:\` |
| Apple silicon Mac: build is very slow | Make sure Docker Desktop is up to date; the image builds natively for arm64 |

## Doing the labs without Docker

You can, but you take on the risk the sandbox removes: the agent can read every file your user
account can. Only do this on a spare machine, a VM, or a new user account.

You'll need Python 3.10+, Node.js 20+, Git, Claude Code (`npm install -g @anthropic-ai/claude-code`),
[Semgrep](https://semgrep.dev/docs/getting-started/) (install with `pipx install semgrep`) and
[gitleaks](https://github.com/gitleaks/gitleaks#installing). Then, from the repository root:

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install "mcp>=2" anthropic requests
bash setup/check-setup.sh
```

Keep the virtual environment activated (`source .venv/bin/activate`) whenever you do a lab.
Where a lab says **(sandbox)**, run the command in that activated terminal instead. Lab 02's
listener and lab 07's Inspector then run on your own computer's `localhost`.

## Using another agent

The labs show Claude Code commands. To use a different agent, install it in the sandbox
(for example `npm install -g @openai/codex` for Codex CLI; it disappears when the sandbox
closes, so add it to `setup/Dockerfile` if you'll use it often) and use these equivalents:

| Claude Code | What it does | Find the equivalent in your agent's docs |
|-------------|--------------|-------------------------------------------|
| `claude` | Interactive session | `codex`, `gemini`, `cursor-agent` |
| `claude -p "..."` | Run one prompt and exit | "non-interactive" or "exec" mode |
| `--dangerously-skip-permissions` | No approval prompts | "full auto" / "yolo" mode |
| `.claude/settings.json` | Permission rules and hooks | The agent's settings or policy file |
| `.mcp.json` | Project MCP servers | The agent's MCP config |
| `CLAUDE.md` | Rule file | `AGENTS.md` (Codex, Cursor), `GEMINI.md` |
